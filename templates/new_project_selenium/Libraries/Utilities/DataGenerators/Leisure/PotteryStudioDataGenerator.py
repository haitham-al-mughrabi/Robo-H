import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PotteryStudioDataGenerator:
    """
    Robot Framework library for pottery-studio test data: studios, instructors,
    members, workshop classes, enrollments, pottery pieces, kiln firings, glazes,
    memberships and invoices.

    Generators are dynamic, derive class totals, kiln durations and energy costs,
    glaze totals, membership fees and invoice totals from linked records and
    accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${studio}= | Generate Pottery Studio | city=Riyadh |
    | ${studio_class}= | Generate Pottery Workshop Class | capacity=12 |
    | ${firing}= | Generate Pottery Kiln Firing | pieces_count=20 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CLAY_TYPES = ["Stoneware", "Earthenware", "Porcelain", "Terracotta", "Raku Clay", "Paper Clay", "Slip Casting", "Buff Stoneware", "Grogged Stoneware"]
    TECHNIQUES = ["Wheel Throwing", "Hand Building", "Slab Building", "Coiling", "Pinch Pots", "Glazing", "Raku Firing", "Kiln Firing", "Sculpting", "Underglazing", "Sgraffito", "Slip Decoration"]
    KILN_TYPES = ["Electric Kiln", "Gas Kiln", "Raku Kiln", "Wood Kiln", "Test Kiln", "Top-Loading Kiln", "Front-Loading Kiln"]
    MEMBERSHIP_TIERS = {"Taster": 250.0, "Social": 700.0, "Studio": 1800.0, "Member Plus": 3200.0, "Studio Pro": 5400.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    STUDIO_NAMES = ["Clay House", "Earth & Fire Studio", "Al Noor Pottery", "Wheel & Kiln", "Desert Clay", "Handmade Studio", "Terra Studio", "Mud & Flame"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(PotteryStudioDataGenerator.FIRST_NAMES)} {random.choice(PotteryStudioDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Pottery Studio Clay Types")
    def get_pottery_studio_clay_types(self):
        """Returns supported pottery clay types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Pottery Studio Clay Types |
        """
        return list(self.CLAY_TYPES)

    @keyword("Get Pottery Studio Techniques")
    def get_pottery_studio_techniques(self):
        """Returns supported pottery studio techniques.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Pottery Studio Techniques |
        """
        return list(self.TECHNIQUES)

    @keyword("Generate Pottery Studio")
    def generate_pottery_studio(self, name=None, city=None, status=None, overrides=None):
        """Generates a pottery studio with wheels, kilns, instructors, members, classes and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``studio_id``, ``studio_code``, ``name``, ``owner_name``, ``head_instructor``, ``studio_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``wheels_count``, ``hand_building_tables``, ``kilns_count``, ``kiln_types``, ``clay_types``, ``techniques``, ``instructors_count``, ``members_count``, ``classes_per_week``, ``clay_price_per_kg``, ``firing_fee_per_piece``, ``wheel_hourly_rate``, ``glaze_room``, ``open_studio_hours``, ``gallery``, ``gift_shop``, ``cafe``, ``membership_tiers``, ``wheelchair_accessible``, ``parking_spaces``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pottery Studio |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.STUDIO_NAMES)} {city}"
        record = {
            "studio_id": f"pot_{secrets.token_hex(4)}",
            "studio_code": f"POT-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "head_instructor": self._person(),
            "studio_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"hello_{secrets.token_hex(3)}@pottery.example.sa",
            "website": f"https://www.pottery_{secrets.token_hex(2)}.example.sa",
            "wheels_count": random.randint(2, 30),
            "hand_building_tables": random.randint(2, 20),
            "kilns_count": random.randint(1, 6),
            "kiln_types": random.sample(self.KILN_TYPES, k=random.randint(1, 3)),
            "clay_types": random.sample(self.CLAY_TYPES, k=random.randint(4, 7)),
            "techniques": random.sample(self.TECHNIQUES, k=random.randint(5, 9)),
            "instructors_count": random.randint(1, 14),
            "members_count": random.randint(30, 600),
            "classes_per_week": random.randint(3, 40),
            "clay_price_per_kg": round(random.uniform(12, 45), 2),
            "firing_fee_per_piece": round(random.uniform(10, 45), 2),
            "wheel_hourly_rate": round(random.uniform(40, 140), 2),
            "glaze_room": random.choice([True, True, False]),
            "open_studio_hours": random.choice([True, True, False]),
            "gallery": random.choice([True, True, False]),
            "gift_shop": random.choice([True, True, False]),
            "cafe": random.choice([True, False]),
            "membership_tiers": list(self.MEMBERSHIP_TIERS.keys()),
            "wheelchair_accessible": random.choice([True, True, False]),
            "parking_spaces": random.randint(5, 100),
            "opening_hours": random.choice(["09:00-21:00", "10:00-22:00", "09:00-18:00", "Sunday-Thursday 10:00-20:00"]),
            "staff_count": random.randint(3, 50),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1000),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "class_day", "kiln_day", "maintenance", "closed"]),
            "notes": random.choice(["", "Open studio hours", "Raku firings monthly", "Gallery on site", "Beginner friendly"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Pottery Instructor")
    def generate_pottery_instructor(self, studio=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a pottery instructor with specialty, certifications, languages, rate and status.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``instructor_id``, ``instructor_code``, ``studio_id``, ``studio_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``hourly_rate``, ``classes_per_week``, ``students_per_class``, ``rating``, ``studio``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pottery Instructor |
        """
        studio = studio or self.generate_pottery_studio()
        name = name or self._person()
        record = {
            "instructor_id": f"poti_{secrets.token_hex(4)}",
            "instructor_code": f"INS-{random.randint(10000, 99999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@instructor.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Wheel Throwing", "Hand Building", "Glazing Chemistry", "Raku", "Sculpting", "Kiln Firing", "Porcelain", "Children's Classes", "Slip Casting"]),
            "certifications": random.sample(["Ceramics Diploma", "Kiln Safety", "First Aid", "Glaze Chemistry", "Teaching Certificate", "Raku Safety"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 28),
            "languages": random.sample(["Arabic", "English", "French", "Turkish", "Japanese"], k=random.randint(1, 3)),
            "hourly_rate": round(random.uniform(90, 350), 2),
            "classes_per_week": random.randint(2, 16),
            "students_per_class": random.randint(4, 16),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "studio": studio,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "teaching", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Wheel specialist", "Glaze expert", "Kids classes", "Bilingual"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Pottery Member")
    def generate_pottery_member(self, studio=None, name=None, skill_level=None, status=None, overrides=None):
        """Generates a pottery member with skill level, preferences, membership tier and contact details.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``skill_level`` (default ``None``): Optional skill level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``member_id``, ``member_code``, ``studio_id``, ``studio_name``, ``name``, ``email``, ``phone``, ``skill_level``, ``preferred_technique``, ``favorite_clay``, ``membership_tier``, ``classes_taken``, ``pieces_made``, ``kiln_firings``, ``has_own_tools``, ``joined_date``, ``studio``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pottery Member |
        """
        studio = studio or self.generate_pottery_studio()
        name = name or self._person()
        record = {
            "member_id": f"potm_{secrets.token_hex(4)}",
            "member_code": f"MEM-{random.randint(100000, 999999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@member.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "skill_level": skill_level or random.choice(["Beginner", "Beginner", "Intermediate", "Advanced", "Professional"]),
            "preferred_technique": random.choice(studio.get("techniques", self.TECHNIQUES)),
            "favorite_clay": random.choice(studio.get("clay_types", self.CLAY_TYPES)),
            "membership_tier": random.choice(list(self.MEMBERSHIP_TIERS.keys())),
            "classes_taken": random.randint(0, 80),
            "pieces_made": random.randint(0, 300),
            "kiln_firings": random.randint(0, 120),
            "has_own_tools": random.choice([True, True, False]),
            "joined_date": (self._now().date() - timedelta(days=random.randint(20, 1800))).isoformat(),
            "studio": studio,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "enrolled", "paused", "inactive"]),
            "notes": random.choice(["", "Wheel focus", "Glaze enthusiast", "Gift member", "Exhibition participant"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Pottery Workshop Class")
    def generate_pottery_workshop_class(self, studio=None, instructor=None, title=None, start_date=None, duration_hours=None, capacity=None, enrolled=None, status=None, overrides=None):
        """Generates a workshop class with schedule, capacity, enrolled count, fees, VAT and total.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``title`` (default ``None``): Optional title override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``duration_hours`` (default ``None``): Optional duration in hours.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``enrolled`` (default ``None``): Optional enrolled value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``class_id``, ``class_code``, ``studio_id``, ``studio_name``, ``instructor_id``, ``instructor_name``, ``title``, ``technique``, ``date``, ``start_time``, ``duration_hours``, ``capacity``, ``enrolled``, ``seats_remaining``, ``level``, ``price_per_person``, ``clay_included``, ``firing_included``, ``materials_included``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``studio``, ``instructor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pottery Workshop Class |
        """
        studio = studio or self.generate_pottery_studio()
        instructor = instructor or self.generate_pottery_instructor(studio=studio)
        title = title or random.choice(["Beginner Wheel Throwing", "Hand Building Basics", "Glaze Workshop", "Raku Experience", "Kids Clay Club", "Date Night Pottery", "Sculpting Animals", "Advanced Wheel", "Porcelain Workshop"])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        hours = float(duration_hours) if duration_hours is not None else random.choice([2, 2.5, 3, 4, 6])
        cap = int(capacity) if capacity is not None else random.choice([8, 10, 12, 16, 20])
        count = int(enrolled) if enrolled is not None else random.randint(0, cap)
        price = round(hours * random.uniform(55, 130), 2)
        subtotal = round(price * count, 2)
        discount_pct = 10 if count >= cap and cap > 0 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "class_id": f"potc_{secrets.token_hex(4)}",
            "class_code": f"CLASS-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "instructor_id": instructor.get("instructor_id"),
            "instructor_name": instructor.get("name"),
            "title": title,
            "technique": random.choice(studio.get("techniques", self.TECHNIQUES)),
            "date": day.isoformat(),
            "start_time": random.choice(["09:00", "10:00", "11:00", "15:00", "17:00", "18:30"]),
            "duration_hours": hours,
            "capacity": cap,
            "enrolled": count,
            "seats_remaining": 0,
            "level": random.choice(["Beginner", "All Levels", "Intermediate", "Advanced", "Kids", "Family"]),
            "price_per_person": price,
            "clay_included": random.choice([True, True, True, False]),
            "firing_included": random.choice([True, True, False]),
            "materials_included": random.choice([True, True, False]),
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "studio": studio,
            "instructor": instructor,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["planned", "open", "open", "full", "in_progress", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Clay included", "Bring apron", "Firing included", "Beginner friendly"]),
        }
        record["seats_remaining"] = max(0, cap - count)
        return self._merge_overrides(record, overrides)

    @keyword("Generate Pottery Class Enrollment")
    def generate_pottery_class_enrollment(self, studio=None, studio_class=None, member=None, enrollment_date=None, status=None, overrides=None):
        """Generates a class enrollment with fee, payment state, attendance and status.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``studio_class`` (default ``None``): Optional studio class value; the default or a generated value is used when omitted.
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``enrollment_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``enrollment_id``, ``enrollment_code``, ``studio_id``, ``class_id``, ``class_title``, ``member_id``, ``member_name``, ``date``, ``fee``, ``paid``, ``payment_method``, ``attendance_status``, ``materials_kit_issued``, ``beginner_class``, ``studio``, ``studio_class``, ``member``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pottery Class Enrollment |
        """
        studio = studio or self.generate_pottery_studio()
        studio_class = studio_class or self.generate_pottery_workshop_class(studio=studio)
        member = member or self.generate_pottery_member(studio=studio)
        day = date.fromisoformat(str(enrollment_date)) if enrollment_date else self._date_from_days(0)
        record = {
            "enrollment_id": f"pote_{secrets.token_hex(4)}",
            "enrollment_code": f"ENR-{random.randint(100000, 999999)}",
            "studio_id": studio.get("studio_id"),
            "class_id": studio_class.get("class_id"),
            "class_title": studio_class.get("title"),
            "member_id": member.get("member_id"),
            "member_name": member.get("name"),
            "date": day.isoformat(),
            "fee": float(studio_class.get("price_per_person", 200.0)),
            "paid": random.choice([True, True, False]),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "attendance_status": random.choice(["Not started", "Attended", "Attended", "Missed", "Rescheduled"]),
            "materials_kit_issued": random.choice([True, True, False]),
            "beginner_class": studio_class.get("level") == "Beginner",
            "studio": studio,
            "studio_class": studio_class,
            "member": member,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["registered", "registered", "confirmed", "confirmed", "attended", "cancelled", "no_show"]),
            "notes": random.choice(["", "Paid enrollment", "Kit issued", "Rescheduled once", "First pottery class"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Pottery Clay Piece")
    def generate_pottery_clay_piece(self, studio=None, member=None, studio_class=None, name=None, clay_type=None, technique=None, created_date=None, weight_kg=None, status=None, overrides=None):
        """Generates a pottery piece with clay, technique, weight, status and estimated value.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``studio_class`` (default ``None``): Optional studio class value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``clay_type`` (default ``None``): Optional clay type override; a realistic value is chosen when omitted.
        - ``technique`` (default ``None``): Optional technique value; the default or a generated value is used when omitted.
        - ``created_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``weight_kg`` (default ``None``): Optional weight in kilograms.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``piece_id``, ``piece_code``, ``studio_id``, ``member_id``, ``member_name``, ``class_id``, ``name``, ``type``, ``clay_type``, ``technique``, ``weight_kg``, ``height_cm``, ``diameter_cm``, ``created_date``, ``drying_days``, ``bisque_fired``, ``glazed``, ``glaze_fired``, ``firing_type``, ``condition``, ``estimated_value``, ``for_sale``, ``gallery_featured``, ``studio``, ``member``, ``studio_class``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pottery Clay Piece |
        """
        studio = studio or self.generate_pottery_studio()
        member = member or self.generate_pottery_member(studio=studio)
        studio_class = studio_class or self.generate_pottery_workshop_class(studio=studio)
        clay_type = clay_type or random.choice(studio.get("clay_types", self.CLAY_TYPES))
        technique = technique or random.choice(studio.get("techniques", self.TECHNIQUES))
        name = name or f"{random.choice(['Desert', 'Blue', 'Earth', 'Rustic', 'Wabi-Sabi', 'Ivory', 'Saffron', 'Terracotta'])} {random.choice(['Vase', 'Mug', 'Bowl', 'Plate', 'Jug', 'Planter', 'Cup', 'Sculpture'])}"
        day = date.fromisoformat(str(created_date)) if created_date else self._date_from_days(0)
        weight = float(weight_kg) if weight_kg is not None else round(random.uniform(0.2, 4.5), 2)
        estimated = round(weight * random.uniform(60, 220) + random.uniform(20, 120), 2)
        record = {
            "piece_id": f"potp_{secrets.token_hex(4)}",
            "piece_code": f"PC-{random.randint(10000, 99999)}",
            "studio_id": studio.get("studio_id"),
            "member_id": member.get("member_id"),
            "member_name": member.get("name"),
            "class_id": studio_class.get("class_id"),
            "name": name,
            "type": random.choice(["Vase", "Mug", "Bowl", "Plate", "Jug", "Planter", "Cup", "Sculpture", "Teapot", "Dish"]),
            "clay_type": clay_type,
            "technique": technique,
            "weight_kg": weight,
            "height_cm": round(random.uniform(5, 40), 1),
            "diameter_cm": round(random.uniform(5, 35), 1),
            "created_date": day.isoformat(),
            "drying_days": random.choice([3, 5, 7, 10, 14]),
            "bisque_fired": random.choice([True, True, False]),
            "glazed": random.choice([True, True, False]),
            "glaze_fired": random.choice([True, True, False]),
            "firing_type": random.choice(["Electric", "Electric", "Gas", "Raku", "Wood", "Not Fired"]),
            "condition": random.choice(["Greenware", "Leather-hard", "Bisque", "Glazed", "Finished", "Cracked"]),
            "estimated_value": estimated,
            "for_sale": random.choice([True, False]),
            "gallery_featured": random.choice([True, False]),
            "studio": studio,
            "member": member,
            "studio_class": studio_class,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["greenware", "drying", "bisque_fired", "glazed", "finished", "finished", "cracked"]),
            "notes": random.choice(["", "Gallery quality", "Gift piece", "Needs glaze", "Raku finish"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Pottery Kiln Firing")
    def generate_pottery_kiln_firing(self, studio=None, instructor=None, firing_date=None, kiln_name=None, pieces_count=None, temperature_c=None, status=None, overrides=None):
        """Generates a kiln firing with temperature, duration, energy cost, pieces, VAT and total.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``firing_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``kiln_name`` (default ``None``): Optional kiln name override; a realistic value is chosen when omitted.
        - ``pieces_count`` (default ``None``): Optional number of pieces items; randomized when omitted.
        - ``temperature_c`` (default ``None``): Optional temperature c value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``firing_id``, ``firing_code``, ``studio_id``, ``instructor_id``, ``instructor_name``, ``kiln_name``, ``date``, ``start_time``, ``kiln_type``, ``firing_type``, ``pieces_count``, ``temperature_c``, ``duration_hours``, ``energy_kwh``, ``energy_cost``, ``firing_fee_per_piece``, ``firing_fee``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``cone``, ``soak_minutes``, ``ventilation_ok``, ``pieces_cracked``, ``quality_check_passed``, ``studio``, ``instructor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pottery Kiln Firing |
        """
        studio = studio or self.generate_pottery_studio()
        instructor = instructor or self.generate_pottery_instructor(studio=studio)
        day = date.fromisoformat(str(firing_date)) if firing_date else self._date_from_days(0)
        kiln_name = kiln_name or random.choice(["Kiln 1", "Kiln 2", "Raku Kiln", "Test Kiln", "Large Front Loader", "Studio Kiln"])
        count = int(pieces_count) if pieces_count is not None else random.randint(3, 80)
        temp = int(temperature_c) if temperature_c is not None else random.choice([600, 800, 1000, 1060, 1220, 1240, 1280])
        duration = max(1.0, round(temp / random.uniform(25, 45) + random.uniform(1.5, 4.0), 1))
        energy_kwh = round(duration * random.uniform(3.0, 9.0), 2)
        energy_cost = round(energy_kwh * float(studio.get("power_cost_per_kwh", 0.35) or 0.35), 2)
        firing_fee = round(count * float(studio.get("firing_fee_per_piece", 20.0)), 2)
        subtotal = round(energy_cost + firing_fee, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "firing_id": f"potkf_{secrets.token_hex(4)}",
            "firing_code": f"FIR-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "studio_id": studio.get("studio_id"),
            "instructor_id": instructor.get("instructor_id"),
            "instructor_name": instructor.get("name"),
            "kiln_name": kiln_name,
            "date": day.isoformat(),
            "start_time": random.choice(["06:00", "08:00", "10:00", "14:00", "18:00"]),
            "kiln_type": random.choice(studio.get("kiln_types", self.KILN_TYPES)),
            "firing_type": random.choice(["Bisque", "Bisque", "Glaze", "Raku", "Wood", "Crystalline"]),
            "pieces_count": count,
            "temperature_c": temp,
            "duration_hours": duration,
            "energy_kwh": energy_kwh,
            "energy_cost": energy_cost,
            "firing_fee_per_piece": float(studio.get("firing_fee_per_piece", 20.0)),
            "firing_fee": firing_fee,
            "subtotal": subtotal,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "cone": random.choice(["04", "06", "08", "5", "6", "10"]),
            "soak_minutes": random.choice([0, 10, 15, 20, 30]),
            "ventilation_ok": True,
            "pieces_cracked": random.randint(0, max(1, count // 8)),
            "quality_check_passed": random.choice([True, True, True, False]),
            "studio": studio,
            "instructor": instructor,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "loading", "firing", "cooling", "completed", "completed", "completed", "failed"]),
            "notes": random.choice(["", "Cooling overnight", "Raku reduction", "No cracks", "Kiln shelves cleaned"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Pottery Glaze")
    def generate_pottery_glaze(self, studio=None, name=None, glaze_type=None, color=None, firing_temp_c=None, quantity_liters=None, status=None, overrides=None):
        """Generates a glaze with type, color, firing temperature, quantity, cost, VAT and total.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``glaze_type`` (default ``None``): Optional glaze type override; a realistic value is chosen when omitted.
        - ``color`` (default ``None``): Optional color value; the default or a generated value is used when omitted.
        - ``firing_temp_c`` (default ``None``): Optional firing temp c value; the default or a generated value is used when omitted.
        - ``quantity_liters`` (default ``None``): Optional quantity liters value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``glaze_id``, ``glaze_code``, ``studio_id``, ``name``, ``glaze_type``, ``color``, ``finish``, ``firing_temp_c``, ``quantity_liters``, ``unit_cost_per_liter``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``ingredients``, ``food_safe``, ``food_safe_tested``, ``trial_tested``, ``stock_location``, ``studio``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pottery Glaze |
        """
        studio = studio or self.generate_pottery_studio()
        name = name or f"{random.choice(['Celadon', 'Tenmoku', 'Shino', 'Cobalt', 'Copper Red', 'Matte White', 'Oatmeal', 'Sage', 'Midnight'])} Glaze"
        qtys = float(quantity_liters) if quantity_liters is not None else round(random.uniform(0.5, 20.0), 2)
        unit_cost = round(random.uniform(25, 140), 2)
        subtotal = round(unit_cost * qtys, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "glaze_id": f"potg_{secrets.token_hex(4)}",
            "glaze_code": f"GLZ-{random.randint(1000, 9999)}",
            "studio_id": studio.get("studio_id"),
            "name": name,
            "glaze_type": glaze_type or random.choice(["Mid-Fire", "High-Fire", "Low-Fire", "Raku", "Crystalline", "Commercial", "Studio Mixed"]),
            "color": color or random.choice(["White", "Blue", "Green", "Black", "Turquoise", "Amber", "Pink", "Cream", "Gray", "Red"]),
            "finish": random.choice(["Glossy", "Satin", "Matte", "Crawling", "Crackle", "Metallic"]),
            "firing_temp_c": int(firing_temp_c) if firing_temp_c is not None else random.choice([1000, 1060, 1220, 1240, 1280]),
            "quantity_liters": qtys,
            "unit_cost_per_liter": unit_cost,
            "subtotal": subtotal,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "ingredients": random.sample(["Silica", "Feldspar", "Kaolin", "Whiting", "Bentonite", "Copper carbonate", "Cobalt oxide", "Iron oxide", "Rutile"], k=random.randint(3, 6)),
            "food_safe": random.choice([True, True, False]),
            "food_safe_tested": random.choice([True, False]),
            "trial_tested": random.choice([True, True, False]),
            "stock_location": random.choice(["Glaze Room Shelf A", "Glaze Room Shelf B", "Storage Room", "Class Room"]),
            "studio": studio,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["in_stock", "in_stock", "in_stock", "low_stock", "testing", "out_of_stock", "discontinued"]),
            "notes": random.choice(["", "Food safe tested", "Great on porcelain", "Crawls on stoneware", "Studio favorite"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Pottery Studio Membership")
    def generate_pottery_studio_membership(self, studio=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a pottery membership with tier, fees, benefits, discount, VAT, total and validity.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``studio_id``, ``studio_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``open_studio_hours_monthly``, ``class_discount_percent``, ``firing_discount_percent``, ``clay_included_kg``, ``glaze_access``, ``storage_shelf``, ``guest_passes``, ``studio``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pottery Studio Membership |
        """
        studio = studio or self.generate_pottery_studio()
        member_name = member_name or self._person()
        tier = tier if tier in self.MEMBERSHIP_TIERS else random.choice(list(self.MEMBERSHIP_TIERS.keys()))
        duration = int(months) if months is not None else random.choice([3, 6, 12])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        annual = self.MEMBERSHIP_TIERS[tier]
        monthly = round(annual / 12.0, 2)
        subtotal = round(monthly * duration, 2)
        discount_pct = 15 if duration >= 12 else (5 if duration >= 6 else 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "membership_id": f"potmm_{secrets.token_hex(4)}",
            "membership_number": f"POTM-{random.randint(100000, 999999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "member_name": member_name,
            "tier": tier,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration * 30)).isoformat(),
            "months": duration,
            "monthly_fee": monthly,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "open_studio_hours_monthly": {"Taster": 2, "Social": 6, "Studio": 16, "Member Plus": 30, "Studio Pro": 50}.get(tier, 4),
            "class_discount_percent": {"Taster": 0, "Social": 5, "Studio": 10, "Member Plus": 15, "Studio Pro": 25}.get(tier, 5),
            "firing_discount_percent": {"Taster": 0, "Social": 5, "Studio": 10, "Member Plus": 15, "Studio Pro": 25}.get(tier, 5),
            "clay_included_kg": {"Taster": 0, "Social": 2, "Studio": 8, "Member Plus": 15, "Studio Pro": 30}.get(tier, 0),
            "glaze_access": random.choice([True, True, False]),
            "storage_shelf": tier in ("Studio", "Member Plus", "Studio Pro"),
            "guest_passes": {"Taster": 0, "Social": 1, "Studio": 2, "Member Plus": 4, "Studio Pro": 6}.get(tier, 1),
            "studio": studio,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Shelf space assigned", "Clay included", "Renewal reminder set", "Class discount applied"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Pottery Studio Invoice")
    def generate_pottery_studio_invoice(self, studio=None, enrollment=None, kiln_firing=None, glaze=None, membership=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled pottery invoice from enrollments, kiln firings, glazes and memberships.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``enrollment`` (default ``None``): Optional enrollment value; the default or a generated value is used when omitted.
        - ``kiln_firing`` (default ``None``): Optional kiln firing value; the default or a generated value is used when omitted.
        - ``glaze`` (default ``None``): Optional glaze value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``studio_id``, ``studio_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``studio``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pottery Studio Invoice |
        """
        studio = studio or self.generate_pottery_studio()
        items = []
        if enrollment:
            items.append({"description": f"Class enrollment: {enrollment.get('class_title', '')}", "quantity": 1, "unit_price": float(enrollment.get("fee", 0.0))})
        if kiln_firing:
            items.append({"description": f"Kiln firing {kiln_firing.get('firing_code', '')} ({kiln_firing.get('pieces_count', 0)} pieces)", "quantity": 1, "unit_price": float(kiln_firing.get("subtotal", 0.0))})
        if glaze:
            items.append({"description": f"Glaze: {glaze.get('name', '')} ({glaze.get('quantity_liters', 0)} L)", "quantity": 1, "unit_price": float(glaze.get("subtotal", 0.0))})
        if membership:
            items.append({"description": f"{membership.get('tier', '')} pottery membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("subtotal", 0.0))})
        if not items:
            items.append({"description": "Pottery class", "quantity": 1, "unit_price": 200.0})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"poti2_{secrets.token_hex(4)}",
            "invoice_number": f"INV-POT-{random.randint(100000, 999999)}",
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
            "notes": random.choice(["", "Includes VAT", "Member discount applied", "Kiln firing included", "Class enrollment included"]),
        }
        return self._merge_overrides(record, overrides)
