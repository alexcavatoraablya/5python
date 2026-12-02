from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
import random

User = get_user_model()

class Command(BaseCommand):
    help = 'Генерує тестових користувачів для бази даних'

    def add_arguments(self, parser):
        parser.add_argument(
            '--total',
            type=int,
            default=10,
            help='Кількість користувачів для створення'
        )
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Видалити всіх не-суперкористувачів перед генерацією'
        )

    def handle(self, *args, **kwargs):
        total = kwargs['total']
        clear = kwargs['clear']
        fake = Faker('uk_UA')  # Використовуємо українську локалізацію

        if clear:
            deleted_count, _ = User.objects.filter(is_superuser=False).delete()
            self.stdout.write(self.style.WARNING(f'Видалено старих користувачів: {deleted_count}'))

        created_count = 0
        for _ in range(total):
            first_name = fake.first_name()
            last_name = fake.last_name()
            # Генеруємо унікальний username та email
            username = f"{fake.user_name()}_{random.randint(100, 999)}"
            email = f"{username}@example.com"

            if not User.objects.filter(username=username).exists():
                # Використовуємо create_user, щоб пароль правильно захешувався
                User.objects.create_user(
                    username=username,
                    email=email,
                    password='TestPassword123!',
                    first_name=first_name,
                    last_name=last_name,
                    is_active=True
                )
                created_count += 1

        self.stdout.write(self.style.SUCCESS(f'Успішно створено {created_count} користувачів!'))
