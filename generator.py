# generator.py
import random
import config

def generate_password(complexity='medium', custom_length=None):
    """
    Генерирует пароль с заданным уровнем сложности
    complexity: 'easy', 'medium', 'strong'
    """
    # Получаем настройки для выбранного уровня
    level_config = config.COMPLEXITY_LEVELS.get(complexity, config.COMPLEXITY_LEVELS['medium'])
    
    # Длина: либо кастомная, либо из уровня
    length = custom_length if custom_length else level_config['length']
    
    # Собираем символы
    characters = config.LOWERCASE
    
    if level_config['use_uppercase']:
        characters += config.UPPERCASE
    
    if level_config['use_digits']:
        characters += config.DIGITS
    
    if level_config['use_symbols']:
        characters += config.SYMBOLS
    
    # Генерируем
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def check_password_strength(password):
    """Проверяет надёжность пароля и возвращает оценку"""
    score = 0
    feedback = []
    
    # Длина
    if len(password) >= 12:
        score += 3
        feedback.append("✓ Отличная длина")
    elif len(password) >= 8:
        score += 2
        feedback.append("✓ Хорошая длина")
    else:
        feedback.append("✗ Слишком короткий")
    
    # Разные типы символов
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(not c.isalnum() for c in password)
    
    types_count = sum([has_upper, has_lower, has_digit, has_symbol])
    score += types_count
    
    if has_upper:
        feedback.append("✓ Есть заглавные буквы")
    if has_lower:
        feedback.append("✓ Есть строчные буквы")
    if has_digit:
        feedback.append("✓ Есть цифры")
    if has_symbol:
        feedback.append("✓ Есть спецсимволы")
    
    if not has_upper:
        feedback.append("✗ Нет заглавных букв")
    if not has_symbol and len(password) > 6:
        feedback.append("✗ Нет спецсимволов")
    
    # Итоговая оценка
    if score >= 8:
        rating = "🔒 Очень надёжный"
    elif score >= 5:
        rating = "🔐 Средней надёжности"
    else:
        rating = "⚠️ Слабый"
    
    return rating, feedback

if __name__ == "__main__":
    # Тест
    for level in ['easy', 'medium', 'strong']:
        pwd = generate_password(level)
        rating, _ = check_password_strength(pwd)
        print(f"{level}: {pwd} -> {rating}")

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
