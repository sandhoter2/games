from django.urls import path

from . import views

app_name = "api"

urlpatterns = [
    path("", views.GameIndexView.as_view(), name="index"),
    path("game/", views.GameView.as_view(), name="game"),
]
