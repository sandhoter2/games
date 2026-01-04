from django.urls import path

from . import views

app_name = "users"

urlpatterns = [
    path("me/", views.CurrentUserView.as_view(), name="current-user"),
    path("<int:pk>/", views.UserDetailView.as_view(), name="user-detail"),
]
