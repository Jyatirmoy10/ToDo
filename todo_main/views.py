from django.shortcuts import render, redirect, get_object_or_404
from todo.models import Task

def home(request):
    tasks = Task.objects.filter(is_completed=False).order_by("-created_at")
    completed_tasks = Task.objects.filter(is_completed=True).order_by("-created_at")
    context = {
        "tasks": tasks,
        "completed_tasks": completed_tasks,
    }
    return render(request, "home.html", context)

def add_task(request):
    if request.method == "POST":
        task_name = request.POST.get("task")
        if task_name:
            Task.objects.create(task=task_name)
    return redirect("home")

def mark_as_done(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.is_completed = True
    task.save()
    return redirect("home")

def mark_as_undone(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.is_completed = False
    task.save()
    return redirect("home")

def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect("home")

def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == "POST":
        new_task = request.POST.get("task")
        if new_task:
            task.task = new_task
            task.save()
            return redirect("home")
    return render(request, "edit_task.html", {"task": task})
