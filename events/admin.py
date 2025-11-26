from django.contrib import admin
from events.models import EventRegistration, Event

admin.site.register(Event)
admin.site.register(EventRegistration)
