import logging
from celery import shared_task
from django.conf import settings
from django.core.mail import send_mail

logger = logging.getLogger(__name__)


@shared_task
def send_welcome_email(user_email):
    send_mail(
        subject="Добро пожаловать!",
        message="Спасибо за регистрацию в блоге.",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user_email],
        fail_silently=False,
    )


@shared_task
def log_periodic_message():
    logger.info("Периодическая задача Celery Beat сработала (раз в 5 минут)")