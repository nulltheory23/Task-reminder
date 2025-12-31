from django.core.management.base import BaseCommand
from django.utils import timezone
from myapp.models import Task
from datetime import timedelta

class Command(BaseCommand):
    help = 'Mark tasks as reminded when due'

    def handle(self, *args, **kwargs):
        now = timezone.now()
        tasks = Task.objects.filter(reminded=False)

        for task in tasks:
            reminder_time = task.due_date - timedelta(minutes=task.remind_before)
            if reminder_time <= now:
                task.reminded = True
                task.save()

        self.stdout.write(self.style.SUCCESS("Tasks marked as reminded successfully!"))