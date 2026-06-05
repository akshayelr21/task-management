from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Count
from django.contrib.auth.models import User
from .models import Board, Task, Comment
from .forms import BoardForm, TaskForm, CommentForm


@login_required
def dashboard(request):
    """Main dashboard with overview"""
    user = request.user
    boards = Board.objects.filter(Q(owner=user) | Q(members=user)).distinct()

    # Stats
    my_tasks = Task.objects.filter(assigned_to=user)
    total_tasks = my_tasks.count()
    todo_count = my_tasks.filter(status='todo').count()
    in_progress_count = my_tasks.filter(status='in_progress').count()
    done_count = my_tasks.filter(status='done').count()
    overdue_tasks = [t for t in my_tasks if t.is_overdue()]

    # Recent tasks
    recent_tasks = Task.objects.filter(
        Q(board__owner=user) | Q(board__members=user)
    ).distinct().order_by('-updated_at')[:5]

    context = {
        'boards': boards,
        'total_tasks': total_tasks,
        'todo_count': todo_count,
        'in_progress_count': in_progress_count,
        'done_count': done_count,
        'overdue_count': len(overdue_tasks),
        'recent_tasks': recent_tasks,
    }
    return render(request, 'tasks/dashboard.html', context)


# ─── Board Views ───────────────────────────────────────────────────────────────

@login_required
def board_list(request):
    user = request.user
    boards = Board.objects.filter(Q(owner=user) | Q(members=user)).distinct()
    return render(request, 'tasks/board_list.html', {'boards': boards})


@login_required
def board_create(request):
    if request.method == 'POST':
        form = BoardForm(request.POST, user=request.user)
        if form.is_valid():
            board = form.save(commit=False)
            board.owner = request.user
            board.save()
            form.save_m2m()
            messages.success(request, f'Board "{board.name}" created successfully!')
            return redirect('board_detail', pk=board.pk)
    else:
        form = BoardForm(user=request.user)
    return render(request, 'tasks/board_form.html', {'form': form, 'title': 'Create Board'})


@login_required
def board_detail(request, pk):
    board = get_object_or_404(Board, pk=pk)
    user = request.user

    # Check access
    if board.owner != user and user not in board.members.all():
        messages.error(request, 'You do not have access to this board.')
        return redirect('board_list')

    tasks_by_status = {
        'todo': board.tasks.filter(status='todo'),
        'in_progress': board.tasks.filter(status='in_progress'),
        'review': board.tasks.filter(status='review'),
        'done': board.tasks.filter(status='done'),
    }

    context = {
        'board': board,
        'tasks_by_status': tasks_by_status,
    }
    return render(request, 'tasks/board_detail.html', context)


@login_required
def board_edit(request, pk):
    board = get_object_or_404(Board, pk=pk, owner=request.user)
    if request.method == 'POST':
        form = BoardForm(request.POST, instance=board, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Board updated successfully!')
            return redirect('board_detail', pk=board.pk)
    else:
        form = BoardForm(instance=board, user=request.user)
    return render(request, 'tasks/board_form.html', {'form': form, 'title': 'Edit Board', 'board': board})


@login_required
def board_delete(request, pk):
    board = get_object_or_404(Board, pk=pk, owner=request.user)
    if request.method == 'POST':
        board.delete()
        messages.success(request, 'Board deleted.')
        return redirect('board_list')
    return render(request, 'tasks/confirm_delete.html', {'object': board, 'type': 'Board'})


# ─── Task Views ────────────────────────────────────────────────────────────────

@login_required
def task_create(request, board_pk=None):
    board = get_object_or_404(Board, pk=board_pk) if board_pk else None
    if request.method == 'POST':
        form = TaskForm(request.POST, user=request.user, board=board)
        if form.is_valid():
            task = form.save(commit=False)
            task.created_by = request.user
            task.save()
            messages.success(request, f'Task "{task.title}" created!')
            return redirect('board_detail', pk=task.board.pk)
    else:
        form = TaskForm(user=request.user, board=board)
    return render(request, 'tasks/task_form.html', {'form': form, 'title': 'Create Task', 'board': board})


@login_required
def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk)
    comment_form = CommentForm()

    if request.method == 'POST':
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.task = task
            comment.author = request.user
            comment.save()
            messages.success(request, 'Comment added.')
            return redirect('task_detail', pk=task.pk)

    context = {
        'task': task,
        'comment_form': comment_form,
        'comments': task.comments.all(),
    }
    return render(request, 'tasks/task_detail.html', context)


@login_required
def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated!')
            return redirect('task_detail', pk=task.pk)
    else:
        form = TaskForm(instance=task, user=request.user)
    return render(request, 'tasks/task_form.html', {'form': form, 'title': 'Edit Task'})


@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    board_pk = task.board.pk
    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted.')
        return redirect('board_detail', pk=board_pk)
    return render(request, 'tasks/confirm_delete.html', {'object': task, 'type': 'Task'})


@login_required
def task_update_status(request, pk):
    """Quick status update via AJAX or form"""
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(Task.STATUS_CHOICES):
            task.status = new_status
            task.save()
            messages.success(request, f'Status updated to "{task.get_status_display()}"')
    return redirect('task_detail', pk=pk)


@login_required
def my_tasks(request):
    """All tasks assigned to the logged-in user"""
    status_filter = request.GET.get('status', '')
    priority_filter = request.GET.get('priority', '')

    tasks = Task.objects.filter(assigned_to=request.user)
    if status_filter:
        tasks = tasks.filter(status=status_filter)
    if priority_filter:
        tasks = tasks.filter(priority=priority_filter)

    context = {
        'tasks': tasks,
        'status_filter': status_filter,
        'priority_filter': priority_filter,
        'status_choices': Task.STATUS_CHOICES,
        'priority_choices': Task.PRIORITY_CHOICES,
    }
    return render(request, 'tasks/my_tasks.html', context)
