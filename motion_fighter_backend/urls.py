"""
URL configuration for motion_fighter_backend project.
"""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from rest_framework_simplejwt.views import (TokenObtainPairView,
                                            TokenRefreshView)

urlpatterns = [
    # Admin
    path("admin/", admin.site.urls),
    # API Authentication
    path("api/auth/", include("dj_rest_auth.urls")),
    path("api/auth/registration/", include("dj_rest_auth.registration.urls")),
    path("api/auth/social/", include("allauth.socialaccount.urls")),
    # JWT Tokens
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    # App URLs
    path("api/users/", include("users.urls")),
    path("api/profiles/", include("profiles.urls")),
    path("api/game/", include("game_history.urls")),
    path("api/face-auth/", include("face_auth.urls")),
    # Game Frontend
    path("", include("api.urls")),  # Main game routes
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Admin site customization
admin.site.site_header = "Motion Fighter Admin"
admin.site.site_title = "Motion Fighter Admin Portal"
admin.site.index_title = "Welcome to Motion Fighter Administration"
