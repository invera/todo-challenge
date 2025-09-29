from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("id", "content", "owner", "is_completed", "created_at", "updated_at")
    list_filter = ("is_completed", "created_at")
    search_fields = ("content", "owner__username")
    ordering = ("-created_at",)
    readonly_fields = ("created_at", "updated_at")