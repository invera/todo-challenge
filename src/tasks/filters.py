import django_filters
from .models import Task

class TaskFilter(django_filters.FilterSet):
    created_date = django_filters.DateFromToRangeFilter(field_name="created_at", label="created_between")
    class Meta:
        model = Task
        fields = ["created_date"]