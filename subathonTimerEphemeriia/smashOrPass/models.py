from django.db import models
from subathonTimerEphemeriia.storage_backends import SmashOrPassStorage
from utils.utils import rename_file_to_upload


class Suggestion(models.Model):
    name = models.CharField(max_length=100, blank=True, null=True)
    image = models.ImageField(
        storage=SmashOrPassStorage(), upload_to=rename_file_to_upload
    )
    active = models.BooleanField(default=False)
    already_used = models.BooleanField(default=False)

    def __str__(self):
        return self.name if self.name else "Unnamed Suggestion"


class User(models.Model):
    twitch_id = models.CharField(max_length=100, unique=True)


class Vote(models.Model):
    suggestion = models.ForeignKey(
        Suggestion, on_delete=models.CASCADE, related_name="votes"
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="votes")
    smash_or_pass = models.BooleanField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["suggestion", "user_id"], name="unique_vote_per_suggestion"
            )
        ]

    def __str__(self):
        return f"Vote for {self.suggestion} by user {self.user}"
