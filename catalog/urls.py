from django.urls import path
from . import views

urlpatterns = [
    path("", views.task_list, name="task_list"),
    path("tasks/add/", views.add_task, name="add_task"),
    path("tasks/update/<int:pk>/", views.update_task, name="update_task"),
    path("tasks/delete/<int:pk>/", views.delete_task, name="delete_task"),
    path(
        "tasks/toggle/<int:pk>/",
        views.toggle_task_status,
        name="toggle_task_status"
    ),
    path("tags/", views.tag_list, name="tag_list"),
    path("tags/add/", views.add_tag, name="add_tag"),
    path("tags/update/<int:pk>/", views.update_tag, name="update_tag"),
    path("tags/delete/<int:pk>/", views.delete_tag, name="delete_tag"),
]
