from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.filters import SearchFilter
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from events.task import send_email

from events.models import Event, EventRegistration
from events.serializers import (
    EventRegistrationSerializer,
    EventReadSerializer,
    EventCreateSerializer,
    EventListSerializer,
)
from utils.custom_mixin import BaseViewSetMethodMixin


class EventViewSet(BaseViewSetMethodMixin, viewsets.ModelViewSet):
    """
    Event CRUD operations.

    list: List all events (filterable by date, location, organizer, title).
    retrieve: Retrieve a single event.
    create/update/partial_update: Create or update an event (organizer required).
    destroy: Delete an event (organizer or staff only).
    register: Register the authenticated user for the event.
    """

    queryset = Event.objects.all()
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ["date", "location", "organizer", "title"]

    action_serializers = {
        "list": EventListSerializer,
        "retrieve": EventReadSerializer,
        "create": EventCreateSerializer,
        "update": EventCreateSerializer,
        "partial_update": EventCreateSerializer,
        "register": EventRegistrationSerializer,
    }

    action_permissions = {
        "register": [IsAuthenticated],
    }

    def get_queryset(self):
        user = self.request.user
        if self.action in ["update", "partial_update", "destroy"]:
            if user.is_staff or user.is_superuser:
                return Event.objects.all()
            return Event.objects.filter(organizer=user)
        return super().get_queryset()

    def perform_create(self, serializer):
        serializer.save(organizer=self.request.user)

    @action(detail=True, methods=["post"])
    def register(self, request, pk=None):
        event = self.get_object()
        user = request.user

        registration, created = EventRegistration.objects.get_or_create(
            user=user, event=event
        )
        if not created:
            return Response(
                {"detail": "User was registered."}, status=status.HTTP_400_BAD_REQUEST
            )

        send_email.delay(
            user_email=user.email,
            username=user.username,
            event_title=event.title,
            event_date=event.date.strftime("%Y-%m-%d %H:%M"),
        )

        serializer = self.get_serializer(registration)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class EventRegistrationViewSet(viewsets.ReadOnlyModelViewSet):
    """
    View for listing events the authenticated user is registered for.
    """

    serializer_class = EventRegistrationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return EventRegistration.objects.filter(user=self.request.user)
