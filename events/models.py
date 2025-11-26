from django.db import models
from django.db.models import UniqueConstraint

from config import settings


class Event(models.Model):
    title = models.CharField(max_length=64, unique=True)
    description = models.TextField(null=True, blank=True)
    date = models.DateTimeField()
    location = models.CharField(max_length=64, null=True, blank=True)
    organizer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="events",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"Event: {self.title}"


class EventRegistration(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="event_registration",
    )
    event = models.ForeignKey(
        Event, on_delete=models.CASCADE, related_name="registration"
    )
    registered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            UniqueConstraint(
                fields=["user", "event"],
                name="unique_event",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.user.username} to {self.event.title}"
