from django.urls import path

from . import views

app_name = "game_history"

urlpatterns = [
    path("sessions/", views.GameSessionListCreateView.as_view(), name="session-list"),
    path(
        "sessions/<int:pk>/",
        views.GameSessionDetailView.as_view(),
        name="session-detail",
    ),
    path("sessions/my/", views.MyGameSessionsView.as_view(), name="my-sessions"),
    path("leaderboard/", views.LeaderboardView.as_view(), name="leaderboard"),
]
