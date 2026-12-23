
import os
import resend

from django.conf import settings
from django.core.mail.backends.base import BaseEmailBackend


class ResendEmailBackend(BaseEmailBackend):

    def send_messages(self, email_messages):
        api_key = os.environ.get("RESEND_API_KEY")

        if not api_key:
            raise ValueError("RESEND_API_KEY is not configured.")

        resend.api_key = api_key

        sent_count = 0

        for message in email_messages:
            try:
                params = {
                    "from": message.from_email or settings.DEFAULT_FROM_EMAIL,
                    "to": message.recipients(),
                    "subject": message.subject,
                    "text": message.body,
                }

                resend.Emails.send(params)
                sent_count += 1

            except Exception:
                if not self.fail_silently:
                    raise

        return sent_count
