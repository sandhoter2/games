from rest_framework import serializers

from .models import FaceAuthAttempt, FaceAuthSettings, FaceEncoding


class FaceEncodingSerializer(serializers.ModelSerializer):
    class Meta:
        model = FaceEncoding
        fields = "__all__"
        read_only_fields = ["id", "user", "created_at", "last_used", "use_count"]


class FaceAuthAttemptSerializer(serializers.ModelSerializer):
    class Meta:
        model = FaceAuthAttempt
        fields = "__all__"
        read_only_fields = ["id", "created_at"]


class FaceAuthSettingsSerializer(serializers.ModelSerializer):
    is_locked_out = serializers.SerializerMethodField()

    class Meta:
        model = FaceAuthSettings
        fields = "__all__"
        read_only_fields = [
            "id",
            "user",
            "last_lockout",
            "failed_attempts_count",
            "created_at",
            "updated_at",
        ]

    def get_is_locked_out(self, obj):
        return obj.is_locked_out()
