from django.urls import path
from . import views

app_name = 'task'

urlpatterns = [
    path('manager/', views.manager_view, name='manager'),
    path('employee/', views.employee_view, name='employee'),
    path('add/', views.task_add, name='task_add'),
    path('task/<int:task_id>/edit/', views.task_edit, name='task_edit'),
    path('task/<int:task_id>/delete/', views.task_delete, name='task_delete'),
    path('task/<int:task_id>/assign/', views.task_assign, name='task_assign'),
    path('task/<int:task_id>/status/', views.task_status_update, name='task_status_update'),

    path('assign/<int:task_id>/', views.assign_to_me, name='assign_to_me'),
    path('update_status/<int:task_id>/', views.update_status, name='update_status'),
]
