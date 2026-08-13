from django.core.mail import send_mail
from django.conf import settings
from .models import MailingAttempt


def send_mailing(mailing):
    """Отправляет рассылку и создаёт записи о попытках"""
    if not mailing.is_active():
        return False, 'Рассылка не активна (время отправки вне диапазона)'

    recipients = mailing.recipients.all()
    if not recipients:
        return False, 'Нет получателей'

    success_count = 0
    fail_count = 0

    for client in recipients:
        try:
            send_mail(
                subject=mailing.message.subject,
                message=mailing.message.body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[client.email],
                fail_silently=False,
            )
            status = 'success'
            response = 'OK'
            success_count += 1
        except Exception as e:
            status = 'failed'
            response = str(e)
            fail_count += 1

        MailingAttempt.objects.create(
            mailing=mailing,
            status=status,
            server_response=response,
        )

    return True, f'Успешно: {success_count}, Ошибок: {fail_count}'
