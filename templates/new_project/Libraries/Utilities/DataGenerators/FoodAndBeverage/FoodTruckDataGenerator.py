import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class FoodTruckDataGenerator:
    """
    Robot Framework library for food-truck test data: trucks, menus, menu
    items, serving locations, permits, shifts, orders and inspections.

    Examples:
    | ${truck}= | Generate Food Truck | city=Riyadh | cuisine=Burgers |
    | ${item}= | Generate Food Truck Menu Item | truck=${truck} |
    | ${shift}= | Generate Food Truck Shift | truck=${truck} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    TRUCK_TYPES = ["Food Truck", "Food Trailer", "Mobile Kitchen", "Food Cart", "Pop-up Kitchen", "Converted Bus", "Mobile Coffee Van", "Dessert Van", "Ice Cream Truck", "Kebab Truck"]
    CUISINES = ["Burgers", "Tacos", "Shawarma", "Grilled Cheese", "Pizza", "Asian Street Food", "Falafel", "Sandwiches", "Coffee", "Desserts", "Ice Cream", "Juices", "Breakfast", "BBQ", "Seafood", "Fusion"]
    SERVICE_MODES = ["Walk-up Window", "Self-Service Pickup", "Catering", "Event Service", "Drive-thru", "Delivery Only", "Market Stall", "Festival Service"]
    ORDER_STATUSES = ["placed", "accepted", "preparing", "ready", "served", "served", "completed", "cancelled", "refunded"]
    PERMIT_TYPES = ["Food Truck License", "Mobile Food Permit", "Municipality Health Permit", "Fire Safety Permit", "Gas Cylinder Permit", "Street Vending Permit", "Parking Permit", "Event Vendor Permit", "Hot Food Permit"]
    LOCATION_TYPES = ["Business District", "Park", "Beach", "University", "Hospital", "Market", "Festival Grounds", "Residential Compound", "Sports Stadium", "Industrial Area", "Mall Parking"]
    PAYMENT_METHODS = ["Mada", "Apple Pay", "Cash", "STC Pay", "Credit Card", "Voucher"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    TRUCK_NAMES = ["Street Bite", "Rolling Grill", "The Lunch Wagon", "Desert Bites", "Taco Wheels", "Shawarma Express", "Urban Eats", "Curbside Kitchen", "Food on Wheels", "Bite Mobile"]
    MENU_ITEMS = ["Classic Burger", "Chicken Burger", "Beef Tacos", "Chicken Tacos", "Shawarma Wrap", "Falafel Pita", "Grilled Cheese", "Pepperoni Slice", "Loaded Fries", "Mozzarella Sticks", "Chicken Tenders", "Coffee", "Iced Latte", "Lemonade", "Ice Cream Cone", "Churros", "Brownie", "Water"]
    MENU_CATEGORIES = ["Mains", "Sides", "Drinks", "Desserts", "Combos", "Breakfast", "Snacks"]
    OWNERS = ["Mobile Eats LLC", "Street Food Group", "Al Noor Catering", "Food Truck Ventures", "Independent Owner", "Franchise Operator"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(FoodTruckDataGenerator.FIRST_NAMES)} {random.choice(FoodTruckDataGenerator.LAST_NAMES)}"

    @keyword("Get Food Truck Cuisines")
    def get_food_truck_cuisines(self):
        """Returns supported food-truck cuisines.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Food Truck Cuisines |
        """
        return list(self.CUISINES)

    @keyword("Get Food Truck Service Types")
    def get_food_truck_service_types(self):
        """Returns supported food-truck service modes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Food Truck Service Types |
        """
        return list(self.SERVICE_MODES)

    @keyword("Generate Food Truck")
    def generate_food_truck(self, name=None, city=None, owner_name=None, cuisine=None, status=None):
        """Generates a food truck profile with vehicle details, cuisine, equipment, permits and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``owner_name`` (default ``None``): Optional owner name override.
        - ``cuisine`` (default ``None``): Optional cuisine value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``truck_id``, ``truck_code``, ``name``, ``owner_name``, ``owner_company``, ``owner_phone``, ``cuisine``, ``secondary_cuisines``, ``truck_type``, ``service_modes``, ``city``, ``home_district``, ``make``, ``model``, ``year``, ``plate_number``, ``color``, ``length_m``, ``seating_capacity``, ``staff_count``, ``menu_items_count``, ``kitchen_equipment``, ``power_source``, ``water_tank_liters``, ``waste_tank_liters``, ``has_pos``, ``has_card_reader``, ``has_cctv``, ``has_gps``, ``insurance_valid``, ``insurance_expiry``, ``food_license_number``, ``food_license_expiry``, ``average_rating``, ``reviews_count``, ``instagram_followers``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Food Truck |
        """
        city = city or random.choice(self.CITIES)
        cuisine = cuisine or random.choice(self.CUISINES)
        if cuisine not in self.CUISINES:
            cuisine = random.choice(self.CUISINES)
        owner_name = owner_name or self._person()
        year = random.randint(2005, 2025)
        return {
            "truck_id": f"ftk_{secrets.token_hex(4)}",
            "truck_code": f"TRK-{city[:3].upper()}-{random.randint(100, 999)}",
            "name": name or random.choice(self.TRUCK_NAMES),
            "owner_name": owner_name,
            "owner_company": random.choice(self.OWNERS),
            "owner_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "cuisine": cuisine,
            "secondary_cuisines": random.sample([c for c in self.CUISINES if c != cuisine], k=min(len([c for c in self.CUISINES if c != cuisine]), random.randint(0, 2))),
            "truck_type": random.choice(self.TRUCK_TYPES),
            "service_modes": random.sample(self.SERVICE_MODES, k=random.randint(1, 4)),
            "city": city,
            "home_district": random.choice(self.DISTRICTS),
            "make": random.choice(["Ford", "Isuzu", "Toyota", "Nissan", "Mercedes", "Hyundai", "Chevrolet"]),
            "model": random.choice(["F-350", "NPR", "Hilux", "Urvan", "Sprinter", "H350", "Silverado"]),
            "year": year,
            "plate_number": f"{random.randint(1000, 9999)} {random.choice(['أ', 'ب', 'ج', 'د', 'ر', 'س'])}",
            "color": random.choice(["White", "Black", "Red", "Blue", "Yellow", "Silver", "Branded Wrap"]),
            "length_m": round(random.uniform(3.5, 9.5), 1),
            "seating_capacity": random.choice([0, 0, 4, 6, 8, 12]),
            "staff_count": random.randint(1, 6),
            "menu_items_count": random.randint(4, 22),
            "kitchen_equipment": random.sample(["Griddle", "Deep Fryer", "Grill", "Espresso Machine", "Coffee Brewer", "Ice Cream Machine", "Display Fridge", "Freezer", "Sink", "Generator", "Gas Range", "Shawarma Rotisserie", "Oven"], k=random.randint(4, 8)),
            "power_source": random.choice(["Generator", "Battery + Inverter", "Shore Power", "Propane", "Hybrid"]),
            "water_tank_liters": random.choice([20, 40, 60, 100, 150]),
            "waste_tank_liters": random.choice([20, 40, 60, 100]),
            "has_pos": random.choice([True, True, False]),
            "has_card_reader": random.choice([True, True, False]),
            "has_cctv": random.choice([False, False, True]),
            "has_gps": random.choice([True, True, False]),
            "insurance_valid": random.choice([True, True, True, False]),
            "insurance_expiry": (date.today() + timedelta(days=random.randint(-20, 365))).isoformat(),
            "food_license_number": f"FTL-{random.randint(100000, 999999)}",
            "food_license_expiry": (date.today() + timedelta(days=random.randint(-20, 400))).isoformat(),
            "average_rating": round(random.uniform(3.5, 5.0), 1),
            "reviews_count": random.randint(5, 1800),
            "instagram_followers": random.randint(0, 45000),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "inactive", "maintenance", "suspended"]),
            "notes": random.choice(["", "Popular lunch spot", "New truck in fleet", "Needs generator repair", "Weekend events only", "Permit renewal pending"]),
        }

    @keyword("Generate Food Truck Menu Item")
    def generate_food_truck_menu_item(self, truck=None, category=None, price=None, status=None):
        """Generates a food-truck menu item with category, pricing, cost, allergens and availability.

        Arguments:
        - ``truck`` (default ``None``): Optional truck value; the default or a generated value is used when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``menu_item_id``, ``sku``, ``item_name``, ``truck_id``, ``truck_name``, ``category``, ``description``, ``price``, ``cost``, ``margin_percent``, ``currency``, ``vat_percent``, ``preparation_minutes``, ``calories``, ``serving_size``, ``allergens``, ``dietary_tags``, ``available``, ``stock_count``, ``is_combo``, ``is_signature``, ``image_url``, ``rating``, ``orders_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Food Truck Menu Item |
        """
        truck = truck or self.generate_food_truck()
        category = category or random.choice(self.MENU_CATEGORIES)
        if category not in self.MENU_CATEGORIES:
            category = random.choice(self.MENU_CATEGORIES)
        cost = round(random.uniform(3, 28), 2)
        selling = round(float(price), 2) if price is not None else round(cost * random.uniform(2.0, 3.3), 2)
        return {
            "menu_item_id": f"ftmi_{secrets.token_hex(4)}",
            "sku": f"FT-{random.randint(10000, 99999)}",
            "item_name": random.choice(self.MENU_ITEMS),
            "truck_id": truck.get("truck_id"),
            "truck_name": truck.get("name"),
            "category": category,
            "description": random.choice(["Made fresh to order", "Served with house sauce", "Signature recipe", "Popular seller", "Vegan-friendly option", "Spicy favorite"]),
            "price": selling,
            "cost": cost,
            "margin_percent": round((selling - cost) * 100.0 / max(0.01, selling), 1),
            "currency": "SAR",
            "vat_percent": 15,
            "preparation_minutes": random.randint(2, 15),
            "calories": random.randint(120, 1100),
            "serving_size": random.choice(["Regular", "Large", "Combo", "Single", "Sharing"]),
            "allergens": random.sample(["Gluten", "Dairy", "Eggs", "Nuts", "Soy", "Sesame", "Fish", "Mustard"], k=random.randint(0, 3)),
            "dietary_tags": random.sample(["Halal", "Vegetarian", "Vegan", "Spicy", "Gluten-Free", "Dairy-Free"], k=random.randint(0, 3)),
            "available": random.choice([True, True, True, False]),
            "stock_count": random.randint(0, 200),
            "is_combo": "Combo" in category or random.choice([False, False, False, True]),
            "is_signature": random.choice([False, False, True]),
            "image_url": f"https://cdn.foodtruck.example.com/menu/{secrets.token_hex(3)}.jpg",
            "rating": round(random.uniform(3.5, 5.0), 1),
            "orders_count": random.randint(0, 5000),
            "status": status or random.choice(["active", "active", "active", "active", "seasonal", "sold_out", "archived"]),
            "notes": random.choice(["", "Best seller", "Contains dairy", "Limited quantity", "New item", "Spicy - warn customer"]),
        }

    @keyword("Generate Food Truck Location")
    def generate_food_truck_location(self, truck=None, city=None, spot_type=None, status=None):
        """Generates a food-truck serving location with address, hours, fees, capacity and status.

        Arguments:
        - ``truck`` (default ``None``): Optional truck value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``spot_type`` (default ``None``): Optional spot type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``location_id``, ``location_code``, ``location_name``, ``truck_id``, ``truck_name``, ``city``, ``district``, ``address``, ``spot_type``, ``surface``, ``latitude``, ``longitude``, ``serving_days``, ``operating_hours``, ``peak_hours``, ``expected_foot_traffic``, ``parking_spaces``, ``power_available``, ``water_available``, ``restroom_available``, ``shade``, ``location_fee``, ``revenue_share_percent``, ``security_deposit``, ``currency``, ``landowner_name``, ``landowner_phone``, ``permit_required``, ``capacity_orders_hour``, ``access_notes``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Food Truck Location |
        """
        truck = truck or self.generate_food_truck(city=city)
        city = city or truck.get("city")
        spot_type = spot_type or random.choice(self.LOCATION_TYPES)
        if spot_type not in self.LOCATION_TYPES:
            spot_type = "Business District"
        return {
            "location_id": f"ftloc_{secrets.token_hex(4)}",
            "location_code": f"LOC-{city[:3].upper()}-{random.randint(100, 999)}",
            "location_name": random.choice(["King Fahd Road Park", "Al Olaya Plaza", "Business Park Gate 2", "Corniche Walkway", "University Main Gate", "Festival Grounds", "Tech Campus", "Waterfront Promenade", "City Market"]),
            "truck_id": truck.get("truck_id"),
            "truck_name": truck.get("name"),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Corniche Road'])}, {city}",
            "spot_type": spot_type,
            "surface": random.choice(["Paved", "Gravel", "Grass", "Concrete", "Asphalt"]),
            "latitude": round(random.uniform(18.0, 31.0), 5),
            "longitude": round(random.uniform(35.0, 50.0), 5),
            "serving_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(2, 6)),
            "operating_hours": random.choice(["11:00-15:00", "12:00-22:00", "08:00-14:00", "16:00-23:00", "10:00-20:00", "24/7"]),
            "peak_hours": random.choice(["12:00-14:00", "13:00-15:00", "18:00-21:00", "07:00-09:00"]),
            "expected_foot_traffic": random.choice(["low", "medium", "medium", "high", "very_high"]),
            "parking_spaces": random.randint(0, 60),
            "power_available": random.choice([True, False]),
            "water_available": random.choice([True, False]),
            "restroom_available": random.choice([True, False]),
            "shade": random.choice([True, False]),
            "location_fee": round(random.uniform(0, 1200), 2),
            "revenue_share_percent": random.choice([0, 0, 5, 8, 10, 12]),
            "security_deposit": round(random.uniform(0, 2000), 2),
            "currency": "SAR",
            "landowner_name": self._person(),
            "landowner_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "permit_required": random.choice([True, True, False]),
            "capacity_orders_hour": random.randint(20, 160),
            "access_notes": random.choice(["", "Check in with security", "Enter through service gate", "No vehicles after 10 PM", "Market manager assigns spot"]),
            "status": status or random.choice(["active", "active", "active", "reserved", "pending_approval", "paused", "expired"]),
            "notes": random.choice(["", "Great weekday lunch crowd", "No power access", "Event-only spot", "High foot traffic on weekends"]),
        }

    @keyword("Generate Food Truck Permit")
    def generate_food_truck_permit(self, truck=None, authority=None, permit_type=None, status=None):
        """Generates a food-truck permit with authority, dates, fees, documents and status.

        Arguments:
        - ``truck`` (default ``None``): Optional truck value; the default or a generated value is used when omitted.
        - ``authority`` (default ``None``): Optional permit authority override.
        - ``permit_type`` (default ``None``): Optional permit type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``permit_id``, ``permit_number``, ``truck_id``, ``truck_code``, ``truck_name``, ``owner_name``, ``permit_type``, ``authority``, ``city``, ``issue_date``, ``valid_from``, ``valid_until``, ``validity_days``, ``days_until_expiry``, ``fee``, ``vat``, ``currency``, ``payment_status``, ``application_date``, ``payment_date``, ``approved_by``, ``approval_date``, ``documents``, ``missing_documents``, ``inspection_required``, ``inspection_passed``, ``conditions``, ``renewal_reminder_days``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Food Truck Permit |
        """
        truck = truck or self.generate_food_truck()
        permit_type = permit_type or random.choice(self.PERMIT_TYPES)
        if permit_type not in self.PERMIT_TYPES:
            permit_type = "Food Truck License"
        authority = authority or random.choice(["Municipality", "Saudi Food and Drug Authority", "Civil Defense", "General Traffic Department", "Royal Commission for AlUla", "Event Organizer"])
        issued = date.today() - timedelta(days=random.randint(0, 300))
        valid_days = random.choice([90, 180, 365])
        expires = issued + timedelta(days=valid_days)
        fee = round(random.uniform(100, 3500), 2)
        return {
            "permit_id": f"ftpm_{secrets.token_hex(4)}",
            "permit_number": f"FTP-{issued.year}-{random.randint(10000, 99999)}",
            "truck_id": truck.get("truck_id"),
            "truck_code": truck.get("truck_code"),
            "truck_name": truck.get("name"),
            "owner_name": truck.get("owner_name"),
            "permit_type": permit_type,
            "authority": authority,
            "city": truck.get("city"),
            "issue_date": issued.isoformat(),
            "valid_from": issued.isoformat(),
            "valid_until": expires.isoformat(),
            "validity_days": valid_days,
            "days_until_expiry": (expires - date.today()).days,
            "fee": fee,
            "vat": round(fee * 0.15, 2),
            "currency": "SAR",
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid"]),
            "application_date": (issued - timedelta(days=random.randint(1, 20))).isoformat(),
            "payment_date": (issued - timedelta(days=random.randint(0, 10))).isoformat() if random.random() < 0.7 else None,
            "approved_by": self._person(),
            "approval_date": issued.isoformat() if random.random() < 0.9 else None,
            "documents": random.sample(["Trade license", "Food handler certificates", "Vehicle registration", "Insurance certificate", "Kitchen layout", "Fire extinguisher certificate", "Gas safety certificate", "Owner ID"], k=random.randint(4, 7)),
            "missing_documents": random.sample(["Insurance certificate", "Fire extinguisher certificate", "Gas safety certificate", "Kitchen layout"], k=random.randint(0, 2)),
            "inspection_required": random.choice([True, True, False]),
            "inspection_passed": random.choice([True, True, False]),
            "conditions": random.sample(["No vending during prayer times", "Maintain 10m clearance", "Only at approved spot", "Keep waste area clean", "Display permit on truck"], k=random.randint(0, 3)),
            "renewal_reminder_days": random.choice([15, 30, 45, 60]),
            "status": status or random.choice(["pending", "under_review", "approved", "approved", "active", "active", "expired", "rejected", "suspended"]),
            "notes": random.choice(["", "Renewal submitted", "Waiting for fire certificate", "Approved for 12 months", "Restricted to events only"]),
        }

    @keyword("Generate Food Truck Shift")
    def generate_food_truck_shift(self, truck=None, days_from_now=None, start_time=None, status=None):
        """Generates a food-truck operating shift with location, crew, times, sales and status.

        Arguments:
        - ``truck`` (default ``None``): Optional truck value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``shift_id``, ``shift_code``, ``truck_id``, ``truck_name``, ``city``, ``location_id``, ``location_name``, ``shift_date``, ``start_time``, ``end_time``, ``planned_duration_hours``, ``crew_count``, ``crew_lead``, ``weather``, ``temperature_c``, ``orders_served``, ``items_sold``, ``gross_sales``, ``average_ticket``, ``payment_breakdown``, ``currency``, ``location_fee``, ``fuel_cost``, ``staff_cost``, ``net_sales_estimate``, ``stock_remaining_percent``, ``waste_cost``, ``breakdown_minutes``, ``opening_odometer_km``, ``notes``, ``status``, ``Mada``, ``Apple Pay``, ``Cash``, ``Other``.

        Example:
        | ${result}= | Generate Food Truck Shift |
        """
        truck = truck or self.generate_food_truck()
        location = self.generate_food_truck_location(truck=truck)
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-7, 0, 0, 1, 2, 3, 5, 7]))
        start = start_time or random.choice(["07:00", "09:00", "11:00", "12:00", "16:00", "18:00"])
        hour, minute = [int(part) for part in start.split(":")[:2]]
        duration = random.choice([3, 4, 5, 6, 8, 10, 12])
        start_dt = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        total = round(random.uniform(500, 6800), 2)
        orders_served = random.randint(0, int(duration * random.randint(15, 45)))
        location_fee = float(location.get("location_fee", 0))
        fuel_cost = round(random.uniform(20, 150), 2)
        staff_cost = round(random.uniform(100, 700), 2)
        net_sales = round(total - location_fee - fuel_cost - staff_cost, 2)
        return {
            "shift_id": f"ftsh_{secrets.token_hex(5)}",
            "shift_code": f"SH-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "truck_id": truck.get("truck_id"),
            "truck_name": truck.get("name"),
            "city": location.get("city"),
            "location_id": location.get("location_id"),
            "location_name": location.get("location_name"),
            "shift_date": day.isoformat(),
            "start_time": f"{hour:02d}:{minute:02d}",
            "end_time": (start_dt + timedelta(hours=duration)).strftime("%H:%M"),
            "planned_duration_hours": duration,
            "crew_count": random.randint(1, 6),
            "crew_lead": self._person(),
            "weather": random.choice(["clear", "hot", "warm", "windy", "dusty", "rainy"]),
            "temperature_c": round(random.uniform(18, 46), 1),
            "orders_served": orders_served,
            "items_sold": random.randint(0, int(duration * random.randint(25, 70))),
            "gross_sales": total,
            "average_ticket": round(total / max(1, orders_served), 2),
            "payment_breakdown": {"Mada": round(total * 0.45, 2), "Apple Pay": round(total * 0.2, 2), "Cash": round(total * 0.25, 2), "Other": round(total * 0.1, 2)},
            "currency": "SAR",
            "location_fee": location_fee,
            "fuel_cost": fuel_cost,
            "staff_cost": staff_cost,
            "net_sales_estimate": net_sales,
            "stock_remaining_percent": random.randint(10, 95),
            "waste_cost": round(random.uniform(0, 120), 2),
            "breakdown_minutes": random.choice([0, 0, 15, 30, 60]),
            "opening_odometer_km": random.randint(10000, 250000),
            "notes": random.choice(["", "Busy lunch service", "Ran out of popular item", "Left early due to weather", "Good event turnout", "Refrigerator issue reported"]),
            "status": status or random.choice(["scheduled", "scheduled", "active", "closed", "closed", "cancelled"]),
        }

    @keyword("Generate Food Truck Order")
    def generate_food_truck_order(self, truck=None, items_count=None, days_from_now=None, status=None):
        """Generates a food-truck order with items, totals, VAT, payment and pickup details.

        Arguments:
        - ``truck`` (default ``None``): Optional truck value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``truck_id``, ``truck_name``, ``location_id``, ``order_type``, ``customer_name``, ``customer_phone``, ``items``, ``items_count``, ``subtotal``, ``discount``, ``service_fee``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``order_time``, ``pickup_time``, ``queue_number``, ``promo_code``, ``cutlery_requested``, ``spicy_preference``, ``allergy_notes``, ``rating``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Food Truck Order |
        """
        truck = truck or self.generate_food_truck()
        count = int(items_count) if items_count is not None else random.randint(1, 5)
        items = [self.generate_food_truck_menu_item(truck=truck) for _ in range(count)]
        for item in items:
            item["quantity"] = random.randint(1, 3)
            item["line_total"] = round(float(item["price"]) * item["quantity"], 2)
        subtotal = round(sum(float(i["line_total"]) for i in items), 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1, 0.15]), 2)
        service_fee = round(random.uniform(0, 6), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat + service_fee, 2)
        order_dt = self._now() - timedelta(hours=random.randint(0, 72)) if days_from_now is None else self._now() + timedelta(days=int(days_from_now), hours=random.randint(-6, 6))
        return {
            "order_id": f"fto_{secrets.token_hex(5)}",
            "order_number": f"FTO-{order_dt.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "truck_id": truck.get("truck_id"),
            "truck_name": truck.get("name"),
            "location_id": f"ftloc_{secrets.token_hex(3)}",
            "order_type": random.choice(["Walk-up", "Pickup", "Event", "Catering", "Delivery"]),
            "customer_name": self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "items": items,
            "items_count": len(items),
            "subtotal": subtotal,
            "discount": discount,
            "service_fee": service_fee,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "order_time": self._iso(order_dt),
            "pickup_time": random.choice(["5 min", "10 min", "15 min", "20 min", "ASAP"]),
            "queue_number": random.randint(1, 80),
            "promo_code": random.choice([None, None, None, "TRUCK10", "LUNCH5", "COMBO15"]),
            "cutlery_requested": random.choice([True, False]),
            "spicy_preference": random.choice(["none", "mild", "medium", "hot"]),
            "allergy_notes": random.choice(["", "", "No nuts", "No dairy", "Gluten-free", "No onions"]),
            "rating": random.randint(1, 5) if random.random() < 0.3 else None,
            "status": status or random.choice(self.ORDER_STATUSES),
            "notes": random.choice(["", "Call on arrival", "No sauce", "Extra napkins", "Customer waiting at window"]),
            "created_at": self._iso(order_dt),
        }

    @keyword("Generate Food Truck Inspection")
    def generate_food_truck_inspection(self, truck=None, days_from_now=None, status=None):
        """Generates a food-truck inspection with scores, violations, temperature logs and status.

        Arguments:
        - ``truck`` (default ``None``): Optional truck value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_number``, ``truck_id``, ``truck_code``, ``truck_name``, ``owner_name``, ``city``, ``inspection_date``, ``inspection_time``, ``inspection_type``, ``authority``, ``inspector_name``, ``location``, ``score``, ``grade``, ``passed``, ``violations``, ``violations_count``, ``critical_count``, ``major_count``, ``minor_count``, ``hot_holding_temp_c``, ``cold_holding_temp_c``, ``handwash_sink_working``, ``fire_extinguisher_present``, ``gas_certificate_valid``, ``employee_certificates_valid``, ``temperature_logs_complete``, ``re_inspection_required``, ``re_inspection_date``, ``photos_count``, ``report_url``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Food Truck Inspection |
        """
        truck = truck or self.generate_food_truck()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-30, -5, 0, 1, 3, 7, 14]))
        score = random.randint(60, 100)
        grade = "A" if score >= 90 else "B" if score >= 80 else "C" if score >= 70 else "D"
        violations = []
        for area in random.sample(["Handwashing", "Temperature Control", "Food Storage", "Cleaning", "Waste Disposal", "Pest Control", "Employee Hygiene", "Labeling", "Utensils", "Water Supply"], k=random.randint(0, 4)):
            violations.append({
                "area": area,
                "severity": random.choice(["minor", "minor", "major", "critical"]) if score < 95 else "minor",
                "description": random.choice(["Not compliant at time of inspection", "Corrective action required", "Observed during review", "Documentation missing", "Equipment not clean"]),
                "corrected_on_site": random.choice([True, False]),
            })
        passed = score >= 70 and not any(v["severity"] == "critical" for v in violations)
        return {
            "inspection_id": f"ftin_{secrets.token_hex(4)}",
            "inspection_number": f"FTI-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "truck_id": truck.get("truck_id"),
            "truck_code": truck.get("truck_code"),
            "truck_name": truck.get("name"),
            "owner_name": truck.get("owner_name"),
            "city": truck.get("city"),
            "inspection_date": day.isoformat(),
            "inspection_time": random.choice(["07:30", "08:00", "09:00", "10:30", "11:00", "13:00", "15:00"]),
            "inspection_type": random.choice(["Routine", "Follow-up", "Complaint", "Permit Renewal", "Event Pre-Check"]),
            "authority": random.choice(["Municipality", "Saudi Food and Drug Authority", "Civil Defense", "Event Health Team"]),
            "inspector_name": self._person(),
            "location": random.choice(["Al Olaya Plaza", "Corniche Walkway", "Festival Grounds", "Business Park Gate 2", "University Main Gate"]),
            "score": score,
            "grade": grade,
            "passed": passed,
            "violations": violations,
            "violations_count": len(violations),
            "critical_count": sum(1 for v in violations if v["severity"] == "critical"),
            "major_count": sum(1 for v in violations if v["severity"] == "major"),
            "minor_count": sum(1 for v in violations if v["severity"] == "minor"),
            "hot_holding_temp_c": round(random.uniform(50, 72), 1),
            "cold_holding_temp_c": round(random.uniform(-18, 6), 1),
            "handwash_sink_working": random.choice([True, True, False]),
            "fire_extinguisher_present": random.choice([True, True, False]),
            "gas_certificate_valid": random.choice([True, True, False]),
            "employee_certificates_valid": random.choice([True, True, False]),
            "temperature_logs_complete": random.choice([True, True, False]),
            "re_inspection_required": not passed or random.choice([False, False, True]),
            "re_inspection_date": (day + timedelta(days=random.choice([3, 7, 14, 30]))).isoformat() if not passed or random.random() < 0.4 else None,
            "photos_count": random.randint(0, 10),
            "report_url": f"https://foodsafety.example.sa/reports/{secrets.token_hex(4)}.pdf",
            "status": status or ("completed" if day <= date.today() else random.choice(["scheduled", "scheduled", "confirmed"])),
            "notes": random.choice(["", "Owner corrected items on site", "Follow-up scheduled", "Good hygiene practices", "Fire certificate pending"]),
        }
