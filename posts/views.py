from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import Task
from .forms import TaskForm

# Вспомогательная функция для процентов
def get_stats():
    total = Task.objects.count()
    if total == 0:
        return 0
    completed = Task.objects.filter(is_completed=True).count()
    return round((completed / total) * 100)

# 1. Все задачи
def all_tasks(request):
    tasks = Task.objects.all().order_by('-created_at')
    return render(request, 'posts/all_tasks.html', {
        'tasks': tasks, 
        'progress': get_stats()
    })

# 2. Только выполненные
def completed_tasks(request):
    tasks = Task.objects.filter(is_completed=True)
    return render(request, 'posts/completed.html', {'tasks': tasks})

# 3. Невыполненные
def uncompleted_tasks(request):
    tasks = Task.objects.filter(is_completed=False)
    return render(request, 'posts/uncompleted.html', {'tasks': tasks})

# 4. Переключатель (выполнено/нет)
def toggle_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if not task.is_completed:
        task.is_completed = True
        task.completed_at = timezone.now()
    else:
        task.is_completed = False
        task.completed_at = None
    task.save()
    return redirect('all_tasks')

# 5. Создание
def create_task(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('all_tasks')
    else:
        form = TaskForm()
    return render(request, 'posts/task_form.html', {'form': form})

# 6. Удаление
def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('all_tasks')

# Редактирование задачи
def edit_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('all_tasks')
    else:
        form = TaskForm(instance=task)
    return render(request, 'posts/task_form.html', {'form': form, 'edit': True})

# Удаление всех выполненных одним махом
def clear_completed(request):
    Task.objects.filter(is_completed=True).delete()
    return redirect('all_tasks')