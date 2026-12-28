import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PhotographyDataGenerator:
    """
    Robot Framework library for photography studio test data: photographers,
    packages, shoots, galleries, print orders, editing tasks and invoices.

    Examples:
    | ${package}= | Generate Photo Package | service_type="Wedding" |
    | ${shoot}= | Generate Photography Shoot | package=${package} |
    | ${gallery}= | Generate Client Gallery | shoot=${shoot} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SERVICES = ["Portrait", "Wedding", "Product", "Fashion", "Real Estate", "Event", "Food", "Newborn", "Corporate", "Sports", "Maternity", "Graduation"]
    SHOOT_STATUSES = ["inquiry", "booked", "confirmed", "confirmed", "shot", "editing", "delivered", "completed", "cancelled"]
    EDITING_TASKS = ["Culling", "Color Grading", "Retouching", "Background Removal", "Album Design", "Video Highlight", "Batch Export", "Watermarking"]
    CAMERAS = ["Sony A7 IV", "Canon R5", "Nikon Z8", "Fujifilm GFX 100S", "Panasonic Lumix S5", "Leica SL3"]
    LENSES = ["24-70mm f/2.8", "50mm f/1.2", "70-200mm f/2.8", "85mm f/1.4", "35mm f/1.4", "16-35mm f/2.8", "100mm Macro"]
    PRINT_PRODUCTS = [
        ("4x6 Print", 8), ("8x10 Print", 40), ("A4 Print", 65), ("Canvas 16x20", 320),
        ("Photo Album 30 pages", 650), ("Framed Print", 180), ("Album Upgrade", 250), ("USB Box", 120), ("Digital Download", 35),
    ]
    DELIVERABLES = ["Online gallery", "High-resolution JPEGs", "Web-size images", "Print release", "USB drive", "Album", "Highlight video", "Social media set"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(PhotographyDataGenerator.FIRST_NAMES)} {random.choice(PhotographyDataGenerator.LAST_NAMES)}"

    @keyword("Get Photography Services")
    def get_photography_services(self):
        """Returns supported photography services.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Photography Services |
        """
        return list(self.SERVICES)

    @keyword("Get Print Products")
    def get_print_products(self):
        """Returns supported photo print products with base prices.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``product``, ``price``, ``currency``.

        Example:
        | ${values}= | Get Print Products |
        """
        return [{"product": name, "price": price, "currency": "SAR"} for name, price in self.PRINT_PRODUCTS]

    @keyword("Generate Photographer")
    def generate_photographer(self, name=None, specialty=None, experience_years=None, city=None, status=None):
        """Generates a photographer profile with specialties, gear, rates and availability.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``experience_years`` (default ``None``): Optional number of years of experience.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``photographer_id``, ``name``, ``email``, ``phone``, ``city``, ``specialties``, ``primary_specialty``, ``experience_years``, ``level``, ``hourly_rate``, ``half_day_rate``, ``full_day_rate``, ``currency``, ``cameras``, ``lenses``, ``drone_certified``, ``has_studio``, ``portfolio_url``, ``instagram_followers``, ``rating``, ``completed_shoots``, ``availability``, ``languages``, ``status``.

        Example:
        | ${result}= | Generate Photographer |
        """
        specialty = specialty or random.choice(self.SERVICES)
        if specialty not in self.SERVICES:
            specialty = random.choice(self.SERVICES)
        years = int(experience_years) if experience_years is not None else random.randint(1, 25)
        name = name or self._person()
        hourly = round(random.uniform(150, 900), 2)
        return {
            "photographer_id": f"phg_{secrets.token_hex(4)}",
            "name": name,
            "email": f"photo_{secrets.token_hex(3)}@example.sa",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "city": city or random.choice(self.CITIES),
            "specialties": list(dict.fromkeys([specialty] + random.sample(self.SERVICES, k=random.randint(1, 3)))),
            "primary_specialty": specialty,
            "experience_years": years,
            "level": random.choice(["Junior", "Mid-Level", "Senior", "Lead", "Master"]),
            "hourly_rate": hourly,
            "half_day_rate": round(hourly * random.uniform(4, 5.5), 2),
            "full_day_rate": round(hourly * random.uniform(8, 11), 2),
            "currency": "SAR",
            "cameras": random.sample(self.CAMERAS, k=random.randint(1, 2)),
            "lenses": random.sample(self.LENSES, k=random.randint(2, 5)),
            "drone_certified": random.choice([True, False]),
            "has_studio": random.choice([True, False]),
            "portfolio_url": f"https://portfolio.example.com/{secrets.token_hex(3)}",
            "instagram_followers": random.randint(200, 500000),
            "rating": round(random.uniform(3.8, 5.0), 1),
            "completed_shoots": random.randint(0, 1200),
            "availability": random.choice(["available", "available", "busy", "on_leave", "booked_weekends"]),
            "languages": random.sample(["Arabic", "English", "French", "Urdu"], k=random.randint(1, 2)),
            "status": status or random.choice(["active", "active", "active", "freelance", "inactive"]),
        }

    @keyword("Generate Photo Package")
    def generate_photo_package(self, name=None, service_type=None, hours=None, edited_photos=None, price=None):
        """Generates a photography package with hours, deliverables, prints and price.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``edited_photos`` (default ``None``): Optional edited photos value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).

        Returns:
        Dictionary with keys: ``package_id``, ``package_code``, ``name``, ``service_type``, ``hours``, ``edited_photos``, ``raw_photos_included``, ``deliverables``, ``prints_included``, ``album_included``, ``second_photographer``, ``shoot_locations``, ``outfit_changes``, ``delivery_days``, ``price``, ``cost``, ``currency``, ``deposit_required``, ``deposit_percent``, ``travel_included_km``, ``online_gallery_included``, ``active``, ``popular``, ``description``.

        Example:
        | ${result}= | Generate Photo Package |
        """
        service_type = service_type or random.choice(self.SERVICES)
        if service_type not in self.SERVICES:
            raise ValueError(f"Unsupported service_type '{service_type}'")
        hours = float(hours) if hours is not None else random.choice([1, 2, 3, 4, 6, 8, 10, 12])
        count = int(edited_photos) if edited_photos is not None else random.choice([10, 25, 50, 100, 200, 400, 800])
        package_price = round(float(price), 2) if price is not None else round(hours * random.uniform(250, 900) + count * random.uniform(2, 12), 2)
        return {
            "package_id": f"php_{secrets.token_hex(4)}",
            "package_code": f"PKG-{random.randint(1000, 9999)}",
            "name": name or f"{service_type} {random.choice(['Essential', 'Classic', 'Premium', 'Luxury', 'Signature'])} Package",
            "service_type": service_type,
            "hours": hours,
            "edited_photos": count,
            "raw_photos_included": random.choice([False, False, True]),
            "deliverables": random.sample(self.DELIVERABLES, k=random.randint(2, 5)),
            "prints_included": random.randint(0, 20),
            "album_included": random.choice([False, False, True]),
            "second_photographer": hours >= 8 and random.choice([True, False]),
            "shoot_locations": random.choice([1, 1, 2, 3]),
            "outfit_changes": random.choice([1, 2, 3, 5]),
            "delivery_days": random.choice([3, 5, 7, 14, 21, 30]),
            "price": package_price,
            "cost": round(package_price * random.uniform(0.1, 0.25), 2),
            "currency": "SAR",
            "deposit_required": True,
            "deposit_percent": random.choice([25, 30, 50]),
            "travel_included_km": random.choice([0, 20, 50, 100]),
            "online_gallery_included": True,
            "active": random.choice([True, True, True, False]),
            "popular": random.choice([False, False, True]),
            "description": f"{hours}-hour {service_type.lower()} session with {count} edited photos.",
        }

    @keyword("Generate Photography Shoot")
    def generate_photography_shoot(self, client_name=None, photographer=None, package=None, service_type=None, days_ahead=None, city=None, status=None):
        """Generates a photography shoot booking with schedule, location, package and totals.

        Arguments:
        - ``client_name`` (default ``None``): Optional client name override; a realistic value is chosen when omitted.
        - ``photographer`` (default ``None``): Optional photographer value; the default or a generated value is used when omitted.
        - ``package`` (default ``None``): Optional lesson package name override.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``shoot_id``, ``booking_reference``, ``client_name``, ``client_phone``, ``photographer_id``, ``photographer_name``, ``service_type``, ``package_id``, ``package_name``, ``shoot_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_hours``, ``location_name``, ``city``, ``address``, ``indoor``, ``shot_list``, ``props_required``, ``extras``, ``extras_total``, ``subtotal``, ``deposit_paid``, ``balance_due``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``contract_signed``, ``second_photographer``, ``drone``, ``delivery_date``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Photography Shoot |
        """
        photographer = photographer or self.generate_photographer()
        package = package or self.generate_photo_package(service_type=service_type or photographer.get("primary_specialty"))
        service_type = package.get("service_type", random.choice(self.SERVICES))
        client_name = client_name or self._person()
        city = city or photographer.get("city") or random.choice(self.CITIES)
        day = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([0, 1, 2, 3, 5, 7, 14, 30]))
        start_hour = random.choice([8, 9, 10, 11, 14, 15, 16, 17, 18])
        start_time = f"{start_hour:02d}:{random.choice(['00', '30'])}"
        hours = float(package.get("hours", 2))
        price = float(package.get("price", 800))
        extras = []
        extras_total = 0.0
        for extra, cost in random.sample([("Extra hour", 350), ("Drone coverage", 400), ("Second photographer", 600), ("Rush delivery", 250), ("Hair & makeup", 500), ("Extra retouching (10 photos)", 200)], k=random.randint(0, 3)):
            extras.append({"extra": extra, "price": float(cost)})
            extras_total += cost
        subtotal = round(price + extras_total, 2)
        deposit = round(subtotal * 0.3, 2)
        vat = round(subtotal * 0.15, 2)
        start_dt = datetime(day.year, day.month, day.day, start_hour, int(start_time.split(":")[1]), tzinfo=timezone.utc)
        return {
            "shoot_id": f"shoot_{secrets.token_hex(5)}",
            "booking_reference": f"PHO-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "client_name": client_name,
            "client_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "photographer_id": photographer.get("photographer_id"),
            "photographer_name": photographer.get("name"),
            "service_type": service_type,
            "package_id": package.get("package_id"),
            "package_name": package.get("name"),
            "shoot_date": day.isoformat(),
            "start_time": start_time,
            "start_at": self._iso(start_dt),
            "end_at": self._iso(start_dt + timedelta(hours=hours)),
            "duration_hours": hours,
            "location_name": random.choice(["Al Noor Studio", "King Abdullah Park", "AlUla Old Town", "Riyadh Oasis", "Jeddah Corniche", "Client Office", "Hotel Ballroom", "Home Studio"]),
            "city": city,
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {city}",
            "indoor": random.choice([True, False]),
            "shot_list": random.sample(["Wide shots", "Close-ups", "Details", "Group photos", "Candid moments", "Portraits", "Product hero shot", "Lifestyle shots"], k=random.randint(3, 6)),
            "props_required": random.sample(["Backdrop", "Lighting kit", "Reflector", "Ring light", "Fabric", "Flowers", "None"], k=random.randint(0, 3)),
            "extras": extras,
            "extras_total": extras_total,
            "subtotal": subtotal,
            "deposit_paid": deposit,
            "balance_due": round(subtotal - deposit, 2),
            "vat": vat,
            "total": round(subtotal + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Bank Transfer", "Cash"]),
            "payment_status": random.choice(["deposit_paid", "deposit_paid", "paid", "pending"]),
            "contract_signed": random.choice([True, True, True, False]),
            "second_photographer": any(e["extra"] == "Second photographer" for e in extras),
            "drone": any(e["extra"] == "Drone coverage" for e in extras),
            "delivery_date": (day + timedelta(days=int(package.get("delivery_days", 14)))).isoformat(),
            "status": status or random.choice(self.SHOOT_STATUSES),
            "notes": random.choice(["", "Golden hour preferred", "Client brings outfit changes", "Outdoor backup plan needed", "Parking info sent", "Requested specific poses"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 200))),
        }

    @keyword("Generate Client Gallery")
    def generate_client_gallery(self, shoot=None, photos_count=None, edited_count=None, status=None):
        """Generates an online client gallery with photo counts, password, views and expiry.

        Arguments:
        - ``shoot`` (default ``None``): Optional shoot value; the default or a generated value is used when omitted.
        - ``photos_count`` (default ``None``): Optional number of photos items; randomized when omitted.
        - ``edited_count`` (default ``None``): Optional number of edited items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``gallery_id``, ``gallery_code``, ``shoot_id``, ``booking_reference``, ``client_name``, ``photographer_name``, ``service_type``, ``gallery_name``, ``gallery_url``, ``password``, ``photos_count``, ``edited_count``, ``favorites_count``, ``download_enabled``, ``downloads_count``, ``views_count``, ``watermark``, ``print_store_enabled``, ``password_protected``, ``client_feedback_enabled``, ``created_date``, ``expiry_date``, ``days_remaining``, ``status``.

        Example:
        | ${result}= | Generate Client Gallery |
        """
        shoot = shoot or self.generate_photography_shoot()
        total = int(photos_count) if photos_count is not None else random.choice([50, 100, 200, 400, 800, 1500])
        edited = int(edited_count) if edited_count is not None else min(total, random.choice([10, 25, 50, 100, 200, 300]))
        created = date.today() - timedelta(days=random.randint(0, 30))
        expiry = created + timedelta(days=random.choice([30, 60, 90, 180, 365]))
        return {
            "gallery_id": f"gal_{secrets.token_hex(4)}",
            "gallery_code": f"GAL-{random.randint(100000, 999999)}",
            "shoot_id": shoot.get("shoot_id"),
            "booking_reference": shoot.get("booking_reference"),
            "client_name": shoot.get("client_name"),
            "photographer_name": shoot.get("photographer_name"),
            "service_type": shoot.get("service_type"),
            "gallery_name": f"{shoot.get('client_name', 'Client')} - {shoot.get('service_type', 'Shoot')} Gallery",
            "gallery_url": f"https://gallery.example.com/{secrets.token_hex(4)}",
            "password": f"{secrets.token_hex(3).upper()}",
            "photos_count": total,
            "edited_count": edited,
            "favorites_count": random.randint(0, edited),
            "download_enabled": random.choice([True, True, False]),
            "downloads_count": random.randint(0, max(1, edited * 2)),
            "views_count": random.randint(0, 500),
            "watermark": random.choice([True, True, False]),
            "print_store_enabled": random.choice([True, False]),
            "password_protected": True,
            "client_feedback_enabled": random.choice([True, False]),
            "created_date": created.isoformat(),
            "expiry_date": expiry.isoformat(),
            "days_remaining": (expiry - date.today()).days,
            "status": status or random.choice(["preparing", "ready", "sent", "sent", "viewed", "approved", "expired", "archived"]),
        }

    @keyword("Generate Print Order")
    def generate_print_order(self, customer_name=None, gallery=None, shoot=None, items_count=None, status=None):
        """Generates a photo print order with print products, shipping, VAT and delivery.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``gallery`` (default ``None``): Optional gallery value; the default or a generated value is used when omitted.
        - ``shoot`` (default ``None``): Optional shoot value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``customer_name``, ``customer_phone``, ``shoot_id``, ``gallery_id``, ``items``, ``items_count``, ``total_quantity``, ``subtotal``, ``discount``, ``shipping_fee``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``lab``, ``paper_finish``, ``delivery_method``, ``delivery_date``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Print Order |
        """
        shoot = shoot or self.generate_photography_shoot()
        customer_name = customer_name or shoot.get("client_name") or self._person()
        count = int(items_count) if items_count is not None else random.randint(1, 4)
        lines = []
        subtotal = 0.0
        for product, base_price in random.sample(self.PRINT_PRODUCTS, k=min(count, len(self.PRINT_PRODUCTS))):
            qty = random.randint(1, 4)
            price = round(base_price * random.uniform(0.95, 1.2), 2)
            line = round(qty * price, 2)
            subtotal += line
            lines.append({"product": product, "quantity": qty, "unit_price": price, "line_total": line, "photo_reference": f"IMG_{random.randint(1000, 9999)}"})
        subtotal = round(subtotal, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        shipping = random.choice([0.0, 0.0, 20.0, 35.0, 50.0])
        vat = round((subtotal - discount + shipping) * 0.15, 2)
        today = date.today()
        return {
            "order_id": f"ppo_{secrets.token_hex(5)}",
            "order_number": f"PRT-{today.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name,
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "shoot_id": shoot.get("shoot_id"),
            "gallery_id": (gallery or {}).get("gallery_id"),
            "items": lines,
            "items_count": len(lines),
            "total_quantity": sum(line["quantity"] for line in lines),
            "subtotal": subtotal,
            "discount": discount,
            "shipping_fee": shipping,
            "vat": vat,
            "total": round(subtotal - discount + shipping + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Credit Card", "Cash"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending"]),
            "lab": random.choice(["Pro Photo Lab", "In-house Print Lab", "ColorLab", "Print Masters"]),
            "paper_finish": random.choice(["Glossy", "Matte", "Lustre", "Fine Art", "Canvas"]),
            "delivery_method": random.choice(["Lab delivery", "Store pickup", "Home delivery", "Gallery pickup"]),
            "delivery_date": (today + timedelta(days=random.choice([2, 3, 5, 7, 10]))).isoformat(),
            "status": status or random.choice(["new", "confirmed", "printing", "quality_check", "shipped", "delivered", "delivered", "cancelled"]),
            "notes": random.choice(["", "Color correction required", "Rush order", "Gift wrap", "Deliver to studio"]),
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Photo Editing Task")
    def generate_photo_editing_task(self, shoot=None, task_type=None, photos_assigned=None, editor_name=None, status=None):
        """Generates a photo editing task with assigned photos, due date, hours and status.

        Arguments:
        - ``shoot`` (default ``None``): Optional shoot value; the default or a generated value is used when omitted.
        - ``task_type`` (default ``None``): Optional task type override; a realistic value is chosen when omitted.
        - ``photos_assigned`` (default ``None``): Optional photos assigned value; the default or a generated value is used when omitted.
        - ``editor_name`` (default ``None``): Optional editor name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``task_id``, ``task_number``, ``shoot_id``, ``booking_reference``, ``client_name``, ``task_type``, ``photos_assigned``, ``photos_completed``, ``photos_remaining``, ``progress_percent``, ``editor_name``, ``due_date``, ``days_remaining``, ``estimated_hours``, ``hours_spent``, ``preset_used``, ``retouch_level``, ``revisions``, ``priority``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Photo Editing Task |
        """
        shoot = shoot or self.generate_photography_shoot()
        task_type = task_type or random.choice(self.EDITING_TASKS)
        if task_type not in self.EDITING_TASKS:
            task_type = random.choice(self.EDITING_TASKS)
        total = int(photos_assigned) if photos_assigned is not None else random.choice([10, 25, 50, 100, 200, 400])
        done = min(total, random.randint(0, total))
        due = date.today() + timedelta(days=random.choice([1, 2, 3, 5, 7, 14]))
        return {
            "task_id": f"pet_{secrets.token_hex(4)}",
            "task_number": f"EDIT-{random.randint(100000, 999999)}",
            "shoot_id": shoot.get("shoot_id"),
            "booking_reference": shoot.get("booking_reference"),
            "client_name": shoot.get("client_name"),
            "task_type": task_type,
            "photos_assigned": total,
            "photos_completed": done,
            "photos_remaining": total - done,
            "progress_percent": round(done * 100.0 / max(1, total), 1),
            "editor_name": editor_name or self._person(),
            "due_date": due.isoformat(),
            "days_remaining": (due - date.today()).days,
            "estimated_hours": round(total * random.uniform(0.03, 0.25), 1),
            "hours_spent": round(done * random.uniform(0.03, 0.25), 1),
            "preset_used": random.choice(["Natural Warm", "Film Look", "Clean Portrait", "High Contrast", "Client Custom", "Batch Auto"]),
            "retouch_level": random.choice(["Light", "Standard", "Advanced", "Beauty", "Editorial"]),
            "revisions": random.randint(0, 2),
            "priority": random.choice(["normal", "normal", "high", "urgent"]),
            "status": status or random.choice(["queued", "in_progress", "in_progress", "review", "completed", "completed", "revision", "blocked"]),
            "notes": random.choice(["", "Client wants warmer tones", "Remove background", "Match previous gallery style", "Check skin tones"]),
        }

    @keyword("Generate Photography Invoice")
    def generate_photography_invoice(self, shoot=None, package=None, discount_percent=None, status=None):
        """Generates a photography invoice with package, extras, discount, VAT and payment.

        Arguments:
        - ``shoot`` (default ``None``): Optional shoot value; the default or a generated value is used when omitted.
        - ``package`` (default ``None``): Optional lesson package name override.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``shoot_id``, ``booking_reference``, ``client_name``, ``lines``, ``subtotal``, ``discount_percent``, ``discount``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``issue_date``, ``due_date``, ``payment_method``, ``payment_status``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Photography Invoice |
        """
        shoot = shoot or self.generate_photography_shoot()
        package = package or {"name": shoot.get("package_name", "Photography Package"), "price": float(shoot.get("subtotal", 1000))}
        base = float(shoot.get("subtotal", package.get("price", 1000)))
        lines = [{"description": shoot.get("package_name") or package.get("name"), "quantity": 1, "unit_price": base, "line_total": base}]
        extras_total = 0.0
        for extra in shoot.get("extras", []):
            price = float(extra.get("price", 0))
            extras_total += price
            lines.append({"description": extra.get("extra"), "quantity": 1, "unit_price": price, "line_total": price})
        subtotal = round(base + extras_total, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 0.05, 0.1])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = float(shoot.get("deposit_paid", 0))
        today = date.today()
        return {
            "invoice_id": f"pinv_{secrets.token_hex(5)}",
            "invoice_number": f"PHI-{today.year}-{random.randint(10000, 99999)}",
            "shoot_id": shoot.get("shoot_id"),
            "booking_reference": shoot.get("booking_reference"),
            "client_name": shoot.get("client_name"),
            "lines": lines,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(total - paid, 2),
            "currency": "SAR",
            "issue_date": today.isoformat(),
            "due_date": (today + timedelta(days=random.choice([0, 7, 14, 30]))).isoformat(),
            "payment_method": shoot.get("payment_method", random.choice(["Mada", "Apple Pay", "Bank Transfer", "Cash"])),
            "payment_status": "paid" if paid >= total else ("partial" if paid > 0 else random.choice(["unpaid", "pending"])),
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Payable before shoot date", "Balance due on delivery", "Includes editing and gallery"]),
        }
