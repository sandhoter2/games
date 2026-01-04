from django.urls import path

from . import views

app_name = "profiles"

urlpatterns = [
    path("me/", views.MyProfileView.as_view(), name="my-profile"),
    path("<int:pk>/", views.ProfileDetailView.as_view(), name="profile-detail"),
    path("leaderboard/", views.LeaderboardListView.as_view(), name="leaderboard"),
]
