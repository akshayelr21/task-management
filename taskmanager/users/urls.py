from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    path('', views.user_list, name='user_list'),
    path('profile/', views.user_profile, name='user_profile'),
    path('profile/<int:pk>/', views.user_profile, name='user_profile_detail'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
]
