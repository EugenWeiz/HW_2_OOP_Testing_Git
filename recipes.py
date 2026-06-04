class Ingredient:
    def __init__(self, name: str, quantity: float, unit: str) -> None:
        self.name = name
        self.quantity = quantity
        self.unit = unit

    @property
    def quantity(self) -> float:
        return self._quantity

    @quantity.setter
    def quantity(self, value: float) -> None:
        value = float(value)
        if value <= 0:
            raise ValueError("Количество должно быть положительным")

        self._quantity = value

    def __str__(self) -> str:
        return f"{self.name}: {self.quantity} {self.unit}"

    def __repr__(self) -> str:
        return f"Ingredient('{self.name}', {self.quantity}, '{self.unit}')"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Ingredient):
            return False

        return self.name == other.name and self.unit == other.unit


class Recipe:
    def __init__(self, title: str, ingredients: list[Ingredient]) -> None:
        self.title = title
        self.ingredients = []
        for ingredient in ingredients:
            self.add_ingredient(ingredient)

    def add_ingredient(self, ingredient: Ingredient) -> None:
        for exist_ingredient in self.ingredients:
            if exist_ingredient == ingredient:
                exist_ingredient.quantity += ingredient.quantity
                return

        self.ingredients.append(ingredient)

    @staticmethod
    def is_valid_ratio(ratio: float) -> bool:
        return (isinstance(ratio, float) or isinstance(ratio, int)) and ratio > 0

    def scale(self, ratio: float) -> "Recipe":
        if not Recipe.is_valid_ratio(ratio):
            raise ValueError("Коэффициент должен быть положительным числом")

        scaled_ingredients = []
        for ingredient in self.ingredients:
            scaled_ingredient = Ingredient(ingredient.name, ingredient.quantity * ratio, ingredient.unit)
            scaled_ingredients.append(scaled_ingredient)

        return Recipe(self.title, scaled_ingredients)

    def __len__(self) -> int:
        return len(self.ingredients)

    def __str__(self) -> str:
        recipe_text = f"{self.title}:"
        for ingredient in self.ingredients:
            recipe_text += f"\n{ingredient}"

        return recipe_text


class ShoppingList:
    def __init__(self) -> None:
        self._items = []

    def add_recipe(self, recipe: Recipe, portions: float) -> None:
        if not Recipe.is_valid_ratio(portions):
            raise ValueError("Количество порций должно быть положительным")

        scale_recipe = recipe.scale(portions)
        for ingredient in scale_recipe.ingredients:
            self._items.append((ingredient, recipe.title))

    def remove_recipe(self, title: str) -> None:
        new_items = []
        for ingredient, recipe_title in self._items:
            if recipe_title != title:
                new_items.append((ingredient, recipe_title))

        self._items = new_items

    def get_list(self) -> list[Ingredient]:
        ingredients = {}
        for ingredient, recipe_title in self._items:
            key = (ingredient.name, ingredient.unit)
            if key in ingredients:
                ingredients[key] += ingredient.quantity
            else:
                ingredients[key] = ingredient.quantity

        result = []
        for key, quantity in ingredients.items():
            name, unit = key
            result.append(Ingredient(name, quantity, unit))
        result.sort(key = lambda ingredient: ingredient.name)

        return result

    def __add__(self, other: "ShoppingList") -> "ShoppingList":
        if not isinstance(other, ShoppingList):
            return NotImplemented

        new_shopping_list = ShoppingList()
        for ingredient, recipe_title in self._items:
            new_shopping_list._items.append((Ingredient(ingredient.name, ingredient.quantity, ingredient.unit), recipe_title))
        for ingredient, recipe_title in other._items:
            new_shopping_list._items.append((Ingredient(ingredient.name, ingredient.quantity, ingredient.unit), recipe_title))

        return new_shopping_list


class DietaryRecipe(Recipe):
    def __init__(self, title: str, diet_type: str, ingredients = None) -> None:
        if ingredients is None:
            ingredients = []

        super().__init__(title, ingredients)
        self.diet_type = diet_type

    def scale(self, ratio: float) -> "DietaryRecipe":
        scale_recipe = super().scale(ratio)
        return DietaryRecipe(scale_recipe.title, self.diet_type, scale_recipe.ingredients)

    def __str__(self) -> str:
        recipe_text = f"[{self.diet_type}] {self.title}:"
        for ingredient in self.ingredients:
            recipe_text += f"\n{ingredient}"

        return recipe_text
