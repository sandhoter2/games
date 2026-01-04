from rest_framework import generics, permissions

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
