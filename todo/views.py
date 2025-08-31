from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

def home(request):
    if request.method == 'POST':
        task_text = request.POST.get('task')
        if task_text:
            Task.objects.create(task=task_text)

    tasks = Task.objects.filter(is_completed=False).order_by('created_at')
    completed_tasks = Task.objects.filter(is_completed=True).order_by('created_at')

    context = {
        'tasks': tasks,
        'completed_tasks': completed_tasks,
    }
    return render(request, 'home.html', context)

def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        task_text = request.POST.get('task')
        if task_text:
            task.task = task_text
            task.save()
            return redirect('home')

    context = {'task': task}
    return render(request, 'edit_task.html', context)

def complete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.is_completed = True
    task.save()
    return redirect('home')

def undone_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.is_completed = False
    task.save()
    return redirect('home')

def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect('home')
