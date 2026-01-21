from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('add-todo/', views.add_todo, name='add_todo'),
    path('delete-todo/<uuid:todo_id>/', views.delete_todo, name='delete_todo'),
    path('mark-complete/<uuid:todo_id>/', views.mark_complete, name='mark_complete'),
    path('mark-incomplete/<uuid:todo_id>/', views.mark_incomplete, name='mark_incomplete'),
]