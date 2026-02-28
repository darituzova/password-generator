# main.py
import generator
import utils
from colorama import init, Fore, Style

# Инициализация colorama для цветного вывода
init()

def main():
    print(f"{Fore.CYAN} Генератор паролей{Style.RESET_ALL}")
    print("-" * 40)
    
    # Выбор уровня сложности
    print("\nВыберите уровень сложности:")
    print("1. Лёгкий (только строчные буквы)")
    print("2. Средний (буквы + цифры)")
    print("3. Сложный (буквы + цифры + символы)")
    
    choice = input("Ваш выбор (1/2/3): ")
    
    complexity_map = {
        '1': 'easy',
        '2': 'medium', 
        '3': 'strong'
    }
    complexity = complexity_map.get(choice, 'medium')
    
    # Кастомная длина (опционально)
    custom_length = input("\nЖелаемая длина (Enter - по умолчанию): ")
    custom_length = int(custom_length) if custom_length.isdigit() else None
    
    # Генерируем
    password = generator.generate_password(complexity, custom_length)
    
    print(f"\n{Fore.GREEN} Сгенерированный пароль:{Style.RESET_ALL} {password}")
    
    # Проверяем надёжность
    rating, feedback = generator.check_password_strength(password)
    print(f"\n{Fore.YELLOW}Оценка:{Style.RESET_ALL} {rating}")
    print("Детали:")
    for line in feedback:
        print(f"  {line}")
    
    # Сохранение
    save = input(f"\n{Fore.CYAN}Сохранить в файл? (y/n):{Style.RESET_ALL} ").lower()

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
