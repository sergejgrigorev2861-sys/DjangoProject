from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from catalog.models import Product


class Command(BaseCommand):
    help = 'Создает группу "Модератор продуктов" и назначает ей права'

    def handle(self, *args, **options):
        # 1. Создаем или получаем группу
        group, created = Group.objects.get_or_create(name='Модератор продуктов')

        if created:
            self.stdout.write(self.style.SUCCESS('Группа "Модератор продуктов" создана.'))
        else:
            self.stdout.write('Группа "Модератор продуктов" уже существует.')

        # 2. Получаем ContentType для модели Product
        content_type = ContentType.objects.get_for_model(Product)

        # 3. Получаем права
        # Право на удаление продукта (стандартное)
        perm_delete = Permission.objects.get(
            content_type=content_type,
            codename='delete_product'
        )
        # Право на отмену публикации (кастомное)
        perm_unpublish = Permission.objects.get(
            content_type=content_type,
            codename='can_unpublish_product'
        )

        # 4. Назначаем права группе
        group.permissions.add(perm_delete, perm_unpublish)

        self.stdout.write(self.style.SUCCESS('Права "delete_product" и "can_unpublish_product" назначены группе.'))
