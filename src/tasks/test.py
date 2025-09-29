from django.urls import reverse
from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from src.tasks.models import Task

class TodoApiTest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        res = self.client.post(reverse('token_obtain_pair'), {'username': 'testuser', 'password': 'testpass123'})
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.token = res.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.token}')

    def test_create_and_list_task(self):
        res = self.client.post(reverse('task_list_create'), {'content': 'Write project report'})
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        res = self.client.get(reverse('task_list_create'))
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(res.data['results']), 1)

    def test_complete_task(self):
        t = Task.objects.create(owner=self.user, content='Schedule dentist appointment')
        res = self.client.post(reverse('task_complete', args=[t.id]))
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertTrue(res.data['is_completed'])

    def test_search_and_filter(self):
        Task.objects.create(owner=self.user, content='Buy groceries at the supermarket')
        Task.objects.create(owner=self.user, content='Review pull requests on GitHub')
        res = self.client.get(reverse('task_list_create'), {'search': 'GitHub'})
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertTrue(any('GitHub' in t['content'] for t in res.data['results']))
        res = self.client.get(reverse('task_list_create'), {
            'created_date_after': '2000-01-01',
            'created_date_before': '2100-01-01'
        })
        self.assertEqual(res.status_code, status.HTTP_200_OK)

    def test_unauthorized_list_returns_401(self):
        self.client.credentials()  
        res = self.client.get(reverse('task_list_create'))
        self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_blank_content_returns_400(self):
        res = self.client.post(reverse('task_list_create'), {'content': '   '})
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)
