# HW_2_OOP_Testing_Git: Recipes

Проект реализует систему для работы с рецептами, ингредиентами и списками покупок.

В проекте реализованы классы:

* `Ingredient` — ингредиент с названием, количеством и единицей измерения;
* `Recipe` — рецепт со списком ингредиентов;
* `ShoppingList` — список покупок, который позволяет добавлять и удалять рецепты, а также складывать списки покупок.
* `DietaryRecipe` — диетический рецепт, расширяющий обычный рецепт;

## Установка

Чтобы развернуть проект из чистого клона, выполните команды:

```bash
git clone https://github.com/EugenWeiz/HW_2_OOP_Testing_Git/tree/main
cd HW_2_OOP_Testing_Git
pip install -r requirements.txt
```

## Использование

Основной код проекта находится в файле `recipes.py`.

Использовать необходимые классы можно импортировав их из recipes, например:

```python
from recipes import Ingredient, Recipe, ShoppingList

recipe = Recipe("Сырники", [
    Ingredient("Творог", 400, "г"),
    Ingredient("Яйца", 2, "шт"),
    Ingredient("Сахар", 3, "столовые ложки"),
    Ingredient("Мука", 2, "столовые ложки"),
    Ingredient("Ванильный сахар", 10, ""),
    Ingredient("Соль", 1, "щепотка")
])

shopping_list = ShoppingList()
shopping_list.add_recipe(recipe, 2)

...
```

## Запуск тестов

Тесты находятся в файле `test_recipes.py`.

Для запуска тестов необходимо выполнить команду:

```bash
pytest
```

## Автор

ФИО: Пшеничников Евгений Алиджонович

Учебная группа: ББИ2510