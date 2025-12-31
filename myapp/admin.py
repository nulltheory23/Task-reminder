from django.contrib import admin
from .models import Task

# Register your models here.
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display=['title', 'user', 'due_date', 'remind_before', 'reminded']
    list_filter=('reminded',)
    search_fields=('title', 'description')