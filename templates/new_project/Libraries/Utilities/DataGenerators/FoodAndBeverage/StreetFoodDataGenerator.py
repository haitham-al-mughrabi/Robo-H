import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class StreetFoodDataGenerator:
    """
    Robot Framework library for street-food test data: vendors, carts, menu
    items, pitches, permits, inspections, orders, event bookings, reviews and
    invoices.

    Generators are dynamic, derive item margins, order totals and inspection
    results from parent records and accept explicit optional arguments plus an
    ``overrides`` dictionary.

    Examples:
    | ${vendor}= | Generate Street Food Vendor | city=Riyadh |
    | ${item}= | Generate Street Food Menu Item | price=18 |
    | ${order}= | Generate Street Food Order | quantity=3 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    STALL_TYPES = ["Food Cart", "Food Truck", "Mobile Trailer", "Street Kiosk", "Pop-Up Stall", "Bicycle Cart", "Container Kitchen", "Night Market Booth"]
    CUISINES = ["Shawarma", "Falafel", "Grilled Meat", "Crepes", "Corn", "Chicken Rice", "Samosas", "Fruit Juice", "Waffles", "Falooda", "Koshari", "Coffee"]
    PITCH_TYPES = ["Street Corner", "Park Entrance", "Corniche Walkway", "Market Lane", "Festival Ground", "Beach Road", "University Gate", "Industrial Area"]
    PERMIT_TYPES = ["Street Vending Permit", "Food Handling Permit", "Mobile Vendor Permit", "Event Permit", "Night Market Permit", "Cart Registration"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Abha"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Corniche", "Old Town", "Downtown"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    VENDOR_NAMES = ["Street Bites", "Al Noor Cart", "Desert Flavors", "Corn Corner", "Shawarma King", "Night Snacks", "Mama's Kitchen", "Falafel House", "Sip & Go"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(StreetFoodDataGenerator.FIRST_NAMES)} {random.choice(StreetFoodDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Street Food Stall Types")
    def get_street_food_stall_types(self):
        """Returns supported street-food stall types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Street Food Stall Types |
        """
        return list(self.STALL_TYPES)

    @keyword("Get Street Food Cuisine Types")
    def get_street_food_cuisine_types(self):
        """Returns supported street-food cuisine types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Street Food Cuisine Types |
        """
        return list(self.CUISINES)

    @keyword("Generate Street Food Vendor")
    def generate_street_food_vendor(self, name=None, city=None, stall_type=None, cuisine=None, status=None, overrides=None):
        """Generates a street-food vendor with stall type, cuisine, permit, hygiene rating and prices.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``stall_type`` (default ``None``): Optional stall type override; a realistic value is chosen when omitted.
        - ``cuisine`` (default ``None``): Optional cuisine value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``vendor_id``, ``vendor_code``, ``name``, ``owner_name``, ``city``, ``district``, ``stall_type``, ``cuisine``, ``menu_specialties``, ``phone``, ``email``, ``instagram_handle``, ``cart_count``, ``staff_count``, ``working_days``, ``opening_hours``, ``permit_number``, ``permit_expiry``, ``hygiene_rating``, ``avg_item_price``, ``min_order``, ``avg_daily_sales``, ``delivery_available``, ``card_payments``, ``halal_certified``, ``vegan_options``, ``seating_available``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Street Food Vendor |
        """
        city = city or random.choice(self.CITIES)
        stall_type = stall_type or random.choice(self.STALL_TYPES)
        cuisine = cuisine or random.choice(self.CUISINES)
        name = name or f"{random.choice(self.VENDOR_NAMES)} {city}"
        record = {
            "vendor_id": f"sfv_{secrets.token_hex(4)}",
            "vendor_code": f"SFV-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "stall_type": stall_type,
            "cuisine": cuisine,
            "menu_specialties": random.sample([c for c in self.CUISINES if c != cuisine], k=min(len([c for c in self.CUISINES if c != cuisine]), random.randint(1, 3))) + [cuisine],
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"vendor_{secrets.token_hex(3)}@streetfood.example.sa",
            "instagram_handle": f"@{name.split()[0].lower()}_{random.randint(10, 99)}",
            "cart_count": random.randint(1, 6),
            "staff_count": random.randint(1, 12),
            "working_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(4, 6)),
            "opening_hours": random.choice(["16:00-23:00", "18:00-02:00", "11:00-23:00", "07:00-14:00", "19:00-01:00"]),
            "permit_number": f"PERMIT-{random.randint(100000, 999999)}",
            "permit_expiry": self._date_from_days(random.randint(30, 700)).isoformat(),
            "hygiene_rating": random.choice(["A", "A", "A", "B", "B", "C"]),
            "avg_item_price": round(random.uniform(8, 45), 2),
            "min_order": round(random.choice([10, 15, 20, 30]), 2),
            "avg_daily_sales": random.randint(30, 500),
            "delivery_available": random.choice([True, True, False]),
            "card_payments": random.choice([True, True, False]),
            "halal_certified": True,
            "vegan_options": random.choice([True, False]),
            "seating_available": random.choice([False, False, True]),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 2500),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "closed", "seasonal", "suspended"]),
            "notes": random.choice(["", "Late-night favorite", "Popular with students", "Cash and card", "Family recipe"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Street Food Cart")
    def generate_street_food_cart(self, vendor=None, cart_type=None, status=None, overrides=None):
        """Generates a food cart with equipment, dimensions, power, water, value and inspection dates.

        Arguments:
        - ``vendor`` (default ``None``): Optional vendor record to link or reuse.
        - ``cart_type`` (default ``None``): Optional cart type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``cart_id``, ``cart_code``, ``vendor_id``, ``vendor_name``, ``cart_type``, ``name``, ``manufacturer``, ``year``, ``length_m``, ``width_m``, ``height_m``, ``weight_kg``, ``equipment``, ``power_source``, ``power_watts``, ``water_tank_liters``, ``gas_cylinders``, ``purchase_price``, ``market_value``, ``last_inspection_date``, ``next_inspection_date``, ``inspection_passed``, ``insurance_expiry``, ``vendor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Street Food Cart |
        """
        vendor = vendor or self.generate_street_food_vendor()
        cart_type = cart_type or vendor.get("stall_type", random.choice(self.STALL_TYPES))
        last_inspected = self._now().date() - timedelta(days=random.randint(5, 200))
        price = round(random.uniform(2500, 35000), 2)
        record = {
            "cart_id": f"sfc_{secrets.token_hex(4)}",
            "cart_code": f"CART-{random.randint(1000, 9999)}",
            "vendor_id": vendor.get("vendor_id"),
            "vendor_name": vendor.get("name"),
            "cart_type": cart_type,
            "name": f"{cart_type} {random.randint(1, 99)}",
            "manufacturer": random.choice(["Custom Build", "Gulf Trailers", "FoodCart Pro", "Mobile Kitchen Co", "Local Workshop"]),
            "year": random.randint(2015, 2026),
            "length_m": round(random.uniform(1.5, 6.0), 1),
            "width_m": round(random.uniform(1.0, 2.5), 1),
            "height_m": round(random.uniform(1.8, 2.8), 1),
            "weight_kg": random.randint(150, 1800),
            "equipment": random.sample(["Grill", "Griddle", "Fryer", "Shawarma Rotisserie", "Crepe Maker", "Coffee Machine", "Blender", "Warmer", "Water Tank", "Generator"], k=random.randint(3, 6)),
            "power_source": random.choice(["Generator", "Battery", "Electric Hookup", "Gas", "Hybrid"]),
            "power_watts": random.choice([2000, 3500, 5000, 8000, 12000]),
            "water_tank_liters": random.choice([20, 40, 60, 100, 150]),
            "gas_cylinders": random.randint(0, 4),
            "purchase_price": price,
            "market_value": round(price * random.uniform(0.7, 1.2), 2),
            "last_inspection_date": last_inspected.isoformat(),
            "next_inspection_date": (last_inspected + timedelta(days=random.choice([30, 90, 180]))).isoformat(),
            "inspection_passed": random.choice([True, True, False]),
            "insurance_expiry": self._date_from_days(random.randint(30, 500)).isoformat(),
            "vendor": vendor,
            "currency": vendor.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "in_use", "parked", "maintenance", "retired"]),
            "notes": random.choice(["", "New generator", "Needs gas refill", "Recently inspected", "Custom signage"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Street Food Menu Item")
    def generate_street_food_menu_item(self, vendor=None, name=None, cuisine=None, price=None, status=None, overrides=None):
        """Generates a menu item with category, cost, margin, prep time and popularity.

        Arguments:
        - ``vendor`` (default ``None``): Optional vendor record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``cuisine`` (default ``None``): Optional cuisine value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``item_id``, ``item_code``, ``vendor_id``, ``vendor_name``, ``name``, ``cuisine``, ``category``, ``description``, ``serving_size``, ``price``, ``cost``, ``gross_margin``, ``gross_margin_percent``, ``prep_minutes``, ``calories``, ``spicy_level``, ``vegetarian``, ``vegan``, ``gluten_free``, ``allergens``, ``popular``, ``units_sold_today``, ``vendor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Street Food Menu Item |
        """
        vendor = vendor or self.generate_street_food_vendor()
        cuisine = cuisine or vendor.get("cuisine", random.choice(self.CUISINES))
        name = name or f"{cuisine} {random.choice(['Classic', 'Special', 'Combo', 'Box', 'Wrap', 'Plate', 'Cup'])}"
        unit_price = round(float(price) if price is not None else random.uniform(8, 45), 2)
        cost = round(unit_price * random.uniform(0.28, 0.55), 2)
        record = {
            "item_id": f"sfi_{secrets.token_hex(4)}",
            "item_code": f"ITEM-{random.randint(1000, 9999)}",
            "vendor_id": vendor.get("vendor_id"),
            "vendor_name": vendor.get("name"),
            "name": name,
            "cuisine": cuisine,
            "category": random.choice(["Main", "Snack", "Side", "Drink", "Dessert", "Combo", "Breakfast"]),
            "description": random.choice(["Freshly prepared daily", "Street-style recipe", "Served hot", "Family favorite", "Spicy option available"]),
            "serving_size": random.choice(["Small", "Regular", "Large", "Family", "Single"]),
            "price": unit_price,
            "cost": cost,
            "gross_margin": round(unit_price - cost, 2),
            "gross_margin_percent": round((unit_price - cost) / max(0.01, unit_price) * 100.0, 1),
            "prep_minutes": random.randint(2, 25),
            "calories": random.randint(120, 950),
            "spicy_level": random.choice(["None", "Mild", "Medium", "Hot"]),
            "vegetarian": random.choice([True, False]),
            "vegan": random.choice([False, False, True]),
            "gluten_free": random.choice([False, False, True]),
            "allergens": random.sample(["Gluten", "Dairy", "Eggs", "Nuts", "Sesame", "Soy"], k=random.randint(0, 3)),
            "popular": random.choice([True, True, False]),
            "units_sold_today": random.randint(0, 250),
            "vendor": vendor,
            "currency": vendor.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "available", "limited", "sold_out", "seasonal", "inactive"]),
            "notes": random.choice(["", "Best seller", "New recipe", "Kid favorite", "Spicy upon request"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Street Food Pitch")
    def generate_street_food_pitch(self, city=None, area=None, pitch_type=None, status=None, overrides=None):
        """Generates a street-food pitch/location with size, fee, utilities, slots and status.

        Arguments:
        - ``city`` (default ``None``): Optional city name override.
        - ``area`` (default ``None``): Optional area value; the default or a generated value is used when omitted.
        - ``pitch_type`` (default ``None``): Optional pitch type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``pitch_id``, ``pitch_code``, ``name``, ``city``, ``area``, ``pitch_type``, ``address``, ``size_sqm``, ``max_carts``, ``daily_fee``, ``monthly_fee``, ``power_available``, ``water_available``, ``covered``, ``near_parking``, ``foot_traffic``, ``available_slots``, ``total_slots``, ``operating_hours``, ``managed_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Street Food Pitch |
        """
        city = city or random.choice(self.CITIES)
        area = area or random.choice(self.DISTRICTS)
        pitch_type = pitch_type or random.choice(self.PITCH_TYPES)
        record = {
            "pitch_id": f"sfp_{secrets.token_hex(4)}",
            "pitch_code": f"PITCH-{city[:3].upper()}-{random.randint(100, 999)}",
            "name": f"{area} {pitch_type}",
            "city": city,
            "area": area,
            "pitch_type": pitch_type,
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Corniche Road', 'Market Street'])}, {area}, {city}",
            "size_sqm": round(random.uniform(6, 60), 1),
            "max_carts": random.randint(1, 12),
            "daily_fee": round(random.uniform(50, 450), 2),
            "monthly_fee": round(random.uniform(900, 8000), 2),
            "power_available": random.choice([True, True, False]),
            "water_available": random.choice([True, True, False]),
            "covered": random.choice([False, False, True]),
            "near_parking": random.choice([True, True, False]),
            "foot_traffic": random.choice(["Low", "Medium", "High", "Very High"]),
            "available_slots": random.randint(0, 20),
            "total_slots": random.randint(5, 40),
            "operating_hours": random.choice(["16:00-23:00", "18:00-01:00", "10:00-22:00", "24 hours"]),
            "managed_by": random.choice(["Municipality", "Private Landowner", "Market Operator", "Event Organizer"]),
            "status": status or random.choice(["available", "available", "available", "limited", "full", "closed", "seasonal"]),
            "notes": random.choice(["", "High foot traffic", "Power included", "Near park", "Night market area"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Street Food Permit")
    def generate_street_food_permit(self, vendor=None, permit_type=None, issue_date=None, status=None, overrides=None):
        """Generates a street-food permit with type, authority, validity, fees, VAT and total.

        Arguments:
        - ``vendor`` (default ``None``): Optional vendor record to link or reuse.
        - ``permit_type`` (default ``None``): Optional permit type override; a realistic value is chosen when omitted.
        - ``issue_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``permit_id``, ``permit_number``, ``vendor_id``, ``vendor_name``, ``city``, ``permit_type``, ``issuing_authority``, ``issue_date``, ``expiry_date``, ``duration_days``, ``permit_fee``, ``vat_amount``, ``total``, ``inspection_required``, ``inspection_passed``, ``documents_required``, ``vendor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Street Food Permit |
        """
        vendor = vendor or self.generate_street_food_vendor()
        permit_type = permit_type or random.choice(self.PERMIT_TYPES)
        day = date.fromisoformat(str(issue_date)) if issue_date else self._date_from_days(0)
        duration = random.choice([30, 90, 180, 365])
        fee = round(random.uniform(150, 1500), 2)
        vat = round(fee * 0.15, 2)
        record = {
            "permit_id": f"sfpm_{secrets.token_hex(4)}",
            "permit_number": f"SFP-{random.randint(100000, 999999)}",
            "vendor_id": vendor.get("vendor_id"),
            "vendor_name": vendor.get("name"),
            "city": vendor.get("city"),
            "permit_type": permit_type,
            "issuing_authority": random.choice(["Municipality", "Food Safety Authority", "Ministry of Commerce", "Market Authority"]),
            "issue_date": day.isoformat(),
            "expiry_date": (day + timedelta(days=duration)).isoformat(),
            "duration_days": duration,
            "permit_fee": fee,
            "vat_amount": vat,
            "total": round(fee + vat, 2),
            "inspection_required": random.choice([True, True, False]),
            "inspection_passed": random.choice([True, True, False]),
            "documents_required": random.sample(["Commercial registration", "ID copy", "Cart photos", "Food safety certificate", "Site map", "Insurance"], k=random.randint(2, 4)),
            "vendor": vendor,
            "currency": vendor.get("currency", "SAR"),
            "status": status or random.choice(["applied", "under_review", "approved", "active", "active", "expired", "suspended"]),
            "notes": random.choice(["", "Renewal reminder sent", "Inspection booked", "Permit card issued", "Documents complete"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Street Food Inspection")
    def generate_street_food_inspection(self, vendor=None, inspector=None, inspection_date=None, status=None, overrides=None):
        """Generates a hygiene inspection with score, violations, result and next inspection date.

        Arguments:
        - ``vendor`` (default ``None``): Optional vendor record to link or reuse.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``vendor_id``, ``vendor_name``, ``inspector_name``, ``date``, ``inspection_type``, ``score``, ``violations_count``, ``violations``, ``critical_violations``, ``temperature_ok``, ``hygiene_rating``, ``result``, ``corrective_deadline``, ``reinspection_required``, ``vendor``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Street Food Inspection |
        """
        vendor = vendor or self.generate_street_food_vendor()
        day = date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0)
        violations = random.randint(0, 7)
        score = max(0, 100 - violations * random.randint(5, 12))
        record = {
            "inspection_id": f"sfq_{secrets.token_hex(4)}",
            "inspection_code": f"INSP-ST-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "vendor_id": vendor.get("vendor_id"),
            "vendor_name": vendor.get("name"),
            "inspector_name": inspector or self._person(),
            "date": day.isoformat(),
            "inspection_type": random.choice(["Routine", "Complaint", "Follow-up", "Permit Renewal", "Random", "Event"]),
            "score": score,
            "violations_count": violations,
            "violations": random.sample(["No gloves", "Temperature control", "Dirty surface", "Expired permit", "Handwashing station", "Waste storage", "Food labeling", "Pest control"], k=min(violations, 8)),
            "critical_violations": random.randint(0, min(2, violations)),
            "temperature_ok": random.choice([True, True, False]),
            "hygiene_rating": "A" if score >= 90 else ("B" if score >= 75 else ("C" if score >= 60 else "D")),
            "result": "pass" if score >= 75 else ("conditional" if score >= 60 else "fail"),
            "corrective_deadline": (day + timedelta(days=random.choice([3, 7, 14]))).isoformat(),
            "reinspection_required": score < 75,
            "vendor": vendor,
            "status": status or random.choice(["scheduled", "completed", "completed", "passed", "failed", "reinspection_due"]),
            "notes": random.choice(["", "Owner briefed", "Minor issues corrected", "Follow-up booked", "Rating updated"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Street Food Order")
    def generate_street_food_order(self, vendor=None, item=None, quantity=None, order_date=None, status=None, overrides=None):
        """Generates a customer order with quantity, subtotal, discount, VAT and total.

        Arguments:
        - ``vendor`` (default ``None``): Optional vendor record to link or reuse.
        - ``item`` (default ``None``): Optional item value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``vendor_id``, ``vendor_name``, ``item_id``, ``item_name``, ``cuisine``, ``quantity``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``customer_name``, ``order_date``, ``order_time``, ``channel``, ``payment_method``, ``spicy``, ``takeaway``, ``vendor``, ``item``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Street Food Order |
        """
        vendor = vendor or self.generate_street_food_vendor()
        item = item or self.generate_street_food_menu_item(vendor=vendor)
        qty = int(quantity) if quantity is not None else random.randint(1, 6)
        day = date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0)
        unit = float(item.get("price", 20.0))
        subtotal = round(unit * qty, 2)
        discount_pct = 10 if qty >= 4 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "order_id": f"sfso_{secrets.token_hex(4)}",
            "order_number": f"SFO-{random.randint(100000, 999999)}",
            "vendor_id": vendor.get("vendor_id"),
            "vendor_name": vendor.get("name"),
            "item_id": item.get("item_id"),
            "item_name": item.get("name"),
            "cuisine": item.get("cuisine"),
            "quantity": qty,
            "unit_price": unit,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "customer_name": self._person(),
            "order_date": day.isoformat(),
            "order_time": f"{random.randint(17, 23):02d}:{random.choice(['00', '10', '20', '30', '40', '50'])}",
            "channel": random.choice(["Walk-up", "Phone", "App", "Delivery Platform", "Pre-order"]),
            "payment_method": random.choice(["Cash", "Card", "Apple Pay", "Wallet"]),
            "spicy": random.choice([False, True]),
            "takeaway": random.choice([True, True, False]),
            "vendor": vendor,
            "item": item,
            "currency": vendor.get("currency", "SAR"),
            "status": status or random.choice(["pending", "preparing", "ready", "completed", "completed", "cancelled", "refunded"]),
            "notes": random.choice(["", "Extra sauce", "No onions", "Customer waiting", "Large order"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Street Food Event Booking")
    def generate_street_food_event_booking(self, vendor=None, event_name=None, event_date=None, hours=None, status=None, overrides=None):
        """Generates an event booking with hours, expected customers, fee, deposit, VAT and total.

        Arguments:
        - ``vendor`` (default ``None``): Optional vendor record to link or reuse.
        - ``event_name`` (default ``None``): JavaScript event name to dispatch (for example ``click``).
        - ``event_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``vendor_id``, ``vendor_name``, ``event_name``, ``event_date``, ``start_time``, ``hours``, ``location``, ``expected_customers``, ``booking_fee``, ``deposit``, ``vat_amount``, ``total``, ``balance_due``, ``power_provided``, ``water_provided``, ``table_provided``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Street Food Event Booking |
        """
        vendor = vendor or self.generate_street_food_vendor()
        event_name = event_name or random.choice(["Night Market", "Food Festival", "Corporate Event", "School Fair", "Corniche Festival", "Weekend Market", "Sports Event"])
        day = date.fromisoformat(str(event_date)) if event_date else self._date_from_days(None)
        duration = float(hours) if hours is not None else random.choice([4, 6, 8, 10, 12])
        customers = random.randint(50, 1500)
        fee = round(random.uniform(300, 2500), 2)
        deposit = round(fee * 0.3, 2)
        vat = round(fee * 0.15, 2)
        record = {
            "booking_id": f"sfeb_{secrets.token_hex(4)}",
            "booking_reference": f"EVT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "vendor_id": vendor.get("vendor_id"),
            "vendor_name": vendor.get("name"),
            "event_name": event_name,
            "event_date": day.isoformat(),
            "start_time": random.choice(["10:00", "12:00", "16:00", "17:00", "18:00"]),
            "hours": duration,
            "location": random.choice(["Festival Ground", "Corniche", "Convention Center", "Park", "Mall Courtyard", "Waterfront"]),
            "expected_customers": customers,
            "booking_fee": fee,
            "deposit": deposit,
            "vat_amount": vat,
            "total": round(fee + vat, 2),
            "balance_due": round(fee + vat - deposit, 2),
            "power_provided": random.choice([True, True, False]),
            "water_provided": random.choice([True, True, False]),
            "table_provided": random.choice([True, False]),
            "currency": vendor.get("currency", "SAR"),
            "status": status or random.choice(["inquiry", "pending", "confirmed", "confirmed", "completed", "cancelled"]),
            "notes": random.choice(["", "Deposit paid", "Power needed", "Corner pitch assigned", "High foot traffic"]),
        }
        record["vendor"] = vendor
        return self._merge_overrides(record, overrides)

    @keyword("Generate Street Food Review")
    def generate_street_food_review(self, vendor=None, customer_name=None, rating=None, review_date=None, status=None, overrides=None):
        """Generates a customer review with rating, comment, order amount and date.

        Arguments:
        - ``vendor`` (default ``None``): Optional vendor record to link or reuse.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``rating`` (default ``None``): Optional review/test rating override.
        - ``review_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``review_id``, ``vendor_id``, ``vendor_name``, ``customer_name``, ``rating``, ``title``, ``comment``, ``date``, ``order_amount``, ``recommended``, ``verified_purchase``, ``vendor_replied``, ``helpful_votes``, ``vendor``, ``status``.

        Example:
        | ${result}= | Generate Street Food Review |
        """
        vendor = vendor or self.generate_street_food_vendor()
        customer_name = customer_name or self._person()
        score = int(rating) if rating is not None else random.randint(1, 5)
        day = date.fromisoformat(str(review_date)) if review_date else self._date_from_days(-random.randint(0, 30))
        record = {
            "review_id": f"sfr_{secrets.token_hex(4)}",
            "vendor_id": vendor.get("vendor_id"),
            "vendor_name": vendor.get("name"),
            "customer_name": customer_name,
            "rating": score,
            "title": random.choice(["Great taste", "Quick bite", "Value for money", "Will come back", "Needs improvement", "Late night favorite"]),
            "comment": random.choice(["Excellent flavor and fast service.", "Good portion size for the price.", "Long wait but worth it.", "Friendly staff and fresh food.", "Too salty for my taste.", "Best street food in the area."]),
            "date": day.isoformat(),
            "order_amount": round(random.uniform(10, 180), 2),
            "recommended": score >= 4,
            "verified_purchase": random.choice([True, True, False]),
            "vendor_replied": random.choice([False, False, True]),
            "helpful_votes": random.randint(0, 80),
            "vendor": vendor,
            "status": status or random.choice(["published", "published", "published", "pending", "hidden", "flagged"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Street Food Vendor Invoice")
    def generate_street_food_vendor_invoice(self, vendor=None, booking=None, permit=None, pitch_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled street-food invoice from event bookings, permits and pitch fees.

        Arguments:
        - ``vendor`` (default ``None``): Optional vendor record to link or reuse.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``permit`` (default ``None``): Optional permit record to link or reuse.
        - ``pitch_fee`` (default ``None``): Optional pitch fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``vendor_id``, ``vendor_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``vendor``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Street Food Vendor Invoice |
        """
        vendor = vendor or self.generate_street_food_vendor()
        items = []
        if booking:
            items.append({"description": f"{booking.get('event_name', 'Event')} booking ({booking.get('hours', 1)} h)", "quantity": 1, "unit_price": float(booking.get("booking_fee", 0.0))})
        if permit:
            items.append({"description": f"{permit.get('permit_type', 'Street food permit')}", "quantity": 1, "unit_price": float(permit.get("permit_fee", 0.0))})
        if pitch_fee is not None:
            items.append({"description": "Street pitch rental", "quantity": 1, "unit_price": float(pitch_fee)})
        if not items:
            items.append({"description": "Street food menu order", "quantity": 1, "unit_price": float(vendor.get("avg_item_price", 20.0)) * 5})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"sfsi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-SFV-{random.randint(100000, 999999)}",
            "vendor_id": vendor.get("vendor_id"),
            "vendor_name": vendor.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": vendor.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Cash", "Bank Transfer", "Apple Pay"]),
            "vendor": vendor,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Event invoice", "Pitch fee included", "Permit fee included"]),
        }
        return self._merge_overrides(record, overrides)
