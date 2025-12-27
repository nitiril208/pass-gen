import random
import string


def generate_password(length=12):
    """Generate a securely random password of the given length"""
    chars = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(chars) for _ in range(length))


if __name__ == "__main__":
    password_length = int(input("Enter desired password length: "))
    generated_password = generate_password(password_length)
    print("Generated Password:", generated_password)
