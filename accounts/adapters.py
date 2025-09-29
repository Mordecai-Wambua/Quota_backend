from allauth.account.adapter import DefaultAccountAdapter
from django.template.loader import render_to_string
from django.core.mail import EmailMultiAlternatives
from django.conf import settings
from django.utils.timezone import now

class CustomAccountAdapter(DefaultAccountAdapter):
    def send_mail(self, template_prefix, email, context):
        """
        Overrides allauth's send_mail to use our HTML templates with Resend.
        template_prefix = e.g. "account/email/email_confirmation"
        email = recipient email
        context = dict with keys like 'activate_url', 'user', 'request'
        """
        user = context.get("user")
        year = now().year

        # Map allauth's template_prefix to our custom templates
        if "email_confirmation" in template_prefix:
            subject = "Please verify your email — Quota"
            txt_template = "emails/verification.txt"
            html_template = "emails/verification.html"
            extra_ctx = {
                "verify_url": context.get("activate_url"),
                "expiry_hours": 24,
            }
        elif "password_reset_key" in template_prefix:
            subject = "Reset your Quota password"
            txt_template = "emails/password_reset_request.txt"
            html_template = "emails/password_reset_request.html"
            extra_ctx = {
                "reset_url": context.get("password_reset_url"),
                "expiry_minutes": 60,
            }
        else:
            # fallback to default if not mapped
            return super().send_mail(template_prefix, email, context)

        # Merge contexts
        merged_ctx = {**context, **extra_ctx, "year": year, "user": user}

        # Render
        text_body = render_to_string(txt_template, merged_ctx)
        html_body = render_to_string(html_template, merged_ctx)

        # Build & send
        msg = EmailMultiAlternatives(subject, text_body, settings.DEFAULT_FROM_EMAIL, [email])
        msg.attach_alternative(html_body, "text/html")
        msg.send()
