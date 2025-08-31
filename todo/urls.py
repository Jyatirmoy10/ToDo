from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('edit/<int:task_id>/', views.edit_task, name='edit_task'),
    path('complete/<int:task_id>/', views.complete_task, name='complete_task'),
    path('undone/<int:task_id>/', views.undone_task, name='undone'),
    path('delete/<int:task_id>/', views.delete_task, name='delete_task'),
]
