from django import forms
from django.contrib.auth.models import User
from .models import Board, Task, Comment


class BoardForm(forms.ModelForm):
    class Meta:
        model = Board
        fields = ['name', 'description', 'color', 'members']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Board name'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Description (optional)'}),
            'color': forms.TextInput(attrs={'class': 'form-control form-control-color', 'type': 'color'}),
            'members': forms.SelectMultiple(attrs={'class': 'form-select'}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if user:
            self.fields['members'].queryset = User.objects.exclude(id=user.id)
        self.fields['members'].required = False


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'board', 'assigned_to', 'status', 'priority', 'due_date']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Task title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'board': forms.Select(attrs={'class': 'form-select'}),
            'assigned_to': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'priority': forms.Select(attrs={'class': 'form-select'}),
            'due_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        board = kwargs.pop('board', None)
        super().__init__(*args, **kwargs)
        if user:
            # Only show boards user has access to
            self.fields['board'].queryset = Board.objects.filter(
                models.Q(owner=user) | models.Q(members=user)
            ).distinct()
            self.fields['assigned_to'].queryset = User.objects.all()
        if board:
            self.fields['board'].initial = board
        self.fields['assigned_to'].required = False
        self.fields['due_date'].required = False
        self.fields['description'].required = False

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        board = kwargs.pop('board', None)
        super().__init__(*args, **kwargs)
        from django.db import models as m
        if user:
            from .models import Board as B
            self.fields['board'].queryset = B.objects.filter(
                m.Q(owner=user) | m.Q(members=user)
            ).distinct()
        self.fields['assigned_to'].queryset = User.objects.all()
        self.fields['assigned_to'].required = False
        self.fields['due_date'].required = False
        self.fields['description'].required = False
        if board:
            self.fields['board'].initial = board


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Add a comment...'
            }),
        }
