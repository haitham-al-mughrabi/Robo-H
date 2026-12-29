import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class NutritionDataGenerator:
    """
    Robot Framework library for nutrition/diet test data: foods, nutrition
    facts, allergens, meal plans and dietary profiles.

    Examples:
    | ${food}= | Generate Food Item |
    | ${facts}= | Generate Nutrition Facts | food=${food} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CATEGORIES = ["Fruits", "Vegetables", "Grains", "Dairy", "Meat", "Poultry", "Seafood", "Legumes", "Nuts", "Beverages", "Snacks", "Desserts"]
    ALLERGENS = ["Milk", "Eggs", "Fish", "Shellfish", "Tree Nuts", "Peanuts", "Wheat", "Soybeans", "Sesame", "Sulfites"]
    DIETARY_PREFERENCES = ["Vegetarian", "Vegan", "Halal", "Gluten-Free", "Dairy-Free", "Keto", "Low-Carb", "Low-Sodium"]
    MEAL_TYPES = ["Breakfast", "Lunch", "Dinner", "Snack"]
    SERVING_UNITS = ["g", "ml", "cup", "piece", "tbsp", "slice"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Food Categories")
    def get_food_categories(self):
        """Returns supported food categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Food Categories |
        """
        return list(self.CATEGORIES)

    @keyword("Get Allergens")
    def get_allergens(self):
        """Returns supported allergen names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Allergens |
        """
        return list(self.ALLERGENS)

    @keyword("Get Dietary Preferences")
    def get_dietary_preferences(self):
        """Returns supported dietary preference labels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Dietary Preferences |
        """
        return list(self.DIETARY_PREFERENCES)

    @keyword("Generate Food Item")
    def generate_food_item(self, name=None, category=None):
        """Generates a food catalog item with serving information.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.

        Returns:
        Dictionary with keys: ``food_id``, ``name``, ``category``, ``serving_size``, ``serving_unit``, ``calories_per_serving``, ``allergens``, ``dietary_tags``, ``barcode``, ``brand``, ``is_processed``.

        Example:
        | ${result}= | Generate Food Item |
        """
        category = category or random.choice(self.CATEGORIES)
        if category not in self.CATEGORIES:
            raise ValueError(f"Unsupported category '{category}'")
        return {
            "food_id": f"fd_{secrets.token_hex(4)}",
            "name": name or f"{random.choice(['Fresh', 'Organic', 'Grilled', 'Roasted', 'Whole', 'Low-Fat', 'Spicy'])} {category[:-1] if category.endswith('s') else category} {random.randint(1, 99)}",
            "category": category,
            "serving_size": random.choice([100, 150, 200, 250, 330]),
            "serving_unit": random.choice(["g", "g", "g", "ml"]),
            "calories_per_serving": random.randint(20, 650),
            "allergens": random.sample(self.ALLERGENS, k=random.randint(0, 3)),
            "dietary_tags": random.sample(self.DIETARY_PREFERENCES, k=random.randint(0, 3)),
            "barcode": f"{random.randint(6000000000000, 6999999999999)}",
            "brand": random.choice(["Al Noor Foods", "Fresh Saudi", "Healthy Bites", "Gulf Kitchen", "Organic Valley"]),
            "is_processed": random.choice([True, False]),
        }

    @keyword("Generate Nutrition Facts")
    def generate_nutrition_facts(self, food=None):
        """Generates nutrition facts with macros reconciled to calories.

        Arguments:
        - ``food`` (default ``None``): Optional food value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``nutrition_id``, ``food_id``, ``food_name``, ``serving_size``, ``serving_unit``, ``calories``, ``protein_g``, ``carbohydrates_g``, ``sugars_g``, ``fiber_g``, ``fat_g``, ``saturated_fat_g``, ``trans_fat_g``, ``cholesterol_mg``, ``sodium_mg``, ``potassium_mg``, ``calcium_mg``, ``iron_mg``, ``allergens``, ``dietary_tags``, ``health_score``.

        Example:
        | ${result}= | Generate Nutrition Facts |
        """
        food = food or self.generate_food_item()
        protein_g = round(random.uniform(0, 35), 1)
        carbs_g = round(random.uniform(0, 75), 1)
        fat_g = round(random.uniform(0, 30), 1)
        # 4 kcal/g protein & carbs, 9 kcal/g fat.
        calories = round(protein_g * 4 + carbs_g * 4 + fat_g * 9)
        sugars_g = round(carbs_g * random.uniform(0.05, 0.65), 1)
        fiber_g = round(carbs_g * random.uniform(0.05, 0.35), 1)
        sodium_mg = random.randint(0, 1200)
        saturated_fat_g = round(fat_g * random.uniform(0.15, 0.55), 1)
        return {
            "nutrition_id": f"nut_{secrets.token_hex(4)}",
            "food_id": food.get("food_id"),
            "food_name": food.get("name"),
            "serving_size": food.get("serving_size", 100),
            "serving_unit": food.get("serving_unit", "g"),
            "calories": calories,
            "protein_g": protein_g,
            "carbohydrates_g": carbs_g,
            "sugars_g": sugars_g,
            "fiber_g": fiber_g,
            "fat_g": fat_g,
            "saturated_fat_g": saturated_fat_g,
            "trans_fat_g": round(fat_g * random.uniform(0.0, 0.05), 2),
            "cholesterol_mg": random.randint(0, 120),
            "sodium_mg": sodium_mg,
            "potassium_mg": random.randint(0, 900),
            "calcium_mg": random.randint(0, 400),
            "iron_mg": round(random.uniform(0, 8), 1),
            "allergens": food.get("allergens", []),
            "dietary_tags": food.get("dietary_tags", []),
            "health_score": random.randint(20, 100),
        }

    @keyword("Generate Meal Plan")
    def generate_meal_plan(self, plan_name=None, days=7, calorie_target=None):
        """Generates a multi-day meal plan with daily calorie totals.

        Arguments:
        - ``plan_name`` (default ``None``): Optional plan name override; a realistic value is chosen when omitted.
        - ``days`` (default ``7``): Optional days value; the default or a generated value is used when omitted.
        - ``calorie_target`` (default ``None``): Optional calorie target value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``meal_plan_id``, ``name``, ``days``, ``calorie_target``, ``plan_days``, ``created_at``.

        Example:
        | ${result}= | Generate Meal Plan |
        """
        target = int(calorie_target) if calorie_target is not None else random.choice([1600, 1800, 2000, 2200, 2500, 3000])
        plan_days = []
        for day_index in range(int(days)):
            meals = []
            daily_total = 0
            for meal_type in self.MEAL_TYPES:
                count = 1 if meal_type != "Snack" else random.randint(1, 2)
                for _ in range(count):
                    food = self.generate_food_item()
                    facts = self.generate_nutrition_facts(food)
                    meals.append(
                        {
                            "meal_type": meal_type,
                            "food_name": food.get("name"),
                            "calories": facts["calories"],
                            "protein_g": facts["protein_g"],
                            "carbs_g": facts["carbohydrates_g"],
                            "fat_g": facts["fat_g"],
                        }
                    )
                    daily_total += facts["calories"]
            plan_days.append(
                {
                    "day": day_index + 1,
                    "meals": meals,
                    "total_calories": daily_total,
                    "target_calories": target,
                    "difference": daily_total - target,
                }
            )
        return {
            "meal_plan_id": f"mp_{secrets.token_hex(4)}",
            "name": plan_name or f"{random.choice(['Balanced', 'Low-Calorie', 'High-Protein', 'Athlete', 'Family'])} Meal Plan",
            "days": days,
            "calorie_target": target,
            "plan_days": plan_days,
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Dietary Profile")
    def generate_dietary_profile(self, customer_id=None, preference=None):
        """Generates a user dietary/allergy profile.

        Arguments:
        - ``customer_id`` (default ``None``): Optional customer identifier; generated when omitted.
        - ``preference`` (default ``None``): Optional preference value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``profile_id``, ``customer_id``, ``name``, ``preference``, ``allergies``, ``disliked_foods``, ``daily_calorie_goal``, ``activity_level``, ``goal``, ``updated_at``.

        Example:
        | ${result}= | Generate Dietary Profile |
        """
        preference = preference or random.choice(self.DIETARY_PREFERENCES)
        if preference not in self.DIETARY_PREFERENCES:
            raise ValueError(f"Unsupported preference '{preference}'")
        return {
            "profile_id": f"diet_{secrets.token_hex(4)}",
            "customer_id": customer_id or f"cus_{secrets.token_hex(4)}",
            "name": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "preference": preference,
            "allergies": random.sample(self.ALLERGENS, k=random.randint(0, 2)),
            "disliked_foods": random.sample([f for f in ["Broccoli", "Olives", "Eggplant", "Cilantro", "Liver", "Tofu"]], k=min(len([f for f in ["Broccoli", "Olives", "Eggplant", "Cilantro", "Liver", "Tofu"]]), random.randint(0, 2))),
            "daily_calorie_goal": random.choice([1500, 1800, 2000, 2200, 2500]),
            "activity_level": random.choice(["sedentary", "light", "moderate", "active", "athlete"]),
            "goal": random.choice(["weight_loss", "maintain", "muscle_gain", "health"]),
            "updated_at": self._iso(self._now()),
        }

    @keyword("Generate Allergen Declaration")
    def generate_allergen_declaration(self, food=None, contains=None):
        """Generates an allergen declaration with contains/may-contain lists.

        Arguments:
        - ``food`` (default ``None``): Optional food value; the default or a generated value is used when omitted.
        - ``contains`` (default ``None``): Optional contains value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``declaration_id``, ``food_id``, ``food_name``, ``contains``, ``may_contain``, ``free_from``, ``declaration_date``, ``label_statement``.

        Example:
        | ${result}= | Generate Allergen Declaration |
        """
        food = food or self.generate_food_item()
        if contains is not None:
            allergens = list(contains)
        else:
            allergens = list(food.get("allergens", []))
        may_contain = random.sample([a for a in self.ALLERGENS if a not in allergens], k=min(len(self.ALLERGENS) - len(allergens), random.randint(0, 2)))
        return {
            "declaration_id": f"alg_{secrets.token_hex(4)}",
            "food_id": food.get("food_id"),
            "food_name": food.get("name"),
            "contains": allergens,
            "may_contain": may_contain,
            "free_from": [a for a in self.ALLERGENS if a not in allergens and a not in may_contain][:random.randint(0, 3)],
            "declaration_date": date.today().isoformat(),
            "label_statement": "Contains: " + (", ".join(allergens) if allergens else "None"),
        }
