from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

# Create your models here.
class Task(models.Model):
    user= models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
    title= models.CharField(max_length=200)
    description= models.TextField(blank=True)
    due_date= models.DateTimeField()
    remind_before= models.PositiveBigIntegerField(help_text='Minutes before due_date to remind', default=60)
    reminded= models.BooleanField(default=False)
    notified = models.BooleanField(default=False)
    created_at= models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['due_date']

    def __str__(self):
       return f"{self.title} (due{self.due_date})"

    def get_reminder_time(self):
        from datetime import timedelta
        return self.due_date - timedelta(minutes=self.remind_before)
        