from django.urls import path
from . import views

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),
    path('my-tasks/', views.my_tasks, name='my_tasks'),

    # Boards
    path('boards/', views.board_list, name='board_list'),
    path('boards/create/', views.board_create, name='board_create'),
    path('boards/<int:pk>/', views.board_detail, name='board_detail'),
    path('boards/<int:pk>/edit/', views.board_edit, name='board_edit'),
    path('boards/<int:pk>/delete/', views.board_delete, name='board_delete'),

    # Tasks
    path('tasks/create/', views.task_create, name='task_create'),
    path('tasks/create/<int:board_pk>/', views.task_create, name='task_create_for_board'),
    path('tasks/<int:pk>/', views.task_detail, name='task_detail'),
    path('tasks/<int:pk>/edit/', views.task_edit, name='task_edit'),
    path('tasks/<int:pk>/delete/', views.task_delete, name='task_delete'),
    path('tasks/<int:pk>/status/', views.task_update_status, name='task_update_status'),
]
