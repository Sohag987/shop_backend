from celery import shared_task 
from django.core.mail import send_mail 
from django.conf import settings
from .models import MyCustomUser

@shared_task
def send_welcome_mail(user_id):
    user = MyCustomUser.objects.get(id=user_id)
    send_mail(
        subject="Welcome to GoodChoiceShop",
        message=f"""
        Hello {user.first_name},

        Welcome GoodChoice Shop. 

        Thank you for creating an account. 

        Happy Shopping!
        
        """,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
        fail_silently=False
    )
    return f"Email sent to {user.email}"