from rest_framework import generics, permissions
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

    queryset = Leaderboard.objects.filter(period="all_time")[:100]
    serializer_class = LeaderboardSerializer
    permission_classes = [permissions.AllowAny]
