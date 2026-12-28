import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class RestaurantDataGenerator:
    """
    Robot Framework library for restaurant test data: menu items, tables,
    reservations, orders, kitchen tickets, reviews and staff shifts.

    Examples:
    | ${table}= | Generate Restaurant Table |
    | ${reservation}= | Generate Table Reservation | party_size=4 |
    | ${order}= | Generate Restaurant Order | table=${table} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CUISINES = ["Saudi", "Lebanese", "Egyptian", "Indian", "Italian", "Japanese", "Chinese", "Burger & Fast Food", "Seafood", "Healthy", "Cafe & Bakery", "Turkish"]
    MENU_CATEGORIES = ["Appetizers", "Soups", "Salads", "Main Courses", "Grills", "Sandwiches", "Sides", "Desserts", "Beverages", "Kids Menu"]
    DISHES = [
        "Chicken Mandi", "Lamb Kabsa", "Mixed Grill Platter", "Hummus", "Fattoush", "Moutabal", "Shish Tawook",
        "Beef Burger", "Margherita Pizza", "Pasta Alfredo", "Grilled Salmon", "Chicken Biryani", "Shawarma Plate",
        "Kunafa", "Cheesecake", "Arabic Coffee", "Mint Lemonade", "Fresh Orange Juice", "French Fries", "Mozzarella Sticks",
    ]
    TABLE_ZONES = ["Main Hall", "Family Section", "Terrace", "Private Room", "VIP Area", "Window Side", "Outdoor", "Bar"]
    RESERVATION_STATUSES = ["pending", "confirmed", "confirmed", "seated", "completed", "no_show", "cancelled"]
    ORDER_TYPES = ["Dine In", "Takeaway", "Delivery", "Room Service", "Drive Thru", "Catering"]
    ORDER_STATUSES = ["new", "preparing", "ready", "served", "completed", "completed", "cancelled", "refunded"]
    PAYMENT_METHODS = ["Mada", "Apple Pay", "STC Pay", "Cash", "Credit Card", "Voucher"]
    STAFF_ROLES = ["Waiter", "Host", "Chef", "Line Cook", "Runner", "Cashier", "Barista", "Manager"]
    OCCASIONS = ["None", "None", "Birthday", "Anniversary", "Business Dinner", "Family Gathering", "Graduation", "Eid"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(RestaurantDataGenerator.FIRST_NAMES)} {random.choice(RestaurantDataGenerator.LAST_NAMES)}"

    @keyword("Get Restaurant Cuisines")
    def get_restaurant_cuisines(self):
        """Returns supported restaurant cuisines.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Restaurant Cuisines |
        """
        return list(self.CUISINES)

    @keyword("Get Restaurant Menu Categories")
    def get_restaurant_menu_categories(self):
        """Returns supported restaurant menu categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Restaurant Menu Categories |
        """
        return list(self.MENU_CATEGORIES)

    @keyword("Generate Restaurant Menu Item")
    def generate_restaurant_menu_item(self, name=None, category=None, cuisine=None, price=None):
        """Generates a restaurant menu item with price, cost, allergens and availability.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``cuisine`` (default ``None``): Optional cuisine value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).

        Returns:
        Dictionary with keys: ``item_id``, ``sku``, ``name``, ``category``, ``cuisine``, ``description``, ``price``, ``cost``, ``currency``, ``calories``, ``preparation_minutes``, ``allergens``, ``dietary_tags``, ``spice_level``, ``is_new``, ``is_featured``, ``available``, ``stock_remaining``, ``station``, ``image_url``.

        Example:
        | ${result}= | Generate Restaurant Menu Item |
        """
        category = category or random.choice(self.MENU_CATEGORIES)
        cuisine = cuisine or random.choice(self.CUISINES)
        dish = name or random.choice(self.DISHES)
        menu_price = round(float(price), 2) if price is not None else round(random.uniform(8, 180), 2)
        return {
            "item_id": f"mi_{secrets.token_hex(4)}",
            "sku": f"MNU-{random.randint(10000, 99999)}",
            "name": dish,
            "category": category,
            "cuisine": cuisine,
            "description": f"{dish} prepared fresh with house spices",
            "price": menu_price,
            "cost": round(menu_price * random.uniform(0.25, 0.45), 2),
            "currency": "SAR",
            "calories": random.randint(80, 1200),
            "preparation_minutes": random.randint(3, 35),
            "allergens": random.sample(["Gluten", "Dairy", "Nuts", "Eggs", "Soy", "Fish", "Shellfish", "Sesame"], k=random.randint(0, 3)),
            "dietary_tags": random.sample(["Vegetarian", "Vegan", "Halal", "Gluten-Free", "Spicy", "Kid-Friendly", "Low-Calorie"], k=random.randint(0, 3)),
            "spice_level": random.choice(["none", "mild", "medium", "hot"]),
            "is_new": random.choice([False, False, False, True]),
            "is_featured": random.choice([False, False, True]),
            "available": random.choice([True, True, True, True, False]),
            "stock_remaining": random.choice([None, random.randint(0, 50)]),
            "station": random.choice(["Cold Kitchen", "Hot Kitchen", "Grill", "Fryer", "Pastry", "Beverage"]),
            "image_url": f"https://cdn.restaurant.example.com/menu/{secrets.token_hex(4)}.jpg",
        }

    @keyword("Generate Restaurant Table")
    def generate_restaurant_table(self, table_number=None, capacity=None, zone=None, status=None):
        """Generates a restaurant table with capacity, zone, server and QR code.

        Arguments:
        - ``table_number`` (default ``None``): Optional table number value; the default or a generated value is used when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``zone`` (default ``None``): Optional desk zone override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``table_id``, ``table_number``, ``qr_code``, ``capacity``, ``min_guests``, ``zone``, ``shape``, ``smoking``, ``window_view``, ``accessible``, ``high_chair_available``, ``status``, ``current_guests``, ``assigned_server``, ``reservation_id``, ``last_cleaned_at``.

        Example:
        | ${result}= | Generate Restaurant Table |
        """
        number = str(table_number) if table_number is not None else f"T{random.randint(1, 120)}"
        cap = int(capacity) if capacity is not None else random.choice([2, 2, 4, 4, 4, 6, 8, 10, 12])
        return {
            "table_id": f"tbl_{secrets.token_hex(4)}",
            "table_number": number,
            "qr_code": f"TABLE-{number}-{secrets.token_hex(3).upper()}",
            "capacity": cap,
            "min_guests": 1 if cap <= 4 else 2,
            "zone": zone or random.choice(self.TABLE_ZONES),
            "shape": random.choice(["Round", "Square", "Rectangle", "Bar"]),
            "smoking": random.choice([False, False, False, True]),
            "window_view": random.choice([False, True]),
            "accessible": random.choice([True, False]),
            "high_chair_available": random.choice([True, False]),
            "status": status or random.choice(["available", "available", "available", "occupied", "reserved", "cleaning", "out_of_service"]),
            "current_guests": random.randint(0, cap) if status == "occupied" else 0,
            "assigned_server": self._person(),
            "reservation_id": None,
            "last_cleaned_at": self._iso(self._now() - timedelta(minutes=random.randint(1, 120))),
        }

    @keyword("Generate Table Reservation")
    def generate_table_reservation(self, customer_name=None, party_size=None, days_from_today=None, time="19:30", table=None, status=None, occasion=None):
        """Generates a table reservation with date/time, party size, table and deposit.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``party_size`` (default ``None``): Optional party size value; the default or a generated value is used when omitted.
        - ``days_from_today`` (default ``None``): Optional days from today value; the default or a generated value is used when omitted.
        - ``time`` (default ``'19:30'``): Optional time value; the default or a generated value is used when omitted.
        - ``table`` (default ``None``): Optional table value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``occasion`` (default ``None``): Optional occasion value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``reservation_id``, ``confirmation_code``, ``customer_name``, ``customer_phone``, ``party_size``, ``table_id``, ``table_number``, ``zone``, ``reservation_date``, ``reservation_time``, ``start_at``, ``estimated_end_at``, ``duration_minutes``, ``occasion``, ``high_chair_needed``, ``special_requests``, ``deposit_required``, ``deposit_amount``, ``currency``, ``status``, ``created_at``, ``notes``.

        Example:
        | ${result}= | Generate Table Reservation |
        """
        table = table or self.generate_restaurant_table()
        party = int(party_size) if party_size is not None else random.randint(1, int(table.get("capacity", 4)))
        day = date.today() + timedelta(days=int(days_from_today) if days_from_today is not None else random.choice([0, 1, 2, 3, 7, 14]))
        hour, minute = (str(time).split(":") + ["00"])[:2]
        start = datetime.combine(day, datetime.strptime(f"{int(hour):02d}:{minute}", "%H:%M").time(), tzinfo=timezone.utc)
        duration = random.choice([60, 75, 90, 120])
        occasion = occasion or random.choice(self.OCCASIONS)
        return {
            "reservation_id": f"resv_{secrets.token_hex(4)}",
            "confirmation_code": f"RSV{secrets.token_hex(3).upper()}",
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "party_size": party,
            "table_id": table.get("table_id"),
            "table_number": table.get("table_number"),
            "zone": table.get("zone"),
            "reservation_date": day.isoformat(),
            "reservation_time": f"{int(hour):02d}:{minute}",
            "start_at": self._iso(start),
            "estimated_end_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "occasion": occasion,
            "high_chair_needed": party < 12 and random.choice([False, False, True]),
            "special_requests": random.choice(["", "Window table if possible", "Birthday cake at end", "Nut allergy", "Quiet corner", "Vegetarian options"]),
            "deposit_required": party >= 8 and random.choice([True, False]),
            "deposit_amount": round(random.uniform(50, 500), 2) if party >= 8 else 0.0,
            "currency": "SAR",
            "status": status or random.choice(self.RESERVATION_STATUSES),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 200))),
            "notes": random.choice(["", "VIP guest", "Repeat customer", "Arriving 15 minutes late", "Celebration"]),
        }

    @keyword("Generate Restaurant Order")
    def generate_restaurant_order(self, table=None, items_count=None, order_type=None, status=None, customer_name=None, waiter_name=None):
        """Generates a restaurant order with menu items, service charge, VAT and total.

        Arguments:
        - ``table`` (default ``None``): Optional table value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``order_type`` (default ``None``): Optional order type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``waiter_name`` (default ``None``): Optional waiter name override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``order_type``, ``table_id``, ``table_number``, ``customer_name``, ``customer_phone``, ``waiter_name``, ``items``, ``items_count``, ``total_quantity``, ``subtotal``, ``service_charge``, ``delivery_fee``, ``discount``, ``promo_code``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``status``, ``order_time``, ``estimated_ready_at``, ``notes``.

        Example:
        | ${result}= | Generate Restaurant Order |
        """
        table = table or self.generate_restaurant_table()
        order_type = order_type or random.choice(self.ORDER_TYPES)
        if order_type not in self.ORDER_TYPES:
            raise ValueError(f"Unsupported order_type '{order_type}'")
        count = int(items_count) if items_count is not None else random.randint(1, 6)
        items = []
        subtotal = 0.0
        for _ in range(count):
            menu = self.generate_restaurant_menu_item()
            qty = random.randint(1, 3)
            line = round(menu["price"] * qty, 2)
            subtotal += line
            items.append({
                "item_id": menu["item_id"],
                "name": menu["name"],
                "category": menu["category"],
                "quantity": qty,
                "unit_price": menu["price"],
                "line_total": line,
                "station": menu["station"],
                "notes": random.choice(["", "No onions", "Extra spicy", "Well done", "No sauce", "Gluten-free"]),
            })
        subtotal = round(subtotal, 2)
        service_charge = round(subtotal * 0.05, 2) if order_type == "Dine In" else 0.0
        delivery_fee = round(random.uniform(5, 25), 2) if order_type == "Delivery" else 0.0
        discount = round(subtotal * random.choice([0.0, 0.0, 0.0, 0.1, 0.15]), 2)
        vat = round((subtotal + service_charge + delivery_fee - discount) * 0.15, 2)
        total = round(subtotal + service_charge + delivery_fee - discount + vat, 2)
        now = self._now()
        return {
            "order_id": f"ord_{secrets.token_hex(5)}",
            "order_number": f"ORD-{now.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "order_type": order_type,
            "table_id": table.get("table_id") if order_type == "Dine In" else None,
            "table_number": table.get("table_number") if order_type == "Dine In" else None,
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "waiter_name": waiter_name or self._person(),
            "items": items,
            "items_count": len(items),
            "total_quantity": sum(item["quantity"] for item in items),
            "subtotal": subtotal,
            "service_charge": service_charge,
            "delivery_fee": delivery_fee,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "WELCOME10", "FAMILY15", "RAMADAN20"]),
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "status": status or random.choice(self.ORDER_STATUSES),
            "order_time": self._iso(now),
            "estimated_ready_at": self._iso(now + timedelta(minutes=random.randint(10, 45))),
            "notes": random.choice(["", "Rush order", "Allergy note: nuts", "Separate packaging", "No cutlery"]),
        }

    @keyword("Generate Kitchen Order Ticket")
    def generate_kitchen_order_ticket(self, order=None, station=None, priority=None):
        """Generates a kitchen ticket with items, due time, chef and status.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``ticket_id``, ``ticket_number``, ``order_id``, ``order_number``, ``order_type``, ``table_number``, ``station``, ``priority``, ``items``, ``items_count``, ``fired_at``, ``due_at``, ``target_minutes``, ``chef``, ``status``, ``recall_reason``, ``notes``.

        Example:
        | ${result}= | Generate Kitchen Order Ticket |
        """
        order = order or self.generate_restaurant_order()
        priority = priority or random.choice(["normal", "normal", "high", "rush"])
        fired = self._now() - timedelta(minutes=random.randint(0, 15))
        due_minutes = 10 if priority == "rush" else random.randint(12, 35)
        return {
            "ticket_id": f"kt_{secrets.token_hex(4)}",
            "ticket_number": f"K-{random.randint(1000, 9999)}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "order_type": order.get("order_type"),
            "table_number": order.get("table_number"),
            "station": station or random.choice(["Cold Kitchen", "Hot Kitchen", "Grill", "Fryer", "Pastry", "Beverage"]),
            "priority": priority,
            "items": order.get("items", []),
            "items_count": order.get("items_count", len(order.get("items", []))),
            "fired_at": self._iso(fired),
            "due_at": self._iso(fired + timedelta(minutes=due_minutes)),
            "target_minutes": due_minutes,
            "chef": self._person(),
            "status": random.choice(["queued", "preparing", "preparing", "ready", "served", "recalled"]),
            "recall_reason": random.choice([None, None, None, "Wrong dish", "Undercooked", "Missing side"]),
            "notes": random.choice(["", "Fire with appetizers", "Allergy warning", "No onions", "Extra sauce"]),
        }

    @keyword("Generate Restaurant Review")
    def generate_restaurant_review(self, customer_name=None, rating=None, order=None):
        """Generates a restaurant review with category ratings, comment and response.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``rating`` (default ``None``): Optional review/test rating override.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``review_id``, ``order_id``, ``customer_name``, ``rating``, ``food_rating``, ``service_rating``, ``ambiance_rating``, ``value_rating``, ``headline``, ``comment``, ``recommended``, ``verified_order``, ``visit_date``, ``created_at``, ``restaurant_response``, ``helpful_count``, ``status``.

        Example:
        | ${result}= | Generate Restaurant Review |
        """
        rating = int(rating) if rating is not None else random.choice([1, 2, 3, 4, 4, 5, 5, 5])
        comment_pool = {
            1: ["Very disappointing service and cold food.", "Long wait and wrong order.", "Will not return."],
            2: ["Food was okay but service was slow.", "Portions too small for the price.", "Table was not clean."],
            3: ["Average experience, nothing special.", "Good food but noisy.", "Fine for a quick meal."],
            4: ["Great food and friendly staff.", "Nice atmosphere, will visit again.", "Good value for money."],
            5: ["Excellent food and outstanding service!", "Best restaurant in town!", "Highly recommended, loved everything."],
        }
        order = order or self.generate_restaurant_order()
        return {
            "review_id": f"rev_{secrets.token_hex(4)}",
            "order_id": order.get("order_id"),
            "customer_name": customer_name or self._person(),
            "rating": rating,
            "food_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "service_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "ambiance_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "value_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "headline": random.choice(["Amazing experience", "Good but room to improve", "Will come again", "Disappointing", "Fantastic food", "Slow service"]),
            "comment": random.choice(comment_pool.get(rating, comment_pool[3])),
            "recommended": rating >= 4,
            "verified_order": random.choice([True, True, False]),
            "visit_date": (date.today() - timedelta(days=random.randint(0, 30))).isoformat(),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 30))),
            "restaurant_response": random.choice([None, None, "Thank you for your feedback!", "We are sorry for the experience and will contact you.", "We hope to see you again soon."]),
            "helpful_count": random.randint(0, 85),
            "status": random.choice(["published", "published", "pending_moderation", "flagged", "hidden"]),
        }

    @keyword("Generate Restaurant Shift Schedule")
    def generate_restaurant_shift_schedule(self, staff_name=None, role=None, shift_date=None, shift=None):
        """Generates a restaurant staff shift with hours, section and estimated tips.

        Arguments:
        - ``staff_name`` (default ``None``): Optional staff name override; a realistic value is chosen when omitted.
        - ``role`` (default ``None``): ARIA role or element role to match.
        - ``shift_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``shift`` (default ``None``): Optional shift value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``shift_id``, ``shift_date``, ``day_of_week``, ``staff_name``, ``role``, ``employee_number``, ``shift``, ``start_time``, ``end_time``, ``break_minutes``, ``expected_hours``, ``section``, ``hourly_rate``, ``estimated_tips``, ``currency``, ``overtime_approved``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Restaurant Shift Schedule |
        """
        role = role or random.choice(self.STAFF_ROLES)
        if role not in self.STAFF_ROLES:
            role = "Waiter"
        day = date.fromisoformat(str(shift_date)[:10]) if shift_date else date.today() + timedelta(days=random.randint(0, 14))
        shift = shift or random.choice(["Morning", "Evening", "Night", "Split"])
        hours_map = {"Morning": (8, 16), "Evening": (16, 24), "Night": (18, 2), "Split": (11, 23)}
        start_h, end_h = hours_map.get(shift, (9, 17))
        return {
            "shift_id": f"shf_{secrets.token_hex(4)}",
            "shift_date": day.isoformat(),
            "day_of_week": day.strftime("%A"),
            "staff_name": staff_name or self._person(),
            "role": role,
            "employee_number": f"EMP-{random.randint(1000, 9999)}",
            "shift": shift,
            "start_time": f"{start_h:02d}:00",
            "end_time": f"{end_h % 24:02d}:00",
            "break_minutes": random.choice([30, 45, 60]),
            "expected_hours": round((end_h - start_h) % 24 - 0.5, 1),
            "section": random.choice(["Main Hall", "Family Section", "Terrace", "Private Room", "Kitchen", "Bar", "Cashier"]),
            "hourly_rate": round(random.uniform(22, 60), 2),
            "estimated_tips": round(random.uniform(0, 350), 2),
            "currency": "SAR",
            "overtime_approved": random.choice([False, False, True]),
            "status": random.choice(["scheduled", "scheduled", "confirmed", "completed", "absent", "swapped"]),
            "notes": random.choice(["", "Training new staff", "Shift swap requested", "Double shift", "Weekend busy"]),
        }
