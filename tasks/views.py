from django.shortcuts import render, get_object_or_404
from .models import Task

def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'tasks/task_list.html', {'tasks': tasks})

def add_task(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        if title:
            Task.objects.create(title=title)
    tasks = Task.objects.all()
    return render(request, 'tasks/partials/task_list_items.html', {'tasks': tasks})

def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    tasks = Task.objects.all()
    return render(request, 'tasks/partials/task_list_items.html', {'tasks': tasks})

def toggle_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.completed = not task.completed
    task.save()
    tasks = Task.objects.all()
    return render(request, 'tasks/partials/task_list_items.html', {'tasks': tasks})
