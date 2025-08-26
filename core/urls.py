from django.urls import path
from .views import index, add_user, delete_user

urlpatterns = [
    path("", index, name="index"),
    path("users/add/", add_user, name="add_user"),
    path("users/<int:user_id>/delete/", delete_user, name="delete_user"),
]


