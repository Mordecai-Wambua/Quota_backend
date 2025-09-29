from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.timezone import now
from django.conf import settings

def send_verification_email(user, verify_url, expiry_hours=24):
    subject = "Please verify your email — Quota"
    from_email = settings.DEFAULT_FROM_EMAIL
    to = [user.email]

    context = {
        "user": user,
        "verify_url": verify_url,
        "expiry_hours": expiry_hours,
        "year": now().year,
    }

    text_body = render_to_string("emails/verification.txt", context)
    html_body = render_to_string("emails/verification.html", context)

    msg = EmailMultiAlternatives(subject, text_body, from_email, to)
    msg.attach_alternative(html_body, "text/html")
    msg.send()
