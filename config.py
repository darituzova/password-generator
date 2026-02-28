# config.py
# Настройки генератора паролей

# Длина пароля по умолчанию
DEFAULT_LENGTH = 8

# Уровни сложности
COMPLEXITY_LEVELS = {
    'easy': {
        'length': 6,
        'use_uppercase': False,
        'use_digits': False,
        'use_symbols': False
    },
    'medium': {
        'length': 8,
        'use_uppercase': True,
        'use_digits': True,
        'use_symbols': False
    },
    'strong': {
        'length': 12,
        'use_uppercase': True,
        'use_digits': True,
        'use_symbols': True
    }
}

# Наборы символов
LOWERCASE = 'abcdefghijklmnopqrstuvwxyz'
UPPERCASE = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
DIGITS = '0123456789'
SYMBOLS = '!@#$%^&*()_+-=[]{}|;:,.<>?'

# Какие наборы использовать
USE_UPPERCASE = True
USE_DIGITS = True
USE_SYMBOLS = False  # пока отключим, Sonya добавит позже
