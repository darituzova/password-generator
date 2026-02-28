# main.py
import generator
import utils

def main():
    print(" Генератор паролей")
    print("-" * 30)
    
    # Просим длину
    try:
        length = int(input("Введите длину пароля (по умолчанию 8): ") or "8")
    except ValueError:
        length = 8
        print("Использую значение по умолчанию: 8")
    
    # Генерируем
    password = generator.generate_password(length)
    print(f"\nСгенерированный пароль: {password}")
    
    # Спрашиваем, сохранить ли
    save = input("\nСохранить в файл? (y/n): ").lower()
    if save == 'y':
        utils.save_password_to_file(password)

if __name__ == "__main__":
    main()
