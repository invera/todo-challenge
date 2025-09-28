from django.urls import path
from .views import TaskListCreateView, TaskDetailView, TaskCompleteView, RegisterView

urlpatterns = [
    path("auth/register/", RegisterView.as_view(), name="register"),
    path("tasks/", TaskListCreateView.as_view(), name="task_list_create"),
    path("tasks/<int:pk>/", TaskDetailView.as_view(), name="task_detail"),
    path("tasks/<int:pk>/complete/", TaskCompleteView.as_view(), name="task_complete"),
]