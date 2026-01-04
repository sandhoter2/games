from django.contrib import admin

from .models import FaceAuthAttempt, FaceAuthSettings, FaceEncoding


@admin.register(FaceEncoding)
class FaceEncodingAdmin(admin.ModelAdmin):
    list_display = [
        "user",
        "label",
        "is_active",
        "is_primary",
        "use_count",
        "created_at",
    ]
    list_filter = ["is_active", "is_primary"]
    search_fields = ["user__email", "label"]
    readonly_fields = ["created_at", "last_used", "use_count"]


@admin.register(FaceAuthAttempt)
class FaceAuthAttemptAdmin(admin.ModelAdmin):
    list_display = ["user", "status", "confidence_score", "ip_address", "created_at"]
    list_filter = ["status"]
    search_fields = ["user__email", "ip_address"]
    readonly_fields = ["created_at"]


@admin.register(FaceAuthSettings)
class FaceAuthSettingsAdmin(admin.ModelAdmin):
    list_display = [
        "user",
        "enabled",
        "require_for_login",
        "failed_attempts_count",
        "last_lockout",
    ]
    list_filter = ["enabled", "require_for_login", "require_for_game_start"]
    search_fields = ["user__email"]
    readonly_fields = ["last_lockout", "created_at", "updated_at"]
