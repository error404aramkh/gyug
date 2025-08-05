from django.conf import settings
from django.db import models
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.html import strip_tags

class Feedback(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.send_notification_email()

    def send_notification_email(self):
        subject = f'{self.name}, вам пришло новое сообщение'
        html_message = render_to_string('emails/feedback_notification.html', {
            'name': self.name,
            'email': self.email,
            'message': self.message,
        })
        plain_message = strip_tags(html_message)

        email = EmailMultiAlternatives(
            subject=subject,
            body=plain_message,
            from_email=settings.EMAIL_HOST_USER,
            to=['error404aramkh@gmail.com'],
        )
        email.attach_alternative(html_message, "text/html")
        email.send()

    def __str__(self):
        return f'Feedback from {self.name}'
