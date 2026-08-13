from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from mailing.models import Mailing


class Command(BaseCommand):
    help = 'Создаёт группы и права для сервиса рассылок'

    def handle(self, *args, **options):
        # Создаём группу "Менеджеры"
        group, created = Group.objects.get_or_create(name='Менеджеры')

        # Получаем разрешения для модели Mailing
        content_type = ContentType.objects.get_for_model(Mailing)
        permissions = Permission.objects.filter(content_type=content_type)

        # Назначаем все разрешения группе
        group.permissions.set(permissions)
        group.save()

        self.stdout.write(self.style.SUCCESS('✅ Группа "Менеджеры" создана и настроена.'))
