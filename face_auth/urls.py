from django.urls import path

from . import views

app_name = "face_auth"

urlpatterns = [
    path(
        "encodings/", views.FaceEncodingListCreateView.as_view(), name="encoding-list"
    ),
    path(
        "encodings/<int:pk>/",
        views.FaceEncodingDetailView.as_view(),
        name="encoding-detail",
    ),
    path("verify/", views.FaceVerifyView.as_view(), name="verify"),
    path("settings/", views.FaceAuthSettingsView.as_view(), name="settings"),
]
