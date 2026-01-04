import json

from django.conf import settings
from django.db import models


class FaceEncoding(models.Model):
    """
    Model to store face encodings for user authentication
    Uses MediaPipe face landmarks instead of face_recognition library
    """

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="face_encodings",
    )

    # Store face encoding as JSON (MediaPipe landmarks)
    encoding_data = models.TextField(
        help_text="JSON representation of face landmarks from MediaPipe"
    )

    # Metadata
    image = models.ImageField(
        upload_to="face_encodings/",
        null=True,
        blank=True,
        help_text="Reference image for this encoding",
    )
    label = models.CharField(
        max_length=100,
        blank=True,
        help_text="Optional label for this encoding (e.g., 'Front view', 'Side view')",
    )

    # Status
    is_active = models.BooleanField(default=True)
    is_primary = models.BooleanField(default=False)

    # Tracking
    created_at = models.DateTimeField(auto_now_add=True)
    last_used = models.DateTimeField(null=True, blank=True)
    use_count = models.IntegerField(default=0)

    class Meta:
        verbose_name = "Face Encoding"
        verbose_name_plural = "Face Encodings"
        ordering = ["-is_primary", "-created_at"]
        indexes = [
            models.Index(fields=["user", "is_active"]),
        ]

    def __str__(self):
        return f"{self.user.email} - {self.label or 'Encoding'} (ID: {self.id})"

    def get_encoding(self):
        """Return the encoding data as a Python object"""
        try:
            return json.loads(self.encoding_data)
        except json.JSONDecodeError:
            return None

    def set_encoding(self, encoding):
        """Set the encoding data from a Python object"""
        self.encoding_data = json.dumps(encoding)

    def mark_as_used(self):
        """Update last_used timestamp and increment use_count"""
        from django.utils import timezone

        self.last_used = timezone.now()
        self.use_count += 1
        self.save(update_fields=["last_used", "use_count"])


class FaceAuthAttempt(models.Model):
    """
    Model to track face authentication attempts
    """

    STATUS_CHOICES = [
        ("success", "Success"),
        ("failed", "Failed"),
        ("error", "Error"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="face_auth_attempts",
        null=True,
        blank=True,
    )

    # Attempt Details
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    confidence_score = models.FloatField(
        null=True, blank=True, help_text="Confidence score of the face match (0-1)"
    )

    # Technical Details
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    error_message = models.TextField(blank=True)

    # Matched encoding (if successful)
    matched_encoding = models.ForeignKey(
        FaceEncoding,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="auth_attempts",
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Face Auth Attempt"
        verbose_name_plural = "Face Auth Attempts"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["-created_at"]),
            models.Index(fields=["user", "-created_at"]),
            models.Index(fields=["status"]),
        ]

    def __str__(self):
        user_email = self.user.email if self.user else "Unknown"
        return f"{user_email} - {self.status} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"


class FaceAuthSettings(models.Model):
    """
    Model to store per-user face authentication settings
    """

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="face_auth_settings",
    )

    # Settings
    enabled = models.BooleanField(default=False)
    require_for_login = models.BooleanField(
        default=False, help_text="Require face authentication for login"
    )
    require_for_game_start = models.BooleanField(
        default=False, help_text="Require face authentication before starting a game"
    )

    # Security
    min_confidence_threshold = models.FloatField(
        default=0.6,
        help_text="Minimum confidence score required for authentication (0-1)",
    )
    max_failed_attempts = models.IntegerField(
        default=3, help_text="Maximum failed attempts before temporary lockout"
    )
    lockout_duration_minutes = models.IntegerField(
        default=15, help_text="Duration of temporary lockout in minutes"
    )

    # Tracking
    last_lockout = models.DateTimeField(null=True, blank=True)
    failed_attempts_count = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Face Auth Settings"
        verbose_name_plural = "Face Auth Settings"

    def __str__(self):
        return f"{self.user.email} - Face Auth Settings"

    def is_locked_out(self):
        """Check if the user is currently locked out"""
        if not self.last_lockout:
            return False

        from datetime import timedelta

        from django.utils import timezone

        lockout_end = self.last_lockout + timedelta(
            minutes=self.lockout_duration_minutes
        )
        return timezone.now() < lockout_end

    def record_failed_attempt(self):
        """Record a failed authentication attempt"""
        from django.utils import timezone

        self.failed_attempts_count += 1

        if self.failed_attempts_count >= self.max_failed_attempts:
            self.last_lockout = timezone.now()
            self.failed_attempts_count = 0

        self.save()

    def reset_failed_attempts(self):
        """Reset failed attempts counter after successful auth"""
        self.failed_attempts_count = 0
        self.save(update_fields=["failed_attempts_count"])
