from rest_framework import serializers

from .models import UserProfile


class UserProfileSerializer(serializers.ModelSerializer):
    """Serializer for user profile"""

    win_rate = serializers.ReadOnlyField()
    average_score = serializers.ReadOnlyField()

    class Meta:
        model = UserProfile
        fields = [
            "id",
            "avatar",
            "bio",
            "skill_level",
            "total_games_played",
            "total_wins",
            "total_losses",
            "total_knockouts",
            "highest_score",
            "total_score",
            "win_streak",
            "longest_win_streak",
            "win_rate",
            "average_score",
            "camera_enabled_by_default",
            "sound_enabled",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "total_games_played",
            "total_wins",
            "total_losses",
            "total_knockouts",
            "highest_score",
            "total_score",
            "win_streak",
            "longest_win_streak",
            "created_at",
            "updated_at",
        ]
