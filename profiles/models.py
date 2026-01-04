from django.conf import settings
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver


class UserProfile(models.Model):
    """
    Extended user profile with game-related statistics
    """

    SKILL_LEVEL_CHOICES = [
        ("beginner", "Beginner"),
        ("intermediate", "Intermediate"),
        ("advanced", "Advanced"),
        ("expert", "Expert"),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile"
    )
    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True)
    bio = models.TextField(max_length=500, blank=True)
    skill_level = models.CharField(
        max_length=20, choices=SKILL_LEVEL_CHOICES, default="beginner"
    )

    # Game Statistics
    total_games_played = models.IntegerField(default=0)
    total_wins = models.IntegerField(default=0)
    total_losses = models.IntegerField(default=0)
    total_knockouts = models.IntegerField(default=0)
    highest_score = models.IntegerField(default=0)
    total_score = models.IntegerField(default=0)
    win_streak = models.IntegerField(default=0)
    longest_win_streak = models.IntegerField(default=0)

    # Preferences
    camera_enabled_by_default = models.BooleanField(default=False)
    sound_enabled = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "User Profile"
        verbose_name_plural = "User Profiles"
        ordering = ["-total_score"]

    def __str__(self):
        return f"{self.user.email}'s Profile"

    @property
    def win_rate(self):
        """Calculate win rate percentage"""
        if self.total_games_played == 0:
            return 0
        return round((self.total_wins / self.total_games_played) * 100, 2)

    @property
    def average_score(self):
        """Calculate average score per game"""
        if self.total_games_played == 0:
            return 0
        return round(self.total_score / self.total_games_played, 2)

    def update_stats(self, won, score, knockout=False):
        """Update profile statistics after a game"""
        self.total_games_played += 1
        self.total_score += score

        if score > self.highest_score:
            self.highest_score = score

        if won:
            self.total_wins += 1
            self.win_streak += 1
            if self.win_streak > self.longest_win_streak:
                self.longest_win_streak = self.win_streak
            if knockout:
                self.total_knockouts += 1
        else:
            self.total_losses += 1
            self.win_streak = 0

        # Auto-update skill level based on performance
        if self.win_rate >= 80 and self.total_games_played >= 50:
            self.skill_level = "expert"
        elif self.win_rate >= 60 and self.total_games_played >= 30:
            self.skill_level = "advanced"
        elif self.win_rate >= 40 and self.total_games_played >= 15:
            self.skill_level = "intermediate"

        self.save()


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_user_profile(sender, instance, created, **kwargs):
    """Automatically create a profile when a new user is created"""
    if created:
        UserProfile.objects.create(user=instance)


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def save_user_profile(sender, instance, **kwargs):
    """Save profile when user is saved"""
    if hasattr(instance, "profile"):
        instance.profile.save()
