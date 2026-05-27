from django.shortcuts import render, redirect
from .models import Task

def task_list(request):
    # Fetch all tasks from the database
    tasks = Task.objects.all().order_by('-created_at')
    
    # Handle task creation if form is submitted
    if request.method == "POST":
        title = request.POST.get('title')
        if title:
            Task.objects.create(title=title)
        return redirect('task_list')

    return render(request, 'tasks/task_list.html', {'tasks': tasks})

def toggle_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.is_completed = not task.is_completed
    task.save()
    return redirect('task_list')