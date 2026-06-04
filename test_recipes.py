import pytest
from recipes import *

class TestIngredient:
    def test_create(self):
        ingredient = Ingredient("Ну что ж такое...", 7, "предметов на сессии")
        assert ingredient.name == "Ну что ж такое..."
        assert ingredient.quantity == 7.0
        assert ingredient.unit == "предметов на сессии"

    def test_create_wrong_quantity(self):
        with pytest.raises(ValueError):
            Ingredient("Ну что ж такое...", 0, "предметов на сессии")
        with pytest.raises(ValueError):
            Ingredient("Ну что ж такое...", -1, "предметов на сессии")

    def test_str(self):
        ingredient = Ingredient("Ну что ж такое...", 7, "предметов на сессии")
        assert str(ingredient) == "Ну что ж такое...: 7.0 предметов на сессии"

    def test_eq(self):
        first = Ingredient("Ну что ж такое...", 7, "предметов на сессии")
        second = Ingredient("Ну что ж такое...", 6, "предметов на сессии")
        assert first == second

    def test_eq_different_name(self):
        first = Ingredient("Ну что ж такое...", 7, "предметов на сессии")
        second = Ingredient("А вот в СССР делали это тихо, не спеша, не дыша, не шиша", 7, "предметов на сессии")
        assert first != second

    def test_eq_different_unit(self):
        first = Ingredient("Ну что ж такое...", 7, "предметов на сессии")
        second = Ingredient("Ну что ж такое...", 7, "причин для отчисления")
        assert first != second


class TestRecipe:
    def test_create(self):
        ingredients = [
            Ingredient("Ну что ж такое...", 7, "предметов на сессии"),
            Ingredient("Так ещё и курсовой защищать...", 1, "шт")
        ]

        recipe = Recipe("Июнь", ingredients)
        assert recipe.title == "Июнь"
        assert recipe.ingredients == ingredients

    def test_add_ingredient(self):
        recipe = Recipe("Июнь", [Ingredient("Ну что ж такое...", 7, "предметов на сессии")])
        recipe.add_ingredient(Ingredient("Так ещё и курсовой защищать...", 1, "шт"))
        assert len(recipe.ingredients) == 2
        assert recipe.ingredients[1].name == "Так ещё и курсовой защищать..."
        assert recipe.ingredients[1].quantity == 1.0
        assert recipe.ingredients[1].unit == "шт"

    def test_add_exist_ingredient(self):
        recipe = Recipe("Июнь", [Ingredient("Ну что ж такое...", 7, "предметов на сессии")])
        recipe.add_ingredient(Ingredient("Ну что ж такое...", 1, "предметов на сессии"))
        assert len(recipe.ingredients) == 1
        assert recipe.ingredients[0].name == "Ну что ж такое..."
        assert recipe.ingredients[0].quantity == 8.0
        assert recipe.ingredients[0].unit == "предметов на сессии"

    def test_scale_new_recipe(self):
        recipe = Recipe("Июнь", [
            Ingredient("Ну что ж такое...", 7, "предметов на сессии"),
            Ingredient("Так ещё и курсовой защищать...", 1, "шт")
        ])
        scaled_recipe = recipe.scale(2)
        assert scaled_recipe is not recipe

    def test_scale_quantities(self):
        recipe = Recipe("Июнь", [
            Ingredient("Ну что ж такое...", 7, "предметов на сессии"),
            Ingredient("Так ещё и курсовой защищать...", 1, "шт")
        ])
        scaled_recipe = recipe.scale(2)
        assert scaled_recipe.ingredients[0].quantity == 14.0
        assert scaled_recipe.ingredients[1].quantity == 2.0

    def test_scale_wrong_ratio(self):
        recipe = Recipe("Июнь", [Ingredient("Ну что ж такое...", 7, "предметов на сессии")])
        with pytest.raises(ValueError):
            recipe.scale(0)
        with pytest.raises(ValueError):
            recipe.scale(-1)

    def test_len(self):
        recipe = Recipe("Июнь", [
            Ingredient("Ну что ж такое...", 7, "предметов на сессии"),
            Ingredient("Ну что ж такое...", 7, "предметов на сессии"),
            Ingredient("Так ещё и курсовой защищать...", 1, "шт")
        ])
        assert len(recipe) == 2


class TestShoppingList:
    def test_add_recipe(self):
        recipe = Recipe("Июнь", [
            Ingredient("Ну что ж такое...", 7, "предметов на сессии"),
            Ingredient("Так ещё и курсовой защищать...", 1, "шт")
        ])
        shopping_list = ShoppingList()
        shopping_list.add_recipe(recipe, 2)
        result = shopping_list.get_list()

        assert result[0].name == "Ну что ж такое..."
        assert result[0].quantity == 14.0
        assert result[0].unit == "предметов на сессии"
        assert result[1].name == "Так ещё и курсовой защищать..."
        assert result[1].quantity == 2.0
        assert result[1].unit == "шт"

    def test_add_recipe_wrong_portions(self):
        recipe = Recipe("Июнь", [
            Ingredient("Ну что ж такое...", 7, "предметов на сессии"),
            Ingredient("Так ещё и курсовой защищать...", 1, "шт")
        ])
        shopping_list = ShoppingList()

        with pytest.raises(ValueError):
            shopping_list.add_recipe(recipe, 0)
        with pytest.raises(ValueError):
            shopping_list.add_recipe(recipe, -1)

    def test_remove_recipe(self):
        first = Recipe("Июнь", [
            Ingredient("Ну что ж такое...", 7, "предметов на сессии"),
            Ingredient("Так ещё и курсовой защищать...", 1, "шт")
        ])
        second = Recipe("Июль", [
            Ingredient("Отдых", 1001, "часов"),
            Ingredient("Работа", 2026, "часов")
        ])
        shopping_list = ShoppingList()
        shopping_list.add_recipe(first, 1)
        shopping_list.add_recipe(second, 1)
        shopping_list.remove_recipe("Июнь")
        result = shopping_list.get_list()

        assert len(result) == 2
        assert result[0].name == "Отдых"
        assert result[0].quantity == 1001.0
        assert result[0].unit == "часов"
        assert result[1].name == "Работа"
        assert result[1].quantity == 2026.0
        assert result[1].unit == "часов"

    def test_remove_no_recipe(self):
        recipe = Recipe("Июль", [
            Ingredient("Отдых", 1001, "часов"),
            Ingredient("Работа", 2026, "часов")
        ])
        shopping_list = ShoppingList()
        shopping_list.add_recipe(recipe, 1)
        shopping_list.remove_recipe("Июнь")
        result = shopping_list.get_list()

        assert len(result) == 2
        assert result[0].name == "Отдых"
        assert result[0].quantity == 1001.0
        assert result[0].unit == "часов"
        assert result[1].name == "Работа"
        assert result[1].quantity == 2026.0
        assert result[1].unit == "часов"

    def test_get_list_sums_same(self):
        first = Recipe("Июнь", [
            Ingredient("Отдых", 0.0001, "часов")
        ])
        second = Recipe("Июль", [
            Ingredient("Отдых", 1001, "часов"),
        ])
        shopping_list = ShoppingList()
        shopping_list.add_recipe(first, 1)
        shopping_list.add_recipe(second, 1)
        result = shopping_list.get_list()

        assert len(result) == 1
        assert result[0].name == "Отдых"
        assert result[0].quantity == 1001.0001

    def test_get_list_sorted(self):
        recipe = Recipe("Июнь", [
            Ingredient("Так ещё и курсовой защищать...", 1, "шт"),
            Ingredient("Ну что ж такое...", 7, "предметов на сессии"),
            Ingredient("Отдых", 0.0001, "часов")
        ])
        shopping_list = ShoppingList()
        shopping_list.add_recipe(recipe, 1)
        result = shopping_list.get_list()

        assert result[0].name == "Ну что ж такое..."
        assert result[1].name == "Отдых"
        assert result[2].name == "Так ещё и курсовой защищать..."

    def test_add_shopping_lists(self):
        first = Recipe("Июнь", [
            Ingredient("Ну что ж такое...", 7, "предметов на сессии"),
            Ingredient("Так ещё и курсовой защищать...", 1, "шт")
        ])
        second = Recipe("Июль", [
            Ingredient("Отдых", 1001, "часов"),
            Ingredient("Работа", 2026, "часов")
        ])
        first_list = ShoppingList()
        first_list.add_recipe(first, 1)
        second_list = ShoppingList()
        second_list.add_recipe(second, 1)
        result_list = first_list + second_list
        result = result_list.get_list()

        assert len(result) == 4
        assert result[0].name == "Ну что ж такое..."
        assert result[0].quantity == 7.0
        assert result[0].unit == "предметов на сессии"
        assert result[1].name == "Отдых"
        assert result[1].quantity == 1001.0
        assert result[1].unit == "часов"
        assert result[2].name == "Работа"
        assert result[2].quantity == 2026.0
        assert result[2].unit == "часов"
        assert result[3].name == "Так ещё и курсовой защищать..."
        assert result[3].quantity == 1.0
        assert result[3].unit == "шт"

    def test_add_shopping_lists_save_original_lists(self):
        first = Recipe("Июнь", [
            Ingredient("Ну что ж такое...", 7, "предметов на сессии"),
            Ingredient("Так ещё и курсовой защищать...", 1, "шт")
        ])
        second = Recipe("Июль", [
            Ingredient("Отдых", 1001, "часов"),
            Ingredient("Работа", 2026, "часов")
        ])
        first_list = ShoppingList()
        first_list.add_recipe(first, 1)
        second_list = ShoppingList()
        second_list.add_recipe(second, 1)
        result_list = first_list + second_list
        first_result = first_list.get_list()
        second_result = second_list.get_list()
        result = result_list.get_list()

        assert len(result) == 4
        assert len(first_result) == 2
        assert first_result[0].name == "Ну что ж такое..."
        assert first_result[0].quantity == 7.0
        assert first_result[0].unit == "предметов на сессии"
        assert first_result[1].name == "Так ещё и курсовой защищать..."
        assert first_result[1].quantity == 1.0
        assert first_result[1].unit == "шт"
        assert len(second_result) == 2
        assert second_result[0].name == "Отдых"
        assert second_result[0].quantity == 1001.0
        assert second_result[0].unit == "часов"
        assert second_result[1].name == "Работа"
        assert second_result[1].quantity == 2026.0
        assert second_result[1].unit == "часов"
