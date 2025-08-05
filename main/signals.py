from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from .models import Feedback
from django.conf import settings

@receiver(post_save, sender=Feedback)
def send_feedback_email(sender, instance, created, **kwargs):
    if created:
        subject = f'Новое сообщение от {instance.name}'
        message = f'''
        От: {instance.email}
        Имя: {instance.name}
        Сообщение: 
        {instance.message}
        '''
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=['error404aramkh@gmail.com'],
            fail_silently=False,
        )