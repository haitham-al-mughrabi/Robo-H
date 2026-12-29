import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class GlassblowingStudioDataGenerator:
    """
    Robot Framework library for glassblowing studio test data: studios, artists,
    glass pieces, classes, kiln firings, studio rentals, commissions and invoices.

    Every generator is dynamic, derives related values from parent records and
    accepts an optional ``overrides`` dictionary for full customization.

    Examples:
    | ${studio}= | Generate Glassblowing Studio | city=Riyadh |
    | ${piece}= | Generate Glass Piece | product_type=Vase |
    | ${class}= | Generate Glassblowing Class | class_type=Beginner |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PRODUCT_TYPES = ["Vase", "Bowl", "Paperweight", "Sculpture", "Pendant", "Drinking Glass", "Platter", "Candle Holder", "Ornament", "Goblet", "Plate", "Inkwell"]
    TECHNIQUES = ["Hand-blown", "Kiln-formed", "Fused", "Cast", "Flameworked", "Sandblasted", "Etched", "Marbled"]
    COLORS = ["Cobalt Blue", "Emerald Green", "Amber", "Ruby Red", "Clear", "Aqua", "Amethyst", "Smoke Grey", "Gold Ruby", "Opal White"]
    STUDIO_NAMES = ["Nar Glass Studio", "Desert Flame Glassworks", "Riyadh Glass House", "Molten Light Studio", "Oasis Glassblowing", "Crystal Sands Atelier", "The Hot Shop", "Layali Glass Studio"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "AlUla", "Makkah", "Madinah", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLASS_TYPES = ["Beginner Blown Glass", "Bowl Blowing", "Paperweight Workshop", "Flameworking", "Fusing & Slumping", "Ornament Making", "Advanced Sculpture", "Family Taster"]
    KILN_LOAD_TYPES = ["Annealing", "Fusing", "Slumping", "Casting", "Bath Annealing"]
    EQUIPMENT_TYPES = ["Glass Furnace", "Glory Hole", "Annealing Oven", "Kiln", "Grinder", "Sandblaster", "Torch Station"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(GlassblowingStudioDataGenerator.FIRST_NAMES)} {random.choice(GlassblowingStudioDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict):
                raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record

    def _date_from_days(self, days_from_now):
        base = self._now().date()
        return base + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 30)))

    @keyword("Get Glass Product Types")
    def get_glass_product_types(self):
        """Returns supported glass product types.
        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Glass Product Types |
        """
        return list(self.PRODUCT_TYPES)

    @keyword("Get Glass Techniques")
    def get_glass_techniques(self):
        """Returns supported glassblowing and kiln-forming techniques.
        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Glass Techniques |
        """
        return list(self.TECHNIQUES)

    @keyword("Get Glass Class Types")
    def get_glass_class_types(self):
        """Returns supported glassblowing class types.
        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Glass Class Types |
        """
        return list(self.CLASS_TYPES)

    @keyword("Generate Glassblowing Studio")
    def generate_glassblowing_studio(self, name=None, city=None, status=None, overrides=None):
        """Generates a glassblowing studio with equipment, capacity, classes and pricing.
        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``studio_id``, ``studio_code``, ``name``, ``owner_name``, ``studio_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``furnaces_count``, ``glory_holes_count``, ``kilns_count``, ``torch_stations``, ``annealing_ovens``, ``studio_area_sqm``, ``max_students_per_class``, ``class_types``, ``techniques``, ``classes_per_week``, ``monthly_membership``, ``day_rental_rate``, ``safety_glasses_required``, ``heat_protective_gear``, ``gallery_shop``, ``custom_commissions``, ``parking_spaces``, ``staff_count``, ``opening_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Glassblowing Studio |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.STUDIO_NAMES)} {city}"
        furnaces = random.randint(1, 4)
        record = {
            "studio_id": f"gbs_{secrets.token_hex(4)}",
            "studio_code": f"GBS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "studio_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"heat_{secrets.token_hex(3)}@glassstudio.example.sa",
            "website": f"https://www.glass_{secrets.token_hex(2)}.example.sa",
            "furnaces_count": furnaces,
            "glory_holes_count": random.randint(1, 4),
            "kilns_count": random.randint(1, 6),
            "torch_stations": random.randint(2, 10),
            "annealing_ovens": random.randint(1, 4),
            "studio_area_sqm": random.randint(150, 1200),
            "max_students_per_class": random.choice([4, 6, 8, 10, 12]),
            "class_types": random.sample(self.CLASS_TYPES, k=random.randint(3, 7)),
            "techniques": random.sample(self.TECHNIQUES, k=random.randint(3, 6)),
            "classes_per_week": random.randint(4, 25),
            "monthly_membership": round(random.uniform(350, 1200), 2),
            "day_rental_rate": round(random.uniform(450, 1800), 2),
            "safety_glasses_required": True,
            "heat_protective_gear": True,
            "gallery_shop": random.choice([True, True, False]),
            "custom_commissions": True,
            "parking_spaces": random.randint(4, 40),
            "staff_count": random.randint(3, 22),
            "opening_hours": random.choice(["09:00-18:00", "10:00-20:00", "12:00-21:00", "09:00-17:00"]),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "reviews_count": random.randint(5, 1200),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "Weekend taster classes", "Custom commissions welcome", "Studio access for members", "Gallery on site"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Glass Artist")
    def generate_glass_artist(self, studio=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a glass artist or instructor profile with specialty and experience.
        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``artist_id``, ``artist_code``, ``studio_id``, ``studio_name``, ``name``, ``email``, ``phone``, ``specialty``, ``product_focus``, ``experience_years``, ``training_background``, ``classes_taught``, ``pieces_created``, ``studio_resident``, ``commissions_accepted``, ``awards_count``, ``rating``, ``studio``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Glass Artist |
        """
        studio = studio or self.generate_glassblowing_studio()
        name = name or self._person()
        record = {
            "artist_id": f"gba_{secrets.token_hex(4)}",
            "artist_code": f"ART-{random.randint(1000, 9999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@artist.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(self.TECHNIQUES),
            "product_focus": random.sample(self.PRODUCT_TYPES, k=random.randint(2, 5)),
            "experience_years": random.randint(1, 25),
            "training_background": random.choice(["Fine Arts Degree", "Studio Apprenticeship", "Corning Workshop", "Self-taught", "Venice Masterclass"]),
            "classes_taught": random.randint(0, 600),
            "pieces_created": random.randint(20, 5000),
            "studio_resident": random.choice([True, True, False]),
            "commissions_accepted": random.choice([True, True, False]),
            "awards_count": random.randint(0, 12),
            "rating": round(random.uniform(4.2, 5.0), 1),
            "studio": studio,
            "status": status or random.choice(["active", "active", "active", "teaching", "on_leave", "inactive"]),
            "notes": random.choice(["", "Teaches beginner classes", "Specializes in sculptural pieces", "Custom lighting commissions"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Glass Piece")
    def generate_glass_piece(self, studio=None, artist=None, product_type=None, technique=None, color=None, status=None, overrides=None):
        """Generates a glass piece with dimensions, weight, technique and dynamic price.
        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``artist`` (default ``None``): Optional tattoo artist dictionary used to link fields.
        - ``product_type`` (default ``None``): Optional product type override; a realistic value is chosen when omitted.
        - ``technique`` (default ``None``): Optional technique value; the default or a generated value is used when omitted.
        - ``color`` (default ``None``): Optional color value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``piece_id``, ``piece_code``, ``studio_id``, ``studio_name``, ``artist_id``, ``artist_name``, ``product_type``, ``technique``, ``primary_color``, ``secondary_color``, ``height_cm``, ``width_cm``, ``diameter_cm``, ``weight_grams``, ``price``, ``cost``, ``kiln_temp_c``, ``annealed``, ``signed``, ``edition``, ``stock_quantity``, ``gallery_location``, ``created_at``, ``studio``, ``artist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Glass Piece |
        """
        studio = studio or self.generate_glassblowing_studio()
        artist = artist or self.generate_glass_artist(studio=studio)
        product_type = product_type or random.choice(self.PRODUCT_TYPES)
        technique = technique or random.choice(self.TECHNIQUES)
        color = color or random.choice(self.COLORS)
        height = round(random.uniform(6, 55), 1)
        width = round(random.uniform(8, 45), 1)
        weight = round(random.uniform(120, 4500), 1)
        base = weight * random.uniform(0.25, 0.85)
        price = round(max(45.0, base + random.uniform(20, 180)), 2)
        record = {
            "piece_id": f"gbp_{secrets.token_hex(4)}",
            "piece_code": f"GL-{product_type[:3].upper()}-{random.randint(1000, 9999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "artist_id": artist.get("artist_id"),
            "artist_name": artist.get("name"),
            "product_type": product_type,
            "technique": technique,
            "primary_color": color,
            "secondary_color": random.choice(self.COLORS),
            "height_cm": height,
            "width_cm": width,
            "diameter_cm": round(random.uniform(5, 40), 1),
            "weight_grams": weight,
            "price": price,
            "cost": round(price * random.uniform(0.3, 0.6), 2),
            "kiln_temp_c": random.choice([760, 820, 900, 1040, 1100, 1180]),
            "annealed": random.choice([True, True, True, False]),
            "signed": random.choice([True, True, False]),
            "edition": f"{random.randint(1, 20)}/{random.randint(20, 50)}" if random.choice([True, False]) else "One-off",
            "stock_quantity": random.randint(0, 8),
            "gallery_location": random.choice(["Front window", "Shelf A", "Shelf B", "Showcase", "Storage", "Sold"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 365))),
            "studio": studio,
            "artist": artist,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "for_sale", "sold", "commissioned", "on_display", "reserved"]),
            "notes": random.choice(["", "Hand-blown", "Unique texture", "Signed by artist", "Featured in gallery"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Glassblowing Class")
    def generate_glassblowing_class(self, studio=None, instructor=None, class_type=None, capacity=None, start_date=None, hours=None, status=None, overrides=None):
        """Generates a glassblowing class with schedule, capacity, fees and availability.
        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``class_type`` (default ``None``): Optional class type override; a realistic value is chosen when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``class_id``, ``class_code``, ``studio_id``, ``studio_name``, ``instructor_id``, ``instructor_name``, ``class_type``, ``technique``, ``date``, ``start_time``, ``duration_hours``, ``hours``, ``capacity``, ``enrolled_count``, ``seats_available``, ``price``, ``materials_fee``, ``total_price``, ``age_min``, ``safety_glasses_provided``, ``take_home_piece``, ``language``, ``studio``, ``instructor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Glassblowing Class |
        """
        studio = studio or self.generate_glassblowing_studio()
        instructor = instructor or self.generate_glass_artist(studio=studio)
        class_type = class_type or random.choice(self.CLASS_TYPES)
        cap = int(capacity) if capacity is not None else int(studio.get("max_students_per_class", 8) or 8)
        duration = float(hours) if hours is not None else random.choice([1.5, 2, 2.5, 3, 4])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        price = round(random.uniform(180, 650), 2)
        materials = round(random.uniform(30, 100), 2)
        enrolled = random.randint(0, cap)
        record = {
            "class_id": f"gbc_{secrets.token_hex(4)}",
            "class_code": f"CLS-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "instructor_id": instructor.get("artist_id"),
            "instructor_name": instructor.get("name"),
            "class_type": class_type,
            "technique": random.choice(self.TECHNIQUES),
            "date": day.isoformat(),
            "start_time": random.choice(["09:00", "10:00", "13:00", "16:00", "18:00"]),
            "duration_hours": duration,
            "hours": duration,
            "capacity": cap,
            "enrolled_count": enrolled,
            "seats_available": cap - enrolled,
            "price": price,
            "materials_fee": materials,
            "total_price": round(price + materials, 2),
            "age_min": random.choice([12, 14, 16, 18]),
            "safety_glasses_provided": True,
            "take_home_piece": True,
            "language": random.choice(["Arabic", "English", "Bilingual"]),
            "studio": studio,
            "instructor": instructor,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "open", "full", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Beginner friendly", "Wear cotton clothing", "Closed-toe shoes required", "Includes materials"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Studio Kiln Firing")
    def generate_studio_kiln_firing(self, studio=None, load_type=None, duration_hours=None, temperature_c=None, status=None, overrides=None):
        """Generates a kiln firing record with temperature, energy, cost and cycle details.
        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``load_type`` (default ``None``): Optional load type override; a realistic value is chosen when omitted.
        - ``duration_hours`` (default ``None``): Optional duration in hours.
        - ``temperature_c`` (default ``None``): Optional temperature c value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``firing_id``, ``firing_code``, ``studio_id``, ``studio_name``, ``kiln_name``, ``load_type``, ``pieces_count``, ``duration_hours``, ``temperature_c``, ``ramp_rate_c_per_hour``, ``annealing_temp_c``, ``energy_kwh``, ``energy_cost``, ``operator_name``, ``started_at``, ``completed_at``, ``shelf_used``, ``kiln_washed``, ``glass``, ``studio``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Studio Kiln Firing |
        """
        studio = studio or self.generate_glassblowing_studio()
        load_type = load_type or random.choice(self.KILN_LOAD_TYPES)
        duration = float(duration_hours) if duration_hours is not None else random.choice([4, 6, 8, 12, 16, 24])
        temp = int(temperature_c) if temperature_c is not None else random.choice([516, 677, 732, 788, 815, 1040, 1100])
        energy_kwh = round(duration * random.uniform(3.5, 9.0), 2)
        cost_kwh = random.uniform(0.18, 0.45)
        cost = round(energy_kwh * cost_kwh, 2)
        started = self._now() - timedelta(hours=random.randint(1, 30))
        record = {
            "firing_id": f"gbk_{secrets.token_hex(4)}",
            "firing_code": f"KILN-{random.randint(10000, 99999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "kiln_name": f"Kiln {random.randint(1, max(1, int(studio.get('kilns_count', 3) or 3)))}",
            "load_type": load_type,
            "pieces_count": random.randint(1, 24),
            "duration_hours": duration,
            "temperature_c": temp,
            "ramp_rate_c_per_hour": round(temp / max(duration, 0.5), 1),
            "annealing_temp_c": random.choice([482, 516, 538]),
            "energy_kwh": energy_kwh,
            "energy_cost": cost,
            "operator_name": self._person(),
            "started_at": self._iso(started),
            "completed_at": self._iso(started + timedelta(hours=duration + random.uniform(2, 8))),
            "shelf_used": random.choice(["Top", "Middle", "Bottom", "Full", "Partial"]),
            "kiln_washed": random.choice([True, True, False]),
            "glass": random.sample(self.PRODUCT_TYPES, k=random.randint(1, 4)),
            "studio": studio,
            "status": status or random.choice(["scheduled", "loading", "firing", "annealing", "completed", "completed", "failed"]),
            "notes": random.choice(["", "Hold 30 min at peak", "Slow ramp for thick pieces", "Inspection after cooling"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Studio Equipment Maintenance")
    def generate_studio_equipment_maintenance(self, studio=None, equipment_type=None, technician=None, start_date=None, status=None, overrides=None):
        """Generates an equipment maintenance record with cost, parts and next service.
        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``equipment_type`` (default ``None``): Optional equipment type override.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``maintenance_id``, ``maintenance_code``, ``studio_id``, ``studio_name``, ``equipment_type``, ``equipment_name``, ``technician_name``, ``date``, ``start_time``, ``duration_hours``, ``maintenance_type``, ``labor_cost``, ``parts_cost``, ``total_cost``, ``equipment_downtime_hours``, ``next_service_date``, ``studio``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Studio Equipment Maintenance |
        """
        studio = studio or self.generate_glassblowing_studio()
        equipment_type = equipment_type or random.choice(self.EQUIPMENT_TYPES)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        hours = random.randint(1, 8)
        labor_rate = random.uniform(150, 400)
        parts = round(random.uniform(0, 1500), 2)
        record = {
            "maintenance_id": f"gbm_{secrets.token_hex(4)}",
            "maintenance_code": f"MNT-{random.randint(10000, 99999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "equipment_type": equipment_type,
            "equipment_name": f"{equipment_type} #{random.randint(1, 6)}",
            "technician_name": technician or self._person(),
            "date": day.isoformat(),
            "start_time": random.choice(["08:00", "09:00", "10:00", "12:00"]),
            "duration_hours": hours,
            "maintenance_type": random.choice(["Preventive", "Corrective", "Inspection", "Calibration", "Thermocouple replacement", "Refractory repair"]),
            "labor_cost": round(hours * labor_rate, 2),
            "parts_cost": parts,
            "total_cost": round(hours * labor_rate + parts, 2),
            "equipment_downtime_hours": hours + random.randint(0, 6),
            "next_service_date": (day + timedelta(days=random.choice([30, 60, 90, 180]))).isoformat(),
            "studio": studio,
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "completed", "completed", "deferred"]),
            "notes": random.choice(["", "Check thermocouple", "Replace refractory bricks", "Calibrate controller", "Order spare elements"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Glass Studio Rental")
    def generate_glass_studio_rental(self, studio=None, artist=None, start_date=None, hours=None, status=None, overrides=None):
        """Generates a studio rental session with bench, equipment and reconciled total.
        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``artist`` (default ``None``): Optional tattoo artist dictionary used to link fields.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_code``, ``studio_id``, ``studio_name``, ``artist_id``, ``artist_name``, ``date``, ``start_time``, ``duration_hours``, ``bench``, ``furnace_access``, ``glory_hole_access``, ``kiln_annealing_included``, ``equipment_included``, ``hourly_rate``, ``subtotal``, ``resident_discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``currency``, ``safety_briefing``, ``studio``, ``artist``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Glass Studio Rental |
        """
        studio = studio or self.generate_glassblowing_studio()
        artist = artist or self.generate_glass_artist(studio=studio)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = float(hours) if hours is not None else random.choice([2, 3, 4, 6, 8])
        rate = float(studio.get("day_rental_rate", 800.0)) / 8.0
        subtotal = round(rate * duration, 2)
        discount_pct = 10 if artist.get("studio_resident") else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "rental_id": f"gbr_{secrets.token_hex(4)}",
            "rental_code": f"RENT-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "artist_id": artist.get("artist_id"),
            "artist_name": artist.get("name"),
            "date": day.isoformat(),
            "start_time": random.choice(["09:00", "10:00", "12:00", "14:00", "16:00"]),
            "duration_hours": duration,
            "bench": random.choice(["Bench 1", "Bench 2", "Bench 3", "Hot shop A", "Hot shop B"]),
            "furnace_access": True,
            "glory_hole_access": random.choice([True, True, False]),
            "kiln_annealing_included": random.choice([True, True, False]),
            "equipment_included": random.sample(["Jacks", "Shears", "Blowpipe", "Punty", "Paddle", "Mold", "Marver"], k=random.randint(2, 5)),
            "hourly_rate": round(rate, 2),
            "subtotal": subtotal,
            "resident_discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": studio.get("currency", "SAR"),
            "safety_briefing": random.choice([True, True, False]),
            "studio": studio,
            "artist": artist,
            "status": status or random.choice(["requested", "confirmed", "confirmed", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Bring own glass", "Assistant requested", "Kiln space reserved"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Glass Commission")
    def generate_glass_commission(self, studio=None, artist=None, customer_name=None, product_type=None, budget=None, status=None, overrides=None):
        """Generates a custom glass commission with budget, deposit, milestones and due date.
        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``artist`` (default ``None``): Optional tattoo artist dictionary used to link fields.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``product_type`` (default ``None``): Optional product type override; a realistic value is chosen when omitted.
        - ``budget`` (default ``None``): Optional budget value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``commission_id``, ``commission_code``, ``studio_id``, ``studio_name``, ``artist_id``, ``artist_name``, ``customer_name``, ``customer_phone``, ``product_type``, ``technique``, ``colors``, ``dimensions_cm``, ``brief``, ``total_price``, ``deposit_percent``, ``deposit_amount``, ``balance_due``, ``start_date``, ``due_date``, ``progress_percent``, ``revisions_included``, ``delivery_method``, ``currency``, ``studio``, ``artist``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Glass Commission |
        """
        studio = studio or self.generate_glassblowing_studio()
        artist = artist or self.generate_glass_artist(studio=studio)
        product_type = product_type or random.choice(self.PRODUCT_TYPES)
        total = round(float(budget) if budget is not None else random.uniform(600, 12000), 2)
        deposit_pct = random.choice([25, 30, 40, 50])
        deposit = round(total * deposit_pct / 100.0, 2)
        start = self._now().date()
        progress = random.choice([0, 10, 25, 40, 60, 80, 100])
        record = {
            "commission_id": f"gbx_{secrets.token_hex(4)}",
            "commission_code": f"COM-{random.randint(10000, 99999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "artist_id": artist.get("artist_id"),
            "artist_name": artist.get("name"),
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "product_type": product_type,
            "technique": random.choice(self.TECHNIQUES),
            "colors": random.sample(self.COLORS, k=random.randint(1, 3)),
            "dimensions_cm": f"{random.randint(15, 60)} x {random.randint(15, 50)} x {random.randint(10, 40)}",
            "brief": random.choice(["Conference award sculpture", "Custom lighting pendant", "Wedding gift vase", "Hotel lobby centerpiece", "Corporate gift set"]),
            "total_price": total,
            "deposit_percent": deposit_pct,
            "deposit_amount": deposit,
            "balance_due": round(total - deposit, 2),
            "start_date": start.isoformat(),
            "due_date": (start + timedelta(days=random.randint(14, 90))).isoformat(),
            "progress_percent": progress,
            "revisions_included": random.choice([1, 2, 3]),
            "delivery_method": random.choice(["Studio pickup", "Courier", "White-glove delivery"]),
            "currency": studio.get("currency", "SAR"),
            "studio": studio,
            "artist": artist,
            "status": status or random.choice(["inquiry", "quoted", "deposit_paid", "in_progress", "ready", "delivered", "cancelled"]),
            "notes": random.choice(["", "Customer approved sketch", "Fragile packing required", "Rush order", "Final payment due on delivery"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Glass Studio Invoice")
    def generate_glass_studio_invoice(self, studio=None, class_booking=None, rental=None, commission=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled studio invoice from a class, rental or commission.
        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``class_booking`` (default ``None``): Optional class booking value; the default or a generated value is used when omitted.
        - ``rental`` (default ``None``): Optional storage rental dictionary used to link fields.
        - ``commission`` (default ``None``): Optional commission value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``studio_id``, ``studio_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``studio``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Glass Studio Invoice |
        """
        studio = studio or self.generate_glassblowing_studio()
        items = []
        if class_booking:
            items.append({"description": f"{class_booking.get('class_type', 'Class')} - {class_booking.get('enrolled_count', 1)} seat(s)", "quantity": 1, "unit_price": float(class_booking.get("total_price", 0.0)) * max(1, int(class_booking.get("enrolled_count", 1)))})
        if rental:
            items.append({"description": f"Studio rental - {rental.get('duration_hours', 1)}h", "quantity": 1, "unit_price": float(rental.get("subtotal", 0.0))})
        if commission:
            items.append({"description": f"Custom {commission.get('product_type', 'glass')} commission", "quantity": 1, "unit_price": float(commission.get("total_price", 0.0))})
        if not items:
            items.append({"description": "Glassblowing studio day pass", "quantity": 1, "unit_price": float(studio.get("day_rental_rate", 800.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"gbi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-GBS-{random.randint(100000, 999999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": studio.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "studio": studio,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes materials", "VAT 15%", "Thank you for supporting local artists"]),
        }
        return self._merge_overrides(record, overrides)
