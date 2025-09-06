"""
Сортування файлів за розширенням

Використання:
    python script.py <шлях_до_вихідної_теки> [шлях_до_теки_призначення]


Приклад:
    python script.py test_source dist


Опис:
    Скрипт рекурсивно копіює всі файли з вихідної теки та сортує їх у підтеки за розширенням.
    Якщо файл не має розширення — він потрапить у теку "no_extension".

    Якщо тека призначення не вказана, за замовчуванням буде створено "dist/"
"""

import os
import shutil
import sys

def parse_arguments():
    """
    Парсинг аргументів з командного рядка.
    Повертає шляхи: вихідна директорія та директорія призначення.
    """
    if len(sys.argv) < 2:
        print("❗ Помилка: Не вказано шлях до вихідної директорії.")
        sys.exit(1)
    
    source_dir = sys.argv[1]  # шлях до вихідної директорії
    dest_dir = sys.argv[2] if len(sys.argv) > 2 else 'dist'  # директорія призначення за замовчуванням — dist
    return source_dir, dest_dir

def copy_file_to_extension_dir(file_path, dest_root):
    """
    Копіює файл у піддиректорію, яка відповідає розширенню файлу.
    """
    try:
        file_extension = os.path.splitext(file_path)[1].lstrip('.')  # розширення без крапки
        if not file_extension:
            file_extension = 'no_extension'  # якщо немає розширення

        dest_dir = os.path.join(dest_root, file_extension)
        os.makedirs(dest_dir, exist_ok=True)  # створюємо директорію, якщо її ще немає

        shutil.copy2(file_path, dest_dir)  # копіюємо файл
        print(f"Копіюємо: {file_path} → {dest_dir}")

    except Exception as e:
        print(f"❌ Помилка копіювання {file_path}: {e}")

def process_directory_recursively(current_dir, dest_root):
    """
    Рекурсивна функція для обходу директорій і копіювання файлів.
    """
    try:
        for entry in os.listdir(current_dir):
            full_path = os.path.join(current_dir, entry)

            # Якщо директорія — викликаємо функцію рекурсивно
            if os.path.isdir(full_path):
                process_directory_recursively(full_path, dest_root)

            # Якщо файл — копіюємо його
            elif os.path.isfile(full_path):
                copy_file_to_extension_dir(full_path, dest_root)

    except PermissionError as pe:
        print(f"⚠️ Немає доступу до директорії: {current_dir} ({pe})")
    except Exception as e:
        print(f"❌ Помилка обробки директорії {current_dir}: {e}")

def main():
    source_dir, dest_dir = parse_arguments()

    # Перевірка, чи існує вихідна директорія
    if not os.path.exists(source_dir):
        print(f"❗ Вихідна директорія не існує: {source_dir}")
        sys.exit(1)

    # Починаємо рекурсивний обхід
    process_directory_recursively(source_dir, dest_dir)
    print("✅ Завершено!")

if __name__ == '__main__':
    main()
