import ssl
import certifi
from celery import shared_task
from django.core.mail import get_connection, send_mail
from django.conf import settings


@shared_task
def send_email(user_email, username, event_title, event_date):
    context = ssl.create_default_context(cafile=certifi.where())

    connection = get_connection(
        host=settings.EMAIL_HOST,
        port=settings.EMAIL_PORT,
        username=settings.EMAIL_HOST_USER,
        password=settings.EMAIL_HOST_PASSWORD,
        use_tls=settings.EMAIL_USE_TLS,
        ssl_context=context,
    )

    send_mail(
        f"Registration Confirmed: {event_title}",
        f"Hi {username},\n\nYou have successfully registered for the event '{event_title}' on {event_date}.",
        settings.DEFAULT_FROM_EMAIL,
        [user_email],
        connection=connection,
    )
