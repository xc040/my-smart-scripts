import random
import string
import datetime

def print_welcome():
    print(" /\\_/\\ ")
    print("( o.o )")
    print(" > ^ < ")
    print(f"CatSec Password Bot | Date: {datetime.date.today()}")
    print("=" * 35)

def generate_secure_password(length=16):
    """Генерирует криптографически стойкий пароль"""
    chars = string.ascii_letters + string.digits + "!@#$%^&*()_+"
    # Гарантируем, что пароль будет по-настоящему случайным
    password = ''.join(random.SystemRandom().choice(chars) for _ in range(length))
    return password

if __name__ == "__main__":
    print_welcome()
    print("Generating a secure password...")
    new_password = generate_secure_password()
    print(f"Your new password is: {new_password}")
    print("=" * 35)
    print("Keep it safe!")
