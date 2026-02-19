import random
import string
from faker import Faker

faker = Faker()

class DataGenerator:

    @staticmethod
    def generate_random_email():
        random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
        return f"kek{random_string}@gmail.com"

    @staticmethod
    def generate_random_name():
        return f"{faker.first_name()} {faker.last_name()}"

    @staticmethod
    def generate_random_password():
        """
        Генерация пароля, соответствующего требованиям:
        - Минимум 1 буква.
        - Минимум 1 цифра.
        - Допустимые символы.
        - Длина от 8 до 20 символов.
        """
        letters = random.choice(string.ascii_letters)
        digits = random.choice(string.digits)
        special_chars = "?@#$%^&*|:"
        all_chars = string.ascii_letters + string.digits + special_chars
        remaining_length = random.randint(6, 18)
        remaining_chars = ''.join(random.choices(all_chars, k=remaining_length))
        password = list(letters + digits + remaining_chars)
        random.shuffle(password)
        return (''.join(password))

    @ staticmethod
    def generate_movie_name():
            """Генерирует уникальное название фильма"""
            return f"{faker.catch_phrase()} {random.randint(100, 999)}"

    @staticmethod
    def generate_price(min_price=50, max_price=2000):
        return random.randint(min_price, max_price)

    @staticmethod
    def generate_description():
        return faker.paragraph(nb_sentences=2)

    @staticmethod
    def generate_image_url():
        """Генерирует URL постера - ИСПРАВЛЕНО"""
        return faker.image_url()

    @staticmethod
    def generate_location():
        return random.choice(["SPB", "MSK"])

    @staticmethod
    def generate_genre_id():
        return random.randint(1, 5)

    @staticmethod
    def generate_movie_data(**kwargs):
        """Генерирует полные данные фильма, переопределяемые через kwargs"""
        data = {
            "name": DataGenerator.generate_movie_name(),
            "imageUrl": DataGenerator.generate_image_url(),
            "price": DataGenerator.generate_price(),
            "description": DataGenerator.generate_description(),
            "location": DataGenerator.generate_location(),
            "published": random.choice([True, False]),
            "genreId": DataGenerator.generate_genre_id()
        }
        data.update(kwargs)
        return data

    @staticmethod
    def generate_unique_movie_name(base_name=None):
        """Гарантирует уникальность имени (добавляет случайное число)"""
        if base_name:
            return f"{base_name} {random.randint(1000, 9999)}"
        return DataGenerator.generate_movie_name()