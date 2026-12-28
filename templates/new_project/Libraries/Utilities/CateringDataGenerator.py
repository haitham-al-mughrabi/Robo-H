import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CateringDataGenerator:
    """
    Robot Framework library for catering/events test data: menu items, catering
    packages, quotes, events, kitchen prep tasks and deliveries.

    Examples:
    | ${package}= | Generate Catering Package | event_type="Wedding" | guest_count=150 |
    | ${quote}= | Generate Catering Quote | package=${package} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CATEGORIES = ["Appetizers", "Main Courses", "Grills", "Rice & Biryani", "Salads", "Desserts", "Beverages", "Canapes"]
    EVENT_TYPES = ["Wedding", "Corporate Meeting", "Conference", "Birthday", "Gala Dinner", "Ramadan Iftar", "Product Launch", "Exhibition"]
    ALLERGENS = ["Gluten", "Dairy", "Nuts", "Eggs", "Soy", "Fish", "Shellfish", "Sesame"]
    DIETARY = ["Vegetarian", "Vegan", "Halal", "Gluten-Free", "Dairy-Free", "Low-Calorie"]
    DISHES = [
        "Chicken Mandi", "Lamb Kabsa", "Grilled Mixed Platter", "Beef Shawarma", "Hummus", "Fattoush",
        "Kibbeh", "Stuffed Vine Leaves", "Shrimp Tempura", "Chocolate Fountain", "Kunafa", "Fruit Platter",
        "Arabic Coffee", "Mint Lemonade", "Saffron Rice", "Grilled Halloumi", "Tabbouleh", "Babaganoush",
    ]
    STATIONS = ["Cold Kitchen", "Hot Kitchen", "Grill", "Pastry", "Beverage Bar", "Pass"]
    STATUSES = ["new", "confirmed", "preparing", "ready", "delivering", "completed", "cancelled"]
    VENUE_TYPES = ["Hotel Ballroom", "Outdoor Tent", "Conference Center", "Private Villa", "Restaurant", "Corporate Office"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Catering Menu Categories")
    def get_catering_menu_categories(self):
        """Returns supported catering menu categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Catering Menu Categories |
        """
        return list(self.CATEGORIES)

    @keyword("Get Catering Event Types")
    def get_catering_event_types(self):
        """Returns supported catering event types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Catering Event Types |
        """
        return list(self.EVENT_TYPES)

    @keyword("Generate Catering Menu Item")
    def generate_catering_menu_item(self, name=None, category=None, price=None):
        """Generates a catering menu item with price, allergens and dietary tags.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``price`` (default ``None``): Optional price override (SAR).

        Returns:
        Dictionary with keys: ``item_id``, ``name``, ``category``, ``description``, ``unit``, ``price``, ``cost``, ``currency``, ``calories_per_serving``, ``serving_size``, ``allergens``, ``dietary_tags``, ``preparation_time_minutes``, ``halal_certified``, ``available``.

        Example:
        | ${result}= | Generate Catering Menu Item |
        """
        category = category or random.choice(self.CATEGORIES)
        if category not in self.CATEGORIES:
            raise ValueError(f"Unsupported category '{category}'")
        dish = name or random.choice(self.DISHES)
        cost = round(float(price), 2) if price is not None else round(random.uniform(8, 85), 2)
        return {
            "item_id": f"cat_{secrets.token_hex(4)}",
            "name": dish,
            "category": category,
            "description": f"{dish} prepared fresh by our {category.lower()} team",
            "unit": random.choice(["per person", "per platter", "per piece", "per litre", "per tray"]),
            "price": cost,
            "cost": round(cost * random.uniform(0.35, 0.65), 2),
            "currency": "SAR",
            "calories_per_serving": random.randint(35, 650),
            "serving_size": random.choice(["1 piece", "100 g", "150 g", "200 ml", "1 cup"]),
            "allergens": random.sample(self.ALLERGENS, k=random.randint(0, 3)),
            "dietary_tags": random.sample(self.DIETARY, k=random.randint(0, 3)),
            "preparation_time_minutes": random.randint(5, 90),
            "halal_certified": True,
            "available": random.choice([True, True, True, False]),
        }

    @keyword("Generate Catering Package")
    def generate_catering_package(self, name=None, event_type=None, guest_count=None, package_tier=None):
        """Generates a per-person catering package with included menu items and totals.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``event_type`` (default ``None``): Optional event type override; a realistic value is chosen when omitted.
        - ``guest_count`` (default ``None``): Optional number of guest items; randomized when omitted.
        - ``package_tier`` (default ``None``): Optional package tier value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``package_id``, ``name``, ``event_type``, ``tier``, ``guest_count``, ``min_guests``, ``items``, ``items_count``, ``price_per_guest``, ``subtotal``, ``service_charge``, ``vat``, ``total``, ``currency``, ``deposit_required_percent``, ``deposit_amount``, ``includes_staff``, ``includes_setup``, ``duration_hours``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Catering Package |
        """
        event_type = event_type or random.choice(self.EVENT_TYPES)
        if event_type not in self.EVENT_TYPES:
            raise ValueError(f"Unsupported event_type '{event_type}'")
        tier = package_tier or random.choice(["Silver", "Gold", "Platinum", "Royal"])
        tier_multiplier = {"Silver": 1.0, "Gold": 1.35, "Platinum": 1.8, "Royal": 2.5}.get(tier, 1.0)
        guests = int(guest_count) if guest_count is not None else random.choice([20, 50, 75, 100, 150, 250, 500])
        items = []
        per_guest = 0.0
        for category in random.sample(self.CATEGORIES, k=random.randint(3, 6)):
            item = self.generate_catering_menu_item(category=category, price=round(random.uniform(8, 40) * tier_multiplier, 2))
            items.append(item)
            per_guest += item["price"]
        per_guest = round(per_guest * random.uniform(0.85, 1.0), 2)
        subtotal = round(per_guest * guests, 2)
        service_charge = round(subtotal * 0.10, 2)
        vat = round((subtotal + service_charge) * 0.15, 2)
        total = round(subtotal + service_charge + vat, 2)
        return {
            "package_id": f"pkg_{secrets.token_hex(4)}",
            "name": name or f"{tier} {event_type} Package",
            "event_type": event_type,
            "tier": tier,
            "guest_count": guests,
            "min_guests": random.choice([10, 20, 25, 50]),
            "items": items,
            "items_count": len(items),
            "price_per_guest": per_guest,
            "subtotal": subtotal,
            "service_charge": service_charge,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "deposit_required_percent": random.choice([20, 25, 30, 50]),
            "deposit_amount": round(total * 0.25, 2),
            "includes_staff": tier in ("Platinum", "Royal") or random.choice([True, False]),
            "includes_setup": True,
            "duration_hours": random.choice([3, 4, 5, 6, 8]),
            "status": random.choice(["active", "active", "active", "draft", "archived"]),
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Catering Quote")
    def generate_catering_quote(self, customer_name=None, package=None, event_type=None, guest_count=None, event_date=None, validity_days=None):
        """Generates a catering quotation with items, VAT, totals and validity dates.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``package`` (default ``None``): Optional lesson package name override.
        - ``event_type`` (default ``None``): Optional event type override; a realistic value is chosen when omitted.
        - ``guest_count`` (default ``None``): Optional number of guest items; randomized when omitted.
        - ``event_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``validity_days`` (default ``None``): Optional day offset/value for validity days; derived from today when omitted.

        Returns:
        Dictionary with keys: ``quote_id``, ``quote_number``, ``customer_name``, ``package_id``, ``package_name``, ``event_type``, ``guest_count``, ``event_date``, ``event_time``, ``venue``, ``city``, ``items``, ``subtotal``, ``service_charge``, ``vat_rate``, ``vat``, ``total``, ``currency``, ``deposit_amount``, ``valid_until``, ``validity_days``, ``payment_terms``, ``status``, ``sales_rep``, ``created_at``.

        Example:
        | ${result}= | Generate Catering Quote |
        """
        package = package or self.generate_catering_package(event_type=event_type, guest_count=guest_count)
        event_type = event_type or package.get("event_type", "Corporate Meeting")
        guests = int(guest_count) if guest_count is not None else int(package.get("guest_count", 50))
        if event_date:
            event = date.fromisoformat(str(event_date)[:10])
        else:
            event = date.today() + timedelta(days=random.randint(7, 90))
        validity = int(validity_days) if validity_days is not None else random.choice([7, 14, 30])
        items = []
        subtotal = 0.0
        for item in package.get("items", []):
            qty = guests
            line = round(float(item.get("price", 0)) * qty, 2)
            subtotal += line
            items.append({
                "item_name": item.get("name"),
                "category": item.get("category"),
                "quantity": qty,
                "unit_price": float(item.get("price", 0)),
                "line_total": line,
            })
        subtotal = round(subtotal, 2)
        service = round(subtotal * 0.10, 2)
        vat = round((subtotal + service) * 0.15, 2)
        total = round(subtotal + service + vat, 2)
        now = self._now()
        return {
            "quote_id": f"cq_{secrets.token_hex(4)}",
            "quote_number": f"CQ-{now.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name or random.choice(["شركة النور للتقنية", "مؤسسة الرياض للتجارة", "Al Noor Events", "Gulf Conference Center"]),
            "package_id": package.get("package_id"),
            "package_name": package.get("name"),
            "event_type": event_type,
            "guest_count": guests,
            "event_date": event.isoformat(),
            "event_time": random.choice(["12:00", "14:00", "18:00", "19:30", "20:00"]),
            "venue": f"{random.choice(self.VENUE_TYPES)} - {random.choice(self.CITIES)}",
            "city": random.choice(self.CITIES),
            "items": items,
            "subtotal": subtotal,
            "service_charge": service,
            "vat_rate": 0.15,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "deposit_amount": round(total * 0.25, 2),
            "valid_until": (now.date() + timedelta(days=validity)).isoformat(),
            "validity_days": validity,
            "payment_terms": random.choice(["50% deposit, balance on event day", "Net 15", "Net 30", "Full payment 7 days before event"]),
            "status": random.choice(["draft", "sent", "sent", "accepted", "rejected", "expired"]),
            "sales_rep": f"rep_{secrets.token_hex(3)}",
            "created_at": self._iso(now),
        }

    @keyword("Generate Catering Event")
    def generate_catering_event(self, customer_name=None, package=None, guest_count=None, status=None):
        """Generates a booked catering event with timeline, staff and venue details.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``package`` (default ``None``): Optional lesson package name override.
        - ``guest_count`` (default ``None``): Optional number of guest items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``event_id``, ``booking_reference``, ``event_name``, ``customer_name``, ``event_type``, ``package_id``, ``guest_count``, ``event_date``, ``event_time``, ``duration_hours``, ``setup_start_time``, ``venue_name``, ``venue_type``, ``city``, ``address``, ``staff_count``, ``chefs_count``, ``tables_count``, ``equipment``, ``total``, ``currency``, ``status``, ``contact_phone``, ``created_at``.

        Example:
        | ${result}= | Generate Catering Event |
        """
        package = package or self.generate_catering_package(guest_count=guest_count)
        guests = int(guest_count) if guest_count is not None else int(package.get("guest_count", 50))
        event_day = date.today() + timedelta(days=random.randint(-10, 120))
        start_hour = random.choice([11, 12, 13, 17, 18, 19, 20])
        start_time = f"{start_hour:02d}:{random.choice(['00', '30'])}"
        duration = random.choice([3, 4, 5, 6, 8])
        setup_hours = random.choice([2, 3, 4])
        return {
            "event_id": f"evt_{secrets.token_hex(4)}",
            "booking_reference": f"BK-{random.randint(100000, 999999)}",
            "event_name": f"{package.get('name', 'Catering')} - {customer_name or random.choice(['Al Noor Group', 'Riyadh Chamber', 'Gulf Tech'])}",
            "customer_name": customer_name or random.choice(["Al Noor Group", "Riyadh Chamber", "Gulf Tech", "Desert Events"]),
            "event_type": package.get("event_type", random.choice(self.EVENT_TYPES)),
            "package_id": package.get("package_id"),
            "guest_count": guests,
            "event_date": event_day.isoformat(),
            "event_time": start_time,
            "duration_hours": duration,
            "setup_start_time": f"{max(6, start_hour - setup_hours):02d}:00",
            "venue_name": random.choice(["Riyadh Marriott Ballroom", "King Fahd Conference Center", "AlUla Events Tent", "Jeddah Hilton Hall", "Dammam Exhibition Center"]),
            "venue_type": random.choice(self.VENUE_TYPES),
            "city": random.choice(self.CITIES),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Corniche Road', 'King Abdullah Road'])}, {random.choice(self.CITIES)}",
            "staff_count": max(2, guests // random.randint(8, 15)),
            "chefs_count": max(1, guests // random.randint(25, 60)),
            "tables_count": max(1, guests // random.randint(8, 12)),
            "equipment": random.sample(["Chafing dishes", "Serving staff", "Buffet setup", "Tableware", "Beverage station", "Dessert corner", "Lighting"], k=random.randint(2, 5)),
            "total": float(package.get("total", 0)),
            "currency": "SAR",
            "status": status or random.choice(self.STATUSES),
            "contact_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 60))),
        }

    @keyword("Generate Kitchen Prep Task")
    def generate_kitchen_prep_task(self, event=None, dish=None, quantity=None, station=None):
        """Generates a kitchen preparation task with timing, temperature and chef.

        Arguments:
        - ``event`` (default ``None``): Optional event value; the default or a generated value is used when omitted.
        - ``dish`` (default ``None``): Optional dish value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``task_id``, ``event_id``, ``event_name``, ``dish``, ``station``, ``quantity``, ``unit``, ``assigned_chef``, ``priority``, ``start_at``, ``due_at``, ``estimated_minutes``, ``storage_temperature_c``, ``allergen_check_required``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Kitchen Prep Task |
        """
        event = event or self.generate_catering_event()
        guests = int(event.get("guest_count", 50))
        dish = dish or random.choice(self.DISHES)
        qty = int(quantity) if quantity is not None else guests
        station = station or random.choice(self.STATIONS)
        start = self._now() + timedelta(hours=random.randint(1, 24))
        duration = random.randint(30, 240)
        return {
            "task_id": f"prep_{secrets.token_hex(4)}",
            "event_id": event.get("event_id"),
            "event_name": event.get("event_name"),
            "dish": dish,
            "station": station,
            "quantity": qty,
            "unit": random.choice(["portions", "trays", "pieces", "litres"]),
            "assigned_chef": f"chef_{secrets.token_hex(3)}",
            "priority": random.choice(["normal", "normal", "high", "urgent"]),
            "start_at": self._iso(start),
            "due_at": self._iso(start + timedelta(minutes=duration)),
            "estimated_minutes": duration,
            "storage_temperature_c": random.choice([4, 5, 8, -18, 60, 65]),
            "allergen_check_required": random.choice([True, True, False]),
            "status": random.choice(["pending", "pending", "in_progress", "done", "hold"]),
            "notes": random.choice(["", "Prepare in separate allergen area", "Check temperature before service", "Use halal-certified ingredients"]),
        }

    @keyword("Generate Catering Delivery")
    def generate_catering_delivery(self, event=None, driver_name=None, status=None):
        """Generates a catering delivery record with window, vehicle and temperature log.

        Arguments:
        - ``event`` (default ``None``): Optional event value; the default or a generated value is used when omitted.
        - ``driver_name`` (default ``None``): Optional driver name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``delivery_id``, ``event_id``, ``event_name``, ``customer_name``, ``venue_name``, ``delivery_address``, ``city``, ``driver_name``, ``driver_phone``, ``vehicle``, ``dispatch_at``, ``window_minutes``, ``window_start``, ``window_end``, ``crates_count``, ``hot_boxes_count``, ``temperature_on_dispatch_c``, ``temperature_on_arrival_c``, ``status``, ``proof_of_delivery``, ``notes``.

        Example:
        | ${result}= | Generate Catering Delivery |
        """
        event = event or self.generate_catering_event()
        dispatch = self._now() + timedelta(hours=random.randint(1, 72))
        window = random.choice([30, 45, 60, 90])
        return {
            "delivery_id": f"dlv_{secrets.token_hex(4)}",
            "event_id": event.get("event_id"),
            "event_name": event.get("event_name"),
            "customer_name": event.get("customer_name"),
            "venue_name": event.get("venue_name"),
            "delivery_address": event.get("address"),
            "city": event.get("city"),
            "driver_name": driver_name or f"{random.choice(['Ahmed', 'Khalid', 'Omar', 'Faisal'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "driver_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "vehicle": random.choice(["Refrigerated Van 1", "Refrigerated Van 2", "Catering Truck A", "Insulated Pickup"]),
            "dispatch_at": self._iso(dispatch),
            "window_minutes": window,
            "window_start": self._iso(dispatch),
            "window_end": self._iso(dispatch + timedelta(minutes=window)),
            "crates_count": random.randint(2, 30),
            "hot_boxes_count": random.randint(1, 15),
            "temperature_on_dispatch_c": round(random.uniform(0, 8), 1),
            "temperature_on_arrival_c": round(random.uniform(0, 8), 1),
            "status": status or random.choice(["scheduled", "loading", "in_transit", "delivered", "delivered", "failed"]),
            "proof_of_delivery": random.choice([True, True, False]),
            "notes": random.choice(["", "Use service entrance", "Call on arrival", "Keep dessert separate"]),
        }

    @keyword("Generate Catering Staff Assignment")
    def generate_catering_staff_assignment(self, event=None, role=None):
        """Generates a staff assignment for a catering event.

        Arguments:
        - ``event`` (default ``None``): Optional event value; the default or a generated value is used when omitted.
        - ``role`` (default ``None``): ARIA role or element role to match.

        Returns:
        Dictionary with keys: ``assignment_id``, ``event_id``, ``event_name``, ``staff_name``, ``role``, ``shift_start``, ``shift_end``, ``shift_hours``, ``hourly_rate``, ``total_pay``, ``currency``, ``uniform_issued``, ``food_handling_certified``, ``status``.

        Example:
        | ${result}= | Generate Catering Staff Assignment |
        """
        event = event or self.generate_catering_event()
        roles = ["Event Manager", "Captain", "Server", "Chef", "Sous Chef", "Bartender", "Host", "Cleaning Crew"]
        role = role or random.choice(roles)
        shift_hours = random.choice([4, 6, 8, 10])
        start = self._now() + timedelta(days=random.randint(0, 30), hours=random.randint(1, 10))
        return {
            "assignment_id": f"stf_{secrets.token_hex(4)}",
            "event_id": event.get("event_id"),
            "event_name": event.get("event_name"),
            "staff_name": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla', 'Faisal', 'Reem'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi', 'Al-Ghamdi', 'Al-Zahrani'])}",
            "role": role,
            "shift_start": self._iso(start),
            "shift_end": self._iso(start + timedelta(hours=shift_hours)),
            "shift_hours": shift_hours,
            "hourly_rate": round(random.uniform(25, 90), 2),
            "total_pay": round(shift_hours * random.uniform(25, 90), 2),
            "currency": "SAR",
            "uniform_issued": random.choice([True, True, False]),
            "food_handling_certified": random.choice([True, True, False]),
            "status": random.choice(["assigned", "assigned", "confirmed", "checked_in", "absent"]),
        }
