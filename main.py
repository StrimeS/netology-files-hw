"""
Модуль для работы с кулинарной книгой.
Задачи: чтение рецептов из файла, формирование словаря, расчёт ингредиентов.
"""


def parse_recipe_file(file_path: str) -> dict:
    """
    Читает файл с рецептами и возвращает словарь cook_book.
    
    Args:
        file_path: путь к файлу с рецептами
        
    Returns:
        dict: словарь с рецептами в формате:
            {
                'Название блюда': [
                    {'ingredient_name': 'Ингредиент', 'quantity': 2, 'measure': 'шт'},
                ]
            }
    """
    cook_book = {}
    
    with open(file_path, 'r', encoding='utf-8') as file:
        lines = [line.strip() for line in file if line.strip()]
    
    i = 0
    while i < len(lines):
        dish_name = lines[i]
        i += 1
        
        if i >= len(lines):
            break
            
        try:
            ingredient_count = int(lines[i])
        except ValueError:
            break
        i += 1
        
        ingredients = []
        for _ in range(ingredient_count):
            if i >= len(lines):
                break
            ingredient_line = lines[i]
            i += 1
            
            parts = ingredient_line.split(' | ')
            if len(parts) == 3:
                ingredient_name, quantity, measure = parts
                ingredients.append({
                    'ingredient_name': ingredient_name,
                    'quantity': int(quantity),
                    'measure': measure
                })
        
        cook_book[dish_name] = ingredients
    
    return cook_book


def get_shop_list_by_dishes(dishes: list, person_count: int, cook_book: dict) -> dict:
    """
    Рассчитывает количество ингредиентов для заданных блюд и количества персон.
    
    Args:
        dishes: список названий блюд
        person_count: количество персон
        cook_book: словарь с рецептами
        
    Returns:
        dict: словарь с ингредиентами и их количеством:
            {
                'Ингредиент': {'measure': 'ед.', 'quantity': 10}
            }
    """
    shop_list = {}
    
    for dish in dishes:
        if dish not in cook_book:
            print(f"Предупреждение: блюдо '{dish}' не найдено в книге рецептов")
            continue
            
        for ingredient in cook_book[dish]:
            ingredient_name = ingredient['ingredient_name']
            quantity = ingredient['quantity'] * person_count
            measure = ingredient['measure']
            
            if ingredient_name in shop_list:
                shop_list[ingredient_name]['quantity'] += quantity
            else:
                shop_list[ingredient_name] = {
                    'measure': measure,
                    'quantity': quantity
                }
    
    return shop_list


def main():
    """Основная функция для демонстрации работы."""
    # Задача 1: Чтение рецептов
    cook_book = parse_recipe_file('recipes.txt')
    
    print("=" * 50)
    print("ЗАДАЧА 1: Книга рецептов")
    print("=" * 50)
    for dish, ingredients in cook_book.items():
        print(f"\n{dish}:")
        for ing in ingredients:
            print(f"  {ing['ingredient_name']}: {ing['quantity']} {ing['measure']}")
    
    # Задача 2: Расчёт ингредиентов
    print("\n" + "=" * 50)
    print("ЗАДАЧА 2: Список покупок")
    print("=" * 50)
    
    dishes = ['Запеченный картофель', 'Омлет']
    person_count = 2
    
    print(f"\nБлюда: {dishes}")
    print(f"Количество персон: {person_count}")
    
    shop_list = get_shop_list_by_dishes(dishes, person_count, cook_book)
    
    print("\nРезультат (словарь):")
    print(shop_list)
    
    print("\nКрасивый вывод:")
    for ingredient, info in shop_list.items():
        print(f"  {ingredient}: {info['quantity']} {info['measure']}")


if __name__ == '__main__':
    main()