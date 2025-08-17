from django.db import models


   
# Create your models here.

# To interact with database
class Task(models.Model):
    task=models.CharField(max_length=50)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    is_completed=models.BooleanField()
 