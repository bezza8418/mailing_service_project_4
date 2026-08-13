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

    attempts = []

    for client in recipients:
        try:
            send_mail(...)
            attempts.append(MailingAttempt(
                mailing=mailing,
                status='success',
                server_response='OK'
            ))
        except Exception as e:
            attempts.append(MailingAttempt(
                mailing=mailing,
                status='failed',
                server_response=str(e)
            ))

    if attempts:
        MailingAttempt.objects.bulk_create(attempts)

    return True, f'Успешно: {success_count}, Ошибок: {fail_count}'
