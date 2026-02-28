# generator.py
import random
import config

def generate_password(length=None):
    """Генерирует случайный пароль заданной длины"""
    if length is None:
        length = config.DEFAULT_LENGTH
    
    # Собираем доступные символы
    characters = config.LOWERCASE
    
    if config.USE_UPPERCASE:
        characters += config.UPPERCASE
    
    if config.USE_DIGITS:
        characters += config.DIGITS
    
    if config.USE_SYMBOLS:
        characters += config.SYMBOLS
    
    # Генерируем пароль
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

if __name__ == "__main__":
    # Тест
    print(generate_password())
