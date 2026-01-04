from django.contrib import admin

from .models import GameSession, Leaderboard, RoundHistory


class RoundHistoryInline(admin.TabularInline):
    model = RoundHistory
    extra = 0
    readonly_fields = ["created_at"]


@admin.register(GameSession)
class GameSessionAdmin(admin.ModelAdmin):
    list_display = [
        "user",
        "result",
        "total_score",
        "rounds_played",
        "knockout",
        "camera_used",
        "started_at",
    ]
    list_filter = ["result", "knockout", "camera_used", "pose_detection_used"]
    search_fields = ["user__email"]
    readonly_fields = ["accuracy", "defense_rating", "started_at", "ended_at"]
    inlines = [RoundHistoryInline]

    fieldsets = (
        ("User", {"fields": ("user",)}),
        (
            "Game Info",
            {"fields": ("result", "knockout", "rounds_played", "rounds_won")},
        ),
        (
            "Score & Health",
            {"fields": ("total_score", "final_health", "enemy_final_health")},
        ),
        (
            "Statistics",
            {
                "fields": (
                    "total_punches",
                    "total_kicks",
                    "total_uppercuts",
                    "total_blocks",
                    "hits_landed",
                    "hits_received",
                    "accuracy",
                    "defense_rating",
                )
            },
        ),
        (
            "Technical",
            {"fields": ("camera_used", "pose_detection_used", "game_duration")},
        ),
        ("Timestamps", {"fields": ("started_at", "ended_at")}),
    )


@admin.register(Leaderboard)
class LeaderboardAdmin(admin.ModelAdmin):
    list_display = ["rank", "user", "period", "total_score", "games_played", "win_rate"]
    list_filter = ["period"]
    search_fields = ["user__email"]
    ordering = ["period", "rank"]
