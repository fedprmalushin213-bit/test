from faker import Faker

fake = Faker()

def generate_random_username():
    return fake.text(max_nb_chars=30)

def generate_random_password(password_length=10):
    return fake.password(length=password_length)