from django.urls import path
from . import views
urlpatterns = [
    path("boards/<int:board_id>/", views.board_detail),
    path("boards/<int:board_id>/task-counts/", views.task_count_by_column),
    path("tasks/", views.create_task),
    path("tasks/by-priority/", views.tasks_by_priority),
    path("tasks/<int:task_id>/", views.update_task),
    path("tasks/<int:task_id>/move/", views.move_task),
    path("tasks/<int:task_id>/delete/", views.delete_task),
]
