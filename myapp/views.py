from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Task
from .forms import TaskForm
from django.utils import timezone
from django.http import JsonResponse
from datetime import timedelta

@login_required
def check_reminders(request):
    now = timezone.now()
    due_tasks = Task.objects.filter(
        user=request.user,
        reminded=True,
        notified=False,
        due_date__lte=now + timedelta(minutes=5)
    )
    data = [{"title": t.title, "description": t.description} for t in due_tasks]

    for t in due_tasks:
        t.notified = True
        t.save()

    return JsonResponse(data, safe=False)

@login_required
def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('reminders:task_list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'reminders/edit_task.html', {'form': form})

@login_required
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('reminders:task_list')
    return render(request, 'reminders/confirm_delete.html', {'task': task})

@login_required
def task_list(request):
    tasks = Task.objects.filter(user=request.user)
    return render(request, 'reminders/task_list.html', {'tasks': tasks})

@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('reminders:task_list')
    else:
        form = TaskForm()
    return render(request, 'reminders/task_create.html', {'form': form})

@login_required
def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    return render(request, 'reminders/task_detail.html', {'task': task})