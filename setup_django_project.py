#!/usr/bin/env python
"""
Comprehensive Django Project Setup Script
Generates all necessary files for the Motion Fighter Django application
"""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# File templates
TEMPLATES = {
    "users_serializers": '''from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    """Serializer for user details"""
    profile = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            'id', 'email', 'first_name', 'last_name',
            'phone_number', 'is_face_auth_enabled',
            'created_at', 'updated_at', 'profile'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_profile(self, obj):
        from profiles.serializers import UserProfileSerializer
        if hasattr(obj, 'profile'):
            return UserProfileSerializer(obj.profile).data
        return None


class UserRegistrationSerializer(serializers.ModelSerializer):
    """Serializer for user registration"""
    password = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'}
    )
    password_confirm = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'}
    )

    class Meta:
        model = User
        fields = [
            'email', 'password', 'password_confirm',
            'first_name', 'last_name', 'phone_number'
        ]

    def validate(self, attrs):
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError({
                "password": "Password fields didn't match."
            })
        return attrs

    def create(self, validated_data):
        validated_data.pop('password_confirm')
        user = User.objects.create_user(**validated_data)
        return user
''',
    "users_admin": """from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(BaseUserAdmin):
    list_display = ['email', 'first_name', 'last_name', 'is_staff', 'is_face_auth_enabled', 'created_at']
    list_filter = ['is_staff', 'is_superuser', 'is_active', 'is_face_auth_enabled']
    search_fields = ['email', 'first_name', 'last_name']
    ordering = ['-created_at']

    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal Info', {'fields': ('first_name', 'last_name', 'phone_number')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Security', {'fields': ('is_face_auth_enabled',)}),
        ('Important dates', {'fields': ('last_login', 'created_at', 'updated_at')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'password1', 'password2'),
        }),
    )

    readonly_fields = ['created_at', 'updated_at']
""",
    "profiles_serializers": '''from rest_framework import serializers
from .models import UserProfile


class UserProfileSerializer(serializers.ModelSerializer):
    """Serializer for user profile"""
    win_rate = serializers.ReadOnlyField()
    average_score = serializers.ReadOnlyField()

    class Meta:
        model = UserProfile
        fields = [
            'id', 'avatar', 'bio', 'skill_level',
            'total_games_played', 'total_wins', 'total_losses',
            'total_knockouts', 'highest_score', 'total_score',
            'win_streak', 'longest_win_streak',
            'win_rate', 'average_score',
            'camera_enabled_by_default', 'sound_enabled',
            'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'total_games_played', 'total_wins', 'total_losses',
            'total_knockouts', 'highest_score', 'total_score',
            'win_streak', 'longest_win_streak',
            'created_at', 'updated_at'
        ]
''',
    "profiles_admin": """from django.contrib import admin
from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = [
        'user', 'skill_level', 'total_games_played',
        'total_wins', 'total_losses', 'win_rate', 'total_score'
    ]
    list_filter = ['skill_level', 'camera_enabled_by_default']
    search_fields = ['user__email', 'user__first_name', 'user__last_name']
    readonly_fields = [
        'total_games_played', 'total_wins', 'total_losses',
        'total_knockouts', 'highest_score', 'total_score',
        'win_streak', 'longest_win_streak',
        'win_rate', 'average_score', 'created_at', 'updated_at'
    ]

    fieldsets = (
        ('User', {'fields': ('user',)}),
        ('Profile', {'fields': ('avatar', 'bio', 'skill_level')}),
        ('Statistics', {'fields': (
            'total_games_played', 'total_wins', 'total_losses',
            'total_knockouts', 'highest_score', 'total_score',
            'win_streak', 'longest_win_streak',
            'win_rate', 'average_score'
        )}),
        ('Preferences', {'fields': ('camera_enabled_by_default', 'sound_enabled')}),
    )
""",
    "game_history_serializers": """from rest_framework import serializers
from .models import GameSession, RoundHistory, Leaderboard


class RoundHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = RoundHistory
        fields = '__all__'
        read_only_fields = ['id', 'created_at']


class GameSessionSerializer(serializers.ModelSerializer):
    rounds = RoundHistorySerializer(many=True, read_only=True)
    accuracy = serializers.ReadOnlyField()
    defense_rating = serializers.ReadOnlyField()

    class Meta:
        model = GameSession
        fields = '__all__'
        read_only_fields = ['id', 'user', 'started_at', 'ended_at']


class LeaderboardSerializer(serializers.ModelSerializer):
    user_email = serializers.EmailField(source='user.email', read_only=True)
    user_name = serializers.SerializerMethodField()

    class Meta:
        model = Leaderboard
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_user_name(self, obj):
        return obj.user.get_full_name()
""",
    "game_history_admin": """from django.contrib import admin
from .models import GameSession, RoundHistory, Leaderboard


class RoundHistoryInline(admin.TabularInline):
    model = RoundHistory
    extra = 0
    readonly_fields = ['created_at']


@admin.register(GameSession)
class GameSessionAdmin(admin.ModelAdmin):
    list_display = [
        'user', 'result', 'total_score', 'rounds_played',
        'knockout', 'camera_used', 'started_at'
    ]
    list_filter = ['result', 'knockout', 'camera_used', 'pose_detection_used']
    search_fields = ['user__email']
    readonly_fields = ['accuracy', 'defense_rating', 'started_at', 'ended_at']
    inlines = [RoundHistoryInline]

    fieldsets = (
        ('User', {'fields': ('user',)}),
        ('Game Info', {'fields': ('result', 'knockout', 'rounds_played', 'rounds_won')}),
        ('Score & Health', {'fields': ('total_score', 'final_health', 'enemy_final_health')}),
        ('Statistics', {'fields': (
            'total_punches', 'total_kicks', 'total_uppercuts', 'total_blocks',
            'hits_landed', 'hits_received', 'accuracy', 'defense_rating'
        )}),
        ('Technical', {'fields': ('camera_used', 'pose_detection_used', 'game_duration')}),
        ('Timestamps', {'fields': ('started_at', 'ended_at')}),
    )


@admin.register(Leaderboard)
class LeaderboardAdmin(admin.ModelAdmin):
    list_display = ['rank', 'user', 'period', 'total_score', 'games_played', 'win_rate']
    list_filter = ['period']
    search_fields = ['user__email']
    ordering = ['period', 'rank']
""",
    "face_auth_serializers": """from rest_framework import serializers
from .models import FaceEncoding, FaceAuthAttempt, FaceAuthSettings


class FaceEncodingSerializer(serializers.ModelSerializer):
    class Meta:
        model = FaceEncoding
        fields = '__all__'
        read_only_fields = ['id', 'user', 'created_at', 'last_used', 'use_count']


class FaceAuthAttemptSerializer(serializers.ModelSerializer):
    class Meta:
        model = FaceAuthAttempt
        fields = '__all__'
        read_only_fields = ['id', 'created_at']


class FaceAuthSettingsSerializer(serializers.ModelSerializer):
    is_locked_out = serializers.SerializerMethodField()

    class Meta:
        model = FaceAuthSettings
        fields = '__all__'
        read_only_fields = ['id', 'user', 'last_lockout', 'failed_attempts_count', 'created_at', 'updated_at']

    def get_is_locked_out(self, obj):
        return obj.is_locked_out()
""",
    "face_auth_admin": """from django.contrib import admin
from .models import FaceEncoding, FaceAuthAttempt, FaceAuthSettings


@admin.register(FaceEncoding)
class FaceEncodingAdmin(admin.ModelAdmin):
    list_display = ['user', 'label', 'is_active', 'is_primary', 'use_count', 'created_at']
    list_filter = ['is_active', 'is_primary']
    search_fields = ['user__email', 'label']
    readonly_fields = ['created_at', 'last_used', 'use_count']


@admin.register(FaceAuthAttempt)
class FaceAuthAttemptAdmin(admin.ModelAdmin):
    list_display = ['user', 'status', 'confidence_score', 'ip_address', 'created_at']
    list_filter = ['status']
    search_fields = ['user__email', 'ip_address']
    readonly_fields = ['created_at']


@admin.register(FaceAuthSettings)
class FaceAuthSettingsAdmin(admin.ModelAdmin):
    list_display = ['user', 'enabled', 'require_for_login', 'failed_attempts_count', 'last_lockout']
    list_filter = ['enabled', 'require_for_login', 'require_for_game_start']
    search_fields = ['user__email']
    readonly_fields = ['last_lockout', 'created_at', 'updated_at']
""",
}


def create_file(filepath, content):
    """Create a file with the given content"""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    # If file exists and is a directory, remove it
    if os.path.isdir(filepath):
        import shutil

        shutil.rmtree(filepath)

    with open(filepath, "w") as f:
        f.write(content)
    print(f"✓ Created: {filepath}")


def setup_project():
    """Set up all project files"""
    print("🚀 Setting up Django Motion Fighter Project...\n")

    files_to_create = {
        "users/serializers.py": TEMPLATES["users_serializers"],
        "users/admin.py": TEMPLATES["users_admin"],
        "profiles/serializers.py": TEMPLATES["profiles_serializers"],
        "profiles/admin.py": TEMPLATES["profiles_admin"],
        "game_history/serializers.py": TEMPLATES["game_history_serializers"],
        "game_history/admin.py": TEMPLATES["game_history_admin"],
        "face_auth/serializers.py": TEMPLATES["face_auth_serializers"],
        "face_auth/admin.py": TEMPLATES["face_auth_admin"],
    }

    for filepath, content in files_to_create.items():
        full_path = os.path.join(BASE_DIR, filepath)
        create_file(full_path, content)

    print("\n✅ Project setup complete!")
    print("\nNext steps:")
    print("1. Run: .venv/bin/python manage.py makemigrations")
    print("2. Run: .venv/bin/python manage.py migrate")
    print("3. Run: .venv/bin/python create_superuser.py")
    print("4. Run: .venv/bin/python manage.py runserver")


if __name__ == "__main__":
    setup_project()
