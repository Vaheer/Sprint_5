import random
import string

# Постоянный аккаунт для тестов входа, профиля и выхода
TEST_USER_NAME = 'Олеся'
TEST_USER_EMAIL = 'olesya_zubar_58_777@yandex.ru'
TEST_USER_PASSWORD = 'Qwerty123'


def generate_email():
    """Генерирует уникальный email формата имя_фамилия_58_3цифры@yandex.ru"""
    random_digits = random.randint(100, 999)
    return f'olesya_zubar_58_{random_digits}@yandex.ru'


def generate_password(length=8):
    """Генерирует случайный пароль заданной длины (по умолчанию 8 символов)"""
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))