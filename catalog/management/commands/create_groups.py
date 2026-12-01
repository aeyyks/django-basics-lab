from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from catalog.models import Product  # замените catalog на имя вашего приложения


class Command(BaseCommand):
    help = 'Создает группу Модератор продуктов и назначает ей права'

    def handle(self, *args, **options):
        group, created = Group.objects.get_or_create(name='Модератор продуктов')

        content_type = ContentType.objects.get_for_model(Product)

        # Получаем нужное кастомное право и стандартное право на удаление
        unpublish_perm = Permission.objects.get(
            codename='can_unpublish_product',
            content_type=content_type,
        )
        delete_perm = Permission.objects.get(
            codename='delete_product',
            content_type=content_type,
        )

        group.permissions.add(unpublish_perm, delete_perm)

        if created:
            self.stdout.write(self.style.SUCCESS('Группа "Модератор продуктов" успешно создана и права назначены.'))
        else:
            self.stdout.write(self.style.SUCCESS('Права для группы "Модератор продуктов" обновлены.'))
