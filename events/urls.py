from django.urls import path, include
from rest_framework import routers

from events.views import EventViewSet, EventRegistrationViewSet

app_name = "events"

router = routers.DefaultRouter()
router.register("events", EventViewSet, basename="events")
router.register(
    "event-registrations", EventRegistrationViewSet, basename="event-registration"
)


urlpatterns = [
    path("", include(router.urls)),
]
