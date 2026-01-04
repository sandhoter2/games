#!/usr/bin/env python
"""
Generate URL configurations and views for all apps
"""

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

FILES = {
    "users/urls.py": """from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path('me/', views.CurrentUserView.as_view(), name='current-user'),
    path('<int:pk>/', views.UserDetailView.as_view(), name='user-detail'),
]
""",
    "users/views.py": '''from rest_framework import generics, permissions
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from .serializers import UserSerializer

User = get_user_model()


class CurrentUserView(generics.RetrieveUpdateAPIView):
    """Get or update current user"""
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user


class UserDetailView(generics.RetrieveAPIView):
    """Get user details by ID"""
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
''',
    "profiles/urls.py": """from django.urls import path
from . import views

app_name = 'profiles'

urlpatterns = [
    path('me/', views.MyProfileView.as_view(), name='my-profile'),
    path('<int:pk>/', views.ProfileDetailView.as_view(), name='profile-detail'),
    path('leaderboard/', views.LeaderboardListView.as_view(), name='leaderboard'),
]
""",
    "profiles/views.py": '''from rest_framework import generics, permissions
from .models import UserProfile
from .serializers import UserProfileSerializer


class MyProfileView(generics.RetrieveUpdateAPIView):
    """Get or update current user's profile"""
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user.profile


class ProfileDetailView(generics.RetrieveAPIView):
    """Get profile by ID"""
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class LeaderboardListView(generics.ListAPIView):
    """Get top profiles by score"""
    queryset = UserProfile.objects.all()[:100]
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.AllowAny]
''',
    "game_history/urls.py": """from django.urls import path
from . import views

app_name = 'game_history'

urlpatterns = [
    path('sessions/', views.GameSessionListCreateView.as_view(), name='session-list'),
    path('sessions/<int:pk>/', views.GameSessionDetailView.as_view(), name='session-detail'),
    path('sessions/my/', views.MyGameSessionsView.as_view(), name='my-sessions'),
    path('leaderboard/', views.LeaderboardView.as_view(), name='leaderboard'),
]
""",
    "game_history/views.py": '''from rest_framework import generics, permissions
from rest_framework.response import Response
from .models import GameSession, Leaderboard
from .serializers import GameSessionSerializer, LeaderboardSerializer


class GameSessionListCreateView(generics.ListCreateAPIView):
    """List all game sessions or create a new one"""
    queryset = GameSession.objects.all()
    serializer_class = GameSessionSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class GameSessionDetailView(generics.RetrieveAPIView):
    """Get details of a specific game session"""
    queryset = GameSession.objects.all()
    serializer_class = GameSessionSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class MyGameSessionsView(generics.ListAPIView):
    """Get current user's game sessions"""
    serializer_class = GameSessionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return GameSession.objects.filter(user=self.request.user)


class LeaderboardView(generics.ListAPIView):
    """Get leaderboard"""
    queryset = Leaderboard.objects.filter(period='all_time')[:100]
    serializer_class = LeaderboardSerializer
    permission_classes = [permissions.AllowAny]
''',
    "face_auth/urls.py": """from django.urls import path
from . import views

app_name = 'face_auth'

urlpatterns = [
    path('encodings/', views.FaceEncodingListCreateView.as_view(), name='encoding-list'),
    path('encodings/<int:pk>/', views.FaceEncodingDetailView.as_view(), name='encoding-detail'),
    path('verify/', views.FaceVerifyView.as_view(), name='verify'),
    path('settings/', views.FaceAuthSettingsView.as_view(), name='settings'),
]
""",
    "face_auth/views.py": '''from rest_framework import generics, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import FaceEncoding, FaceAuthSettings, FaceAuthAttempt
from .serializers import FaceEncodingSerializer, FaceAuthSettingsSerializer


class FaceEncodingListCreateView(generics.ListCreateAPIView):
    """List or create face encodings"""
    serializer_class = FaceEncodingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return FaceEncoding.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class FaceEncodingDetailView(generics.RetrieveDestroyAPIView):
    """Get or delete a face encoding"""
    serializer_class = FaceEncodingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return FaceEncoding.objects.filter(user=self.request.user)


class FaceVerifyView(APIView):
    """Verify a face against stored encodings"""
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        # TODO: Implement face verification logic using MediaPipe
        return Response({
            'verified': False,
            'message': 'Face verification not yet implemented',
            'confidence': 0.0
        })


class FaceAuthSettingsView(generics.RetrieveUpdateAPIView):
    """Get or update face auth settings"""
    serializer_class = FaceAuthSettingsSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        settings, created = FaceAuthSettings.objects.get_or_create(user=self.request.user)
        return settings
''',
    "api/urls.py": """from django.urls import path
from . import views

app_name = 'api'

urlpatterns = [
    path('', views.GameIndexView.as_view(), name='index'),
    path('game/', views.GameView.as_view(), name='game'),
]
""",
    "api/views.py": '''from django.views.generic import TemplateView
from django.shortcuts import render


class GameIndexView(TemplateView):
    """Main game landing page"""
    template_name = 'index.html'


class GameView(TemplateView):
    """Game play page"""
    template_name = 'game.html'
''',
}


def create_file(filepath, content):
    """Create a file with content"""
    full_path = os.path.join(BASE_DIR, filepath)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)

    with open(full_path, "w") as f:
        f.write(content)
    print(f"✓ Created: {filepath}")


def main():
    print("🚀 Generating URL configurations and views...\n")

    for filepath, content in FILES.items():
        create_file(filepath, content)

    print("\n✅ All URL configurations and views created!")


if __name__ == "__main__":
    main()
