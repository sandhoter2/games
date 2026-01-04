from django.conf import settings
from django.db import models


class GameSession(models.Model):
    """
    Model to track individual game sessions
    """

    RESULT_CHOICES = [
        ("win", "Win"),
        ("loss", "Loss"),
        ("draw", "Draw"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="game_sessions"
    )

    # Game Details
    rounds_played = models.IntegerField(default=0)
    rounds_won = models.IntegerField(default=0)
    total_score = models.IntegerField(default=0)
    final_health = models.IntegerField(default=100)
    enemy_final_health = models.IntegerField(default=100)

    # Game Statistics
    total_punches = models.IntegerField(default=0)
    total_kicks = models.IntegerField(default=0)
    total_uppercuts = models.IntegerField(default=0)
    total_blocks = models.IntegerField(default=0)
    hits_landed = models.IntegerField(default=0)
    hits_received = models.IntegerField(default=0)

    # Game Result
    result = models.CharField(max_length=10, choices=RESULT_CHOICES)
    knockout = models.BooleanField(default=False)

    # Technical Details
    camera_used = models.BooleanField(default=False)
    pose_detection_used = models.BooleanField(default=False)
    game_duration = models.DurationField(null=True, blank=True)

    # Timestamps
    started_at = models.DateTimeField(auto_now_add=True)
    ended_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Game Session"
        verbose_name_plural = "Game Sessions"
        ordering = ["-started_at"]
        indexes = [
            models.Index(fields=["-started_at"]),
            models.Index(fields=["user", "-started_at"]),
        ]

    def __str__(self):
        return f"{self.user.email} - {self.result} - {self.started_at.strftime('%Y-%m-%d %H:%M')}"

    @property
    def accuracy(self):
        """Calculate hit accuracy percentage"""
        total_attacks = self.total_punches + self.total_kicks + self.total_uppercuts
        if total_attacks == 0:
            return 0
        return round((self.hits_landed / total_attacks) * 100, 2)

    @property
    def defense_rating(self):
        """Calculate defense rating based on blocks vs hits received"""
        total_defense_actions = self.total_blocks + self.hits_received
        if total_defense_actions == 0:
            return 0
        return round((self.total_blocks / total_defense_actions) * 100, 2)


class RoundHistory(models.Model):
    """
    Model to track individual rounds within a game session
    """

    game_session = models.ForeignKey(
        GameSession, on_delete=models.CASCADE, related_name="rounds"
    )

    round_number = models.IntegerField()
    player_health_start = models.IntegerField(default=100)
    player_health_end = models.IntegerField()
    enemy_health_start = models.IntegerField(default=100)
    enemy_health_end = models.IntegerField()

    round_score = models.IntegerField(default=0)
    round_duration = models.DurationField(null=True, blank=True)

    # Round Statistics
    punches_thrown = models.IntegerField(default=0)
    kicks_thrown = models.IntegerField(default=0)
    uppercuts_thrown = models.IntegerField(default=0)
    blocks_performed = models.IntegerField(default=0)

    won = models.BooleanField(default=False)
    knockout = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Round History"
        verbose_name_plural = "Round Histories"
        ordering = ["game_session", "round_number"]
        unique_together = ["game_session", "round_number"]

    def __str__(self):
        return f"Round {self.round_number} - Session {self.game_session.id}"


class Leaderboard(models.Model):
    """
    Model for global and time-based leaderboards
    """

    PERIOD_CHOICES = [
        ("daily", "Daily"),
        ("weekly", "Weekly"),
        ("monthly", "Monthly"),
        ("all_time", "All Time"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="leaderboard_entries",
    )

    period = models.CharField(max_length=20, choices=PERIOD_CHOICES)
    rank = models.IntegerField()
    total_score = models.IntegerField(default=0)
    games_played = models.IntegerField(default=0)
    win_rate = models.FloatField(default=0.0)

    period_start = models.DateField()
    period_end = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Leaderboard Entry"
        verbose_name_plural = "Leaderboard Entries"
        ordering = ["period", "rank"]
        unique_together = ["user", "period", "period_start"]
        indexes = [
            models.Index(fields=["period", "rank"]),
        ]

    def __str__(self):
        return f"{self.user.email} - {self.period} - Rank #{self.rank}"
