from rest_framework import serializers

from events.models import Event, EventRegistration


class EventListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = (
            "id",
            "title",
            "description",
            "date",
            "location",
        )


class EventCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = (
            "id",
            "title",
            "description",
            "date",
            "location",
        )


class EventReadSerializer(serializers.ModelSerializer):
    organizer = serializers.SlugRelatedField(read_only=True, slug_field="username")

    class Meta:
        model = Event
        fields = (
            "id",
            "title",
            "description",
            "date",
            "location",
            "organizer",
            "created_at",
            "updated_at",
        )
        read_only_fields = fields


class EventRegistrationSerializer(serializers.ModelSerializer):
    user = serializers.SlugRelatedField(read_only=True, slug_field="username")
    event = serializers.SlugRelatedField(read_only=True, slug_field="title")

    class Meta:
        model = EventRegistration
        fields = ("id", "user", "event", "registered_at")
        read_only_fields = fields
