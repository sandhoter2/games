from rest_framework import serializers

from .models import GameSession, Leaderboard, RoundHistory


class RoundHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = RoundHistory
        fields = "__all__"
        read_only_fields = ["id", "created_at"]


class GameSessionSerializer(serializers.ModelSerializer):
    rounds = RoundHistorySerializer(many=True, read_only=True)
    accuracy = serializers.ReadOnlyField()
    defense_rating = serializers.ReadOnlyField()

    class Meta:
        model = GameSession
        fields = "__all__"
        read_only_fields = ["id", "user", "started_at", "ended_at"]


class LeaderboardSerializer(serializers.ModelSerializer):
    user_email = serializers.EmailField(source="user.email", read_only=True)
    user_name = serializers.SerializerMethodField()

    class Meta:
        model = Leaderboard
        fields = "__all__"
        read_only_fields = ["id", "created_at", "updated_at"]

    def get_user_name(self, obj):
        return obj.user.get_full_name()
