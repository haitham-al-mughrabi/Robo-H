import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class IceCreamShopDataGenerator:
    """
    Robot Framework library for ice-cream shop test data: shops, branches,
    flavors, menu items, customers, orders, catering orders, suppliers,
    memberships and invoices.

    Generators are dynamic, derive serving prices, margins and order totals from
    flavor and container records and accept optional explicit arguments plus an
    ``overrides`` dictionary.

    Examples:
    | ${shop}= | Generate Ice Cream Shop | city=Riyadh |
    | ${menu_item}= | Generate Ice Cream Menu Item | size=Large |
    | ${order}= | Generate Ice Cream Order | quantity=2 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    FLAVORS = ["Vanilla", "Chocolate", "Strawberry", "Mango", "Pistachio", "Saffron", "Date", "Lotus", "Mint Chocolate", "Coffee", "Salted Caramel", "Lemon Sorbet", "Coconut", "Blueberry"]
    CONTAINERS = ["Cup", "Waffle Cone", "Sugar Cone", "Tub 500ml", "Tub 1L", "Stick", "Sandwich", "Sundae Bowl"]
    SIZES = {"Kids": 0.7, "Small": 0.85, "Regular": 1.0, "Large": 1.3, "Family": 1.8}
    TOPPINGS = ["Sprinkles", "Chocolate Sauce", "Caramel Sauce", "Crushed Nuts", "Pistachio", "Oreo Crumbs", "Whipped Cream", "Cherry", "Waffle Crumb", "Marshmallows"]
    TIERS = {"Cone": 0.0, "Scoop": 39.0, "Sundae": 89.0, "Gelato": 169.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Corniche"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    SHOP_NAMES = ["Scoop House", "Gelato Corner", "Sweet Cone", "Frost & Cream", "Baskin Street", "Desert Gelato", "Vanilla Sky", "Chill Zone"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(IceCreamShopDataGenerator.FIRST_NAMES)} {random.choice(IceCreamShopDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict):
                raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record

    def _date_from_days(self, days_from_now):
        base = self._now().date()
        return base + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 21)))

    @keyword("Get Ice Cream Flavors")
    def get_ice_cream_flavors(self):
        """Returns supported ice cream flavors.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Ice Cream Flavors |
        """
        return list(self.FLAVORS)

    @keyword("Get Ice Cream Container Types")
    def get_ice_cream_container_types(self):
        """Returns supported serving containers.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Ice Cream Container Types |
        """
        return list(self.CONTAINERS)

    @keyword("Generate Ice Cream Shop")
    def generate_ice_cream_shop(self, name=None, city=None, status=None, overrides=None):
        """Generates an ice-cream shop with flavors, containers, seating, branches, equipment and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``shop_id``, ``shop_code``, ``name``, ``owner_name``, ``shop_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``flavors``, ``containers``, ``toppings``, ``seats_count``, ``staff_count``, ``branches_count``, ``gelato_machine``, ``soft_serve_machine``, ``waffle_maker``, ``delivery_available``, ``drive_thru``, ``mobile_ordering``, ``loyalty_program``, ``vegan_options``, ``sugar_free_options``, ``catering_service``, ``birthday_cakes``, ``base_scoop_price``, ``container_extra``, ``topping_price``, ``tub_price_500ml``, ``avg_order_value``, ``daily_cups_sold``, ``opening_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ice Cream Shop |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.SHOP_NAMES)} {city}"
        record = {
            "shop_id": f"ics_{secrets.token_hex(4)}",
            "shop_code": f"ICS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "shop_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Corniche Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"hello_{secrets.token_hex(3)}@icecream.example.sa",
            "website": f"https://www.icecream_{secrets.token_hex(2)}.example.sa",
            "flavors": random.sample(self.FLAVORS, k=random.randint(6, 12)),
            "containers": random.sample(self.CONTAINERS, k=random.randint(5, 8)),
            "toppings": random.sample(self.TOPPINGS, k=random.randint(4, 8)),
            "seats_count": random.randint(0, 70),
            "staff_count": random.randint(3, 30),
            "branches_count": random.randint(1, 10),
            "gelato_machine": random.choice([True, True, False]),
            "soft_serve_machine": random.choice([True, True, False]),
            "waffle_maker": random.choice([True, True, False]),
            "delivery_available": random.choice([True, True, False]),
            "drive_thru": random.choice([False, False, True]),
            "mobile_ordering": random.choice([True, True, False]),
            "loyalty_program": True,
            "vegan_options": random.choice([True, True, False]),
            "sugar_free_options": random.choice([True, False]),
            "catering_service": random.choice([True, True, False]),
            "birthday_cakes": random.choice([True, False]),
            "base_scoop_price": round(random.uniform(7, 18), 2),
            "container_extra": round(random.uniform(1, 6), 2),
            "topping_price": round(random.uniform(2, 6), 2),
            "tub_price_500ml": round(random.uniform(18, 45), 2),
            "avg_order_value": round(random.uniform(15, 55), 2),
            "daily_cups_sold": random.randint(50, 900),
            "opening_hours": random.choice(["10:00-00:00", "11:00-01:00", "09:00-23:00", "12:00-02:00"]),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 2500),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "closed", "maintenance", "new"]),
            "notes": random.choice(["", "Homemade gelato", "Fresh waffle cones", "Sugar-free options", "Late-night scoops"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Ice Cream Branch")
    def generate_ice_cream_branch(self, shop=None, name=None, city=None, status=None, overrides=None):
        """Generates an ice-cream shop branch with location, seating, staff, sales and opening hours.

        Arguments:
        - ``shop`` (default ``None``): Optional existing shop record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``branch_id``, ``branch_code``, ``shop_id``, ``shop_name``, ``name``, ``city``, ``district``, ``address``, ``phone``, ``seats_count``, ``staff_count``, ``manager_name``, ``size_sqm``, ``counter_freezers``, ``daily_cups_sold``, ``delivery_available``, ``drive_thru``, ``seating_area``, ``outdoor_seating``, ``wifi``, ``open_date``, ``opening_hours``, ``shop``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ice Cream Branch |
        """
        shop = shop or self.generate_ice_cream_shop()
        city = city or random.choice(self.CITIES)
        name = name or f"{shop.get('name', 'Ice Cream')} {city} Branch"
        record = {
            "branch_id": f"icsb_{secrets.token_hex(4)}",
            "branch_code": f"BR-{random.randint(10, 99)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "name": name,
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Corniche Road', 'Main Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "seats_count": random.randint(0, 80),
            "staff_count": random.randint(2, 25),
            "manager_name": self._person(),
            "size_sqm": round(random.uniform(20, 180), 1),
            "counter_freezers": random.randint(1, 8),
            "daily_cups_sold": random.randint(50, 900),
            "delivery_available": random.choice([True, True, False]),
            "drive_thru": random.choice([False, False, True]),
            "seating_area": random.choice([True, True, False]),
            "outdoor_seating": random.choice([True, False]),
            "wifi": random.choice([True, True, False]),
            "open_date": self._date_from_days(-random.randint(30, 1200)).isoformat(),
            "opening_hours": random.choice(["10:00-00:00", "11:00-01:00", "09:00-23:00", "12:00-02:00"]),
            "shop": shop,
            "status": status or random.choice(["open", "open", "open", "busy", "closed", "renovation", "planned"]),
            "notes": random.choice(["", "Mall kiosk", "Seaside branch", "Drive-thru lane", "Family seating"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Ice Cream Flavor")
    def generate_ice_cream_flavor(self, shop=None, name=None, category=None, price_per_scoop=None, status=None, overrides=None):
        """Generates a flavor batch with category, ingredients, dietary flags, cost, price and stock.

        Arguments:
        - ``shop`` (default ``None``): Optional existing shop record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``price_per_scoop`` (default ``None``): Optional price per scoop value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``flavor_id``, ``flavor_code``, ``shop_id``, ``shop_name``, ``name``, ``category``, ``base``, ``dairy_free``, ``vegan``, ``sugar_free``, ``gluten_free``, ``main_ingredients``, ``calories_per_100g``, ``sugar_percent``, ``fat_percent``, ``color``, ``cost_per_liter``, ``price_per_scoop``, ``gross_margin``, ``stock_liters``, ``allergens``, ``batch_date``, ``shelf_life_days``, ``popular``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ice Cream Flavor |
        """
        shop = shop or self.generate_ice_cream_shop()
        name = name or random.choice(self.FLAVORS)
        price = round(float(price_per_scoop) if price_per_scoop is not None else float(shop.get("base_scoop_price", 12.0)) * random.uniform(0.9, 1.25), 2)
        cost = round(price * random.uniform(0.25, 0.45), 2)
        record = {
            "flavor_id": f"icf_{secrets.token_hex(4)}",
            "flavor_code": f"FLV-{random.randint(100, 999)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "name": name,
            "category": category or random.choice(["Classic", "Fruit", "Nut", "Chocolate", "Coffee", "Sorbet", "Specialty", "Seasonal"]),
            "base": random.choice(["Milk", "Cream", "Gelato Base", "Yogurt", "Water", "Coconut Milk", "Oat Milk"]),
            "dairy_free": random.choice([False, False, False, True]),
            "vegan": random.choice([False, False, False, True]),
            "sugar_free": random.choice([False, False, True]),
            "gluten_free": random.choice([True, True, False]),
            "main_ingredients": random.sample(["Milk", "Cream", "Sugar", "Mango pulp", "Pistachio paste", "Date paste", "Saffron", "Cocoa", "Coffee", "Vanilla bean", "Lotus spread", "Lemon"], k=random.randint(3, 6)),
            "calories_per_100g": random.randint(90, 340),
            "sugar_percent": round(random.uniform(8, 24), 1),
            "fat_percent": round(random.uniform(2, 16), 1),
            "color": random.choice(["White", "Brown", "Pink", "Yellow", "Green", "Beige", "Purple", "Dark brown"]),
            "cost_per_liter": round(cost * 4.0, 2),
            "price_per_scoop": price,
            "gross_margin": round(price - cost, 2),
            "stock_liters": round(random.uniform(0, 80), 1),
            "allergens": random.sample(["Milk", "Nuts", "Soy", "Gluten", "Eggs"], k=random.randint(0, 3)),
            "batch_date": self._date_from_days(-random.randint(0, 7)).isoformat(),
            "shelf_life_days": random.choice([7, 14, 21, 30, 60, 90]),
            "popular": random.choice([True, True, False]),
            "shop": shop,
            "currency": shop.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "available", "seasonal", "limited", "sold_out", "inactive"]),
            "notes": random.choice(["", "Customer favorite", "New recipe", "Made with real fruit", "Rich and creamy"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Ice Cream Menu Item")
    def generate_ice_cream_menu_item(self, shop=None, flavor=None, container=None, size=None, price=None, status=None, overrides=None):
        """Generates a menu item with flavor, container, size, scoops, price, cost, margin and calories.

        Arguments:
        - ``shop`` (default ``None``): Optional existing shop record to link or reuse.
        - ``flavor`` (default ``None``): Optional existing flavor record to link or reuse.
        - ``container`` (default ``None``): Optional container value; the default or a generated value is used when omitted.
        - ``size`` (default ``None``): Optional size override or crew size depending on the keyword.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``item_id``, ``item_code``, ``shop_id``, ``shop_name``, ``name``, ``flavor_name``, ``flavor_id``, ``container``, ``size``, ``scoops``, ``price``, ``cost``, ``gross_margin``, ``gross_margin_percent``, ``calories``, ``allergens``, ``toppings_available``, ``topping_price``, ``popular``, ``units_sold_today``, ``shop``, ``flavor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ice Cream Menu Item |
        """
        shop = shop or self.generate_ice_cream_shop()
        flavor = flavor or self.generate_ice_cream_flavor(shop=shop)
        container = container or random.choice(shop.get("containers", self.CONTAINERS))
        size = size if size in self.SIZES else random.choice(list(self.SIZES.keys()))
        scoops = 1 if container in ("Stick", "Sandwich", "Cup", "Waffle Cone", "Sugar Cone") and size in ("Kids", "Small") else (2 if size in ("Regular", "Large") and container in ("Cup", "Waffle Cone", "Sugar Cone", "Sundae Bowl") else random.choice([1, 2, 3]))
        if container in ("Tub 500ml", "Tub 1L"):
            scoops = 0
        base = float(flavor.get("price_per_scoop", 12.0))
        container_extra = float(shop.get("container_extra", 3.0)) if container in ("Waffle Cone", "Sugar Cone", "Sundae Bowl") else 0.0
        if container == "Tub 500ml":
            default_price = float(shop.get("tub_price_500ml", 30.0))
        elif container == "Tub 1L":
            default_price = float(shop.get("tub_price_500ml", 30.0)) * 1.75
        else:
            default_price = round((base * scoops * self.SIZES[size]) + container_extra, 2)
        unit_price = round(float(price) if price is not None else default_price, 2)
        cost = round(unit_price * random.uniform(0.25, 0.45), 2)
        topping_pool = list(shop.get("toppings", self.TOPPINGS))
        topping_sample_size = random.randint(3, max(3, min(6, len(topping_pool))))
        record = {
            "item_id": f"ici_{secrets.token_hex(4)}",
            "item_code": f"ICI-{random.randint(1000, 9999)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "name": f"{flavor.get('name', 'Ice Cream')} {container} ({size})",
            "flavor_name": flavor.get("name"),
            "flavor_id": flavor.get("flavor_id"),
            "container": container,
            "size": size,
            "scoops": scoops if scoops else max(1, int({"Tub 500ml": 4, "Tub 1L": 8}.get(container, 2))),
            "price": unit_price,
            "cost": cost,
            "gross_margin": round(unit_price - cost, 2),
            "gross_margin_percent": round((unit_price - cost) / max(0.01, unit_price) * 100.0, 1),
            "calories": (flavor.get("calories_per_100g", 220) * max(1, scoops) * 0.8) if scoops else random.randint(500, 1800),
            "allergens": list(flavor.get("allergens", [])),
            "toppings_available": random.sample(topping_pool, k=min(len(topping_pool), topping_sample_size)),
            "topping_price": float(shop.get("topping_price", 4.0)),
            "popular": random.choice([True, True, False]),
            "units_sold_today": random.randint(0, 250),
            "shop": shop,
            "flavor": flavor,
            "currency": shop.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "available", "limited", "sold_out", "seasonal", "inactive"]),
            "notes": random.choice(["", "Best seller", "Waffle cone option", "Great for kids", "New serving"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Ice Cream Customer")
    def generate_ice_cream_customer(self, shop=None, name=None, status=None, overrides=None):
        """Generates a customer profile with favorite flavor, container, toppings, visits and loyalty points.

        Arguments:
        - ``shop`` (default ``None``): Optional existing shop record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``shop_id``, ``shop_name``, ``name``, ``phone``, ``email``, ``favorite_flavor``, ``favorite_container``, ``favorite_topping``, ``preferred_size``, ``dietary_preference``, ``visits_count``, ``orders_count``, ``loyalty_points``, ``tier``, ``birthday_month``, ``family_members``, ``delivery_address_saved``, ``marketing_opt_in``, ``joined_date``, ``shop``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ice Cream Customer |
        """
        shop = shop or self.generate_ice_cream_shop()
        name = name or self._person()
        record = {
            "customer_id": f"icc_{secrets.token_hex(4)}",
            "customer_code": f"CUST-{random.randint(100000, 999999)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@customer.example.sa",
            "favorite_flavor": random.choice(shop.get("flavors", self.FLAVORS)),
            "favorite_container": random.choice(shop.get("containers", self.CONTAINERS)),
            "favorite_topping": random.choice(shop.get("toppings", self.TOPPINGS)),
            "preferred_size": random.choice(list(self.SIZES.keys())),
            "dietary_preference": random.choice(["No preference", "Vegan", "Sugar-free", "Lactose-free", "Gluten-free", "Nut allergy"]),
            "visits_count": random.randint(1, 150),
            "orders_count": 0,
            "loyalty_points": random.randint(0, 900),
            "tier": random.choice(list(self.TIERS.keys())),
            "birthday_month": random.randint(1, 12),
            "family_members": random.randint(1, 6),
            "delivery_address_saved": random.choice([True, True, False]),
            "marketing_opt_in": random.choice([True, False]),
            "joined_date": (self._now().date() - timedelta(days=random.randint(5, 900))).isoformat(),
            "shop": shop,
            "status": status or random.choice(["active", "active", "active", "loyal", "new", "inactive"]),
            "notes": random.choice(["", "Loves pistachio", "Buys family tubs", "Weekly regular", "Tries new flavors"]),
        }
        record["orders_count"] = record["visits_count"]
        return self._merge_overrides(record, overrides)

    @keyword("Generate Ice Cream Order")
    def generate_ice_cream_order(self, shop=None, item=None, quantity=None, order_date=None, status=None, overrides=None):
        """Generates an ice-cream order with quantity, toppings, discount, VAT and total.

        Arguments:
        - ``shop`` (default ``None``): Optional existing shop record to link or reuse.
        - ``item`` (default ``None``): Optional item value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``shop_id``, ``item_id``, ``item_name``, ``flavor_name``, ``container``, ``size``, ``quantity``, ``toppings``, ``unit_price``, ``toppings_total``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``customer_name``, ``order_date``, ``order_time``, ``channel``, ``payment_method``, ``waffle_cone``, ``extra_scoop``, ``shop``, ``item``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ice Cream Order |
        """
        shop = shop or self.generate_ice_cream_shop()
        item = item or self.generate_ice_cream_menu_item(shop=shop)
        qty = int(quantity) if quantity is not None else random.randint(1, 5)
        day = date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0)
        unit_price = float(item.get("price", 18.0))
        toppings = random.sample(shop.get("toppings", self.TOPPINGS), k=min(len(shop.get("toppings", self.TOPPINGS)), random.randint(0, 2)))
        topping_price = float(shop.get("topping_price", 4.0))
        toppings_total = round(topping_price * len(toppings) * qty, 2)
        subtotal = round(unit_price * qty + toppings_total, 2)
        discount_pct = 10 if qty >= 3 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "order_id": f"ico_{secrets.token_hex(4)}",
            "order_number": f"ICO-{random.randint(100000, 999999)}",
            "shop_id": shop.get("shop_id"),
            "item_id": item.get("item_id"),
            "item_name": item.get("name"),
            "flavor_name": item.get("flavor_name"),
            "container": item.get("container"),
            "size": item.get("size"),
            "quantity": qty,
            "toppings": toppings,
            "unit_price": unit_price,
            "toppings_total": toppings_total,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "customer_name": self._person(),
            "order_date": day.isoformat(),
            "order_time": f"{random.randint(10, 23):02d}:{random.choice(['00', '10', '20', '30', '40', '50'])}",
            "channel": random.choice(["In-store", "Mobile App", "Delivery Platform", "Drive-thru", "Kiosk"]),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Wallet"]),
            "waffle_cone": item.get("container") in ("Waffle Cone", "Sugar Cone"),
            "extra_scoop": random.choice([False, False, True]),
            "shop": shop,
            "item": item,
            "currency": shop.get("currency", "SAR"),
            "status": status or random.choice(["pending", "preparing", "ready", "completed", "completed", "cancelled", "refunded"]),
            "notes": random.choice(["", "No sprinkles", "Extra napkins", "Birthday order", "Eat in"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Ice Cream Catering Order")
    def generate_ice_cream_catering_order(self, shop=None, flavor=None, tubs=None, event_date=None, status=None, overrides=None):
        """Generates a catering order with tubs, event, delivery, discount, VAT, total and deposit.

        Arguments:
        - ``shop`` (default ``None``): Optional existing shop record to link or reuse.
        - ``flavor`` (default ``None``): Optional existing flavor record to link or reuse.
        - ``tubs`` (default ``None``): Optional tubs value; the default or a generated value is used when omitted.
        - ``event_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``catering_id``, ``catering_code``, ``shop_id``, ``flavor_id``, ``flavor_name``, ``tubs``, ``tub_volume``, ``event_name``, ``event_date``, ``delivery_time``, ``delivery_address``, ``unit_price``, ``subtotal``, ``delivery_fee``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``deposit_amount``, ``balance_due``, ``dry_ice_packing``, ``cups_included``, ``spoons_included``, ``service_staff``, ``shop``, ``flavor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ice Cream Catering Order |
        """
        shop = shop or self.generate_ice_cream_shop()
        flavor = flavor or self.generate_ice_cream_flavor(shop=shop)
        count = int(tubs) if tubs is not None else random.randint(10, 120)
        day = date.fromisoformat(str(event_date)) if event_date else self._date_from_days(None)
        unit = round(float(shop.get("tub_price_500ml", 30.0)) * random.uniform(0.9, 1.1), 2)
        subtotal = round(unit * count, 2)
        delivery = round(random.uniform(0, 250), 2)
        discount_pct = 15 if count >= 40 else 10
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount + delivery) * 0.15, 2)
        total = round(subtotal - discount + delivery + vat, 2)
        record = {
            "catering_id": f"iccat_{secrets.token_hex(4)}",
            "catering_code": f"CAT-{random.randint(100000, 999999)}",
            "shop_id": shop.get("shop_id"),
            "flavor_id": flavor.get("flavor_id"),
            "flavor_name": flavor.get("name"),
            "tubs": count,
            "tub_volume": random.choice(["500ml", "1L"]),
            "event_name": random.choice(["Corporate Event", "Birthday Party", "Wedding", "School Event", "University Fair", "Product Launch", "Family Gathering"]),
            "event_date": day.isoformat(),
            "delivery_time": random.choice(["09:00", "11:00", "13:00", "15:00", "17:00", "19:00"]),
            "delivery_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Corniche Road'])}, {shop.get('city')}",
            "unit_price": unit,
            "subtotal": subtotal,
            "delivery_fee": delivery,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": total,
            "deposit_amount": round(total * 0.3, 2),
            "balance_due": round(total - round(total * 0.3, 2), 2),
            "dry_ice_packing": random.choice([True, True, False]),
            "cups_included": count * 8,
            "spoons_included": count * 8,
            "service_staff": random.choice([True, False]),
            "shop": shop,
            "flavor": flavor,
            "currency": shop.get("currency", "SAR"),
            "status": status or random.choice(["inquiry", "confirmed", "confirmed", "preparing", "delivered", "cancelled"]),
            "notes": random.choice(["", "Mixed flavors requested", "Dry ice delivery", "Setup table requested", "Deposit paid"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Ice Cream Supplier")
    def generate_ice_cream_supplier(self, shop=None, name=None, category=None, status=None, overrides=None):
        """Generates a supplier with category, lead time, minimum order, rating and status.

        Arguments:
        - ``shop`` (default ``None``): Optional existing shop record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``supplier_id``, ``supplier_code``, ``shop_id``, ``name``, ``category``, ``contact_name``, ``phone``, ``email``, ``city``, ``products``, ``lead_time_days``, ``minimum_order_sar``, ``delivery_days``, ``cold_chain``, ``credit_terms``, ``rating``, ``shop``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ice Cream Supplier |
        """
        shop = shop or self.generate_ice_cream_shop()
        name = name or random.choice(["Gulf Dairy", "Fresh Fruit Co", "Sweet Supply", "Al Noor Ingredients", "Cold Chain Foods", "Waffle Master", "Flavor House"])
        category = category or random.choice(["Dairy", "Fruit & Purees", "Chocolate", "Nuts", "Cones & Waffles", "Toppings", "Packaging", "Cleaning Supplies"])
        record = {
            "supplier_id": f"icsup_{secrets.token_hex(4)}",
            "supplier_code": f"SUP-{random.randint(1000, 9999)}",
            "shop_id": shop.get("shop_id"),
            "name": name,
            "category": category,
            "contact_name": self._person(),
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"sales_{secrets.token_hex(3)}@supplier.example.sa",
            "city": random.choice(self.CITIES),
            "products": random.sample(["Fresh milk", "Cream", "Mango puree", "Pistachio paste", "Belgian chocolate", "Waffle cones", "Paper cups", "Sprinkles", "Date paste", "Vanilla beans"], k=random.randint(2, 5)),
            "lead_time_days": random.randint(1, 10),
            "minimum_order_sar": round(random.uniform(150, 2500), 2),
            "delivery_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Sat"], k=random.randint(1, 4)),
            "cold_chain": category in ("Dairy", "Fruit & Purees", "Chocolate") or random.choice([False, True]),
            "credit_terms": random.choice(["Cash", "Net 15", "Net 30", "Net 45"]),
            "rating": round(random.uniform(3.8, 5.0), 1),
            "shop": shop,
            "status": status or random.choice(["active", "active", "active", "new", "on_hold", "inactive"]),
            "notes": random.choice(["", "Local supplier", "Premium quality", "Fast delivery", "Reliable cold chain"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Ice Cream Membership")
    def generate_ice_cream_membership(self, shop=None, customer=None, tier=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a loyalty membership with tier, fee, points, benefits, validity and status.

        Arguments:
        - ``shop`` (default ``None``): Optional existing shop record to link or reuse.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``shop_id``, ``customer_id``, ``customer_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``subtotal``, ``vat_amount``, ``total``, ``welcome_points``, ``discount_percent``, ``free_scoop_every``, ``birthday_tub``, ``priority_ordering``, ``points_balance``, ``customer``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ice Cream Membership |
        """
        shop = shop or self.generate_ice_cream_shop()
        customer = customer or self.generate_ice_cream_customer(shop=shop)
        tier = tier if tier in self.TIERS else random.choice(list(self.TIERS.keys()))
        duration = int(months) if months is not None else random.choice([3, 6, 12])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        annual = self.TIERS[tier]
        subtotal = round(annual * duration / 12.0, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "membership_id": f"icmm_{secrets.token_hex(4)}",
            "membership_number": f"ICM-{random.randint(100000, 999999)}",
            "shop_id": shop.get("shop_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "tier": tier,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration * 30)).isoformat(),
            "months": duration,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "welcome_points": {"Cone": 10, "Scoop": 50, "Sundae": 120, "Gelato": 250}.get(tier, 10),
            "discount_percent": {"Cone": 0, "Scoop": 5, "Sundae": 10, "Gelato": 15}.get(tier, 0),
            "free_scoop_every": {"Cone": 10, "Scoop": 8, "Sundae": 6, "Gelato": 4}.get(tier, 10),
            "birthday_tub": tier in ("Sundae", "Gelato"),
            "priority_ordering": tier == "Gelato",
            "points_balance": random.randint(0, 700),
            "customer": customer,
            "shop": shop,
            "currency": shop.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Loyalty points active", "Free scoop unlocked", "Birthday gift included", "Priority lane"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Ice Cream Shop Invoice")
    def generate_ice_cream_shop_invoice(self, shop=None, order=None, catering=None, membership=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled ice-cream invoice from orders, catering and memberships.

        Arguments:
        - ``shop`` (default ``None``): Optional existing shop record to link or reuse.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``catering`` (default ``None``): Optional catering value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``shop_id``, ``shop_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``shop``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ice Cream Shop Invoice |
        """
        shop = shop or self.generate_ice_cream_shop()
        items = []
        if order:
            items.append({"description": f"{order.get('item_name', 'Ice cream')} x {order.get('quantity', 1)}", "quantity": 1, "unit_price": float(order.get("subtotal", 0.0))})
        if catering:
            items.append({"description": f"Catering {catering.get('event_name', '')} ({catering.get('tubs', 0)} tubs)", "quantity": 1, "unit_price": float(catering.get("subtotal", 0.0))})
            if float(catering.get("delivery_fee", 0.0) or 0.0) > 0:
                items.append({"description": "Catering delivery", "quantity": 1, "unit_price": float(catering.get("delivery_fee", 0.0))})
        if membership:
            items.append({"description": f"{membership.get('tier', '')} membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("subtotal", 0.0))})
        if not items:
            items.append({"description": "Ice cream order", "quantity": 1, "unit_price": float(shop.get("base_scoop_price", 12.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"ici_{secrets.token_hex(4)}",
            "invoice_number": f"INV-ICS-{random.randint(100000, 999999)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": shop.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "shop": shop,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Catering invoice", "Membership included", "Event order"]),
        }
        return self._merge_overrides(record, overrides)
