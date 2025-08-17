from django.contrib import admin
from task.models import Task

class TaskAdmin(admin.ModelAdmin):
    list_display=['task','is_completed','created_at','updated_at']
    list_editable=['is_completed']
# Register your models here.
admin.site.register(Task,TaskAdmin) 