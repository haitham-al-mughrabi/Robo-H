import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CookingSchoolDataGenerator:
    """
    Robot Framework library for cooking-school test data: cooking schools, chefs,
    students, classes, class bookings, recipes, memberships and invoices.

    Examples:
    | ${school}= | Generate Cooking School | city=Riyadh |
    | ${chef}= | Generate Cooking Chef | school=${school} |
    | ${booking}= | Generate Cooking Class Booking | school=${school} | student=${student} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CLASS_TYPES = ["Knife Skills", "Basic Cooking Techniques", "Saudi Cuisine", "Italian Cooking", "French Pastry", "Baking Fundamentals", "Bread Making", "Sushi Making", "Grill & BBQ", "Healthy Cooking", "Vegetarian Cooking", "Desserts & Cakes", "Chocolate Workshop", "Pizza Making", "Kids Cooking Camp", "Couples Cooking", "Private Chef Class", "Food Photography", "Plating & Presentation", "Menu Planning"]
    CUISINES = ["Saudi", "Lebanese", "Egyptian", "Moroccan", "Italian", "French", "Japanese", "Chinese", "Indian", "Mexican", "Mediterranean", "Turkish", "American", "Fusion"]
    SKILL_LEVELS = ["Beginner", "Beginner", "Intermediate", "Advanced", "Professional"]
    DIETARY_OPTIONS = ["Standard", "Vegetarian", "Vegan", "Gluten-Free", "Dairy-Free", "Halal", "Nut-Free", "Low-Carb", "Diabetic-Friendly"]
    CHEF_SPECIALTIES = ["Pastry", "Saudi Cuisine", "Italian Cuisine", "Baking & Bread", "Grilling", "Seafood", "Chocolate", "Plating", "Knife Skills", "Healthy Cooking", "Sushi", "Cake Decorating"]
    DIFFICULTIES = ["Easy", "Easy", "Medium", "Medium", "Hard", "Chef Level"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    SCHOOL_NAMES = ["The Culinary Studio", "Chef's Table Academy", "Riyadh Cooking School", "Saffron Kitchen", "Le Cordon Kitchen", "Bake & Cook Studio", "Gourmet Lab", "Taste Academy"]
    RECIPE_NAMES = ["Kabsa", "Jareesh", "Mutabbaq", "Shakshuka", "Hummus", "Falafel", "Margherita Pizza", "Pasta Carbonara", "Chicken Tagine", "Butter Chicken", "Chocolate Fondant", "Croissant", "Sourdough Bread", "Sushi Roll", "Beef Wellington", "Tiramisu"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(CookingSchoolDataGenerator.FIRST_NAMES)} {random.choice(CookingSchoolDataGenerator.LAST_NAMES)}"

    @keyword("Get Cooking School Class Types")
    def get_cooking_school_class_types(self):
        """Returns supported cooking school class types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cooking School Class Types |
        """
        return list(self.CLASS_TYPES)

    @keyword("Get Cooking School Cuisines")
    def get_cooking_school_cuisines(self):
        """Returns supported cuisines taught at cooking schools.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cooking School Cuisines |
        """
        return list(self.CUISINES)

    @keyword("Generate Cooking School")
    def generate_cooking_school(self, name=None, city=None, status=None):
        """Generates a cooking school with kitchens, chefs, classes, cuisines, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``school_id``, ``school_code``, ``name``, ``owner_name``, ``culinary_director``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``instagram_handle``, ``opened_year``, ``area_sqm``, ``kitchens_count``, ``stations_per_kitchen``, ``theory_rooms``, ``tasting_area``, ``chefs_count``, ``sous_chefs_count``, ``assistants_count``, ``class_types``, ``cuisines``, ``skill_levels``, ``max_students_per_class``, ``group_classes``, ``private_classes``, ``corporate_events``, ``kids_camps``, ``couples_classes``, ``online_classes``, ``certification_program``, ``recipes_library_count``, ``knives_sets_count``, ``ovens_count``, ``mixers_count``, ``ingredients_included``, ``take_home_boxes``, ``aprons_provided``, ``dietary_options``, ``vegetarian_friendly``, ``halal_only``, ``single_class_price``, ``4_class_package_price``, ``8_class_package_price``, ``private_class_price``, ``kids_camp_daily_price``, ``membership_monthly_price``, ``currency``, ``online_booking``, ``walk_ins_welcome``, ``card_accepted``, ``wheelchair_accessible``, ``parking_spaces``, ``staff_count``, ``rating``, ``reviews_count``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cooking School |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.SCHOOL_NAMES)} {city}"
        return {
            "school_id": f"cksc_{secrets.token_hex(4)}",
            "school_code": f"CS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "culinary_director": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"hello_{secrets.token_hex(3)}@cookingschool.example.sa",
            "website": f"https://www.cookingschool_{secrets.token_hex(2)}.example.sa",
            "instagram_handle": f"@cooking_{city.lower()}_{random.randint(10, 99)}",
            "opened_year": random.randint(2012, 2024),
            "area_sqm": round(random.uniform(120, 1200), 1),
            "kitchens_count": random.randint(1, 8),
            "stations_per_kitchen": random.randint(6, 24),
            "theory_rooms": random.randint(1, 4),
            "tasting_area": random.choice([True, True, False]),
            "chefs_count": random.randint(2, 20),
            "sous_chefs_count": random.randint(1, 12),
            "assistants_count": random.randint(2, 20),
            "class_types": random.sample(self.CLASS_TYPES, k=random.randint(8, 16)),
            "cuisines": random.sample(self.CUISINES, k=random.randint(4, 9)),
            "skill_levels": random.sample(self.SKILL_LEVELS, k=random.randint(2, 5)),
            "max_students_per_class": random.randint(6, 24),
            "group_classes": random.choice([True, True, False]),
            "private_classes": random.choice([True, True, False]),
            "corporate_events": random.choice([True, True, False]),
            "kids_camps": random.choice([True, True, False]),
            "couples_classes": random.choice([True, False]),
            "online_classes": random.choice([True, False]),
            "certification_program": random.choice([False, False, True]),
            "recipes_library_count": random.randint(50, 1200),
            "knives_sets_count": random.randint(10, 100),
            "ovens_count": random.randint(4, 60),
            "mixers_count": random.randint(2, 30),
            "ingredients_included": random.choice([True, True, True, False]),
            "take_home_boxes": random.choice([True, True, False]),
            "aprons_provided": random.choice([True, True, False]),
            "dietary_options": random.sample(self.DIETARY_OPTIONS, k=random.randint(3, 7)),
            "vegetarian_friendly": random.choice([True, True, False]),
            "halal_only": random.choice([True, True, False]),
            "single_class_price": round(random.uniform(150, 450), 2),
            "4_class_package_price": round(random.uniform(500, 1500), 2),
            "8_class_package_price": round(random.uniform(900, 2800), 2),
            "private_class_price": round(random.uniform(600, 2500), 2),
            "kids_camp_daily_price": round(random.uniform(150, 400), 2),
            "membership_monthly_price": round(random.uniform(399, 1200), 2),
            "currency": "SAR",
            "online_booking": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([False, True]),
            "card_accepted": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([True, True, False]),
            "parking_spaces": random.randint(5, 100),
            "staff_count": random.randint(5, 50),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "reviews_count": random.randint(10, 2500),
            "opening_hours": random.choice(["08:00-22:00", "09:00-23:00", "09:00-22:00", "10:00-23:00", "08:00-21:00"]),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Great for beginners", "Kids camps popular", "Saudi cuisine specialist", "Pastry academy", "Corporate team building", "Private chef classes"]),
        }

    @keyword("Generate Cooking Chef")
    def generate_cooking_chef(self, school=None, name=None, status=None):
        """Generates a cooking school chef with specialty, experience, classes, ratings and status.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``chef_id``, ``chef_code``, ``name``, ``gender``, ``age``, ``school_id``, ``school_name``, ``city``, ``phone``, ``email``, ``specialty``, ``specialties``, ``cuisines``, ``experience_years``, ``certifications``, ``languages``, ``signature_dish``, ``teaching_style``, ``classes_per_week``, ``students_per_class``, ``students_total``, ``years_at_school``, ``media_appearances``, ``cookbook_author``, ``awards``, ``instagram_followers``, ``hourly_rate``, ``class_rate``, ``rating``, ``reviews_count``, ``work_days``, ``avatar_url``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cooking Chef |
        """
        school = school or self.generate_cooking_school()
        name = name or self._person()
        specialty = random.choice(self.CHEF_SPECIALTIES)
        return {
            "chef_id": f"ckch_{secrets.token_hex(4)}",
            "chef_code": f"CH-{random.randint(100, 999)}",
            "name": f"Chef {name}",
            "gender": random.choice(["male", "male", "female"]),
            "age": random.randint(24, 58),
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "city": school.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"chef_{secrets.token_hex(3)}@cookingschool.example.sa",
            "specialty": specialty,
            "specialties": list(dict.fromkeys([specialty] + random.sample(self.CHEF_SPECIALTIES, k=random.randint(1, 3)))),
            "cuisines": random.sample(self.CUISINES, k=random.randint(1, 4)),
            "experience_years": random.randint(2, 30),
            "certifications": random.sample(["Le Cordon Bleu Diploma", "Culinary Arts Degree", "Pastry Certificate", "Food Safety & Hygiene", "ServSafe", "Chocolate Masterclass", "Bread Baking Certificate", "Knife Skills Instructor"], k=random.randint(2, 5)),
            "languages": random.sample(["Arabic", "English", "French", "Italian", "Japanese"], k=random.randint(1, 3)),
            "signature_dish": random.choice(["Kabsa Royale", "Truffle Risotto", "Chocolate Souffle", "Beef Wellington", "Saffron Sea Bass", "Artisan Sourdough", "Sushi Deluxe", "Lamb Ouzi"]),
            "teaching_style": random.choice(["Hands-on", "Demonstration + practice", "Structured step-by-step", "Creative & playful", "Intensive", "Friendly & relaxed"]),
            "classes_per_week": random.randint(1, 10),
            "students_per_class": random.randint(6, 20),
            "students_total": random.randint(50, 6000),
            "years_at_school": round(random.uniform(0.5, 15), 1),
            "media_appearances": random.randint(0, 10),
            "cookbook_author": random.choice([False, False, True]),
            "awards": random.sample(["Best Chef Riyadh", "Culinary Excellence Award", "Top Pastry Chef", "Food Writer Choice", "Gulf Culinary Award"], k=random.randint(0, 2)),
            "instagram_followers": random.randint(500, 250000),
            "hourly_rate": round(random.uniform(150, 600), 2),
            "class_rate": round(random.uniform(300, 1200), 2),
            "rating": round(random.uniform(4.2, 5.0), 1),
            "reviews_count": random.randint(5, 900),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(3, 6)),
            "avatar_url": f"https://cdn.cookingschool.example.sa/chefs/{secrets.token_hex(3)}.jpg",
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "busy", "on_leave", "inactive"]),
            "notes": random.choice(["", "Excellent teacher", "Very patient with beginners", "Pastry specialist", "Saudi cuisine expert", "Great with kids", "Popular weekend classes"]),
        }

    @keyword("Generate Cooking Student")
    def generate_cooking_student(self, name=None, city=None, status=None):
        """Generates a cooking school student with level, interests, dietary needs, history and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``student_id``, ``student_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``phone``, ``email``, ``city``, ``district``, ``guardian_name``, ``guardian_phone``, ``skill_level``, ``cooking_experience``, ``interests``, ``favorite_cuisine``, ``favorite_dish``, ``dietary_restrictions``, ``allergies``, ``owns_knife_set``, ``owns_apron``, ``classes_attended``, ``classes_completed``, ``favorite_chef``, ``cooking_goal``, ``kitchen_setup``, ``cooking_frequency``, ``prefers_hands_on``, ``prefers_evening``, ``prefers_weekend``, ``has_membership``, ``membership_tier``, ``package_remaining_classes``, ``loyalty_points``, ``referral_source``, ``birthday``, ``emergency_contact``, ``emergency_phone``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Cooking Student |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        age = random.randint(8, 70)
        return {
            "student_id": f"ckst_{secrets.token_hex(4)}",
            "student_number": f"CKS-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female", "female"]),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 360))).isoformat(),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"student_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "guardian_name": self._person() if age < 16 else None,
            "guardian_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if age < 16 else None,
            "skill_level": random.choice(self.SKILL_LEVELS),
            "cooking_experience": random.choice(["None", "Home cook", "Some experience", "Experienced home cook", "Professional"]),
            "interests": random.sample(self.CLASS_TYPES, k=random.randint(1, 4)),
            "favorite_cuisine": random.choice(self.CUISINES),
            "favorite_dish": random.choice(self.RECIPE_NAMES),
            "dietary_restrictions": random.sample(self.DIETARY_OPTIONS, k=random.randint(1, 2)),
            "allergies": random.sample(["None", "None", "None", "Nuts", "Dairy", "Gluten", "Shellfish", "Eggs", "Sesame"], k=random.randint(1, 2)),
            "owns_knife_set": random.choice([False, False, True]),
            "owns_apron": random.choice([True, True, False]),
            "classes_attended": random.randint(0, 60),
            "classes_completed": random.randint(0, 50),
            "favorite_chef": self._person(),
            "cooking_goal": random.choice(["Cook for family", "Learn Saudi cuisine", "Bake better", "Start catering business", "Improve knife skills", "Eat healthier", "Become pastry chef", "Cook for fun", "Master BBQ", "Learn sushi"]),
            "kitchen_setup": random.choice(["Home kitchen", "Small kitchen", "Large kitchen", "No kitchen", "Professional"]),
            "cooking_frequency": random.choice(["Daily", "Several times a week", "Weekly", "Rarely"]),
            "prefers_hands_on": random.choice([True, True, False]),
            "prefers_evening": random.choice([True, True, False]),
            "prefers_weekend": random.choice([True, True, False]),
            "has_membership": random.choice([False, False, True]),
            "membership_tier": random.choice(["Beginner", "Home Cook", "Seasoned Cook", "VIP", "Couple", "Family"]) if random.choice([False, True]) else None,
            "package_remaining_classes": random.randint(0, 12),
            "loyalty_points": random.randint(0, 3000),
            "referral_source": random.choice(["Walk-in", "Friend", "Instagram", "Google", "Gift card", "Corporate event", "TikTok"]),
            "birthday": (date.today() - timedelta(days=random.randint(0, 365))).isoformat(),
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "new", "inactive", "graduated"]),
            "notes": random.choice(["", "Loves baking", "Wants to open catering business", "Beginner cook", "Kids camp regular", "Enjoys sushi classes", "Allergic to nuts"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 900))),
        }

    @keyword("Generate Cooking Class")
    def generate_cooking_class(self, school=None, chef=None, cuisine=None, class_type=None, days_from_now=None, status=None):
        """Generates a cooking class with chef, cuisine, menu, schedule, seats, pricing and status.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``chef`` (default ``None``): Optional chef value; the default or a generated value is used when omitted.
        - ``cuisine`` (default ``None``): Optional cuisine value; the default or a generated value is used when omitted.
        - ``class_type`` (default ``None``): Optional class type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``class_id``, ``class_code``, ``title``, ``school_id``, ``school_name``, ``city``, ``chef_id``, ``chef_name``, ``class_type``, ``cuisine``, ``class_level``, ``difficulty``, ``class_date``, ``start_time``, ``end_time``, ``start_at``, ``duration_minutes``, ``kitchen_number``, ``capacity``, ``enrolled_count``, ``spots_remaining``, ``waitlist_count``, ``minimum_students``, ``menu``, ``dishes_count``, ``learning_outcomes``, ``ingredients_included``, ``tools_provided``, ``apron_provided``, ``take_home_meal``, ``take_home_box``, ``recipe_pack``, ``certificate_on_completion``, ``vegetarian_option``, ``vegan_option``, ``gluten_free_option``, ``dietary_accommodation_note``, ``price``, ``currency``, ``discount``, ``online_booking``, ``private_class``, ``corporate_event``, ``kids_class``, ``couples_class``, ``is_full``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cooking Class |
        """
        school = school or self.generate_cooking_school()
        chef = chef or self.generate_cooking_chef(school)
        class_type = class_type or random.choice(school.get("class_types", self.CLASS_TYPES))
        if class_type not in self.CLASS_TYPES:
            class_type = "Basic Cooking Techniques"
        cuisine = cuisine or random.choice(school.get("cuisines", self.CUISINES))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-5, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.choice([10, 11, 12, 15, 16, 17, 18, 19])
        duration = random.choice([90, 120, 150, 180, 240])
        capacity = random.randint(6, int(school.get("max_students_per_class", 16) or 16))
        enrolled = random.randint(0, capacity)
        price = round(random.uniform(150, 450), 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "class_id": f"ckcl_{secrets.token_hex(5)}",
            "class_code": f"CKC-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "title": f"{class_type} - {cuisine} Cuisine",
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "city": school.get("city"),
            "chef_id": chef.get("chef_id"),
            "chef_name": chef.get("name"),
            "class_type": class_type,
            "cuisine": cuisine,
            "class_level": random.choice(self.SKILL_LEVELS),
            "difficulty": random.choice(self.DIFFICULTIES),
            "class_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "end_time": (start + timedelta(minutes=duration)).strftime("%H:%M"),
            "start_at": self._iso(start),
            "duration_minutes": duration,
            "kitchen_number": f"Kitchen {random.randint(1, int(school.get('kitchens_count', 3) or 3))}",
            "capacity": capacity,
            "enrolled_count": enrolled,
            "spots_remaining": capacity - enrolled,
            "waitlist_count": random.randint(0, 6),
            "minimum_students": random.choice([2, 4, 6]),
            "menu": random.sample(self.RECIPE_NAMES, k=random.randint(2, 3)),
            "dishes_count": random.randint(2, 4),
            "learning_outcomes": random.sample(["Master knife skills", "Learn spice blending", "Make dough from scratch", "Plate like a chef", "Bake perfect pastry", "Understand heat control", "Prepare restaurant sauces", "Make fresh pasta"], k=random.randint(2, 4)),
            "ingredients_included": True,
            "tools_provided": True,
            "apron_provided": bool(school.get("aprons_provided", True)),
            "take_home_meal": random.choice([True, True, False]),
            "take_home_box": random.choice([True, False]),
            "recipe_pack": random.choice([True, True, False]),
            "certificate_on_completion": random.choice([True, True, False]),
            "vegetarian_option": random.choice([True, True, False]),
            "vegan_option": random.choice([False, False, True]),
            "gluten_free_option": random.choice([False, False, True]),
            "dietary_accommodation_note": "Please inform the school of dietary needs at least 48 hours before class.",
            "price": price,
            "currency": "SAR",
            "discount": round(price * random.choice([0.0, 0.0, 0.05, 0.1]), 2),
            "online_booking": True,
            "private_class": random.choice([False, False, True]),
            "corporate_event": random.choice([False, False, True]),
            "kids_class": "Kids" in class_type,
            "couples_class": "Couples" in class_type,
            "is_full": enrolled >= capacity,
            "rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "reviews_count": random.randint(0, 300) if day < date.today() else 0,
            "status": status or ("completed" if day < date.today() else random.choice(["scheduled", "scheduled", "confirmed", "full", "in_progress", "completed", "completed", "cancelled"])),
            "notes": random.choice(["", "Bring containers for leftovers", "Popular class", "Great for date night", "Kids welcome", "Includes recipe booklet", "Vegetarian option available"]),
        }

    @keyword("Generate Cooking Class Booking")
    def generate_cooking_class_booking(self, school=None, student=None, cooking_class=None, days_from_now=None, status=None):
        """Generates a cooking class booking with student, seats, dietary needs, pricing, payment and status.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``cooking_class`` (default ``None``): Optional cooking class value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``school_id``, ``school_name``, ``city``, ``class_id``, ``class_code``, ``class_title``, ``chef_name``, ``class_date``, ``start_time``, ``duration_minutes``, ``student_id``, ``student_name``, ``student_phone``, ``seats_booked``, ``guests_count``, ``total_attendees``, ``class_level``, ``skill_level``, ``dietary_restrictions``, ``allergies``, ``kitchen_notes``, ``dietary_accommodation_requested``, ``price_per_seat``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``gift_booking``, ``gift_recipient_name``, ``package_applied``, ``package_classes_remaining``, ``waiver_signed``, ``checked_in``, ``checked_in_at``, ``attended``, ``rating``, ``cancellation_reason``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Cooking Class Booking |
        """
        school = school or self.generate_cooking_school()
        student = student or self.generate_cooking_student(city=school.get("city"))
        if cooking_class is None:
            cooking_class = self.generate_cooking_class(school=school, days_from_now=days_from_now)
        day = cooking_class.get("class_date", date.today().isoformat())
        seats = random.randint(1, 3)
        price = float(cooking_class.get("price", 250))
        subtotal = round(price * seats, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        return {
            "booking_id": f"ckbk_{secrets.token_hex(5)}",
            "booking_reference": f"CSS-{random.randint(100000, 999999)}",
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "city": school.get("city"),
            "class_id": cooking_class.get("class_id"),
            "class_code": cooking_class.get("class_code"),
            "class_title": cooking_class.get("title"),
            "chef_name": cooking_class.get("chef_name"),
            "class_date": day,
            "start_time": cooking_class.get("start_time"),
            "duration_minutes": cooking_class.get("duration_minutes"),
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "student_phone": student.get("phone"),
            "seats_booked": seats,
            "guests_count": seats,
            "total_attendees": random.randint(seats, seats + 3),
            "class_level": cooking_class.get("class_level"),
            "skill_level": student.get("skill_level"),
            "dietary_restrictions": student.get("dietary_restrictions", ["Standard"]),
            "allergies": student.get("allergies", ["None"]),
            "kitchen_notes": random.choice(["", "Nut allergy - notifying chef", "Vegetarian option requested", "Gluten-free requested", "Seat near front", "No dairy", "Extra apron needed"]),
            "dietary_accommodation_requested": random.choice([False, False, True]),
            "price_per_seat": price,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "COOK10", "EARLY15", "FAMILY20"]),
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay", "Gift Card"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "deposit_paid"]),
            "booking_channel": random.choice(["Website", "App", "Phone", "Walk-in", "WhatsApp", "Instagram"]),
            "gift_booking": random.choice([False, False, True]),
            "gift_recipient_name": self._person() if random.choice([False, True]) else None,
            "package_applied": random.choice([False, False, True]),
            "package_classes_remaining": random.randint(0, 10) if random.choice([False, True]) else None,
            "waiver_signed": random.choice([True, True, True, False]),
            "checked_in": random.choice([True, False]) if date.fromisoformat(str(day)[:10]) <= date.today() else False,
            "checked_in_at": self._iso(self._now() - timedelta(minutes=random.randint(5, 30))) if date.fromisoformat(str(day)[:10]) <= date.today() and random.choice([False, True]) else None,
            "attended": random.choice([True, True, False]) if date.fromisoformat(str(day)[:10]) < date.today() else None,
            "rating": random.choice([None, None, 4, 5, 5]) if date.fromisoformat(str(day)[:10]) < date.today() else None,
            "cancellation_reason": random.choice([None, None, "Schedule conflict", "Illness", "Weather", "Class rescheduled"]) if random.choice([False, False, True]) else None,
            "status": status or ("completed" if date.fromisoformat(str(day)[:10]) < date.today() else random.choice(["pending", "confirmed", "confirmed", "checked_in", "completed", "cancelled", "no_show", "rescheduled"])),
            "notes": random.choice(["", "First cooking class", "Birthday gift", "Couples class", "Kids camp", "Corporate team", "Vegetarian meal"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Cooking School Recipe")
    def generate_cooking_school_recipe(self, school=None, chef=None, recipe_name=None, cuisine=None):
        """Generates a recipe with ingredients, steps, allergens, nutrition, timing, difficulty and status.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``chef`` (default ``None``): Optional chef value; the default or a generated value is used when omitted.
        - ``recipe_name`` (default ``None``): Optional recipe name override; a realistic value is chosen when omitted.
        - ``cuisine`` (default ``None``): Optional cuisine value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``recipe_id``, ``recipe_code``, ``title``, ``recipe_name``, ``cuisine``, ``school_id``, ``school_name``, ``city``, ``chef_id``, ``chef_name``, ``category``, ``difficulty``, ``prep_time_minutes``, ``cook_time_minutes``, ``total_time_minutes``, ``servings``, ``yield``, ``ingredients``, ``ingredients_count``, ``ingredient_quantities``, ``steps``, ``steps_count``, ``equipment``, ``allergens``, ``dietary_tags``, ``vegetarian``, ``vegan``, ``gluten_free``, ``calories_per_serving``, ``protein_g``, ``carbohydrates_g``, ``fat_g``, ``chef_tips``, ``common_mistakes``, ``photo_url``, ``video_url``, ``popular``, ``created_date``, ``language``, ``status``.

        Example:
        | ${result}= | Generate Cooking School Recipe |
        """
        school = school or self.generate_cooking_school()
        chef = chef or self.generate_cooking_chef(school)
        recipe_name = recipe_name or random.choice(self.RECIPE_NAMES)
        cuisine = cuisine or random.choice(school.get("cuisines", self.CUISINES))
        prep = random.randint(10, 45)
        cook_time = random.randint(15, 180)
        servings = random.randint(2, 8)
        ingredients = random.sample(["Chicken", "Lamb", "Beef", "Rice", "Basmati rice", "Onions", "Garlic", "Tomatoes", "Olive oil", "Butter", "Flour", "Eggs", "Milk", "Sugar", "Salt", "Black pepper", "Cumin", "Cinnamon", "Cardamom", "Saffron", "Yogurt", "Lemon", "Parsley", "Cilantro", "Tomato paste", "Parmesan", "Mozzarella", "Chocolate", "Vanilla"], k=random.randint(6, 12))
        return {
            "recipe_id": f"ckrc_{secrets.token_hex(4)}",
            "recipe_code": f"RCP-{random.randint(1000, 9999)}",
            "title": f"{recipe_name} - {cuisine} Style",
            "recipe_name": recipe_name,
            "cuisine": cuisine,
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "city": school.get("city"),
            "chef_id": chef.get("chef_id"),
            "chef_name": chef.get("name"),
            "category": random.choice(["Main Dish", "Appetizer", "Dessert", "Bread", "Soup", "Salad", "Breakfast", "Snack", "Beverage"]),
            "difficulty": random.choice(self.DIFFICULTIES),
            "prep_time_minutes": prep,
            "cook_time_minutes": cook_time,
            "total_time_minutes": prep + cook_time,
            "servings": servings,
            "yield": random.choice(["1 tray", "6 pieces", "2 loaves", "4 bowls", "8 portions"]),
            "ingredients": ingredients,
            "ingredients_count": len(ingredients),
            "ingredient_quantities": {item: random.choice(["1 cup", "2 cups", "1 tbsp", "1 tsp", "200 g", "500 g", "2 pcs", "1 pinch", "3 cloves"]) for item in ingredients[:5]},
            "steps": random.sample(["Prepare ingredients", "Heat pan", "Sauté onions", "Add spices", "Simmer gently", "Bake until golden", "Rest before serving", "Garnish and serve", "Mix until smooth", "Knead dough"], k=random.randint(4, 7)),
            "steps_count": random.randint(4, 10),
            "equipment": random.sample(["Oven", "Large pot", "Frying pan", "Mixer", "Baking tray", "Blender", "Knife", "Cutting board", "Measuring cups"], k=random.randint(3, 6)),
            "allergens": random.sample(["Gluten", "Dairy", "Eggs", "Nuts", "Soy", "Sesame", "Shellfish", "Mustard"], k=random.randint(0, 3)),
            "dietary_tags": random.sample(self.DIETARY_OPTIONS, k=random.randint(1, 3)),
            "vegetarian": random.choice([False, True]),
            "vegan": random.choice([False, False, True]),
            "gluten_free": random.choice([False, False, True]),
            "calories_per_serving": random.randint(150, 850),
            "protein_g": random.randint(5, 45),
            "carbohydrates_g": random.randint(10, 90),
            "fat_g": random.randint(3, 40),
            "chef_tips": random.choice(["", "Do not rush the onions", "Use fresh spices", "Let dough rest for 20 minutes", "Check seasoning before serving", "Serve immediately", "Toast spices for deeper flavor"]),
            "common_mistakes": random.sample(["Overcooking protein", "Too much salt", "Not preheating oven", "Undercooking onions", "Not resting meat", "Using cold butter"], k=random.randint(1, 3)),
            "photo_url": f"https://cdn.cookingschool.example.sa/recipes/{secrets.token_hex(4)}.jpg",
            "video_url": f"https://cdn.cookingschool.example.sa/recipes/{secrets.token_hex(4)}.mp4" if random.choice([False, False, True]) else None,
            "popular": random.choice([False, False, True]),
            "created_date": (date.today() - timedelta(days=random.randint(0, 700))).isoformat(),
            "language": random.choice(["Arabic", "English", "Bilingual"]),
            "status": random.choice(["published", "published", "published", "draft", "archived"]),
        }

    @keyword("Generate Cooking School Membership")
    def generate_cooking_school_membership(self, school=None, student=None, tier=None, status=None):
        """Generates a cooking school membership with tier, price, benefits, usage, dates and status.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``school_id``, ``school_name``, ``city``, ``student_id``, ``student_name``, ``phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``classes_included``, ``classes_used``, ``discount_percent``, ``guest_passes``, ``priority_booking``, ``private_class_discount_percent``, ``free_apron``, ``free_recipe_book``, ``free_knife_sharpening``, ``birthday_class_discount``, ``kids_camp_discount_percent``, ``family_members_count``, ``loyalty_points``, ``total_saved``, ``payment_method``, ``payment_status``, ``status``, ``notes``, ``created_at``, ``Beginner``, ``Home Cook``, ``Seasoned Cook``, ``VIP``, ``Couple``, ``Family``, ``Student``.

        Example:
        | ${result}= | Generate Cooking School Membership |
        """
        school = school or self.generate_cooking_school()
        student = student or self.generate_cooking_student(city=school.get("city"))
        tier = tier or random.choice(["Beginner", "Home Cook", "Seasoned Cook", "VIP", "Couple", "Family", "Student"])
        price_map = {"Beginner": 399, "Home Cook": 699, "Seasoned Cook": 1099, "VIP": 1799, "Couple": 999, "Family": 1299, "Student": 299}
        price = round(float(price_map.get(tier, 699)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([30, 90, 180, 365]))
        return {
            "membership_id": f"ckms_{secrets.token_hex(5)}",
            "membership_number": f"CKM-{random.randint(100000, 999999)}",
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "city": school.get("city"),
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "phone": student.get("phone"),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Monthly", "Monthly", "Quarterly", "Annual"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "classes_included": {"Beginner": 1, "Home Cook": 2, "Seasoned Cook": 4, "VIP": 8, "Couple": 4, "Family": 6, "Student": 2}.get(tier, 2),
            "classes_used": random.randint(0, 4),
            "discount_percent": {"Beginner": 5, "Home Cook": 10, "Seasoned Cook": 15, "VIP": 20, "Couple": 15, "Family": 15, "Student": 10}.get(tier, 10),
            "guest_passes": random.randint(0, 3),
            "priority_booking": tier in ("Seasoned Cook", "VIP", "Family"),
            "private_class_discount_percent": random.choice([0, 10, 15, 20]),
            "free_apron": tier in ("Seasoned Cook", "VIP", "Family") or random.choice([False, True]),
            "free_recipe_book": random.choice([False, False, True]),
            "free_knife_sharpening": tier == "VIP" or random.choice([False, False, True]),
            "birthday_class_discount": random.choice([True, True, False]),
            "kids_camp_discount_percent": random.choice([0, 10, 15]),
            "family_members_count": random.randint(2, 4) if tier == "Family" else 2 if tier == "Couple" else 1,
            "loyalty_points": random.randint(0, 4000),
            "total_saved": round(random.uniform(0, 1500), 2),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Bank Transfer", "STC Pay"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Loves baking classes", "Couples night regular", "VIP member", "Student discount", "Family weekend classes", "Wants pastry track"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }

    @keyword("Generate Cooking School Invoice")
    def generate_cooking_school_invoice(self, school=None, student=None, booking=None, membership=None, discount_percent=None, status=None):
        """Generates a cooking school invoice with class, package or membership lines, discount, VAT and status.

        Arguments:
        - ``school`` (default ``None``): Optional school value; the default or a generated value is used when omitted.
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``school_id``, ``school_name``, ``city``, ``student_id``, ``student_name``, ``student_phone``, ``billing_email``, ``booking_id``, ``booking_reference``, ``membership_id``, ``invoice_date``, ``due_date``, ``service_date``, ``lines``, ``lines_count``, ``subtotal``, ``discount_percent``, ``discount``, ``promo_code``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``deposit_applied``, ``package_applied``, ``membership_discount``, ``gift_receipt``, ``tax_invoice``, ``vat_number``, ``prepared_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cooking School Invoice |
        """
        school = school or self.generate_cooking_school()
        student = student or self.generate_cooking_student(city=school.get("city"))
        booking = booking or self.generate_cooking_class_booking(school=school, student=student)
        lines = []
        if membership:
            lines.append({"description": f"{membership.get('tier')} membership - {membership.get('billing_cycle')}", "quantity": 1, "unit_price": float(membership.get("price", 0)), "line_total": round(float(membership.get("price", 0)), 2)})
        elif booking.get("package_applied"):
            lines.append({"description": f"Cooking class package - {booking.get('class_title')}", "quantity": 1, "unit_price": float(booking.get("subtotal", 0)), "line_total": round(float(booking.get("subtotal", 0)), 2)})
        else:
            lines.append({"description": f"{booking.get('class_title')} x {booking.get('seats_booked')} seat(s) - {booking.get('class_date')}", "quantity": int(booking.get("seats_booked", 1) or 1), "unit_price": float(booking.get("price_per_seat", 0)), "line_total": round(float(booking.get("subtotal", 0)), 2)})
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0, 15.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = round(total if random.choice([True, True, False]) else 0.0, 2)
        today = date.today()
        return {
            "invoice_id": f"ckinv_{secrets.token_hex(5)}",
            "invoice_number": f"CKI-{today.year}-{random.randint(100000, 999999)}",
            "school_id": school.get("school_id"),
            "school_name": school.get("name"),
            "city": school.get("city"),
            "student_id": student.get("student_id"),
            "student_name": student.get("name"),
            "student_phone": student.get("phone"),
            "billing_email": f"billing_{secrets.token_hex(3)}@example.sa",
            "booking_id": booking.get("booking_id"),
            "booking_reference": booking.get("booking_reference"),
            "membership_id": membership.get("membership_id") if isinstance(membership, dict) else (booking.get("membership_id") if random.choice([False, False, True]) else None),
            "invoice_date": today.isoformat(),
            "due_date": (today + timedelta(days=random.choice([0, 7, 15, 30]))).isoformat(),
            "service_date": booking.get("class_date"),
            "lines": lines,
            "lines_count": len(lines),
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "promo_code": booking.get("promo_code"),
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(max(0.0, total - paid), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay", "Gift Card", "Bank Transfer"]),
            "payment_status": "paid" if paid >= total else random.choice(["unpaid", "pending", "partial", "overdue"]),
            "deposit_applied": 0.0,
            "package_applied": bool(booking.get("package_applied", False)),
            "membership_discount": random.choice([False, False, True]),
            "gift_receipt": bool(booking.get("gift_booking", False)),
            "tax_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "prepared_by": self._person(),
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "paid", "overdue", "disputed", "void"]),
            "notes": random.choice(["", "Thank you for cooking with us", "Gift class booking", "Package balance applied", "Includes ingredients and apron", "Class rebooking discount included"]),
        }
