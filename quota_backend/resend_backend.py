
import resend
from django.conf import settings
from django.core.mail.backends.base import BaseEmailBackend

class ResendEmailBackend(BaseEmailBackend):
    def __init__(self, fail_silently=False, **kwargs):
        super().__init__(fail_silently=fail_silently, **kwargs)
        self.api_key = settings.RESEND_API_KEY

    def send_messages(self, email_messages):
        resend.api_key = self.api_key
        num_sent = 0

        for message in email_messages:
            try:
                resend.Emails.send({
                    "from": message.from_email,
                    "to": message.to,
                    "subject": message.subject,
                    "html": message.alternatives[0][0] if message.alternatives else message.body,
                })
                num_sent += 1
            except Exception as e:
                if not self.fail_silently:
                    raise e
        return num_sent
