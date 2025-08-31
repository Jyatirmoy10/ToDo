from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.method == "POST":
        new_task_text = request.POST.get("task")
        if new_task_text:
            task.task = new_task_text
            task.save()
            return redirect("home")

    return render(request, "edit_task.html", {"task": task})
