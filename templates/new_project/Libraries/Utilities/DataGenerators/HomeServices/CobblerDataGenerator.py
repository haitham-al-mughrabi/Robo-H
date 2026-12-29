import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CobblerDataGenerator:
    """
    Robot Framework library for shoe-repair/cobbler test data: cobbler shops,
    cobblers, customers, shoe repair orders, repair items, pickups, shoe-care
    product sales and invoices.

    Examples:
    | ${shop}= | Generate Cobbler Shop | city=Riyadh |
    | ${cobbler}= | Generate Cobbler | shop=${shop} |
    | ${order}= | Generate Shoe Repair Order | shop=${shop} | cobbler=${cobbler} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    REPAIR_SERVICES = ["Full Resole", "Half Sole", "Heel Replacement", "Zipper Replacement", "Stitching Repair", "Sole Gluing", "Shoe Stretching", "Shoe Polishing", "Leather Conditioning", "Lace Replacement", "Insole Replacement", "Lining Repair", "Buckle Replacement", "Color Restoration", "Waterproofing", "Orthopedic Adjustment", "Bag Repair", "Belt Repair"]
    SHOE_TYPES = ["Dress Shoe", "Oxford", "Derby", "Loafer", "Boot", "Chelsea Boot", "Sneaker", "Running Shoe", "Sandal", "Heel", "Platform", "Ballet Flat", "Ankle Boot", "Work Boot", "Leather Sandal", "Handbag", "Leather Jacket", "Belt"]
    MATERIALS = ["Leather", "Suede", "Nubuck", "Canvas", "Synthetic", "Patent Leather", "Rubber", "Mesh", "Velvet", "Exotic Leather"]
    CONDITIONS = ["Good", "Fair", "Poor", "Damaged", "Heavily Worn", "New", "Vintage", "Neglected"]
    ORDER_STATUSES = ["pending", "received", "in_progress", "in_progress", "waiting_parts", "ready_for_pickup", "completed", "completed", "cancelled", "not_repairable"]
    PRODUCTS = ["Shoe Polish", "Leather Cream", "Suede Brush", "Waterproof Spray", "Shoe Horn", "Cedar Shoe Tree", "Shoe Laces", "Insole", "Heel Grip", "Shoe Bags", "Cleaning Kit", "Leather Balm"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    SHOP_NAMES = ["Master Cobbler", "The Shoe Doctor", "Leather Craft Repairs", "Sole Mate", "Heritage Cobbler", "Quick Fix Shoes", "Traditional Shoemaker", "Shoe Care Studio"]
    BRANDS = ["Florsheim", "ECCO", "Clarks", "Alden", "Gucci", "Prada", "Cole Haan", "Rockport", "Timberland", "Nike", "Adidas", "Local Brand"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(CobblerDataGenerator.FIRST_NAMES)} {random.choice(CobblerDataGenerator.LAST_NAMES)}"

    @keyword("Get Cobbler Repair Services")
    def get_cobbler_repair_services(self):
        """Returns supported shoe and leather repair services.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cobbler Repair Services |
        """
        return list(self.REPAIR_SERVICES)

    @keyword("Get Cobbler Shoe Types")
    def get_cobbler_shoe_types(self):
        """Returns supported shoe and leather item types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cobbler Shoe Types |
        """
        return list(self.SHOE_TYPES)

    @keyword("Generate Cobbler Shop")
    def generate_cobbler_shop(self, name=None, city=None, status=None):
        """Generates a cobbler shop with services, workshop, equipment, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``shop_id``, ``shop_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``instagram_handle``, ``opened_year``, ``area_sqm``, ``workshop_stations``, ``cobblers_count``, ``apprentices_count``, ``services``, ``specialties``, ``leather_materials``, ``brands_serviced``, ``sole_types_stocked``, ``machines``, ``hand_tools``, ``traditional_methods``, ``orthopedic_repairs``, ``dye_services``, ``handbag_repair``, ``belt_repair``, ``express_service``, ``express_fee_percent``, ``pickup_delivery``, ``resole_price_from``, ``heel_replacement_price_from``, ``stitching_price_from``, ``zipper_price_from``, ``polish_price``, ``average_ticket``, ``currency``, ``warranty_days``, ``card_accepted``, ``cash_accepted``, ``walk_ins_welcome``, ``opening_hours``, ``turnaround_days``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cobbler Shop |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.SHOP_NAMES)} {city}"
        return {
            "shop_id": f"cbsh_{secrets.token_hex(4)}",
            "shop_code": f"CB-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"hello_{secrets.token_hex(3)}@cobbler.example.sa",
            "instagram_handle": f"@cobbler_{city.lower()}_{random.randint(10, 99)}",
            "opened_year": random.randint(2000, 2024),
            "area_sqm": round(random.uniform(20, 180), 1),
            "workshop_stations": random.randint(1, 8),
            "cobblers_count": random.randint(1, 10),
            "apprentices_count": random.randint(0, 3),
            "services": random.sample(self.REPAIR_SERVICES, k=random.randint(10, 16)),
            "specialties": random.sample(["Leather resoling", "Luxury shoes", "Boots", "Handbags", "Sneaker cleaning", "Orthopedic adjustments", "Traditional hand stitching"], k=random.randint(2, 5)),
            "leather_materials": random.sample(["Italian leather", "Local leather", "Rubber soles", "Vibram soles", "Leather soles", "Suede", "Thread and wax"], k=random.randint(2, 5)),
            "brands_serviced": random.sample(self.BRANDS, k=random.randint(4, 9)),
            "sole_types_stocked": random.sample(["Leather sole", "Rubber sole", "Vibram sole", "Half sole", "Full sole", "Heel block", "Non-slip rubber"], k=random.randint(3, 6)),
            "machines": random.sample(["Stitching machine", "Sole press", "Polishing wheel", "Buffing wheel", "Skiving machine", "Heat gun", "Sanding machine"], k=random.randint(3, 6)),
            "hand_tools": random.choice([True, True, False]),
            "traditional_methods": random.choice([True, True, False]),
            "orthopedic_repairs": random.choice([False, False, True]),
            "dye_services": random.choice([True, True, False]),
            "handbag_repair": random.choice([True, True, False]),
            "belt_repair": random.choice([True, False]),
            "express_service": random.choice([True, True, False]),
            "express_fee_percent": random.choice([30, 50, 75, 100]),
            "pickup_delivery": random.choice([False, False, True]),
            "resole_price_from": round(random.uniform(45, 120), 2),
            "heel_replacement_price_from": round(random.uniform(30, 80), 2),
            "stitching_price_from": round(random.uniform(20, 60), 2),
            "zipper_price_from": round(random.uniform(40, 100), 2),
            "polish_price": round(random.uniform(15, 50), 2),
            "average_ticket": round(random.uniform(40, 180), 2),
            "currency": "SAR",
            "warranty_days": random.choice([7, 14, 30]),
            "card_accepted": random.choice([True, True, False]),
            "cash_accepted": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([True, True, False]),
            "opening_hours": random.choice(["08:00-22:00", "09:00-22:00", "09:00-23:00", "10:00-22:00", "08:00-21:00"]),
            "turnaround_days": random.choice([1, 2, 3, 5, 7, 10]),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1500),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Traditional hand stitching", "Fast resole", "Luxury shoes specialist", "Sneaker cleaning available", "Pickup and delivery", "Family business"]),
        }

    @keyword("Generate Cobbler")
    def generate_cobbler(self, shop=None, name=None, status=None):
        """Generates a cobbler craftsperson with specialties, experience, certifications, rates and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``cobbler_id``, ``cobbler_code``, ``name``, ``gender``, ``age``, ``shop_id``, ``shop_name``, ``city``, ``phone``, ``email``, ``specialty``, ``specialties``, ``experience_years``, ``training``, ``certifications``, ``languages``, ``station_number``, ``employment_type``, ``hourly_rate``, ``customers_per_day``, ``repairs_per_month``, ``repairs_total``, ``hand_stitching_skill``, ``machine_skill``, ``can_restore_luxury``, ``can_do_orthopedic``, ``average_turnaround_days``, ``repeat_client_percent``, ``rating``, ``reviews_count``, ``apprentice_training``, ``work_days``, ``shift``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cobbler |
        """
        shop = shop or self.generate_cobbler_shop()
        name = name or self._person()
        specialty = random.choice(["Resoling", "Heel Repair", "Leather Stitching", "Shoe Restoration", "Boot Repair", "Handbag Repair", "Orthopedic Repair", "Zipper Repair", "Sneaker Restoration", "Dyeing & Coloring"])
        return {
            "cobbler_id": f"cblr_{secrets.token_hex(4)}",
            "cobbler_code": f"CB-{random.randint(100, 999)}",
            "name": name,
            "gender": random.choice(["male", "male", "male", "female"]),
            "age": random.randint(22, 65),
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "city": shop.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"cobbler_{secrets.token_hex(3)}@cobbler.example.sa",
            "specialty": specialty,
            "specialties": list(dict.fromkeys([specialty] + random.sample(["Resoling", "Heel Repair", "Leather Stitching", "Shoe Restoration", "Boot Repair", "Handbag Repair", "Orthopedic Repair", "Zipper Repair", "Sneaker Restoration", "Dyeing & Coloring"], k=random.randint(1, 3)))),
            "experience_years": random.randint(1, 40),
            "training": random.choice(["Apprenticeship", "Family trade", "Vocational diploma", "Leather craft course", "Self-taught"]),
            "certifications": random.sample(["Leather Craft Certificate", "Orthopedic Shoe Technician", "Shoe Restoration Specialist", "Business Skills Certificate"], k=random.randint(0, 3)),
            "languages": random.sample(["Arabic", "English", "Hindi", "Urdu", "Tagalog", "Egyptian Arabic"], k=random.randint(1, 2)),
            "station_number": random.randint(1, max(1, int(shop.get("workshop_stations", 4) or 4))),
            "employment_type": random.choice(["Owner", "Full-time", "Part-time", "Apprentice", "Contractor"]),
            "hourly_rate": round(random.uniform(30, 150), 2),
            "customers_per_day": random.randint(3, 25),
            "repairs_per_month": random.randint(30, 450),
            "repairs_total": random.randint(100, 10000),
            "hand_stitching_skill": random.choice(["good", "advanced", "expert"]),
            "machine_skill": random.choice(["good", "advanced", "expert"]),
            "can_restore_luxury": random.choice([False, False, True]),
            "can_do_orthopedic": random.choice([False, False, True]),
            "average_turnaround_days": random.choice([1, 2, 3, 5, 7]),
            "repeat_client_percent": round(random.uniform(50, 95), 1),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 500),
            "apprentice_training": random.choice([True, True, False]),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(4, 6)),
            "shift": random.choice(["Morning", "Afternoon", "Full Day", "Split"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "busy", "on_leave", "inactive"]),
            "notes": random.choice(["", "Master cobbler", "Excellent leather work", "Fast turnaround", "Luxury shoe specialist", "Great with boots", "Teaches apprentices"]),
        }

    @keyword("Generate Shoe Repair Customer")
    def generate_shoe_repair_customer(self, name=None, city=None, status=None):
        """Generates a cobbler customer with preferences, history, loyalty, contact and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_number``, ``name``, ``gender``, ``age``, ``phone``, ``email``, ``city``, ``district``, ``preferred_branch``, ``preferred_cobbler``, ``usual_shoe_type``, ``shoe_size_eu``, ``shoe_brand``, ``loves_luxury_shoes``, ``is_sneaker_collector``, ``preferred_contact``, ``pickup_required``, ``preferred_pickup_time``, ``orders_count``, ``last_order_date``, ``total_spend``, ``average_ticket``, ``loyalty_points``, ``received_reminder``, ``referral_source``, ``special_requests``, ``prefers_original_parts``, ``invoice_required``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Shoe Repair Customer |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        return {
            "customer_id": f"cbcus_{secrets.token_hex(4)}",
            "customer_number": f"CBC-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "age": random.randint(18, 75),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"customer_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "preferred_branch": random.choice(self.SHOP_NAMES),
            "preferred_cobbler": self._person(),
            "usual_shoe_type": random.choice(self.SHOE_TYPES),
            "shoe_size_eu": random.randint(35, 48),
            "shoe_brand": random.choice(self.BRANDS),
            "loves_luxury_shoes": random.choice([False, False, True]),
            "is_sneaker_collector": random.choice([False, False, True]),
            "preferred_contact": random.choice(["WhatsApp", "SMS", "Phone", "Email"]),
            "pickup_required": random.choice([False, False, True]),
            "preferred_pickup_time": random.choice(["Morning", "Afternoon", "Evening", "Weekend"]),
            "orders_count": random.randint(1, 60),
            "last_order_date": (date.today() - timedelta(days=random.randint(1, 180))).isoformat(),
            "total_spend": round(random.uniform(0, 6000), 2),
            "average_ticket": round(random.uniform(35, 180), 2),
            "loyalty_points": random.randint(0, 2000),
            "received_reminder": random.choice([True, True, False]),
            "referral_source": random.choice(["Walk-in", "Friend", "Google", "Instagram", "Local flyer", "Returning"]),
            "special_requests": random.choice(["", "Use original sole", "Keep original laces", "Please stitch toe seam", "No polish", "Keep worn-in look", "Use rubber heel"]),
            "prefers_original_parts": random.choice([True, True, False]),
            "invoice_required": random.choice([True, False]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "new", "vip", "inactive"]),
            "notes": random.choice(["", "Loyal customer", "Luxury shoe owner", "Sneaker collector", "Regular resole every year", "Requests same cobbler"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 1000))),
        }

    @keyword("Generate Shoe Repair Order")
    def generate_shoe_repair_order(self, shop=None, customer=None, cobbler=None, days_from_now=None, status=None):
        """Generates a shoe repair order with items, services, schedule, pricing, payment and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``cobbler`` (default ``None``): Optional cobbler value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``shop_id``, ``shop_name``, ``city``, ``customer_id``, ``customer_name``, ``customer_phone``, ``cobbler_id``, ``cobbler_name``, ``order_date``, ``received_time``, ``promised_date``, ``actual_completion_date``, ``items``, ``items_count``, ``total_pairs``, ``express_service``, ``express_fee``, ``pickup_required``, ``pickup_address``, ``delivery_fee``, ``special_instructions``, ``estimate_given``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``deposit_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``order_channel``, ``customer_notified_on_ready``, ``sms_sent_ready``, ``warranty_days``, ``rework_required``, ``rework_notes``, ``customer_rating``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Shoe Repair Order |
        """
        shop = shop or self.generate_cobbler_shop()
        customer = customer or self.generate_shoe_repair_customer(city=shop.get("city"))
        cobbler = cobbler or self.generate_cobbler(shop)
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-10, -3, -1, 0, 0, 1, 2, 3]))
        items_count = random.randint(1, 3)
        items = []
        for _ in range(items_count):
            shoe_type = random.choice(self.SHOE_TYPES)
            brand = random.choice(self.BRANDS)
            services = random.sample(self.REPAIR_SERVICES[:12], k=min(len(self.REPAIR_SERVICES[:12]), random.randint(1, 2)))
            price = round(random.uniform(35, 220) * len(services), 2)
            items.append({"item_type": shoe_type, "brand": brand, "material": random.choice(self.MATERIALS), "condition": random.choice(self.CONDITIONS), "services": services, "price": price, "notes": random.choice(["", "Worn heel on left", "Sole separating at toe", "Zipper stuck", "Stitching loose", "Color faded"])})
        subtotal = round(sum(i["price"] for i in items), 2)
        express = random.choice([False, False, False, True])
        express_fee = round(subtotal * int(shop.get("express_fee_percent", 50) or 50) / 100.0, 2) if express else 0.0
        discount = round((subtotal + express_fee) * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal + express_fee - discount) * 0.15, 2)
        total = round(subtotal + express_fee - discount + vat, 2)
        deposit = round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2)
        due = day + timedelta(days=random.choice([1, 2, 3, 5, 7, 10]))
        return {
            "order_id": f"cbor_{secrets.token_hex(5)}",
            "order_number": f"CBO-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "city": shop.get("city"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "cobbler_id": cobbler.get("cobbler_id"),
            "cobbler_name": cobbler.get("name"),
            "order_date": day.isoformat(),
            "received_time": random.choice(["09:00", "10:30", "12:00", "14:00", "16:30", "18:00"]),
            "promised_date": due.isoformat(),
            "actual_completion_date": (due + timedelta(days=random.randint(-1, 2))).isoformat() if random.choice([False, True]) else None,
            "items": items,
            "items_count": len(items),
            "total_pairs": len(items),
            "express_service": express,
            "express_fee": express_fee,
            "pickup_required": bool(customer.get("pickup_required", False)),
            "pickup_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {shop.get('city')}" if customer.get("pickup_required") else None,
            "delivery_fee": round(random.uniform(10, 30), 2) if customer.get("pickup_required") else 0.0,
            "special_instructions": customer.get("special_requests", ""),
            "estimate_given": random.choice([True, True, False]),
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "SHINE10", "RESOLE15"]),
            "vat": vat,
            "total": total,
            "deposit_paid": deposit,
            "balance_due": round(total - deposit, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay"]),
            "payment_status": "paid" if deposit >= total else ("partial" if deposit > 0 else random.choice(["pending", "unpaid"])),
            "order_channel": random.choice(["Walk-in", "WhatsApp", "Phone", "Pickup Request", "Instagram"]),
            "customer_notified_on_ready": random.choice([True, True, False]),
            "sms_sent_ready": random.choice([False, True]),
            "warranty_days": int(shop.get("warranty_days", 14) or 14),
            "rework_required": random.choice([False, False, False, True]),
            "rework_notes": random.choice([None, None, None, "Heel uneven", "Stitch loose", "Color mismatch"]),
            "customer_rating": random.choice([None, None, 4, 5, 5]) if day <= date.today() else None,
            "status": status or random.choice(self.ORDER_STATUSES),
            "notes": random.choice(["", "Customer needs before weekend", "Use original sole", "Polish included", "Do not dye", "Pickup Friday", "Vintage boots - careful"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Shoe Repair Item")
    def generate_shoe_repair_item(self, order=None, item_type=None, condition=None, status=None):
        """Generates a shoe/leather repair item with brand, material, repairs, cost, images and status.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``item_type`` (default ``None``): Optional item type override; a realistic value is chosen when omitted.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``item_id``, ``item_code``, ``order_id``, ``order_number``, ``customer_name``, ``item_type``, ``brand``, ``model``, ``material``, ``color``, ``condition_before``, ``condition_after``, ``shoe_size``, ``left_right_specific``, ``services_requested``, ``sole_material_requested``, ``heel_type``, ``stitching_color``, ``dye_requested``, ``polish_requested``, ``waterproofing_requested``, ``orthopedic_work``, ``sentimental_value``, ``repairable``, ``not_repairable_reason``, ``before_photo_url``, ``after_photo_url``, ``photos_count``, ``labor_minutes``, ``price``, ``parts_cost``, ``currency``, ``estimated_completion_date``, ``completed_date``, ``warranty_days``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Shoe Repair Item |
        """
        order = order or self.generate_shoe_repair_order()
        item_type = item_type or random.choice(self.SHOE_TYPES)
        if item_type not in self.SHOE_TYPES:
            item_type = "Dress Shoe"
        condition = condition or random.choice(self.CONDITIONS)
        if condition not in self.CONDITIONS:
            condition = "Fair"
        services = random.sample(self.REPAIR_SERVICES, k=random.randint(1, 3))
        cost = round(random.uniform(35, 250) * len(services), 2)
        return {
            "item_id": f"cbit_{secrets.token_hex(4)}",
            "item_code": f"CBI-{random.randint(100000, 999999)}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "customer_name": order.get("customer_name"),
            "item_type": item_type,
            "brand": random.choice(self.BRANDS),
            "model": random.choice(["Classic Oxford", "Cap Toe", "Penny Loafer", "Chelsea Boot", "Work Boot", "Runner", "Trainer", "Heeled Boot", "Handbag Classic"]),
            "material": random.choice(self.MATERIALS),
            "color": random.choice(["Black", "Brown", "Tan", "Dark Brown", "White", "Beige", "Burgundy", "Navy", "Grey"]),
            "condition_before": condition,
            "condition_after": random.choice([None, None, "restored", "good", "excellent", "like new"]),
            "shoe_size": random.choice(["38", "39", "40", "41", "42", "43", "44", "45", "36", "37"]),
            "left_right_specific": random.choice(["Pair", "Left", "Right"]),
            "services_requested": services,
            "sole_material_requested": random.choice(["Leather", "Rubber", "Vibram", "Non-slip rubber", "Original material", "Customer supplied"]),
            "heel_type": random.choice(["Stacked leather", "Rubber", "Block heel", "Low heel", "Original"]),
            "stitching_color": random.choice(["Black", "Brown", "Tan", "Matching", "Contrasting"]),
            "dye_requested": random.choice([False, False, True]),
            "polish_requested": random.choice([True, True, False]),
            "waterproofing_requested": random.choice([False, False, True]),
            "orthopedic_work": random.choice([False, False, False, True]),
            "sentimental_value": random.choice([False, False, True]),
            "repairable": random.choice([True, True, True, False]),
            "not_repairable_reason": random.choice([None, None, None, "Leather cracked through", "Sole structure broken", "Material torn", "Mold damage"]),
            "before_photo_url": f"https://cdn.cobbler.example.sa/items/{secrets.token_hex(4)}-before.jpg",
            "after_photo_url": f"https://cdn.cobbler.example.sa/items/{secrets.token_hex(4)}-after.jpg" if random.choice([False, True]) else None,
            "photos_count": random.randint(1, 6),
            "labor_minutes": random.randint(15, 240),
            "price": cost,
            "parts_cost": round(cost * random.uniform(0.25, 0.45), 2),
            "currency": "SAR",
            "estimated_completion_date": (date.today() + timedelta(days=random.randint(1, 10))).isoformat(),
            "completed_date": (date.today() - timedelta(days=random.randint(0, 3))).isoformat() if status == "completed" or random.choice([False, False, True]) else None,
            "warranty_days": random.choice([7, 14, 30, 60]),
            "status": status or random.choice(["received", "assessed", "in_progress", "waiting_parts", "ready_for_pickup", "completed", "not_repairable", "returned"]),
            "notes": random.choice(["", "Use stitching matching color", "Careful with vintage leather", "Customer approved extra cost", "Need rubber heel only", "Polish to restore shine"]),
        }

    @keyword("Generate Shoe Pickup")
    def generate_shoe_pickup(self, order=None, customer=None, status=None):
        """Generates a shoe pickup/delivery record with driver, window, verification, fee and status.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``pickup_id``, ``pickup_number``, ``order_id``, ``order_number``, ``shop_name``, ``city``, ``customer_id``, ``customer_name``, ``customer_phone``, ``pickup_type``, ``pickup_date``, ``window_start``, ``window_end``, ``address``, ``contact_before_arrival``, ``driver_name``, ``driver_phone``, ``number_of_pairs``, ``pickup_fee``, ``currency``, ``payment_collected``, ``payment_method``, ``payment_status``, ``id_verified``, ``pickup_code``, ``code_verified``, ``signature_captured``, ``photo_proof``, ``proof_url``, ``bags_returned``, ``missing_items``, ``missing_notes``, ``customer_notified``, ``sms_reminder_sent``, ``delivery_attempt_count``, ``completed``, ``completed_at``, ``staff_name``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Shoe Pickup |
        """
        order = order or self.generate_shoe_repair_order()
        customer = customer or {"customer_id": order.get("customer_id"), "name": order.get("customer_name"), "phone": order.get("customer_phone")}
        pickup_date = date.today() + timedelta(days=random.choice([-2, 0, 0, 1]))
        return {
            "pickup_id": f"cbpk_{secrets.token_hex(5)}",
            "pickup_number": f"CBP-{pickup_date.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "shop_name": order.get("shop_name"),
            "city": order.get("city"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "pickup_type": random.choice(["Customer Pickup", "Home Delivery", "Express Pickup", "Pickup by Family", "Office Delivery"]),
            "pickup_date": pickup_date.isoformat(),
            "window_start": random.choice(["09:00", "11:00", "14:00", "16:00", "18:00"]),
            "window_end": random.choice(["11:00", "13:00", "16:00", "18:00", "20:00"]),
            "address": random.choice([f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {order.get('city')}", "Shop Pickup Counter", "Office Reception"]),
            "contact_before_arrival": random.choice([True, True, False]),
            "driver_name": self._person() if random.choice([False, True]) else None,
            "driver_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "number_of_pairs": int(order.get("items_count", 1) or 1),
            "pickup_fee": round(random.uniform(0, 35), 2),
            "currency": "SAR",
            "payment_collected": round(float(order.get("balance_due", 0) or 0), 2),
            "payment_method": random.choice(["Cash", "Mada", "Apple Pay", "Credit Card", "Prepaid"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid"]),
            "id_verified": random.choice([True, True, False]),
            "pickup_code": f"{random.randint(1000, 9999)}",
            "code_verified": random.choice([True, True, False]),
            "signature_captured": random.choice([True, True, False]),
            "photo_proof": random.choice([False, True]),
            "proof_url": f"https://cdn.cobbler.example.sa/pickups/{secrets.token_hex(4)}.jpg" if random.choice([False, True]) else None,
            "bags_returned": random.randint(1, int(order.get("items_count", 1) or 1)),
            "missing_items": random.choice([False, False, False, True]),
            "missing_notes": random.choice([None, None, None, "One pair not ready", "Customer to collect later", "Left shoe polish only"]),
            "customer_notified": random.choice([True, True, False]),
            "sms_reminder_sent": random.choice([False, True]),
            "delivery_attempt_count": random.randint(1, 2),
            "completed": random.choice([False, False, True]) if pickup_date <= date.today() else False,
            "completed_at": self._iso(self._now() - timedelta(hours=random.randint(1, 24))) if random.choice([False, True]) else None,
            "staff_name": self._person(),
            "status": status or random.choice(["scheduled", "scheduled", "ready_for_pickup", "out_for_delivery", "completed", "completed", "failed", "cancelled"]),
            "notes": random.choice(["", "Customer requested call 10 min before", "Leave at reception", "Cash on pickup", "Fragile shoes", "Family member collecting"]),
        }

    @keyword("Generate Cobbler Invoice")
    def generate_cobbler_invoice(self, shop=None, order=None, customer=None, discount_percent=None, status=None):
        """Generates a cobbler invoice with repair lines, express fee, discount, VAT, payment and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``shop_id``, ``shop_name``, ``city``, ``order_id``, ``order_number``, ``customer_id``, ``customer_name``, ``customer_phone``, ``invoice_date``, ``due_date``, ``service_date``, ``lines``, ``lines_count``, ``subtotal``, ``discount_percent``, ``discount``, ``promo_code``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``deposit_applied``, ``warranty_days``, ``warranty_note``, ``tax_invoice``, ``vat_number``, ``prepared_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cobbler Invoice |
        """
        shop = shop or self.generate_cobbler_shop()
        order = order or self.generate_shoe_repair_order(shop=shop)
        customer = customer or {"customer_id": order.get("customer_id"), "name": order.get("customer_name"), "phone": order.get("customer_phone")}
        lines = []
        for item in order.get("items", []) or [{"item_type": "Dress Shoe", "services": ["Full Resole"], "price": 80.0}]:
            lines.append({"description": f"{item.get('item_type')} - {', '.join(item.get('services', []))}", "quantity": 1, "unit_price": float(item.get("price", 0)), "line_total": round(float(item.get("price", 0)), 2)})
        express_fee = float(order.get("express_fee", 0) or 0)
        if express_fee > 0:
            lines.append({"description": "Express service fee", "quantity": 1, "unit_price": express_fee, "line_total": express_fee})
        delivery_fee = float(order.get("delivery_fee", 0) or 0)
        if delivery_fee > 0:
            lines.append({"description": "Pickup/delivery fee", "quantity": 1, "unit_price": delivery_fee, "line_total": delivery_fee})
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = round(total if random.choice([True, True, False]) else 0.0, 2)
        today = date.today()
        return {
            "invoice_id": f"cbinv_{secrets.token_hex(5)}",
            "invoice_number": f"CBI-{today.year}-{random.randint(100000, 999999)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "city": shop.get("city"),
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "invoice_date": today.isoformat(),
            "due_date": today.isoformat(),
            "service_date": order.get("order_date"),
            "lines": lines,
            "lines_count": len(lines),
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "promo_code": order.get("promo_code"),
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(max(0.0, total - paid), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay"]),
            "payment_status": "paid" if paid >= total else random.choice(["unpaid", "pending", "partial"]),
            "deposit_applied": float(order.get("deposit_paid", 0) or 0),
            "warranty_days": int(order.get("warranty_days", 14) or 14),
            "warranty_note": "Repairs are guaranteed against workmanship defects for the warranty period.",
            "tax_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "prepared_by": self._person(),
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Thank you for trusting us with your shoes", "Bring receipt for warranty", "Express fee applied", "Pickup included", "Payment received in cash"]),
        }

    @keyword("Generate Shoe Care Product Sale")
    def generate_shoe_care_product_sale(self, shop=None, customer=None, items_count=None, status=None):
        """Generates a shoe-care product sale with items, totals, payment, loyalty and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``sale_id``, ``sale_number``, ``shop_id``, ``shop_name``, ``city``, ``customer_id``, ``customer_name``, ``customer_phone``, ``items``, ``items_count``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``sold_by_cobbler``, ``sold_with_repair``, ``loyalty_points_earned``, ``recommended_product``, ``returned``, ``return_reason``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Shoe Care Product Sale |
        """
        shop = shop or self.generate_cobbler_shop()
        customer = customer or self.generate_shoe_repair_customer(city=shop.get("city"))
        count = int(items_count) if items_count is not None else random.randint(1, 4)
        items = []
        for _ in range(count):
            product = random.choice(self.PRODUCTS)
            qty = random.randint(1, 3)
            price = round(random.uniform(15, 150), 2)
            items.append({"product": product, "quantity": qty, "unit_price": price, "line_total": round(qty * price, 2)})
        subtotal = round(sum(i["line_total"] for i in items), 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        return {
            "sale_id": f"cbs_{secrets.token_hex(5)}",
            "sale_number": f"CBS-{date.today().strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "city": shop.get("city"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "items": items,
            "items_count": sum(i["quantity"] for i in items),
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "sold_by_cobbler": self._person(),
            "sold_with_repair": random.choice([True, True, False]),
            "loyalty_points_earned": int(total / 5),
            "recommended_product": random.choice(self.PRODUCTS),
            "returned": random.choice([False, False, False, True]),
            "return_reason": random.choice([None, None, None, "Unopened return", "Wrong color", "Wrong product"]),
            "status": status or random.choice(["completed", "completed", "completed", "completed", "refunded", "cancelled", "pending"]),
            "notes": random.choice(["", "Customer bought leather balm", "Gift purchase", "Recommended by cobbler", "Restock shoe trees"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 72))),
        }
