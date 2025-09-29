import logging
from django.utils import timezone
from rest_framework import generics, permissions, filters, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Task
from .serializers import TaskSerializer, RegisterSerializer
from .permissions import IsOwner
from .filters import TaskFilter

log = logging.getLogger("tasks")

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class TaskListCreateView(generics.ListCreateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_class = TaskFilter
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["content"]
    ordering_fields = ["created_at", "updated_at"]

    def get_queryset(self):
        qs = Task.objects.filter(owner=self.request.user)
        log.info("list_tasks user=%s count=%d", self.request.user.username, qs.count())
        return qs

    def perform_create(self, serializer):
        instance = serializer.save(owner=self.request.user)
        log.info("create_task id=%s user=%s", instance.id, self.request.user.username)

class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]
    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)

class TaskCompleteView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def post(self, request, pk):
        try:
            task = Task.objects.get(pk=pk, owner=request.user)
        except Task.DoesNotExist:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        task.is_completed = True
        task.updated_at = timezone.now()
        task.save(update_fields=["is_completed", "updated_at"])
        log.info("complete_task id=%s user=%s", task.id, request.user.username)
        return Response(TaskSerializer(task).data)