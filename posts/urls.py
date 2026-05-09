from django.urls import path
from . import views

urlpatterns = [
    path('', views.all_tasks, name='all_tasks'),
    path('completed/', views.completed_tasks, name='completed_tasks'),
    path('uncompleted/', views.uncompleted_tasks, name='uncompleted_tasks'),
    path('toggle/<int:pk>/', views.toggle_task, name='toggle_task'),
    path('create/', views.create_task, name='create_task'),
    path('delete/<int:pk>/', views.delete_task, name='delete_task'),
    path('edit/<int:pk>/', views.edit_task, name='edit_task'),
    path('clear-completed/', views.clear_completed, name='clear_completed'),
]