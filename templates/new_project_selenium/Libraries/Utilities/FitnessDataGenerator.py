import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class FitnessDataGenerator:
    """
    Robot Framework library for gym/fitness test data: locations, plans,
    members, classes, class bookings, check-ins and payments.

    Examples:
    | ${member}= | Generate Gym Member |
    | ${booking}= | Generate Class Booking | member=${member} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PLAN_NAMES = ["Basic", "Standard", "Premium", "Elite", "Student"]
    CLASS_NAMES = ["Yoga Flow", "HIIT Blast", "Spin Cycle", "Pilates Core", "Strength Circuit", "Zumba", "Boxing Basics", "CrossFit"]
    CLASS_TYPES = ["Cardio", "Strength", "Flexibility", "Dance", "Martial Arts", "Recovery"]
    GENDERS = ["male", "female"]
    GOALS = ["weight_loss", "muscle_gain", "endurance", "flexibility", "general_fitness"]
    MEMBERSHIP_STATUSES = ["active", "active", "active", "frozen", "expired", "cancelled"]
    BOOKING_STATUSES = ["booked", "attended", "attended", "cancelled", "no_show", "waitlisted"]
    PAYMENT_METHODS = ["card", "mada", "apple_pay", "cash", "bank_transfer", "wallet"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina"]
    TRAINERS = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla"]
    PLANS = {
        "Basic": 99.0,
        "Standard": 199.0,
        "Premium": 349.0,
        "Elite": 599.0,
        "Student": 75.0,
    }

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Fitness Plans")
    def get_fitness_plans(self):
        """Returns membership plan name to monthly price mapping.

        Arguments:
        No arguments.

        Returns:
        Supported value(s) returned by the keyword.

        Example:
        | ${values}= | Get Fitness Plans |
        """
        return dict(self.PLANS)

    @keyword("Get Fitness Class Names")
    def get_fitness_class_names(self):
        """Returns sample fitness class names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Fitness Class Names |
        """
        return list(self.CLASS_NAMES)

    @keyword("Generate Gym Location")
    def generate_gym_location(self, name=None, city=None):
        """Generates a gym branch/location.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.

        Returns:
        Dictionary with keys: ``location_id``, ``name``, ``city``, ``address``, ``opening_hours``, ``capacity``, ``has_pool``, ``has_sauna``, ``parking_spaces``, ``status``.

        Example:
        | ${result}= | Generate Gym Location |
        """
        city = city or random.choice(self.CITIES)
        return {
            "location_id": f"gym_{secrets.token_hex(4)}",
            "name": name or f"{city} Fitness Club {random.choice(['Downtown', 'Corniche', 'Mall', 'Park'])}",
            "city": city,
            "address": f"{random.choice(['King Fahd Rd', 'Al Olaya St', 'Tahlia St'])} {random.randint(1, 999)}",
            "opening_hours": random.choice(["06:00-23:00", "24 hours", "07:00-22:00", "05:30-00:00"]),
            "capacity": random.randint(80, 600),
            "has_pool": random.choice([True, False]),
            "has_sauna": random.choice([True, False]),
            "parking_spaces": random.randint(0, 150),
            "status": random.choice(["open", "open", "open", "closed"]),
        }

    @keyword("Generate Membership Plan")
    def generate_membership_plan(self, plan_name=None, duration_months=None):
        """Generates a gym membership plan definition.

        Arguments:
        - ``plan_name`` (default ``None``): Optional plan name override; a realistic value is chosen when omitted.
        - ``duration_months`` (default ``None``): Optional duration/value for duration months; generated when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``name``, ``duration_months``, ``price``, ``currency``, ``includes_classes``, ``includes_personal_trainer``, ``includes_sauna``, ``guest_passes``, ``status``, ``Basic``, ``Standard``, ``Premium``, ``Elite``, ``Student``.

        Example:
        | ${result}= | Generate Membership Plan |
        """
        plan_name = plan_name or random.choice(list(self.PLANS.keys()))
        if plan_name not in self.PLANS:
            raise ValueError(f"Unsupported plan_name '{plan_name}'")
        months = int(duration_months) if duration_months is not None else random.choice([1, 3, 6, 12])
        price = round(self.PLANS[plan_name] * months * (0.9 if months >= 6 else 1.0), 2)
        return {
            "plan_id": f"pln_{secrets.token_hex(4)}",
            "name": plan_name,
            "duration_months": months,
            "price": price,
            "currency": "SAR",
            "includes_classes": plan_name != "Basic",
            "includes_personal_trainer": plan_name in ("Premium", "Elite"),
            "includes_sauna": plan_name in ("Premium", "Elite"),
            "guest_passes": {"Basic": 0, "Standard": 1, "Premium": 2, "Elite": 4, "Student": 0}.get(plan_name, 0),
            "status": random.choice(["active", "active", "retired"]),
        }

    @keyword("Generate Gym Member")
    def generate_gym_member(self, name=None, plan=None, location=None, status=None):
        """Generates a gym member profile with membership dates.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``location`` (default ``None``): Optional location value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``member_id``, ``membership_number``, ``name``, ``gender``, ``age``, ``email``, ``phone``, ``plan``, ``monthly_fee``, ``currency``, ``location_id``, ``start_date``, ``end_date``, ``status``, ``goal``, ``emergency_contact``.

        Example:
        | ${result}= | Generate Gym Member |
        """
        plan_name = plan or random.choice(list(self.PLANS.keys()))
        location = location or self.generate_gym_location()
        start = date.today() - timedelta(days=random.randint(1, 365))
        return {
            "member_id": f"mem_{secrets.token_hex(5)}",
            "membership_number": f"GYM-{random.randint(100000, 999999)}",
            "name": name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi', 'Al-Dosari'])}",
            "gender": random.choice(self.GENDERS),
            "age": random.randint(16, 70),
            "email": f"member_{secrets.token_hex(3)}@example.com",
            "phone": f"+9665{''.join(random.choices('0123456789', k=8))}",
            "plan": plan_name,
            "monthly_fee": self.PLANS.get(plan_name, 199.0),
            "currency": "SAR",
            "location_id": location.get("location_id"),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=random.choice([30, 90, 180, 365]))).isoformat(),
            "status": status or random.choice(self.MEMBERSHIP_STATUSES),
            "goal": random.choice(self.GOALS),
            "emergency_contact": f"+9665{''.join(random.choices('0123456789', k=8))}",
        }

    @keyword("Generate Fitness Class")
    def generate_fitness_class(self, name=None, class_type=None, location=None, trainer=None):
        """Generates a fitness class/session schedule.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``class_type`` (default ``None``): Optional class type override; a realistic value is chosen when omitted.
        - ``location`` (default ``None``): Optional location value; the default or a generated value is used when omitted.
        - ``trainer`` (default ``None``): Optional trainer value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``class_id``, ``name``, ``class_type``, ``location_id``, ``trainer``, ``start_at``, ``duration_minutes``, ``capacity``, ``booked``, ``room``, ``intensity``, ``status``.

        Example:
        | ${result}= | Generate Fitness Class |
        """
        name = name or random.choice(self.CLASS_NAMES)
        location = location or self.generate_gym_location()
        duration = random.choice([30, 45, 60, 75, 90])
        start = self._now() + timedelta(days=random.randint(0, 14), hours=random.randint(0, 10))
        capacity = random.randint(10, 60)
        return {
            "class_id": f"cls_{secrets.token_hex(4)}",
            "name": name,
            "class_type": class_type or random.choice(self.CLASS_TYPES),
            "location_id": location.get("location_id"),
            "trainer": f"{trainer or random.choice(self.TRAINERS)} Trainer",
            "start_at": self._iso(start),
            "duration_minutes": duration,
            "capacity": capacity,
            "booked": random.randint(0, capacity),
            "room": random.choice(["Studio A", "Studio B", "Main Hall", "Cycle Room", "Pool"]),
            "intensity": random.choice(["low", "medium", "high"]),
            "status": random.choice(["scheduled", "scheduled", "full", "cancelled"]),
        }

    @keyword("Generate Class Booking")
    def generate_class_booking(self, fitness_class=None, member=None, status=None):
        """Generates a member booking for a fitness class.

        Arguments:
        - ``fitness_class`` (default ``None``): Optional fitness class value; the default or a generated value is used when omitted.
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``class_id``, ``class_name``, ``member_id``, ``booked_at``, ``status``, ``attended``, ``waitlist_position``, ``equipment_needed``.

        Example:
        | ${result}= | Generate Class Booking |
        """
        fitness_class = fitness_class or self.generate_fitness_class()
        member = member or self.generate_gym_member()
        return {
            "booking_id": f"c bk_{secrets.token_hex(4)}".replace(" ", ""),
            "class_id": fitness_class.get("class_id"),
            "class_name": fitness_class.get("name"),
            "member_id": member.get("member_id"),
            "booked_at": self._iso(self._now() - timedelta(hours=random.randint(1, 120))),
            "status": status or random.choice(self.BOOKING_STATUSES),
            "attended": status == "attended",
            "waitlist_position": random.randint(1, 10) if status == "waitlisted" else None,
            "equipment_needed": random.choice(["mat", "none", "step", "weights"]),
        }

    @keyword("Generate Gym Check In")
    def generate_gym_check_in(self, member=None, location=None):
        """Generates a gym access/check-in record.

        Arguments:
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``location`` (default ``None``): Optional location value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``check_in_id``, ``member_id``, ``location_id``, ``check_in_at``, ``check_out_at``, ``duration_minutes``, ``access_method``, ``valid``, ``reason``.

        Example:
        | ${result}= | Generate Gym Check In |
        """
        member = member or self.generate_gym_member()
        location = location or self.generate_gym_location()
        entry = self._now() - timedelta(hours=random.randint(1, 6))
        duration = random.randint(20, 120)
        return {
            "check_in_id": f"chk_{secrets.token_hex(5)}",
            "member_id": member.get("member_id"),
            "location_id": location.get("location_id"),
            "check_in_at": self._iso(entry),
            "check_out_at": self._iso(entry + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "access_method": random.choice(["qr", "card", "app", "fingerprint"]),
            "valid": random.choice([True, True, True, False]),
            "reason": None if random.random() < 0.9 else "membership_expired",
        }

    @keyword("Generate Membership Payment")
    def generate_membership_payment(self, member=None, amount=None, method=None):
        """Generates a membership fee payment record.

        Arguments:
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``method`` (default ``None``): Optional method value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``payment_id``, ``member_id``, ``amount``, ``currency``, ``method``, ``paid_at``, ``status``, ``invoice_number``.

        Example:
        | ${result}= | Generate Membership Payment |
        """
        member = member or self.generate_gym_member()
        return {
            "payment_id": f"pay_{secrets.token_hex(5)}",
            "member_id": member.get("member_id"),
            "amount": round(float(amount), 2) if amount is not None else round(float(member.get("monthly_fee", 199.0)), 2),
            "currency": member.get("currency", "SAR"),
            "method": method or random.choice(self.PAYMENT_METHODS),
            "paid_at": self._iso(self._now() - timedelta(days=random.randint(0, 30))),
            "status": random.choice(["paid", "paid", "paid", "pending", "failed", "refunded"]),
            "invoice_number": f"INV-{random.randint(100000, 999999)}",
        }
