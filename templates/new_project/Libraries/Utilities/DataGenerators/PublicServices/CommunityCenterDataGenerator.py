import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CommunityCenterDataGenerator:
    """
    Robot Framework library for community-center test data: centers, members,
    programs, rooms, room bookings, registrations, volunteers, events,
    memberships and invoices.

    All generators are dynamic, derive related values from parent records and
    accept an optional ``overrides`` dictionary for field-level customization.

    Examples:
    | ${center}= | Generate Community Center | city=Riyadh |
    | ${program}= | Generate Community Center Program | category=Education |
    | ${booking}= | Generate Community Center Room Booking | hours=2 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PROGRAM_CATEGORIES = ["Arts & Crafts", "Sports & Fitness", "Education", "Technology", "Music", "Cooking", "Language", "Youth", "Senior", "Health & Wellness"]
    ROOM_TYPES = ["Multipurpose Hall", "Classroom", "Computer Lab", "Gym", "Kitchen", "Art Room", "Meeting Room", "Outdoor Court"]
    MEMBERSHIP_TYPES = {"Visitor": 0.0, "Individual": 120.0, "Family": 250.0, "Student": 80.0, "Senior": 60.0}
    AGE_GROUPS = ["Children", "Teens", "Adults", "Families", "Seniors", "All Ages"]
    EVENT_TYPES = ["Open Day", "Health Awareness", "Cultural Festival", "Sports Day", "Workshop Series", "Charity Drive", "National Day"]
    SKILLS = ["Teaching", "First Aid", "Event Support", "Photography", "Translation", "IT Support", "Coaching", "Arts & Crafts"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CENTER_NAMES = ["Al Olaya Community Center", "Al Noor Center", "Al Salam Center", "Neighborhood Hub", "Al Rawda Center", "Park Community Center", "Al Manar Center", "Unity Center"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(CommunityCenterDataGenerator.FIRST_NAMES)} {random.choice(CommunityCenterDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Community Center Program Categories")
    def get_community_center_program_categories(self):
        """Returns supported community-center program categories.
        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Community Center Program Categories |
        """
        return list(self.PROGRAM_CATEGORIES)

    @keyword("Get Community Center Room Types")
    def get_community_center_room_types(self):
        """Returns supported community-center room types.
        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Community Center Room Types |
        """
        return list(self.ROOM_TYPES)

    @keyword("Get Community Center Membership Types")
    def get_community_center_membership_types(self):
        """Returns supported community-center membership types.
        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Community Center Membership Types |
        """
        return list(self.MEMBERSHIP_TYPES.keys())

    @keyword("Generate Community Center")
    def generate_community_center(self, name=None, city=None, status=None, overrides=None):
        """Generates a community center with rooms, programs, amenities and operating hours.
        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``center_id``, ``center_code``, ``name``, ``director_name``, ``programs_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``floor_area_sqm``, ``rooms_count``, ``room_types``, ``programs_count``, ``program_categories``, ``members_count``, ``membership_types``, ``family_membership_fee``, ``individual_membership_fee``, ``library``, ``computer_lab``, ``gym``, ``cafe``, ``prayer_area``, ``parking_spaces``, ``accessible_facilities``, ``volunteers_count``, ``events_per_month``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Community Center |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CENTER_NAMES)} - {city}"
        record = {
            "center_id": f"ccc_{secrets.token_hex(4)}",
            "center_code": f"CC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "director_name": self._person(),
            "programs_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"hello_{secrets.token_hex(3)}@community.example.sa",
            "website": f"https://www.community_{secrets.token_hex(2)}.example.sa",
            "floor_area_sqm": random.randint(400, 3500),
            "rooms_count": random.randint(4, 20),
            "room_types": random.sample(self.ROOM_TYPES, k=random.randint(3, 7)),
            "programs_count": random.randint(5, 40),
            "program_categories": random.sample(self.PROGRAM_CATEGORIES, k=random.randint(4, 8)),
            "members_count": random.randint(100, 3000),
            "membership_types": list(self.MEMBERSHIP_TYPES.keys()),
            "family_membership_fee": self.MEMBERSHIP_TYPES["Family"],
            "individual_membership_fee": self.MEMBERSHIP_TYPES["Individual"],
            "library": random.choice([True, True, False]),
            "computer_lab": random.choice([True, True, False]),
            "gym": random.choice([True, True, False]),
            "cafe": random.choice([True, False]),
            "prayer_area": True,
            "parking_spaces": random.randint(20, 200),
            "accessible_facilities": True,
            "volunteers_count": random.randint(5, 80),
            "events_per_month": random.randint(2, 15),
            "opening_hours": random.choice(["08:00-22:00", "09:00-21:00", "08:00-20:00", "10:00-23:00"]),
            "staff_count": random.randint(6, 45),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1800),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Youth programs available", "Senior activities daily", "Family membership popular"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Community Center Member")
    def generate_community_center_member(self, center=None, name=None, membership_type=None, status=None, overrides=None):
        """Generates a community-center member profile with membership and interests.
        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``name`` (default ``None``): Optional display name override.
        - ``membership_type`` (default ``None``): Optional membership type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``member_id``, ``member_number``, ``center_id``, ``center_name``, ``name``, ``email``, ``phone``, ``membership_type``, ``annual_fee``, ``age_group``, ``family_size``, ``interests``, ``programs_enrolled``, ``joined_date``, ``emergency_contact``, ``center``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Community Center Member |
        """
        center = center or self.generate_community_center()
        name = name or self._person()
        membership_type = membership_type if membership_type in self.MEMBERSHIP_TYPES else random.choice(list(self.MEMBERSHIP_TYPES.keys()))
        record = {
            "member_id": f"ccm_{secrets.token_hex(4)}",
            "member_number": f"CCM-{random.randint(100000, 999999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@member.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "membership_type": membership_type,
            "annual_fee": self.MEMBERSHIP_TYPES[membership_type],
            "age_group": random.choice(["Child", "Teen", "Adult", "Senior"]),
            "family_size": random.randint(1, 6) if membership_type == "Family" else 1,
            "interests": random.sample(self.PROGRAM_CATEGORIES, k=random.randint(1, 4)),
            "programs_enrolled": random.randint(0, 12),
            "joined_date": (self._now().date() - timedelta(days=random.randint(1, 1200))).isoformat(),
            "emergency_contact": self._person(),
            "center": center,
            "status": status or random.choice(["active", "active", "active", "inactive", "expired", "suspended"]),
            "notes": random.choice(["", "Prefers morning classes", "Volunteer interests", "Family membership"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Community Center Program")
    def generate_community_center_program(self, center=None, title=None, category=None, sessions=None, capacity=None, fee=None, status=None, overrides=None):
        """Generates a community-center program with schedule, capacity, instructor and fees.
        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``title`` (default ``None``): Optional title override.
        - ``category`` (default ``None``): Category value override.
        - ``sessions`` (default ``None``): Optional sessions value; the default or a generated value is used when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``fee`` (default ``None``): Optional fee value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``program_id``, ``program_code``, ``center_id``, ``center_name``, ``title``, ``category``, ``age_group``, ``level``, ``instructor_name``, ``sessions``, ``session_duration_minutes``, ``schedule``, ``start_date``, ``end_date``, ``capacity``, ``enrolled_count``, ``seats_available``, ``fee``, ``materials_fee``, ``total_fee``, ``member_discount_percent``, ``certificate``, ``language``, ``center``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Community Center Program |
        """
        center = center or self.generate_community_center()
        category = category or random.choice(self.PROGRAM_CATEGORIES)
        title = title or f"{category} {random.choice(['Basics', 'Club', 'Workshop', 'Series', 'Camp', 'Class'])}"
        count = int(sessions) if sessions is not None else random.choice([4, 6, 8, 10, 12])
        cap = int(capacity) if capacity is not None else random.randint(10, 60)
        program_fee = round(float(fee) if fee is not None else random.uniform(0, 650), 2)
        materials_fee = round(random.uniform(0, 120), 2)
        enrolled = random.randint(0, cap)
        start = self._now().date()
        record = {
            "program_id": f"ccp_{secrets.token_hex(4)}",
            "program_code": f"PRG-{random.randint(1000, 9999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "title": title,
            "category": category,
            "age_group": random.choice(self.AGE_GROUPS),
            "level": random.choice(["Beginner", "Beginner", "Intermediate", "All Levels"]),
            "instructor_name": self._person(),
            "sessions": count,
            "session_duration_minutes": random.choice([45, 60, 90, 120]),
            "schedule": random.choice(["Sun/Tue 17:00", "Mon/Wed 18:00", "Sat 10:00", "Tue/Thu 16:30", "Weekends 11:00"]),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=count * 7)).isoformat(),
            "capacity": cap,
            "enrolled_count": enrolled,
            "seats_available": cap - enrolled,
            "fee": program_fee,
            "materials_fee": materials_fee,
            "total_fee": round(program_fee + materials_fee, 2),
            "member_discount_percent": random.choice([0, 10, 15, 20]),
            "certificate": random.choice([True, False]),
            "language": random.choice(["Arabic", "English", "Bilingual"]),
            "center": center,
            "currency": center.get("currency", "SAR"),
            "status": status or random.choice(["planned", "open", "open", "full", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Open to beginners", "Family friendly", "All materials provided", "Waitlist available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Community Center Room")
    def generate_community_center_room(self, center=None, room_type=None, capacity=None, status=None, overrides=None):
        """Generates a bookable community-center room with capacity, rate and equipment.
        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``room_type`` (default ``None``): Optional room type override; a realistic value is chosen when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``room_id``, ``room_code``, ``center_id``, ``center_name``, ``name``, ``room_type``, ``floor``, ``capacity``, ``hourly_rate``, ``daily_rate``, ``member_hourly_rate``, ``equipment``, ``accessible``, ``air_conditioned``, ``bookable_online``, ``center``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Community Center Room |
        """
        center = center or self.generate_community_center()
        room_type = room_type or random.choice(self.ROOM_TYPES)
        cap = int(capacity) if capacity is not None else random.randint(10, 250)
        hourly = round(random.uniform(40, 500), 2)
        record = {
            "room_id": f"ccr_{secrets.token_hex(4)}",
            "room_code": f"ROOM-{random.randint(100, 999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "name": f"{room_type} {random.choice(['A', 'B', 'C', '1', '2', 'Main'])}",
            "room_type": room_type,
            "floor": random.choice(["Ground", "First", "Second", "Basement"]),
            "capacity": cap,
            "hourly_rate": hourly,
            "daily_rate": round(hourly * 8 * random.uniform(0.7, 0.9), 2),
            "member_hourly_rate": round(hourly * 0.8, 2),
            "equipment": random.sample(["Projector", "Whiteboard", "Sound system", "Tables & chairs", "Smart screen", "Kitchenette", "Sports equipment", "Computers", "Stage"], k=random.randint(2, 5)),
            "accessible": random.choice([True, True, False]),
            "air_conditioned": True,
            "bookable_online": random.choice([True, True, False]),
            "center": center,
            "status": status or random.choice(["available", "available", "available", "booked", "occupied", "maintenance"]),
            "notes": random.choice(["", "Setup time included", "Ideal for workshops", "No food allowed", "Sound system requires staff"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Community Center Room Booking")
    def generate_community_center_room_booking(self, center=None, room=None, member=None, hours=None, days_from_now=None, status=None, overrides=None):
        """Generates a room booking with time slot, rate, discount and reconciled total.
        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``room`` (default ``None``): Optional room/space name override.
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``center_id``, ``center_name``, ``room_id``, ``room_name``, ``member_id``, ``member_name``, ``date``, ``start_at``, ``end_at``, ``duration_hours``, ``purpose``, ``hourly_rate``, ``subtotal``, ``deposit``, ``vat_amount``, ``total``, ``balance_due``, ``currency``, ``member_rate_applied``, ``equipment_requested``, ``center``, ``room``, ``member``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Community Center Room Booking |
        """
        center = center or self.generate_community_center()
        room = room or self.generate_community_center_room(center=center)
        member = member or self.generate_community_center_member(center=center)
        duration = float(hours) if hours is not None else random.choice([1, 2, 3, 4, 6, 8])
        day = self._date_from_days(days_from_now)
        start_hour = random.randint(8, 20)
        start = datetime(day.year, day.month, day.day, start_hour, random.choice([0, 30]), tzinfo=timezone.utc)
        is_member = member.get("membership_type", "Visitor") != "Visitor"
        rate = float(room.get("member_hourly_rate" if is_member else "hourly_rate", 100.0))
        subtotal = round(rate * duration, 2)
        deposit = round(subtotal * 0.25, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "booking_id": f"ccb_{secrets.token_hex(4)}",
            "booking_reference": f"CCB-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "room_id": room.get("room_id"),
            "room_name": room.get("name"),
            "member_id": member.get("member_id"),
            "member_name": member.get("name"),
            "date": day.isoformat(),
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(hours=duration)),
            "duration_hours": duration,
            "purpose": random.choice(["Meeting", "Workshop", "Training", "Community Event", "Birthday Party", "Sports Practice", "Study Group"]),
            "hourly_rate": rate,
            "subtotal": subtotal,
            "deposit": deposit,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "balance_due": round(subtotal + vat - deposit, 2),
            "currency": center.get("currency", "SAR"),
            "member_rate_applied": is_member,
            "equipment_requested": random.sample(["Projector", "Sound system", "Microphone", "Extra chairs", "Flipchart"], k=random.randint(0, 3)),
            "center": center,
            "room": room,
            "member": member,
            "status": status or random.choice(["pending", "confirmed", "confirmed", "checked_in", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Setup from 15 minutes before", "Cleanup required", "Parking permits needed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Community Center Program Registration")
    def generate_community_center_program_registration(self, center=None, program=None, member=None, status=None, overrides=None):
        """Generates a program registration with fees, discount, payment and confirmation.
        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``program`` (default ``None``): Optional program value; the default or a generated value is used when omitted.
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``registration_id``, ``registration_code``, ``center_id``, ``center_name``, ``program_id``, ``program_title``, ``member_id``, ``member_name``, ``registration_date``, ``fee``, ``materials_fee``, ``subtotal``, ``member_discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``attendance_status``, ``can_cancel_until``, ``center``, ``program``, ``member``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Community Center Program Registration |
        """
        center = center or self.generate_community_center()
        program = program or self.generate_community_center_program(center=center)
        member = member or self.generate_community_center_member(center=center)
        fee = float(program.get("fee", 0.0))
        materials = float(program.get("materials_fee", 0.0) or 0.0)
        discount_pct = float(program.get("member_discount_percent", 0)) if member.get("membership_type") != "Visitor" else 0.0
        subtotal = round(fee + materials, 2)
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "registration_id": f"ccg_{secrets.token_hex(4)}",
            "registration_code": f"REG-{random.randint(100000, 999999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "program_id": program.get("program_id"),
            "program_title": program.get("title"),
            "member_id": member.get("member_id"),
            "member_name": member.get("name"),
            "registration_date": self._now().date().isoformat(),
            "fee": fee,
            "materials_fee": materials,
            "subtotal": subtotal,
            "member_discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": center.get("currency", "SAR"),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Bank Transfer"]),
            "payment_status": random.choice(["paid", "paid", "pending", "partial", "refunded"]),
            "attendance_status": random.choice(["registered", "registered", "attended", "attended", "absent", "waitlisted"]),
            "can_cancel_until": (self._now().date() + timedelta(days=random.randint(1, 14))).isoformat(),
            "center": center,
            "program": program,
            "member": member,
            "status": status or random.choice(["confirmed", "confirmed", "confirmed", "pending", "cancelled", "waitlisted"]),
            "notes": random.choice(["", "Sibling discount applied", "Waiver signed", "Needs accessibility seating"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Community Center Volunteer")
    def generate_community_center_volunteer(self, center=None, name=None, skill=None, status=None, overrides=None):
        """Generates a community-center volunteer profile with skills and availability.
        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``name`` (default ``None``): Optional display name override.
        - ``skill`` (default ``None``): Optional skill value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``volunteer_id``, ``volunteer_code``, ``center_id``, ``center_name``, ``name``, ``email``, ``phone``, ``primary_skill``, ``skills``, ``availability``, ``hours_per_month``, ``total_hours``, ``training_completed``, ``first_aid_certified``, ``background_check``, ``rating``, ``center``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Community Center Volunteer |
        """
        center = center or self.generate_community_center()
        name = name or self._person()
        record = {
            "volunteer_id": f"ccv_{secrets.token_hex(4)}",
            "volunteer_code": f"VOL-{random.randint(10000, 99999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@volunteer.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "primary_skill": skill or random.choice(self.SKILLS),
            "skills": random.sample(self.SKILLS, k=random.randint(1, 4)),
            "availability": random.sample(["Weekday mornings", "Weekday evenings", "Weekends", "Friday mornings", "Flexible"], k=random.randint(1, 3)),
            "hours_per_month": random.randint(2, 40),
            "total_hours": random.randint(10, 1200),
            "training_completed": random.choice([True, True, False]),
            "first_aid_certified": random.choice([True, False]),
            "background_check": random.choice([True, True, False]),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "center": center,
            "status": status or random.choice(["active", "active", "active", "on_leave", "inactive"]),
            "notes": random.choice(["", "Available during school holidays", "Prefers event support", "Youth mentor"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Community Center Event")
    def generate_community_center_event(self, center=None, event_type=None, start_date=None, capacity=None, status=None, overrides=None):
        """Generates a community-center event with schedule, capacity and fee.
        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``event_type`` (default ``None``): Optional event type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``event_id``, ``event_code``, ``center_id``, ``center_name``, ``title``, ``event_type``, ``date``, ``start_time``, ``duration_hours``, ``location``, ``capacity``, ``registered_count``, ``entry_fee``, ``family_friendly``, ``food_available``, ``volunteers_needed``, ``organizer_name``, ``center``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Community Center Event |
        """
        center = center or self.generate_community_center()
        event_type = event_type or random.choice(self.EVENT_TYPES)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        cap = int(capacity) if capacity is not None else random.randint(30, 500)
        free = event_type in ("Open Day", "National Day", "Health Awareness", "Charity Drive")
        record = {
            "event_id": f"cce_{secrets.token_hex(4)}",
            "event_code": f"EVT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "title": f"{event_type} at {center.get('name', 'Community Center')}",
            "event_type": event_type,
            "date": day.isoformat(),
            "start_time": random.choice(["09:00", "10:00", "14:00", "16:00", "18:00"]),
            "duration_hours": random.choice([2, 3, 4, 6]),
            "location": random.choice(["Main Hall", "Outdoor Yard", "Gym", "Parking Courtyard", "Multipurpose Hall"]),
            "capacity": cap,
            "registered_count": random.randint(0, cap),
            "entry_fee": 0.0 if free else round(random.uniform(10, 80), 2),
            "family_friendly": True,
            "food_available": random.choice([True, False]),
            "volunteers_needed": random.randint(2, 30),
            "organizer_name": self._person(),
            "center": center,
            "currency": center.get("currency", "SAR"),
            "status": status or random.choice(["planned", "planned", "open", "full", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Bring your family", "Registration recommended", "Outdoor event weather dependent"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Community Center Membership")
    def generate_community_center_membership(self, center=None, member=None, membership_type=None, months=None, status=None, overrides=None):
        """Generates a community-center membership with type, fee and validity dates.
        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``membership_type`` (default ``None``): Optional membership type override; a realistic value is chosen when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``center_id``, ``center_name``, ``member_id``, ``member_name``, ``membership_type``, ``months``, ``annual_fee``, ``total_fee``, ``discount_percent``, ``start_date``, ``end_date``, ``includes_program_discount``, ``includes_gym``, ``guest_passes``, ``auto_renew``, ``currency``, ``center``, ``member``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Community Center Membership |
        """
        center = center or self.generate_community_center()
        member = member or self.generate_community_center_member(center=center)
        membership_type = membership_type if membership_type in self.MEMBERSHIP_TYPES else member.get("membership_type", "Individual")
        duration = int(months) if months is not None else random.choice([1, 3, 6, 12])
        annual = self.MEMBERSHIP_TYPES.get(membership_type, 120.0)
        total = round(annual * duration / 12.0, 2)
        start = self._now().date()
        record = {
            "membership_id": f"ccmem_{secrets.token_hex(4)}",
            "membership_number": f"CCM-{random.randint(100000, 999999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "member_id": member.get("member_id"),
            "member_name": member.get("name"),
            "membership_type": membership_type,
            "months": duration,
            "annual_fee": annual,
            "total_fee": total,
            "discount_percent": {"Family": 15, "Student": 20, "Senior": 25, "Individual": 10, "Visitor": 0}.get(membership_type, 0),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=duration * 30)).isoformat(),
            "includes_program_discount": membership_type != "Visitor",
            "includes_gym": membership_type in ("Individual", "Family", "Student", "Senior"),
            "guest_passes": 2 if membership_type == "Family" else 0,
            "auto_renew": random.choice([True, True, False]),
            "currency": center.get("currency", "SAR"),
            "center": center,
            "member": member,
            "status": status or random.choice(["active", "active", "active", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Program discounts included", "Family plan", "Renewal reminder sent"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Community Center Invoice")
    def generate_community_center_invoice(self, center=None, room_booking=None, registration=None, membership=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled community-center invoice from bookings, registrations or memberships.
        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``room_booking`` (default ``None``): Optional room booking value; the default or a generated value is used when omitted.
        - ``registration`` (default ``None``): Optional registration value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``center_id``, ``center_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``center``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Community Center Invoice |
        """
        center = center or self.generate_community_center()
        items = []
        if room_booking:
            items.append({"description": f"Room booking: {room_booking.get('room_name', '')} ({room_booking.get('duration_hours', 1)}h)", "quantity": 1, "unit_price": float(room_booking.get("subtotal", 0.0))})
        if registration:
            items.append({"description": f"Program: {registration.get('program_title', '')}", "quantity": 1, "unit_price": float(registration.get("subtotal", 0.0))})
        if membership:
            items.append({"description": f"{membership.get('membership_type', '')} membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("total_fee", 0.0))})
        if not items:
            items.append({"description": "Community center day pass", "quantity": 1, "unit_price": float(center.get("individual_membership_fee", 120.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"cci_{secrets.token_hex(4)}",
            "invoice_number": f"INV-CC-{random.randint(100000, 999999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": center.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "center": center,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Member discount applied", "VAT 15%", "Thank you for supporting your community center"]),
        }
        return self._merge_overrides(record, overrides)
