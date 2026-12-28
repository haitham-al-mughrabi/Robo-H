import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class GardenCenterDataGenerator:
    """
    Robot Framework library for garden-center/nursery test data: centers, plant
    products, customers, orders, care guides, workshops, greenhouse batches and
    deliveries.

    Examples:
    | ${center}= | Generate Garden Center | city=Riyadh |
    | ${plant}= | Generate Plant Product | category=Indoor Plants |
    | ${order}= | Generate Garden Center Order | center=${center} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PRODUCT_CATEGORIES = ["Indoor Plants", "Outdoor Plants", "Succulents", "Cacti", "Herbs", "Vegetable Seedlings", "Flowering Plants", "Trees", "Shrubs", "Palm Trees", "Orchids", "Bonsai", "Soil & Compost", "Fertilizers", "Pots & Planters", "Garden Tools", "Seeds", "Irrigation Supplies"]
    PLANT_TYPES = ["Foliage Plant", "Flowering Plant", "Succulent", "Cactus", "Herb", "Tree", "Climber", "Shrub", "Grass", "Palm", "Bedding Plant", "Bonsai", "Orchid", "Fern"]
    SUNLIGHT = ["Full Sun", "Partial Shade", "Full Shade", "Bright Indirect Light", "Direct Sun", "Low Light"]
    WATER_NEEDS = ["Low", "Low", "Moderate", "Moderate", "High", "Very High"]
    CARE_LEVELS = ["Easy", "Easy", "Easy", "Moderate", "Advanced", "Expert"]
    ORDER_STATUSES = ["placed", "confirmed", "preparing", "ready_for_pickup", "out_for_delivery", "delivered", "delivered", "completed", "cancelled", "refunded"]
    DELIVERY_TYPES = ["Home Delivery", "Nursery Pickup", "Bulk Delivery", "Landscaping Delivery", "Courier Delivery", "Customer Pickup"]
    WORKSHOP_TYPES = ["Plant Care 101", "Succulent Arrangement", "Herb Gardening", "Kids Gardening", "Indoor Plants for Beginners", "Watering & Fertilizing", "Repotting Workshop", "Balcony Garden Design"]
    SEASONS = ["Spring", "Summer", "Autumn", "Winter", "All Year"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CENTER_NAMES = ["Al Noor Garden Center", "Riyadh Plant Nursery", "Green Oasis Garden Center", "Desert Garden", "Flora KSA", "Garden House", "The Plant Shop", "Bloom & Grow"]
    PLANT_NAMES = ["Monstera Deliciosa", "Snake Plant", "Peace Lily", "Fiddle Leaf Fig", "Aloe Vera", "Golden Pothos", "ZZ Plant", "Areca Palm", "Basil", "Mint", "Lavender", "Rosemary", "Rose Bush", "Jasmine", "Bougainvillea", "Date Palm", "Olive Tree", "Ficus", "Succulent Mix", "Bird of Paradise", "Orchid White", "Hibiscus"]
    POT_SIZES = ["4 inch", "6 inch", "8 inch", "10 inch", "12 inch", "14 inch", "16 inch", "20 inch", "25 cm", "30 cm", "40 cm", "50 cm", "100L", "200L"]
    PAYMENT_METHODS = ["Mada", "Apple Pay", "Credit Card", "Cash", "Bank Transfer", "Gift Card"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(GardenCenterDataGenerator.FIRST_NAMES)} {random.choice(GardenCenterDataGenerator.LAST_NAMES)}"

    @keyword("Get Garden Center Plant Categories")
    def get_garden_center_plant_categories(self):
        """Returns supported garden-center product categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Garden Center Plant Categories |
        """
        return list(self.PRODUCT_CATEGORIES)

    @keyword("Get Garden Center Plant Types")
    def get_garden_center_plant_types(self):
        """Returns supported plant types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Garden Center Plant Types |
        """
        return list(self.PLANT_TYPES)

    @keyword("Generate Garden Center")
    def generate_garden_center(self, name=None, city=None, status=None):
        """Generates a garden center with retail area, greenhouse, categories, services, staff and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``center_id``, ``center_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``opened_year``, ``retail_area_sqm``, ``nursery_area_sqm``, ``greenhouses_count``, ``shade_house``, ``irrigation_system``, ``categories``, ``plant_types``, ``sku_count``, ``living_plants_count``, ``indoor_section``, ``outdoor_section``, ``succulent_section``, ``herb_section``, ``seeds_section``, ``tools_section``, ``pottery_section``, ``landscaping_service``, ``plant_care_service``, ``workshops``, ``delivery``, ``delivery_radius_km``, ``online_store``, ``garden_cafe``, ``loyalty_program``, ``nursery_license``, ``staff_count``, ``horticulturist_on_staff``, ``opening_hours``, ``average_price``, ``currency``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Garden Center |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CENTER_NAMES)} {city}"
        return {
            "center_id": f"gctr_{secrets.token_hex(4)}",
            "center_code": f"GC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"hello_{secrets.token_hex(3)}@gardencenter.example.sa",
            "opened_year": random.randint(2008, 2023),
            "retail_area_sqm": round(random.uniform(50, 1200), 1),
            "nursery_area_sqm": round(random.uniform(150, 8000), 1) if random.choice([True, True, False]) else 0,
            "greenhouses_count": random.randint(0, 12),
            "shade_house": random.choice([True, True, False]),
            "irrigation_system": random.choice(["Drip irrigation", "Sprinklers", "Mist system", "Manual watering", "Drip + mist"]),
            "categories": random.sample(self.PRODUCT_CATEGORIES, k=random.randint(5, 12)),
            "plant_types": random.sample(self.PLANT_TYPES, k=random.randint(4, 9)),
            "sku_count": random.randint(100, 2500),
            "living_plants_count": random.randint(200, 10000),
            "indoor_section": random.choice([True, True, False]),
            "outdoor_section": random.choice([True, True, True, False]),
            "succulent_section": random.choice([True, True, False]),
            "herb_section": random.choice([True, True, False]),
            "seeds_section": random.choice([True, True, False]),
            "tools_section": random.choice([True, True, False]),
            "pottery_section": random.choice([True, True, False]),
            "landscaping_service": random.choice([True, True, False]),
            "plant_care_service": random.choice([True, False]),
            "workshops": random.choice([True, True, False]),
            "delivery": random.choice([True, True, False]),
            "delivery_radius_km": random.randint(5, 80),
            "online_store": random.choice([True, True, False]),
            "garden_cafe": random.choice([False, False, True]),
            "loyalty_program": random.choice([True, True, False]),
            "nursery_license": f"GC-{random.randint(10000, 99999)}",
            "staff_count": random.randint(4, 30),
            "horticulturist_on_staff": random.choice([True, False]),
            "opening_hours": random.choice(["08:00-22:00", "09:00-22:00", "08:00-23:00", "09:00-21:00", "07:00-20:00"]),
            "average_price": round(random.uniform(15, 180), 2),
            "currency": "SAR",
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(20, 2500),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Known for rare plants", "Great herb selection", "Landscaping design available", "Workshops on weekends", "Large cactus collection"]),
        }

    @keyword("Generate Plant Product")
    def generate_plant_product(self, center=None, category=None, pot_size=None, price=None, status=None):
        """Generates a plant or garden product with care requirements, size, stock, pricing and status.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``category`` (default ``None``): Category value override.
        - ``pot_size`` (default ``None``): Optional pot size value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``name``, ``category``, ``plant_type``, ``botanical_name``, ``description``, ``pot_size``, ``height_cm``, ``spread_cm``, ``age_months``, ``coming_size_label``, ``sunlight``, ``water_needs``, ``watering_frequency_summer_days``, ``watering_frequency_winter_days``, ``humidity_preference``, ``temperature_min_c``, ``temperature_max_c``, ``care_level``, ``pet_safe``, ``air_purifying``, ``fragrant``, ``edible``, ``fruiting``, ``flowering_season``, ``soil_type``, ``fertilizer_frequency``, ``toxicity``, ``propagation``, ``origin``, ``center_id``, ``center_name``, ``price``, ``cost``, ``margin_percent``, ``currency``, ``vat_percent``, ``stock_quantity``, ``in_stock``, ``stock_location``, ``pot_color``, ``barcode``, ``image_url``, ``is_new_arrival``, ``is_bestseller``, ``seasonal``, ``rating``, ``reviews_count``, ``orders_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Plant Product |
        """
        center = center or self.generate_garden_center()
        category = category or random.choice(self.PRODUCT_CATEGORIES)
        if category not in self.PRODUCT_CATEGORIES:
            category = "Indoor Plants"
        plant_type = random.choice(self.PLANT_TYPES) if category not in ("Soil & Compost", "Fertilizers", "Pots & Planters", "Garden Tools", "Seeds", "Irrigation Supplies") else "Garden Supply"
        pot_size = pot_size or random.choice(self.POT_SIZES)
        cost = round(random.uniform(5, 420), 2)
        selling = round(float(price), 2) if price is not None else round(cost * random.uniform(1.8, 3.0), 2)
        return {
            "product_id": f"gprd_{secrets.token_hex(4)}",
            "sku": f"GAR-{random.randint(10000, 99999)}",
            "name": random.choice(self.PLANT_NAMES) if plant_type != "Garden Supply" else random.choice(["Organic Potting Soil 50L", "Liquid Fertilizer 1L", "Ceramic Pot 30cm", "Garden Hand Trowel", "Pruning Shears", "Drip Irrigation Kit", "Tomato Seeds Pack", "Slow Release Fertilizer 5kg", "Terracotta Pot 25cm"]),
            "category": category,
            "plant_type": plant_type,
            "botanical_name": random.choice(["Monstera deliciosa", "Sansevieria trifasciata", "Ficus elastica", "Calathea orbifolia", "Aloe barbadensis", "Epipremnum aureum", "Zamioculcas zamiifolia", "Dypsis lutescens", "Ocimum basilicum", "Rosa damascena", "Phoenix dactylifera", "Olea europaea"]),
            "description": random.choice(["Low-maintenance plant", "Pet-friendly plant", "Air-purifying indoor plant", "Fragrant herb", "Drought-tolerant", "Great for beginners", "Flowering accent plant", "Perfect for balconies"]),
            "pot_size": pot_size,
            "height_cm": random.randint(15, 300),
            "spread_cm": random.randint(15, 180),
            "age_months": random.randint(3, 96),
            "coming_size_label": random.choice(["Starter", "Small", "Medium", "Large", "Extra Large", "Specimen"]),
            "sunlight": random.choice(self.SUNLIGHT),
            "water_needs": random.choice(self.WATER_NEEDS),
            "watering_frequency_summer_days": random.randint(1, 14),
            "watering_frequency_winter_days": random.randint(3, 30),
            "humidity_preference": random.choice(["high", "moderate", "low", "any"]),
            "temperature_min_c": random.randint(-5, 18),
            "temperature_max_c": random.randint(25, 48),
            "care_level": random.choice(self.CARE_LEVELS),
            "pet_safe": random.choice([True, False]),
            "air_purifying": random.choice([True, False]),
            "fragrant": random.choice([True, False]),
            "edible": plant_type == "Herb" or random.choice([False, False]),
            "fruiting": random.choice([False, False, True]) if plant_type == "Tree" else False,
            "flowering_season": random.choice(self.SEASONS) if "Flowering" in plant_type else None,
            "soil_type": random.choice(["Well-draining potting mix", "Cactus mix", "Rich compost", "Loamy soil", "Sandy soil", "Seed starting mix"]),
            "fertilizer_frequency": random.choice(["Monthly", "Every 2 weeks", "Quarterly", "Every 3 months", "Once per season"]),
            "toxicity": random.choice(["Non-toxic", "Toxic to pets", "Mildly toxic", "Irritating sap"]),
            "propagation": random.choice(["Stem cutting", "Leaf cutting", "Division", "Seed", "Offsets", "Grafting"]),
            "origin": random.choice(["Local Nursery", "Netherlands", "Thailand", "Kenya", "Imported", "Saudi Grown", "UAE"]),
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "price": selling,
            "cost": cost,
            "margin_percent": round((selling - cost) * 100.0 / max(0.01, selling), 1),
            "currency": "SAR",
            "vat_percent": 15,
            "stock_quantity": random.randint(0, 600),
            "in_stock": random.choice([True, True, True, False]),
            "stock_location": random.choice(["Indoor Aisle", "Outdoor Yard", "Greenhouse 1", "Shade House", "Herb Section", "Pottery Corner"]),
            "pot_color": random.choice(["White", "Terracotta", "Grey", "Black", "Sage Green"]) if "Plant" in category else None,
            "barcode": f"GAR{random.randint(100000000000, 999999999999)}",
            "image_url": f"https://cdn.gardencenter.example.sa/plants/{secrets.token_hex(3)}.jpg",
            "is_new_arrival": random.choice([False, False, True]),
            "is_bestseller": random.choice([False, False, True]),
            "seasonal": random.choice([False, False, False, True]),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(0, 800),
            "orders_count": random.randint(0, 4000),
            "status": status or random.choice(["active", "active", "active", "active", "seasonal", "low_stock", "out_of_stock", "discontinued"]),
            "notes": random.choice(["", "Water sparingly", "Bright indirect light only", "Great gift plant", "New shipment", "Low stock - reorder"]),
        }

    @keyword("Generate Garden Center Customer")
    def generate_garden_center_customer(self, name=None, city=None, customer_type=None, status=None):
        """Generates a garden-center customer with contact, garden type, preferences, loyalty and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_number``, ``name``, ``customer_type``, ``company_name``, ``gender``, ``phone``, ``email``, ``city``, ``district``, ``address``, ``garden_type``, ``has_garden_space_sqm``, ``sun_exposure``, ``gardening_experience``, ``preferred_plant_types``, ``preferred_categories``, ``has_pets``, ``has_children``, ``prefers_pet_safe``, ``prefers_low_water``, ``prefers_native_plants``, ``irrigation_installed``, ``compost_interest``, ``preferred_contact``, ``payment_method``, ``loyalty_member``, ``loyalty_points``, ``orders_count``, ``lifetime_spend``, ``last_order_date``, ``referral_source``, ``plant_care_reminders``, ``commercial_account``, ``notes``, ``created_at``, ``status``.

        Example:
        | ${result}= | Generate Garden Center Customer |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        customer_type = customer_type or random.choice(["Home Gardener", "Home Gardener", "Balcony Gardener", "Villa Owner", "Landscaper", "Office", "Restaurant", "School", "Hotel", "Landscaping Contractor"])
        return {
            "customer_id": f"gcus_{secrets.token_hex(4)}",
            "customer_number": f"GC-{random.randint(100000, 999999)}",
            "name": name,
            "customer_type": customer_type,
            "company_name": random.choice(["Al Noor Landscaping", "Green Design Co.", "City Hotel", "Local Restaurant", "Private School", "Villa Owner"]) if customer_type not in ("Home Gardener", "Balcony Gardener", "Villa Owner") else None,
            "gender": random.choice(["male", "female"]),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"customer_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "garden_type": random.choice(["Balcony", "Indoor only", "Small garden", "Villa garden", "Roof garden", "Farm", "Commercial landscaping", "Office space"]),
            "has_garden_space_sqm": round(random.uniform(2, 5000), 1),
            "sun_exposure": random.choice(self.SUNLIGHT),
            "gardening_experience": random.choice(["beginner", "beginner", "intermediate", "advanced", "professional"]),
            "preferred_plant_types": random.sample(self.PLANT_TYPES, k=random.randint(1, 4)),
            "preferred_categories": random.sample(self.PRODUCT_CATEGORIES, k=random.randint(2, 5)),
            "has_pets": random.choice([False, False, True]),
            "has_children": random.choice([False, True]),
            "prefers_pet_safe": random.choice([False, True]),
            "prefers_low_water": random.choice([False, True]),
            "prefers_native_plants": random.choice([False, True]),
            "irrigation_installed": random.choice([False, False, True]),
            "compost_interest": random.choice([False, True]),
            "preferred_contact": random.choice(["WhatsApp", "Phone", "Email", "SMS"]),
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "loyalty_member": random.choice([True, True, False]),
            "loyalty_points": random.randint(0, 4000),
            "orders_count": random.randint(0, 60),
            "lifetime_spend": round(random.uniform(0, 80000), 2),
            "last_order_date": (date.today() - timedelta(days=random.randint(0, 150))).isoformat(),
            "referral_source": random.choice(["Walk-in", "Google", "Instagram", "Friend", "Landscaper referral", "Workshop"]),
            "plant_care_reminders": random.choice([True, True, False]),
            "commercial_account": customer_type in ("Landscaper", "Hotel", "School", "Office", "Landscaping Contractor"),
            "notes": random.choice(["", "Loves succulents", "Needs low-water plants", "Requests delivery", "Has cats", "Large villa project"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 800))),
            "status": status or random.choice(["active", "active", "active", "new", "vip", "inactive"]),
        }

    @keyword("Generate Garden Center Order")
    def generate_garden_center_order(self, center=None, customer=None, items_count=None, days_from_now=None, status=None):
        """Generates a garden-center order with plants/items, delivery, VAT, payment and status.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``center_id``, ``center_name``, ``city``, ``customer_id``, ``customer_name``, ``customer_phone``, ``order_type``, ``items``, ``items_count``, ``line_count``, ``subtotal``, ``discount``, ``promo_code``, ``delivery_fee``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``fulfillment_type``, ``delivery_address``, ``delivery_date``, ``delivery_time_slot``, ``order_date``, ``plant_care_card_included``, ``gift_wrap``, ``gift_message``, ``potting_service``, ``repotting_service``, ``landscaping_included``, ``special_instructions``, ``loyalty_points_earned``, ``rating``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Garden Center Order |
        """
        center = center or self.generate_garden_center()
        customer = customer or self.generate_garden_center_customer(city=center.get("city"))
        count = int(items_count) if items_count is not None else random.randint(1, 10)
        items = []
        for _ in range(count):
            prod = self.generate_plant_product(center=center)
            qty = random.randint(1, 5)
            items.append({"product_id": prod["product_id"], "product_name": prod["name"], "category": prod["category"], "sku": prod["sku"], "quantity": qty, "unit_price": float(prod["price"]), "line_total": round(qty * float(prod["price"]), 2)})
        subtotal = round(sum(i["line_total"] for i in items), 2)
        delivery_fee = round(random.uniform(0, 250), 2) if random.choice([True, True, False]) else 0.0
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + delivery_fee + vat, 2)
        order_day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-7, 0, 0, 1, 2, 3, 5, 7]))
        return {
            "order_id": f"gord_{secrets.token_hex(5)}",
            "order_number": f"GCO-{order_day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "city": center.get("city"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "order_type": random.choice(["In-store", "Online", "Phone", "WhatsApp", "Landscaping Project", "Corporate Order"]),
            "items": items,
            "items_count": sum(i["quantity"] for i in items),
            "line_count": len(items),
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "GREEN10", "SPRING15", "WORKSHOP20"]),
            "delivery_fee": delivery_fee,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "fulfillment_type": random.choice(self.DELIVERY_TYPES),
            "delivery_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {random.choice(self.DISTRICTS)}, {center.get('city')}" if random.choice([True, False]) else None,
            "delivery_date": (order_day + timedelta(days=random.choice([0, 0, 1, 1, 2, 3]))).isoformat(),
            "delivery_time_slot": random.choice(["09:00-12:00", "12:00-15:00", "15:00-18:00", "18:00-21:00", "ASAP"]),
            "order_date": order_day.isoformat(),
            "plant_care_card_included": random.choice([True, True, True, False]),
            "gift_wrap": random.choice([False, False, True]),
            "gift_message": random.choice([None, None, "Happy Birthday!", "Thank you!", "Get well soon"]),
            "potting_service": random.choice([False, False, True]),
            "repotting_service": random.choice([False, False, True]),
            "landscaping_included": random.choice([False, False, True]),
            "special_instructions": random.choice(["", "Call before delivery", "Leave with guard", "Fragile plants", "Keep upright", "Deliver to roof garden"]),
            "loyalty_points_earned": int(total / 10),
            "rating": random.randint(3, 5) if random.choice([True, False]) else None,
            "status": status or random.choice(self.ORDER_STATUSES),
            "notes": random.choice(["", "Gift order", "Large plant delivery", "Corporate order", "Customer will collect", "Needs careful transport"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(0, 72))),
        }

    @keyword("Generate Plant Care Guide")
    def generate_plant_care_guide(self, plant_product=None, status=None):
        """Generates a plant care guide with light, water, soil, fertilizer, pruning and troubleshooting.

        Arguments:
        - ``plant_product`` (default ``None``): Optional plant product value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``guide_id``, ``guide_code``, ``plant_name``, ``product_id``, ``sku``, ``plant_type``, ``category``, ``care_level``, ``light_requirement``, ``light_hours_day``, ``watering_summer``, ``watering_winter``, ``watering_method``, ``watering_tips``, ``humidity_tips``, ``soil_mix``, ``fertilizer``, ``fertilizer_frequency``, ``repotting_interval_months``, ``pruning_tips``, ``rotation_tip``, ``common_problems``, ``toxicity``, ``pet_safe``, ``air_purifying``, ``difficulty_reason``, ``seasonal_tips``, ``propagation_method``, ``watering_calendar_template``, ``printable``, ``digital_copy_url``, ``written_by``, ``approved_by``, ``language``, ``status``, ``notes``, ``spring``, ``summer``, ``autumn``, ``winter``, ``problem``, ``cause``, ``solution``.

        Example:
        | ${result}= | Generate Plant Care Guide |
        """
        plant_product = plant_product or self.generate_plant_product()
        care = plant_product.get("care_level", "Easy")
        return {
            "guide_id": f"gpcg_{secrets.token_hex(4)}",
            "guide_code": f"CARE-{random.randint(10000, 99999)}",
            "plant_name": plant_product.get("name"),
            "product_id": plant_product.get("product_id"),
            "sku": plant_product.get("sku"),
            "plant_type": plant_product.get("plant_type"),
            "category": plant_product.get("category"),
            "care_level": care,
            "light_requirement": plant_product.get("sunlight", random.choice(self.SUNLIGHT)),
            "light_hours_day": random.randint(2, 10),
            "watering_summer": f"Every {plant_product.get('watering_frequency_summer_days', random.randint(2, 7))} days",
            "watering_winter": f"Every {plant_product.get('watering_frequency_winter_days', random.randint(7, 21))} days",
            "watering_method": random.choice(["Water thoroughly until drainage", "Bottom watering", "Mist and water", "Soak and dry method", "Keep soil lightly moist"]),
            "watering_tips": random.choice(["Let top 2 inches dry", "Avoid waterlogged soil", "Use room-temperature water", "Reduce watering in winter", "Never let roots sit in water"]),
            "humidity_tips": random.choice(["Mist leaves twice a week", "Use pebble tray", "Group plants together", "Humidifier recommended", "Normal room humidity is fine"]),
            "soil_mix": random.choice(["Well-draining potting mix", "Cactus and succulent mix", "Peat + perlite", "Loamy garden soil", "Orchid bark mix", "Rich organic compost"]),
            "fertilizer": random.choice(["Balanced liquid fertilizer monthly", "Slow-release pellets every 3 months", "Cactus fertilizer every 6 weeks", "Organic compost monthly", "No fertilizer in winter"]),
            "fertilizer_frequency": random.choice(["Monthly", "Every 2 weeks", "Every 3 months", "Every 6 weeks", "Seasonal"]),
            "repotting_interval_months": random.choice([12, 18, 24, 36]),
            "pruning_tips": random.choice(["Remove yellow leaves", "Trim dead flowers", "Pinch stems for bushier growth", "Prune in early spring", "Remove old leaves at base"]),
            "rotation_tip": random.choice(["Rotate weekly for even growth", "Rotate every 2 weeks", "No rotation needed"]),
            "common_problems": [
                {"problem": "Yellow leaves", "cause": random.choice(["Overwatering", "Too much direct sun", "Nutrient deficiency"]), "solution": random.choice(["Reduce watering", "Move to shade", "Feed monthly"])},
                {"problem": "Brown leaf tips", "cause": random.choice(["Low humidity", "Underwatering", "Salt buildup"]), "solution": random.choice(["Increase humidity", "Water regularly", "Flush soil"])},
            ],
            "toxicity": plant_product.get("toxicity", random.choice(["Non-toxic", "Toxic to pets"])),
            "pet_safe": plant_product.get("pet_safe", random.choice([True, False])),
            "air_purifying": plant_product.get("air_purifying", random.choice([True, False])),
            "difficulty_reason": random.choice(["Great for beginners", "Needs bright light", "Requires careful watering", "Needs high humidity", "Fast grower", "Slow grower"]),
            "seasonal_tips": {
                "spring": "Increase watering as growth resumes.",
                "summer": "Protect from harsh afternoon sun.",
                "autumn": "Reduce fertilizer and check for pests.",
                "winter": "Reduce watering and keep away from cold draughts.",
            },
            "propagation_method": plant_product.get("propagation", "Stem cutting"),
            "watering_calendar_template": True,
            "printable": random.choice([True, True, False]),
            "digital_copy_url": f"https://gardencenter.example.sa/care/{secrets.token_hex(3)}.pdf",
            "written_by": self._person(),
            "approved_by": self._person(),
            "language": random.choice(["English", "Arabic", "Bilingual"]),
            "status": status or random.choice(["draft", "draft", "published", "published", "updated", "archived"]),
            "notes": random.choice(["", "Customer favorite", "Added to product page", "Updated for winter", "Includes troubleshooting section"]),
        }

    @keyword("Generate Garden Workshop")
    def generate_garden_workshop(self, center=None, days_from_now=None, status=None):
        """Generates a gardening workshop with schedule, instructor, capacity, materials, price and status.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``workshop_id``, ``workshop_code``, ``title``, ``center_id``, ``center_name``, ``city``, ``instructor_name``, ``instructor_title``, ``workshop_date``, ``start_time``, ``duration_minutes``, ``capacity``, ``booked_count``, ``available_spots``, ``waitlist_count``, ``price_per_person``, ``currency``, ``deposit_required``, ``includes_materials``, ``includes_plants``, ``includes_pots``, ``includes_soil``, ``includes_tools``, ``theme``, ``age_min``, ``family_friendly``, ``language``, ``level``, ``room``, ``notes_included_handout``, ``bookings``, ``photos_count``, ``rating``, ``status``, ``notes``, ``name``, ``phone``, ``seats``, ``paid``.

        Example:
        | ${result}= | Generate Garden Workshop |
        """
        center = center or self.generate_garden_center()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14]))
        capacity = random.randint(6, 30)
        booked = random.randint(0, capacity)
        price = round(random.uniform(60, 350), 2)
        return {
            "workshop_id": f"gwks_{secrets.token_hex(4)}",
            "workshop_code": f"WS-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "title": random.choice(self.WORKSHOP_TYPES),
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "city": center.get("city"),
            "instructor_name": self._person(),
            "instructor_title": random.choice(["Horticulturist", "Plant Care Specialist", "Landscaper", "Garden Educator", "Urban Farmer"]),
            "workshop_date": day.isoformat(),
            "start_time": random.choice(["09:00", "10:00", "11:00", "16:00", "17:00", "18:00"]),
            "duration_minutes": random.choice([60, 90, 120, 150, 180]),
            "capacity": capacity,
            "booked_count": booked,
            "available_spots": capacity - booked,
            "waitlist_count": random.randint(0, 5),
            "price_per_person": price,
            "currency": "SAR",
            "deposit_required": random.choice([0.0, round(price * 0.25, 2), round(price * 0.5, 2)]),
            "includes_materials": random.choice([True, True, True, False]),
            "includes_plants": random.choice([True, True, False]),
            "includes_pots": random.choice([True, False]),
            "includes_soil": random.choice([True, True, False]),
            "includes_tools": random.choice([True, False]),
            "theme": random.choice(["Indoor jungle", "Desert gardening", "Balcony garden", "Herb garden", "Kids nature", "Succulent bowl", "Seasonal planting"]),
            "age_min": random.choice([4, 6, 8, 12, 16, 18]),
            "family_friendly": random.choice([True, True, False]),
            "language": random.choice(["English", "Arabic", "Bilingual"]),
            "level": random.choice(["Beginner", "Beginner", "All levels", "Intermediate"]),
            "room": random.choice(["Workshop Room", "Greenhouse", "Outdoor Area", "Garden Cafe", "Kids Corner"]),
            "notes_included_handout": random.choice([True, True, False]),
            "bookings": [{"name": self._person(), "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}", "seats": random.randint(1, 3), "paid": random.choice([True, True, False])} for _ in range(min(3, max(0, booked)))],
            "photos_count": random.randint(0, 15),
            "rating": round(random.uniform(4.0, 5.0), 1) if day < date.today() else None,
            "status": status or ("completed" if day < date.today() else random.choice(["draft", "scheduled", "scheduled", "confirmed", "open", "full", "completed", "cancelled"])),
            "notes": random.choice(["", "Bring gloves", "Includes plant to take home", "Kids must be accompanied", "Popular weekend workshop", "Handouts provided"]),
        }

    @keyword("Generate Greenhouse Batch")
    def generate_greenhouse_batch(self, center=None, plant_product=None, status=None):
        """Generates a greenhouse propagation batch with seeds/cuttings, quantities, germination, growth and status.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``plant_product`` (default ``None``): Optional plant product value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``batch_id``, ``batch_number``, ``plant_name``, ``plant_type``, ``category``, ``center_id``, ``center_name``, ``city``, ``propagation_method``, ``seeds_or_cuttings``, ``seeds_germinated``, ``germination_rate_percent``, ``ready_plants``, ``mortality_count``, ``mortality_reason``, ``start_date``, ``transplant_date``, ``expected_ready_date``, ``actual_ready_date``, ``greenhouse_number``, ``tray_count``, ``cells_per_tray``, ``medium``, ``container_type``, ``temperature_c``, ``humidity_percent``, ``light_hours``, ``fertilizer_program``, ``pests_found``, ``disease_found``, ``growth_stage``, ``growth_quality``, ``cost_per_seed``, ``total_cost``, ``currency``, ``propagated_by``, ``supervisor``, ``photos_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Greenhouse Batch |
        """
        center = center or self.generate_garden_center()
        plant_product = plant_product or self.generate_plant_product(center=center)
        started = date.today() - timedelta(days=random.randint(5, 150))
        seeds = random.randint(50, 5000)
        germinated = int(seeds * random.uniform(0.55, 0.95))
        ready_qty = int(germinated * random.uniform(0.6, 0.95))
        return {
            "batch_id": f"ghb_{secrets.token_hex(5)}",
            "batch_number": f"GHB-{started.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "plant_name": plant_product.get("name"),
            "plant_type": plant_product.get("plant_type"),
            "category": plant_product.get("category"),
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "city": center.get("city"),
            "propagation_method": random.choice(["Seed", "Stem Cutting", "Leaf Cutting", "Division", "Tissue Culture", "Grafting", "Offsets"]),
            "seeds_or_cuttings": seeds,
            "seeds_germinated": germinated,
            "germination_rate_percent": round(germinated * 100.0 / max(1, seeds), 1),
            "ready_plants": ready_qty,
            "mortality_count": seeds - ready_qty,
            "mortality_reason": random.choice(["None", "None", "Root rot", "Damping off", "Underwatering", "Pest damage", "Transplant shock"]),
            "start_date": started.isoformat(),
            "transplant_date": (started + timedelta(days=random.randint(20, 70))).isoformat(),
            "expected_ready_date": (started + timedelta(days=random.randint(30, 120))).isoformat(),
            "actual_ready_date": (started + timedelta(days=random.randint(30, 120))).isoformat() if status in ("ready", "completed") else None,
            "greenhouse_number": random.choice(["Greenhouse 1", "Greenhouse 2", "Greenhouse 3", "Shade House 1", "Nursery Tunnel 1"]),
            "tray_count": random.randint(1, 60),
            "cells_per_tray": random.choice([50, 72, 98, 128, 200]),
            "medium": random.choice(["Peat mix", "Coco coir", "Perlite + peat", "Seed starting mix", "Rockwool", "Soil mix"]),
            "container_type": random.choice(["Plug tray", "Small pot", "Grow bag", "Seed tray", "Nursery bag"]),
            "temperature_c": round(random.uniform(18, 32), 1),
            "humidity_percent": random.randint(45, 90),
            "light_hours": random.randint(8, 16),
            "fertilizer_program": random.choice(["Mild liquid feed weekly", "Slow release starter", "No fertilizer until transplant", "Organic compost tea", "Hydroponic nutrients"]),
            "pests_found": random.sample(["None", "None", "None", "Aphids", "Whiteflies", "Thrips", "Mealybugs", "Fungus gnats"], k=random.randint(1, 2)),
            "disease_found": random.choice([None, None, None, "Powdery mildew", "Root rot", "Leaf spot", "Damping off"]),
            "growth_stage": random.choice(["Germination", "Seedling", "Vegetative", "Transplanted", "Hardened", "Ready for Sale"]),
            "growth_quality": random.choice(["excellent", "excellent", "good", "good", "fair", "poor"]),
            "cost_per_seed": round(random.uniform(0.2, 4.0), 2),
            "total_cost": round(seeds * random.uniform(0.2, 4.0), 2),
            "currency": "SAR",
            "propagated_by": self._person(),
            "supervisor": self._person(),
            "photos_count": random.randint(0, 10),
            "status": status or random.choice(["planned", "sown", "germinating", "growing", "transplanted", "hardening", "ready", "completed", "completed", "failed", "cancelled"]),
            "notes": random.choice(["", "Good germination rate", "Monitor humidity", "Needs transplanting", "Aphid treatment applied", "Ready for sale floor"]),
        }

    @keyword("Generate Garden Delivery")
    def generate_garden_delivery(self, order=None, days_from_now=None, status=None):
        """Generates a plant delivery with route, driver, load, handling notes, fees, proof and status.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``delivery_id``, ``delivery_number``, ``order_id``, ``order_number``, ``center_name``, ``customer_name``, ``customer_phone``, ``delivery_address``, ``city``, ``delivery_date``, ``window_start``, ``window_end``, ``route``, ``driver_name``, ``driver_phone``, ``helper_name``, ``vehicle``, ``helpers_count``, ``plants_count``, ``tall_plants_count``, ``total_weight_kg``, ``items_loaded``, ``loaded_at``, ``loaded_by``, ``plants_secured``, ``fragile_items``, ``handling_notes``, ``survived_transit``, ``delivered``, ``delivered_at``, ``received_by``, ``customer_signature``, ``photos_taken``, ``replacement_needed``, ``issue``, ``delivery_fee``, ``extra_labor_fee``, ``currency``, ``distance_km``, ``fuel_cost``, ``staff_hours``, ``return_to_nursery_time``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Garden Delivery |
        """
        order = order or self.generate_garden_center_order()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5]))
        hour = random.choice([9, 10, 11, 12, 13, 14, 15, 16, 17, 18])
        plant_items = order.get("items", [])
        return {
            "delivery_id": f"gdel_{secrets.token_hex(5)}",
            "delivery_number": f"DEL-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "center_name": order.get("center_name"),
            "customer_name": order.get("customer_name"),
            "customer_phone": order.get("customer_phone"),
            "delivery_address": order.get("delivery_address") or f"{random.choice(['King Fahd Road', 'Olaya Street'])}, {random.choice(self.CITIES)}",
            "city": random.choice(self.CITIES),
            "delivery_date": day.isoformat(),
            "window_start": f"{hour:02d}:00",
            "window_end": f"{(hour + random.choice([1, 2, 3])) % 24:02d}:00",
            "route": random.choice(["Route A", "Route B", "Route C", "North Route", "South Route", "Bulk Route"]),
            "driver_name": self._person(),
            "driver_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "helper_name": self._person() if random.choice([True, False]) else None,
            "vehicle": random.choice(["Van 1", "Pickup 1", "Truck 1", "Truck 2", "Small Van", "Flatbed"]),
            "helpers_count": random.randint(0, 3),
            "plants_count": sum(int(i.get("quantity", 1)) for i in plant_items),
            "tall_plants_count": random.randint(0, 10),
            "total_weight_kg": round(random.uniform(10, 800), 1),
            "items_loaded": random.choice([True, True, False]),
            "loaded_at": self._iso(self._now() - timedelta(hours=random.randint(1, 6))) if random.choice([False, True]) else None,
            "loaded_by": self._person(),
            "plants_secured": random.choice([True, True, True, False]),
            "fragile_items": random.choice([True, True, False]),
            "handling_notes": random.choice(["", "Keep upright", "Cover plants", "Avoid direct sun", "Fragile pots", "Two-person lift needed"]),
            "survived_transit": random.choice([True, True, True, False]),
            "delivered": random.choice([True, True, False]) if day <= date.today() else False,
            "delivered_at": self._iso(self._now() - timedelta(hours=random.randint(1, 4))) if day <= date.today() and random.choice([True, False]) else None,
            "received_by": self._person(),
            "customer_signature": random.choice([True, True, False]) if random.choice([False, True]) else False,
            "photos_taken": random.choice([True, True, False]),
            "replacement_needed": random.choice([False, False, False, True]),
            "issue": random.choice([None, None, None, "Pot cracked in transit", "Leaves damaged", "Wrong plant size", "Customer not home", "Address not found"]),
            "delivery_fee": round(random.uniform(0, 250), 2),
            "extra_labor_fee": round(random.uniform(0, 300), 2) if random.choice([False, False, True]) else 0.0,
            "currency": "SAR",
            "distance_km": round(random.uniform(2, 60), 1),
            "fuel_cost": round(random.uniform(10, 120), 2),
            "staff_hours": round(random.uniform(0.5, 6.0), 1),
            "return_to_nursery_time": self._iso(self._now() - timedelta(minutes=random.randint(10, 120))) if random.choice([False, True]) else None,
            "status": status or ("delivered" if day < date.today() else random.choice(["scheduled", "scheduled", "confirmed", "loading", "in_transit", "delivered", "delivered", "completed", "failed", "cancelled"])),
            "notes": random.choice(["", "Call customer before arrival", "Use service entrance", "Deliver to roof", "Avoid midday rush", "Cared for plants in shade"]),
        }
