from models import User
from uuid import uuid4
from faker import Faker

fake = Faker()

def exists_user() -> User:
        return User(email="romanromantest2@gmail.com", password="Test123!")


def new_user() -> User:
        return User(email=f"{uuid4().hex[:8]}@dfg.com", password="Qwerty123!")

# {fake.first_name().lower}_