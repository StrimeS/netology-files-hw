"""
Модуль для объединения текстовых файлов.
Сортирует файлы по количеству строк и записывает в один файл.
"""

import os
from pathlib import Path


def get_files_info(directory: str) -> list:
    """
    Получает информацию о всех .txt файлах в указанной директории.
    
    Args:
        directory: путь к директории с файлами
        
    Returns:
        list: список кортежей (имя_файла, количество_строк, содержимое)
    """
    files_info = []
    
    for filename in os.listdir(directory):
        if filename.endswith('.txt'):
            file_path = os.path.join(directory, filename)
            
            with open(file_path, 'r', encoding='utf-8') as file:
                lines = file.readlines()
                content = [line.rstrip('\n') for line in lines]
            
            files_info.append({
                'name': filename,
                'line_count': len(content),
                'content': content
            })
    
    return files_info


def merge_files(directory: str, output_file: str):
    """
    Объединяет все .txt файлы из директории в один файл.
    Файлы сортируются по количеству строк.
    
    Args:
        directory: путь к директории с исходными файлами
        output_file: путь к результирующему файлу
    """
    files_info = get_files_info(directory)
    
    # Сортировка по количеству строк
    files_info.sort(key=lambda x: x['line_count'])
    
    with open(output_file, 'w', encoding='utf-8') as result:
        for file_info in files_info:
            # Запись служебной информации
            result.write(f"{file_info['name']}\n")
            result.write(f"{file_info['line_count']}\n")
            
            # Запись содержимого файла
            for line in file_info['content']:
                result.write(line + '\n')
    
    print(f"Файлы объединены в {output_file}")


def main():
    """Основная функция для демонстрации работы."""
    # Создаём тестовые файлы
    test_dir = 'files'
    os.makedirs(test_dir, exist_ok=True)
    
    # Создаём тестовые файлы для примера
    test_files = {
        '1.txt': ['Строка номер 1 файла номер 1', 'Строка номер 2 файла номер 1'],
        '2.txt': ['Строка номер 1 файла номер 2'],
        '3.txt': ['Строка 1', 'Строка 2', 'Строка 3']
    }
    
    for filename, content in test_files.items():
        file_path = os.path.join(test_dir, filename)
        with open(file_path, 'w', encoding='utf-8') as file:
            file.write('\n'.join(content))
    
    # Объединяем файлы
    merge_files(test_dir, 'result.txt')
    
    # Выводим результат
    print("\nРезультат объединения:")
    with open('result.txt', 'r', encoding='utf-8') as file:
        print(file.read())


if __name__ == '__main__':
    main()