from django.contrib import admin

from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = [
        "user",
        "skill_level",
        "total_games_played",
        "total_wins",
        "total_losses",
        "win_rate",
        "total_score",
    ]
    list_filter = ["skill_level", "camera_enabled_by_default"]
    search_fields = ["user__email", "user__first_name", "user__last_name"]
    readonly_fields = [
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
        "created_at",
        "updated_at",
    ]

    fieldsets = (
        ("User", {"fields": ("user",)}),
        ("Profile", {"fields": ("avatar", "bio", "skill_level")}),
        (
            "Statistics",
            {
                "fields": (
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
                )
            },
        ),
        ("Preferences", {"fields": ("camera_enabled_by_default", "sound_enabled")}),
    )
