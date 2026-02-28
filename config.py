# config.py
# Настройки генератора паролей

# Длина пароля по умолчанию
DEFAULT_LENGTH = 8

# Наборы символов
LOWERCASE = 'abcdefghijklmnopqrstuvwxyz'
UPPERCASE = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
DIGITS = '0123456789'
SYMBOLS = '!@#$%^&*()_+-=[]{}|;:,.<>?'

# Какие наборы использовать
USE_UPPERCASE = True
USE_DIGITS = True
USE_SYMBOLS = False  # пока отключим, Sonya добавит позже
