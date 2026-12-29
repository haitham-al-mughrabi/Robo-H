import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class AdventureTourDataGenerator:
    """
    Robot Framework library for adventure-tour test data: operators, guides,
    tours, departures, participants, bookings, equipment, safety briefings,
    incidents and invoices.

    Generators are dynamic, derive capacity, occupancy, risk and totals from
    parent records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${operator}= | Generate Adventure Tour Operator | city=AlUla |
    | ${tour}= | Generate Adventure Tour | tour_type=Desert Trek |
    | ${booking}= | Generate Adventure Tour Booking | participants=2 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    TOUR_TYPES = ["Hiking", "Desert Trek", "Rock Climbing", "Caving", "Kayaking", "Rafting", "Mountain Biking", "Camping Expedition", "Sandboarding", "Zip Lining", "Snorkeling", "Via Ferrata"]
    DIFFICULTY_LEVELS = ["Easy", "Moderate", "Challenging", "Difficult", "Extreme"]
    EQUIPMENT_CATEGORIES = ["Climbing", "Camping", "Water Sports", "Safety", "Navigation", "Biking", "Caving", "Communication"]
    INCIDENT_TYPES = ["Slip and fall", "Dehydration", "Equipment failure", "Weather change", "Lost participant", "Minor injury", "Vehicle issue", "Wildlife encounter"]
    CITIES = ["AlUla", "Riyadh", "Jeddah", "Abha", "Taif", "Tabuk", "Neom", "Dammam", "Makkah"]
    REGIONS = ["Mountain", "Desert", "Coast", "Valley", "Canyon", "Plateau", "Island", "Oasis"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    OPERATOR_NAMES = ["Peak Adventures", "Desert Trail Co", "Wild Horizon", "Summit Guides", "Blue Coast Adventures", "Rift Valley Tours", "Nomad Trails", "Vertical World"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(AdventureTourDataGenerator.FIRST_NAMES)} {random.choice(AdventureTourDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Adventure Tour Types")
    def get_adventure_tour_types(self):
        """Returns supported adventure tour types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Adventure Tour Types |
        """
        return list(self.TOUR_TYPES)

    @keyword("Get Adventure Tour Difficulty Levels")
    def get_adventure_tour_difficulty_levels(self):
        """Returns supported adventure tour difficulty levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Adventure Tour Difficulty Levels |
        """
        return list(self.DIFFICULTY_LEVELS)

    @keyword("Generate Adventure Tour Operator")
    def generate_adventure_tour_operator(self, name=None, city=None, status=None, overrides=None):
        """Generates an adventure-tour operator with activities, guides, fleet, insurance and ratings.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``operator_id``, ``operator_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``region``, ``address``, ``phone``, ``email``, ``website``, ``tour_types``, ``difficulty_levels``, ``guides_count``, ``vehicles_count``, ``max_group_size``, ``difficulty_max``, ``equipment_rental``, ``camping_gear``, ``transport_included``, ``meals_included``, ``insurance_included``, ``licensed``, ``license_number``, ``license_expiry``, ``safety_record_years``, ``rescue_certified``, ``hospitality_partners``, ``price_range_min``, ``price_range_max``, ``languages``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Adventure Tour Operator |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.OPERATOR_NAMES)} {city}"
        record = {
            "operator_id": f"ato_{secrets.token_hex(4)}",
            "operator_code": f"ATO-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "operations_manager": self._person(),
            "city": city,
            "region": random.choice(self.REGIONS),
            "address": f"{random.choice(['Tourism Road', 'Main Street', 'Adventure Way', 'Valley Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"book_{secrets.token_hex(3)}@adventuretours.example.sa",
            "website": f"https://www.adventuretours_{secrets.token_hex(2)}.example.sa",
            "tour_types": random.sample(self.TOUR_TYPES, k=random.randint(4, 8)),
            "difficulty_levels": random.sample(self.DIFFICULTY_LEVELS, k=random.randint(3, 5)),
            "guides_count": random.randint(3, 40),
            "vehicles_count": random.randint(1, 25),
            "max_group_size": random.choice([8, 10, 12, 16, 20, 25, 30]),
            "difficulty_max": random.choice(self.DIFFICULTY_LEVELS),
            "equipment_rental": random.choice([True, True, False]),
            "camping_gear": random.choice([True, True, False]),
            "transport_included": random.choice([True, True, False]),
            "meals_included": random.choice([True, False]),
            "insurance_included": True,
            "licensed": random.choice([True, True, True, False]),
            "license_number": f"TOUR-{random.randint(10000, 99999)}",
            "license_expiry": self._date_from_days(random.randint(60, 900)).isoformat(),
            "safety_record_years": random.randint(0, 20),
            "rescue_certified": random.choice([True, True, False]),
            "hospitality_partners": random.randint(0, 12),
            "price_range_min": round(random.uniform(150, 900), 2),
            "price_range_max": round(random.uniform(1500, 12000), 2),
            "languages": random.sample(["Arabic", "English", "French", "German", "Spanish"], k=random.randint(1, 4)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "reviews_count": random.randint(10, 2200),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "in_season", "off_season", "maintenance", "closed"]),
            "notes": random.choice(["", "Small-group tours", "Certified mountain guides", "Camping gear available", "Family friendly options"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Adventure Tour Guide")
    def generate_adventure_tour_guide(self, operator=None, name=None, specialty=None, status=None, overrides=None):
        """Generates an adventure guide with specialties, certifications, experience and languages.

        Arguments:
        - ``operator`` (default ``None``): Optional existing operator record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``guide_id``, ``guide_code``, ``operator_id``, ``operator_name``, ``name``, ``email``, ``phone``, ``specialty``, ``secondary_specialties``, ``certifications``, ``experience_years``, ``languages``, ``tours_led``, ``difficulty_max``, ``first_aid_certified``, ``rescue_certified``, ``rating``, ``daily_rate``, ``operator``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Adventure Tour Guide |
        """
        operator = operator or self.generate_adventure_tour_operator()
        name = name or self._person()
        record = {
            "guide_id": f"atg_{secrets.token_hex(4)}",
            "guide_code": f"GUIDE-{random.randint(10000, 99999)}",
            "operator_id": operator.get("operator_id"),
            "operator_name": operator.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@guide.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(operator.get("tour_types", self.TOUR_TYPES)),
            "secondary_specialties": random.sample(self.TOUR_TYPES, k=random.randint(1, 3)),
            "certifications": random.sample(["Wilderness First Responder", "First Aid", "Rope Access", "Swift Water Rescue", "Mountain Guide", "Cave Rescue", "Leave No Trace", "Tour Guide License"], k=random.randint(2, 5)),
            "experience_years": random.randint(1, 25),
            "languages": random.sample(["Arabic", "English", "French", "German", "Spanish", "Mandarin"], k=random.randint(1, 4)),
            "tours_led": random.randint(20, 2000),
            "difficulty_max": random.choice(self.DIFFICULTY_LEVELS),
            "first_aid_certified": random.choice([True, True, False]),
            "rescue_certified": random.choice([True, True, False]),
            "rating": round(random.uniform(4.2, 5.0), 1),
            "daily_rate": round(random.uniform(250, 900), 2),
            "operator": operator,
            "status": status or random.choice(["active", "active", "active", "leading", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Survival specialist", "Bilingual", "Photography guide", "Canyon expert"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Adventure Tour")
    def generate_adventure_tour(self, operator=None, title=None, tour_type=None, difficulty=None, duration_days=None, max_group_size=None, price_per_person=None, start_date=None, status=None, overrides=None):
        """Generates an adventure tour with type, difficulty, duration, group size, inclusions and price.

        Arguments:
        - ``operator`` (default ``None``): Optional existing operator record to link or reuse.
        - ``title`` (default ``None``): Optional title override.
        - ``tour_type`` (default ``None``): Optional tour type override; a realistic value is chosen when omitted.
        - ``difficulty`` (default ``None``): Optional difficulty value; the default or a generated value is used when omitted.
        - ``duration_days`` (default ``None``): Optional trip or billing duration in days.
        - ``max_group_size`` (default ``None``): Maximum allowed value for max group size.
        - ``price_per_person`` (default ``None``): Optional price per person value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``tour_id``, ``tour_code``, ``operator_id``, ``operator_name``, ``title``, ``tour_type``, ``difficulty``, ``region``, ``city``, ``meeting_point``, ``start_date``, ``end_date``, ``duration_days``, ``duration_nights``, ``distance_km``, ``max_group_size``, ``min_group_size``, ``difficulty_rating``, ``age_min``, ``price_per_person``, ``deposit_percent``, ``inclusions``, ``exclusions``, ``physical_requirement``, ``swimming_required``, ``equipment_provided``, ``transport_included``, ``languages``, ``min_participants``, ``operator``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Adventure Tour |
        """
        operator = operator or self.generate_adventure_tour_operator()
        tour_type = tour_type or random.choice(operator.get("tour_types", self.TOUR_TYPES))
        difficulty = difficulty or random.choice(operator.get("difficulty_levels", self.DIFFICULTY_LEVELS))
        title = title or f"{tour_type} {random.choice(['Expedition', 'Experience', 'Escape', 'Challenge', 'Discovery', 'Weekend'])}"
        days = int(duration_days) if duration_days is not None else random.choice([1, 2, 3, 5, 7, 10])
        cap = int(max_group_size) if max_group_size is not None else int(operator.get("max_group_size", 12) or 12)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(random.randint(1, 30))
        price = float(price_per_person) if price_per_person is not None else round(random.uniform(250, 5500) * max(1, days / 2.0), 2)
        record = {
            "tour_id": f"att_{secrets.token_hex(4)}",
            "tour_code": f"TOUR-{tour_type[:3].upper()}-{random.randint(100, 999)}",
            "operator_id": operator.get("operator_id"),
            "operator_name": operator.get("name"),
            "title": title,
            "tour_type": tour_type,
            "difficulty": difficulty,
            "region": operator.get("region"),
            "city": operator.get("city"),
            "meeting_point": random.choice(["Operator Office", "Visitor Center", "Trailhead", "Camp Base", "Marina", "Desert Gate"]),
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=days - 1)).isoformat(),
            "duration_days": days,
            "duration_nights": max(0, days - 1),
            "distance_km": round(days * random.uniform(5, 30), 1),
            "max_group_size": cap,
            "min_group_size": random.choice([2, 3, 4, 5]),
            "difficulty_rating": {"Easy": 1, "Moderate": 2, "Challenging": 3, "Difficult": 4, "Extreme": 5}.get(difficulty, 2),
            "age_min": random.choice([0, 6, 8, 10, 12, 14, 16, 18]),
            "price_per_person": price,
            "deposit_percent": 20,
            "inclusions": random.sample(["Guide", "Transport", "Meals", "Camping gear", "Permits", "Insurance", "Photos", "Equipment"], k=random.randint(3, 6)),
            "exclusions": random.sample(["Personal gear", "Flights", "Hotel", "Tips", "Personal expenses"], k=random.randint(1, 3)),
            "physical_requirement": random.choice(["Low", "Moderate", "High", "Very High"]),
            "swimming_required": tour_type in ("Kayaking", "Rafting", "Snorkeling") and random.choice([True, False]),
            "equipment_provided": random.choice([True, True, False]),
            "transport_included": bool(operator.get("transport_included")),
            "languages": random.sample(["Arabic", "English", "French", "German"], k=random.randint(1, 3)),
            "min_participants": random.choice([2, 4, 6]),
            "operator": operator,
            "currency": operator.get("currency", "SAR"),
            "status": status or random.choice(["draft", "active", "active", "sold_out", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Beginner friendly", "Photography stops", "Camp under stars", "Bring hiking boots"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Adventure Tour Departure")
    def generate_adventure_tour_departure(self, tour=None, guide=None, start_date=None, start_time=None, capacity=None, booked_count=None, status=None, overrides=None):
        """Generates a tour departure with guide, schedule, capacity, booked seats and status.

        Arguments:
        - ``tour`` (default ``None``): Optional adventure tour record to link or reuse.
        - ``guide`` (default ``None``): Optional guide record to link or reuse.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``booked_count`` (default ``None``): Optional number of booked items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``departure_id``, ``departure_code``, ``tour_id``, ``tour_title``, ``operator_id``, ``guide_id``, ``guide_name``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``capacity``, ``booked_count``, ``seats_available``, ``occupancy_percent``, ``meeting_point``, ``weather``, ``weather_risk``, ``vehicle``, ``first_aid_kit``, ``radio_channels``, ``tour``, ``guide``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Adventure Tour Departure |
        """
        tour = tour or self.generate_adventure_tour()
        guide = guide or self.generate_adventure_tour_guide(operator=tour.get("operator"))
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(random.randint(1, 30))
        start_time = start_time or random.choice(["05:30", "06:00", "07:00", "08:00", "09:00", "15:00"])
        hour, minute = (int(x) for x in str(start_time).split(":")[:2])
        starts = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        cap = int(capacity) if capacity is not None else int(tour.get("max_group_size", 12) or 12)
        booked = int(booked_count) if booked_count is not None else random.randint(1, cap)
        duration_days = int(tour.get("duration_days", 1) or 1)
        record = {
            "departure_id": f"atd_{secrets.token_hex(4)}",
            "departure_code": f"DEP-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "tour_id": tour.get("tour_id"),
            "tour_title": tour.get("title"),
            "operator_id": tour.get("operator_id"),
            "guide_id": guide.get("guide_id"),
            "guide_name": guide.get("name"),
            "date": day.isoformat(),
            "start_time": start_time,
            "start_at": self._iso(starts),
            "end_at": self._iso(starts + timedelta(days=duration_days)),
            "capacity": cap,
            "booked_count": booked,
            "seats_available": cap - booked,
            "occupancy_percent": round(booked / max(1, cap) * 100.0, 1),
            "meeting_point": tour.get("meeting_point"),
            "weather": random.choice(["Clear", "Clear", "Hot", "Cloudy", "Windy", "Rain"]),
            "weather_risk": random.choice(["Low", "Low", "Medium", "High"]),
            "vehicle": random.choice(["4x4", "Minibus", "Bus", "Boat", "None"]),
            "first_aid_kit": True,
            "radio_channels": random.randint(1, 8),
            "tour": tour,
            "guide": guide,
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "confirmed", "in_progress", "completed", "cancelled", "weather_hold"]),
            "notes": random.choice(["", "Check waivers", "Weather review morning", "Extra water requested", "Camera permits ready"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Adventure Tour Participant")
    def generate_adventure_tour_participant(self, tour=None, departure=None, name=None, age=None, status=None, overrides=None):
        """Generates a tour participant with experience, fitness, waiver and emergency contact details.

        Arguments:
        - ``tour`` (default ``None``): Optional adventure tour record to link or reuse.
        - ``departure`` (default ``None``): Optional tour departure record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``age`` (default ``None``): Optional age in years.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``participant_id``, ``participant_code``, ``tour_id``, ``tour_title``, ``departure_id``, ``name``, ``phone``, ``email``, ``age``, ``gender``, ``nationality``, ``experience_level``, ``fitness_level``, ``medical_conditions``, ``emergency_contact``, ``emergency_phone``, ``waiver_signed``, ``insurance_provided``, ``gear_rental``, ``pickup_requested``, ``dietary_notes``, ``tour``, ``departure``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Adventure Tour Participant |
        """
        tour = tour or self.generate_adventure_tour()
        departure = departure or self.generate_adventure_tour_departure(tour=tour)
        name = name or self._person()
        participant_age = int(age) if age is not None else random.randint(14, 68)
        record = {
            "participant_id": f"atp_{secrets.token_hex(4)}",
            "participant_code": f"PART-{random.randint(100000, 999999)}",
            "tour_id": tour.get("tour_id"),
            "tour_title": tour.get("title"),
            "departure_id": departure.get("departure_id"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@participant.example.sa",
            "age": participant_age,
            "gender": random.choice(["Male", "Female"]),
            "nationality": random.choice(["Saudi", "GCC", "Egyptian", "British", "French", "American", "Indian", "Pakistani"]),
            "experience_level": random.choice(["Beginner", "Beginner", "Intermediate", "Experienced", "Expert"]),
            "fitness_level": random.choice(["Low", "Moderate", "Good", "High"]),
            "medical_conditions": random.choice(["None", "None", "None", "Asthma", "Knee injury", "Diabetes", "Allergy"]),
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "waiver_signed": random.choice([True, True, True, False]),
            "insurance_provided": random.choice([True, True, False]),
            "gear_rental": random.choice([True, False]),
            "pickup_requested": random.choice([True, False]),
            "dietary_notes": random.choice(["None", "Vegetarian", "Halal", "No nuts", "Gluten-free"]),
            "tour": tour,
            "departure": departure,
            "status": status or random.choice(["registered", "confirmed", "confirmed", "checked_in", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "First adventure tour", "Requires large gear", "Arriving early", "Needs pickup"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Adventure Tour Booking")
    def generate_adventure_tour_booking(self, tour=None, departure=None, customer_name=None, participants=None, status=None, overrides=None):
        """Generates a tour booking with participants, pricing, discount, VAT and total.

        Arguments:
        - ``tour`` (default ``None``): Optional adventure tour record to link or reuse.
        - ``departure`` (default ``None``): Optional tour departure record to link or reuse.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``participants`` (default ``None``): Optional participants value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``tour_id``, ``tour_title``, ``departure_id``, ``departure_code``, ``tour_date``, ``customer_name``, ``phone``, ``email``, ``participants``, ``price_per_person``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``deposit_percent``, ``deposit_amount``, ``balance_due``, ``gear_rental_requested``, ``pickup_requested``, ``insurance_accepted``, ``payment_method``, ``booking_date``, ``tour``, ``departure``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Adventure Tour Booking |
        """
        tour = tour or self.generate_adventure_tour()
        departure = departure or self.generate_adventure_tour_departure(tour=tour)
        customer_name = customer_name or self._person()
        count = int(participants) if participants is not None else random.randint(1, int(tour.get("max_group_size", 12) or 12))
        price = float(tour.get("price_per_person", 500.0))
        subtotal = round(price * count, 2)
        discount_pct = 10 if count >= 4 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "booking_id": f"atb_{secrets.token_hex(4)}",
            "booking_reference": f"ATB-{random.randint(100000, 999999)}",
            "tour_id": tour.get("tour_id"),
            "tour_title": tour.get("title"),
            "departure_id": departure.get("departure_id"),
            "departure_code": departure.get("departure_code"),
            "tour_date": departure.get("date"),
            "customer_name": customer_name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{customer_name.lower().replace(' ', '.')}_{random.randint(10, 99)}@customer.example.sa",
            "participants": count,
            "price_per_person": price,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "deposit_percent": int(tour.get("deposit_percent", 20) or 20),
            "deposit_amount": round((subtotal - discount + vat) * int(tour.get("deposit_percent", 20) or 20) / 100.0, 2),
            "balance_due": 0.0,
            "gear_rental_requested": random.choice([True, False]),
            "pickup_requested": random.choice([True, False]),
            "insurance_accepted": True,
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "booking_date": self._now().date().isoformat(),
            "tour": tour,
            "departure": departure,
            "currency": tour.get("currency", "SAR"),
            "status": status or random.choice(["pending", "confirmed", "confirmed", "paid", "completed", "cancelled", "refunded"]),
            "notes": random.choice(["", "Group discount applied", "Deposit paid", "Gear rental requested", "Pickup confirmed"]),
        }
        record["balance_due"] = round(record["total"] - record["deposit_amount"], 2)
        return self._merge_overrides(record, overrides)

    @keyword("Generate Adventure Tour Equipment")
    def generate_adventure_tour_equipment(self, operator=None, name=None, category=None, quantity=None, status=None, overrides=None):
        """Generates tour equipment with category, quantity, condition, inspections and replacement cost.

        Arguments:
        - ``operator`` (default ``None``): Optional existing operator record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``equipment_id``, ``equipment_code``, ``operator_id``, ``operator_name``, ``name``, ``category``, ``quantity``, ``available_quantity``, ``condition``, ``brand``, ``purchase_date``, ``last_inspection_date``, ``next_inspection_date``, ``inspection_passed``, ``certified``, ``unit_replacement_cost``, ``total_replacement_cost``, ``storage_location``, ``insurance_listed``, ``operator``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Adventure Tour Equipment |
        """
        operator = operator or self.generate_adventure_tour_operator()
        category = category or random.choice(self.EQUIPMENT_CATEGORIES)
        name = name or f"{category} {random.choice(['Kit', 'Set', 'Unit', 'Pack'])} {random.randint(1, 50)}"
        qty = int(quantity) if quantity is not None else random.randint(1, 80)
        last = self._now().date() - timedelta(days=random.randint(1, 120))
        cost = round(random.uniform(50, 4500), 2)
        record = {
            "equipment_id": f"ate_{secrets.token_hex(4)}",
            "equipment_code": f"EQ-{random.randint(1000, 9999)}",
            "operator_id": operator.get("operator_id"),
            "operator_name": operator.get("name"),
            "name": name,
            "category": category,
            "quantity": qty,
            "available_quantity": random.randint(0, qty),
            "condition": random.choice(["New", "Excellent", "Good", "Good", "Fair", "Needs repair"]),
            "brand": random.choice(["Black Diamond", "Petzl", "Marmot", "Salomon", "Decathlon", "Sea to Summit", "Osprey", "Custom"]),
            "purchase_date": self._date_from_days(-random.randint(30, 1800)).isoformat(),
            "last_inspection_date": last.isoformat(),
            "next_inspection_date": (last + timedelta(days=random.choice([30, 60, 90]))).isoformat(),
            "inspection_passed": random.choice([True, True, False]),
            "certified": category in ("Climbing", "Safety"),
            "unit_replacement_cost": cost,
            "total_replacement_cost": round(cost * qty, 2),
            "storage_location": random.choice(["Gear Room", "Trailer 1", "Trailer 2", "Warehouse", "Outdoor Shed"]),
            "insurance_listed": random.choice([True, True, False]),
            "operator": operator,
            "currency": operator.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "in_use", "in_storage", "maintenance", "retired"]),
            "notes": random.choice(["", "Checked before trips", "Needs cleaning", "New stock", "Replacement planned"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Adventure Tour Safety Briefing")
    def generate_adventure_tour_safety_briefing(self, tour=None, departure=None, guide=None, briefing_date=None, attendees=None, status=None, overrides=None):
        """Generates a safety briefing with topics, attendees, risks, completion and status.

        Arguments:
        - ``tour`` (default ``None``): Optional adventure tour record to link or reuse.
        - ``departure`` (default ``None``): Optional tour departure record to link or reuse.
        - ``guide`` (default ``None``): Optional guide record to link or reuse.
        - ``briefing_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``attendees`` (default ``None``): Optional attendees value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``briefing_id``, ``briefing_code``, ``tour_id``, ``departure_id``, ``guide_id``, ``guide_name``, ``date``, ``time``, ``duration_minutes``, ``attendees``, ``topics``, ``emergency_plan_reviewed``, ``first_aid_kit_checked``, ``communications_checked``, ``waivers_collected``, ``risk_level``, ``weather_forecast``, ``tour``, ``departure``, ``guide``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Adventure Tour Safety Briefing |
        """
        tour = tour or self.generate_adventure_tour()
        departure = departure or self.generate_adventure_tour_departure(tour=tour)
        guide = guide or departure.get("guide") or self.generate_adventure_tour_guide()
        day = date.fromisoformat(str(briefing_date)) if briefing_date else self._date_from_days(0)
        count = int(attendees) if attendees is not None else int(departure.get("booked_count", 3) or 3)
        record = {
            "briefing_id": f"atbr_{secrets.token_hex(4)}",
            "briefing_code": f"SAFE-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "tour_id": tour.get("tour_id"),
            "departure_id": departure.get("departure_id"),
            "guide_id": guide.get("guide_id"),
            "guide_name": guide.get("name"),
            "date": day.isoformat(),
            "time": random.choice(["05:30", "06:00", "07:00", "08:00", "15:00"]),
            "duration_minutes": random.choice([10, 15, 20, 30]),
            "attendees": count,
            "topics": random.sample(["Route plan", "Weather conditions", "Hydration", "Emergency contacts", "Equipment check", "Wildlife safety", "Leave no trace", "First aid"], k=random.randint(4, 7)),
            "emergency_plan_reviewed": True,
            "first_aid_kit_checked": True,
            "communications_checked": True,
            "waivers_collected": random.choice([True, True, False]),
            "risk_level": random.choice(["Low", "Moderate", "High"]),
            "weather_forecast": random.choice(["Clear", "Hot", "Windy", "Rain", "Cloudy"]),
            "tour": tour,
            "departure": departure,
            "guide": guide,
            "status": status or random.choice(["scheduled", "completed", "completed", "completed", "missed"]),
            "notes": random.choice(["", "All waivers signed", "Hydration reminder given", "Route changed due to wind", "Extra water distributed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Adventure Tour Incident")
    def generate_adventure_tour_incident(self, tour=None, departure=None, incident_type=None, severity=None, incident_date=None, status=None, overrides=None):
        """Generates an incident report with type, severity, injuries, response and status.

        Arguments:
        - ``tour`` (default ``None``): Optional adventure tour record to link or reuse.
        - ``departure`` (default ``None``): Optional tour departure record to link or reuse.
        - ``incident_type`` (default ``None``): Optional incident type override; a realistic value is chosen when omitted.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``incident_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``incident_id``, ``incident_number``, ``tour_id``, ``departure_id``, ``tour_title``, ``incident_type``, ``severity``, ``date``, ``time``, ``location``, ``description``, ``injuries``, ``people_affected``, ``evacuation_required``, ``response_minutes``, ``first_aid_given``, ``emergency_services_called``, ``report_filed``, ``insured_claim``, ``root_cause``, ``tour``, ``departure``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Adventure Tour Incident |
        """
        tour = tour or self.generate_adventure_tour()
        departure = departure or self.generate_adventure_tour_departure(tour=tour)
        incident_type = incident_type or random.choice(self.INCIDENT_TYPES)
        severity = severity or random.choice(["Minor", "Minor", "Moderate", "Major", "Critical"])
        day = date.fromisoformat(str(incident_date)) if incident_date else self._date_from_days(-random.randint(0, 30))
        record = {
            "incident_id": f"ati_{secrets.token_hex(4)}",
            "incident_number": f"INC-AT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "tour_id": tour.get("tour_id"),
            "departure_id": departure.get("departure_id"),
            "tour_title": tour.get("title"),
            "incident_type": incident_type,
            "severity": severity,
            "date": day.isoformat(),
            "time": f"{random.randint(6, 20):02d}:{random.choice(['00', '15', '30', '45'])}",
            "location": random.choice(["Trail", "Campsite", "Water crossing", "Climbing section", "Road transfer", "Canyon"]),
            "description": random.choice(["Participant slipped on loose gravel", "Dehydration symptoms reported", "Equipment strap failed", "Sudden sandstorm", "Minor ankle sprain", "Group separated briefly"]),
            "injuries": random.randint(0, 2),
            "people_affected": random.randint(1, 3),
            "evacuation_required": severity in ("Major", "Critical") and random.choice([True, False]),
            "response_minutes": random.randint(2, 30),
            "first_aid_given": True,
            "emergency_services_called": severity in ("Major", "Critical") and random.choice([True, False]),
            "report_filed": random.choice([True, True, False]),
            "insured_claim": severity in ("Major", "Critical") and random.choice([True, False]),
            "root_cause": random.choice(["Slip", "Weather", "Equipment", "Medical", "Navigation", "Fatigue", "Unknown", "Under investigation"]),
            "tour": tour,
            "departure": departure,
            "status": status or random.choice(["reported", "investigating", "resolved", "resolved", "closed"]),
            "notes": random.choice(["", "Safety team notified", "Participant recovered", "Route marked hazard", "Report submitted"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Adventure Tour Operator Invoice")
    def generate_adventure_tour_operator_invoice(self, operator=None, booking=None, equipment_fee=None, safety_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled operator invoice from bookings, equipment rental and safety fees.

        Arguments:
        - ``operator`` (default ``None``): Optional existing operator record to link or reuse.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``equipment_fee`` (default ``None``): Optional equipment fee value; the default or a generated value is used when omitted.
        - ``safety_fee`` (default ``None``): Optional safety fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``operator_id``, ``operator_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``operator``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Adventure Tour Operator Invoice |
        """
        operator = operator or self.generate_adventure_tour_operator()
        items = []
        if booking:
            items.append({"description": f"{booking.get('tour_title', 'Adventure tour')} x {booking.get('participants', 1)}", "quantity": 1, "unit_price": float(booking.get("subtotal", 0.0))})
        if equipment_fee is not None:
            items.append({"description": "Equipment rental", "quantity": 1, "unit_price": float(equipment_fee)})
        if safety_fee is not None:
            items.append({"description": "Safety and permit fee", "quantity": 1, "unit_price": float(safety_fee)})
        if not items:
            items.append({"description": "Adventure tour booking", "quantity": 1, "unit_price": round(operator.get("price_range_min", 300.0) * 2, 2)})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"atoi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-ATO-{random.randint(100000, 999999)}",
            "operator_id": operator.get("operator_id"),
            "operator_name": operator.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": operator.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "operator": operator,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Group discount applied", "Gear rental included", "Tour deposit applied"]),
        }
        return self._merge_overrides(record, overrides)
