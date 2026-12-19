from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_http_methods
from django.contrib import messages

from .models import Todo
from .forms import TodoForm


def task_list(request):
    tasks = Todo.objects.all()
    return render(request, 'tasks/task_list.html', {'tasks': tasks})


def task_detail(request, pk):
    task = get_object_or_404(Todo, pk=pk)
    return render(request, 'tasks/task_detail.html', {'task': task})


@require_http_methods(["GET", "POST"])
def task_create(request):
    if request.method == 'POST':
        form = TodoForm(request.POST)
        if form.is_valid():
            task = form.save()
            messages.success(request, 'Task created successfully.')
            return redirect('tasks:task_detail', pk=task.pk)
    else:
        form = TodoForm()

    return render(request, 'tasks/task_form.html', {
        'form': form,
        'page_title': 'Create New Task'
    })


@require_http_methods(["GET", "POST"])
def task_update(request, pk):
    task = get_object_or_404(Todo, pk=pk)

    if request.method == 'POST':
        form = TodoForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated successfully.')
            return redirect('tasks:task_detail', pk=task.pk)
    else:
        form = TodoForm(instance=task)

    return render(request, 'tasks/task_form.html', {
        'form': form,
        'page_title': 'Edit Task',
        'task': task
    })


@require_http_methods(["GET", "POST"])
def task_delete(request, pk):
    task = get_object_or_404(Todo, pk=pk)

    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted successfully.')
        return redirect('tasks:task_list')

    return render(request, 'tasks/task_confirm_delete.html', {
        'task': task
    })