# utils.py
from datetime import datetime

def save_password_to_file(password):
    """Сохраняет пароль в файл с временной меткой"""
    filename = "passwords.txt"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open(filename, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {password}\n")
    
    print(f" Пароль сохранён в {filename}")

def load_passwords_from_file():
    """Загружает все сохранённые пароли (понадобится позже)"""
    try:
        with open("passwords.txt", "r", encoding="utf-8") as f:
            return f.readlines()
    except FileNotFoundError:
        return []
