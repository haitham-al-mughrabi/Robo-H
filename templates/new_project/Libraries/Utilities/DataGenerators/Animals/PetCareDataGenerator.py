import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PetCareDataGenerator:
    """
    Robot Framework library for pet-care test data: pet profiles, owners,
    grooming appointments, boarding stays, dog walking, training sessions,
    invoices and vaccination records.

    Examples:
    | ${pet}= | Generate Pet Profile | pet_type="Dog" |
    | ${owner}= | Generate Pet Owner | pets=[${pet}] |
    | ${appointment}= | Generate Grooming Appointment | pet=${pet} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PET_TYPES = ["Dog", "Cat", "Bird", "Rabbit", "Hamster", "Turtle", "Fish", "Guinea Pig"]
    BREEDS = {
        "Dog": ["Golden Retriever", "German Shepherd", "Labrador", "Poodle", "Husky", "Shiba Inu", "Bulldog", "Mixed Breed", "Saluki"],
        "Cat": ["Persian", "Siamese", "British Shorthair", "Maine Coon", "Scottish Fold", "Domestic Shorthair", "Ragdoll"],
        "Bird": ["Budgie", "Cockatiel", "Parrot", "Canary", "Lovebird"],
        "Rabbit": ["Holland Lop", "Lionhead", "Dutch", "Angora"],
        "Hamster": ["Syrian", "Dwarf Campbell", "Roborovski"],
        "Turtle": ["Red-eared Slider", "Yellow-bellied", "Greek Tortoise"],
        "Fish": ["Goldfish", "Betta", "Guppy", "Angelfish"],
        "Guinea Pig": ["American", "Abyssinian", "Peruvian"],
    }
    GROOMING_SERVICES = [
        ("Full Groom", 180), ("Bath & Brush", 110), ("Haircut", 140), ("Nail Trim", 40),
        ("Ear Cleaning", 50), ("Teeth Cleaning", 80), ("De-shedding", 160), ("Flea Treatment", 120),
        ("Cat Grooming", 150), ("Puppy First Groom", 95),
    ]
    BOARDING_TYPES = ["Standard Kennel", "Deluxe Suite", "Family Room", "Cattery", "Small Pet Room", "VIP Suite"]
    TRAINING_SKILLS = ["Sit", "Stay", "Recall", "Leash Walking", "Potty Training", "Crate Training", "Socialization", "Leave It", "Down", "Heel"]
    TEMPERAMENTS = ["friendly", "friendly", "calm", "playful", "shy", "anxious", "energetic", "protective", "aggressive"]
    VACCINES = ["Rabies", "DHPP", "FVRCP", "Bordetella", "Leptospirosis", "Canine Influenza", "Distemper", "Polyomavirus"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]
    PET_NAMES = ["Luna", "Max", "Bella", "Charlie", "Milo", "Sadie", "Leo", "Daisy", "Rocky", "Coco", "Simba", "Lulu", "Oreo", "Ziggy"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(PetCareDataGenerator.FIRST_NAMES)} {random.choice(PetCareDataGenerator.LAST_NAMES)}"

    @keyword("Get Pet Types")
    def get_pet_types(self):
        """Returns supported pet types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Pet Types |
        """
        return list(self.PET_TYPES)

    @keyword("Get Pet Grooming Services")
    def get_pet_grooming_services(self):
        """Returns supported grooming services with base prices.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``service``, ``base_price``, ``currency``.

        Example:
        | ${values}= | Get Pet Grooming Services |
        """
        return [{"service": name, "base_price": price, "currency": "SAR"} for name, price in self.GROOMING_SERVICES]

    @keyword("Generate Pet Profile")
    def generate_pet_profile(self, name=None, pet_type=None, breed=None, age_months=None, weight_kg=None, owner=None):
        """Generates a pet profile with microchip, vaccinations, temperament and owner.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``pet_type`` (default ``None``): Optional pet type override; a realistic value is chosen when omitted.
        - ``breed`` (default ``None``): Optional breed value; the default or a generated value is used when omitted.
        - ``age_months`` (default ``None``): Optional duration/value for age months; generated when omitted.
        - ``weight_kg`` (default ``None``): Optional weight in kilograms.
        - ``owner`` (default ``None``): Optional owner value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``pet_id``, ``pet_name``, ``pet_type``, ``breed``, ``gender``, ``birth_date``, ``age_months``, ``age_years``, ``color``, ``weight_kg``, ``microchip_number``, ``microchipped``, ``neutered``, ``vaccinated``, ``vaccination_expiry``, ``rabies_tag``, ``temperament``, ``energy_level``, ``good_with_children``, ``good_with_other_pets``, ``allergies``, ``medical_conditions``, ``medications``, ``diet``, ``feeding_schedule``, ``special_instructions``, ``owner_name``, ``owner_phone``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Pet Profile |
        """
        pet_type = pet_type or random.choice(self.PET_TYPES)
        if pet_type not in self.PET_TYPES:
            raise ValueError(f"Unsupported pet_type '{pet_type}'")
        breed = breed or random.choice(self.BREEDS.get(pet_type, ["Mixed"]))
        months = int(age_months) if age_months is not None else random.choice([3, 6, 12, 18, 24, 36, 48, 60, 84, 120])
        birth = date.today() - timedelta(days=months * 30 + random.randint(0, 20))
        default_weight = {"Dog": random.uniform(2, 45), "Cat": random.uniform(2, 7), "Rabbit": random.uniform(1, 4)}.get(pet_type, random.uniform(0.05, 1))
        weight = round(float(weight_kg), 2) if weight_kg is not None else round(default_weight, 2)
        owner_name = owner if isinstance(owner, str) else (owner or {}).get("full_name") or self._person()
        return {
            "pet_id": f"pet_{secrets.token_hex(4)}",
            "pet_name": name or random.choice(self.PET_NAMES),
            "pet_type": pet_type,
            "breed": breed,
            "gender": random.choice(["male", "female"]),
            "birth_date": birth.isoformat(),
            "age_months": months,
            "age_years": round(months / 12.0, 1),
            "color": random.choice(["White", "Black", "Brown", "Golden", "Grey", "Cream", "Ginger", "Spotted", "Mixed"]),
            "weight_kg": weight,
            "microchip_number": f"985{random.randint(100000000000, 999999999999)}" if pet_type in ("Dog", "Cat") else None,
            "microchipped": random.choice([True, True, False]) if pet_type in ("Dog", "Cat") else False,
            "neutered": random.choice([True, True, False]),
            "vaccinated": random.choice([True, True, True, False]),
            "vaccination_expiry": (date.today() + timedelta(days=random.randint(-30, 365))).isoformat(),
            "rabies_tag": f"RAB-{random.randint(10000, 99999)}" if random.random() < 0.7 else None,
            "temperament": random.choice(self.TEMPERAMENTS),
            "energy_level": random.choice(["low", "moderate", "high", "very_high"]),
            "good_with_children": random.choice([True, True, False]),
            "good_with_other_pets": random.choice([True, True, False]),
            "allergies": random.sample(["Chicken", "Beef", "Grain", "Dairy", "Fleas", "Pollen", "None"], k=1),
            "medical_conditions": random.sample(["None", "None", "Arthritis", "Dental issues", "Skin allergy", "Anxiety", "Heart murmur"], k=1),
            "medications": random.choice(["", "", "Joint supplement daily", "Antihistamine as needed"]),
            "diet": random.choice(["Dry kibble", "Wet food", "Raw diet", "Prescription diet", "Mixed", "Seeds/Pellets"]),
            "feeding_schedule": random.choice(["Twice daily", "Once daily", "Three times daily", "Free feeding"]),
            "special_instructions": random.choice(["", "No chicken treats", "Needs slow feeder", "Scared of clippers", "Use hypoallergenic shampoo"]),
            "owner_name": owner_name,
            "owner_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "status": random.choice(["active", "active", "active", "inactive", "deceased"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 1200))),
        }

    @keyword("Generate Pet Owner")
    def generate_pet_owner(self, name=None, city=None, pets=None, phone=None):
        """Generates a pet owner profile with contact, address, pets and emergency contact.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``pets`` (default ``None``): Optional pets value; the default or a generated value is used when omitted.
        - ``phone`` (default ``None``): Phone number value.

        Returns:
        Dictionary with keys: ``owner_id``, ``full_name``, ``phone``, ``email``, ``city``, ``district``, ``address``, ``national_id``, ``emergency_contact_name``, ``emergency_contact_phone``, ``pets_count``, ``pets``, ``preferred_groomer``, ``loyalty_points``, ``loyalty_tier``, ``total_spent``, ``currency``, ``marketing_consent``, ``status``, ``created_at``, ``pet_id``, ``name``, ``type``, ``breed``.

        Example:
        | ${result}= | Generate Pet Owner |
        """
        pets = list(pets) if pets else []
        return {
            "owner_id": f"own_{secrets.token_hex(4)}",
            "full_name": name or self._person(),
            "phone": phone or f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"owner_{secrets.token_hex(3)}@example.sa",
            "city": city or random.choice(self.CITIES),
            "district": random.choice(["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin"]),
            "address": f"{random.choice(['Olaya Street', 'King Fahd Road', 'Tahlia Street'])}, Building {random.randint(1000, 9999)}",
            "national_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "emergency_contact_name": self._person(),
            "emergency_contact_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "pets_count": len(pets) if pets else random.randint(1, 4),
            "pets": [{"pet_id": pet.get("pet_id"), "name": pet.get("pet_name"), "type": pet.get("pet_type"), "breed": pet.get("breed")} for pet in pets],
            "preferred_groomer": self._person(),
            "loyalty_points": random.randint(0, 3000),
            "loyalty_tier": random.choice(["New", "Bronze", "Silver", "Gold", "Platinum"]),
            "total_spent": round(random.uniform(0, 15000), 2),
            "currency": "SAR",
            "marketing_consent": random.choice([True, True, False]),
            "status": random.choice(["active", "active", "active", "inactive"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 1000))),
        }

    @keyword("Generate Grooming Appointment")
    def generate_grooming_appointment(self, pet=None, owner=None, groomer_name=None, service=None, days_ahead=None, status=None, start_time=None):
        """Generates a grooming appointment with service, groomer, price and status.

        Arguments:
        - ``pet`` (default ``None``): Optional pet value; the default or a generated value is used when omitted.
        - ``owner`` (default ``None``): Optional owner value; the default or a generated value is used when omitted.
        - ``groomer_name`` (default ``None``): Optional groomer name override; a realistic value is chosen when omitted.
        - ``service`` (default ``None``): Optional service value; the default or a generated value is used when omitted.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).

        Returns:
        Dictionary with keys: ``appointment_id``, ``booking_reference``, ``pet_id``, ``pet_name``, ``pet_type``, ``breed``, ``owner_id``, ``owner_name``, ``owner_phone``, ``service``, ``groomer_name``, ``appointment_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``price``, ``deposit_paid``, ``currency``, ``status``, ``bring_items``, ``special_notes``, ``reminder_sent``, ``created_at``.

        Example:
        | ${result}= | Generate Grooming Appointment |
        """
        pet = pet or self.generate_pet_profile()
        owner = owner or {"owner_id": None, "full_name": pet.get("owner_name"), "phone": pet.get("owner_phone")}
        if service:
            found = next((s for s in self.GROOMING_SERVICES if service.lower() in s[0].lower()), None)
            svc_name, base_price = found or (service, random.uniform(50, 300))
        else:
            svc_name, base_price = random.choice(self.GROOMING_SERVICES)
        size_factor = 1.35 if float(pet.get("weight_kg", 5)) > 15 else (1.15 if float(pet.get("weight_kg", 5)) > 8 else 1.0)
        price = round(base_price * size_factor * random.uniform(0.95, 1.2), 2)
        day = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([0, 1, 2, 3, 5, 7, 14]))
        slot = start_time or random.choice(["09:00", "10:00", "11:00", "13:00", "14:30", "16:00", "17:30"])
        hour, minute = [int(part) for part in str(slot).split(":")[:2]]
        duration = random.choice([45, 60, 75, 90, 120])
        start_dt = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        return {
            "appointment_id": f"gap_{secrets.token_hex(4)}",
            "booking_reference": f"PET-{random.randint(100000, 999999)}",
            "pet_id": pet.get("pet_id"),
            "pet_name": pet.get("pet_name"),
            "pet_type": pet.get("pet_type"),
            "breed": pet.get("breed"),
            "owner_id": owner.get("owner_id"),
            "owner_name": owner.get("full_name") or pet.get("owner_name"),
            "owner_phone": owner.get("phone") or pet.get("owner_phone"),
            "service": svc_name,
            "groomer_name": groomer_name or self._person(),
            "appointment_date": day.isoformat(),
            "start_time": f"{hour:02d}:{minute:02d}",
            "start_at": self._iso(start_dt),
            "end_at": self._iso(start_dt + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "price": price,
            "deposit_paid": round(price * 0.2, 2) if random.random() < 0.3 else 0.0,
            "currency": "SAR",
            "status": status or random.choice(["pending", "confirmed", "confirmed", "checked_in", "in_progress", "completed", "no_show", "cancelled"]),
            "bring_items": random.sample(["Vaccination card", "Favorite toy", "Muzzle", "Towel", "None"], k=1),
            "special_notes": pet.get("special_instructions") or random.choice(["", "Sensitive skin", "Matting on back", "Do not cut too short"]),
            "reminder_sent": random.choice([True, False]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 200))),
        }

    @keyword("Generate Boarding Stay")
    def generate_boarding_stay(self, pet=None, owner=None, check_in_days=None, nights=None, kennel_type=None, status=None):
        """Generates a pet boarding stay with kennel, dates, feeding notes and total.

        Arguments:
        - ``pet`` (default ``None``): Optional pet value; the default or a generated value is used when omitted.
        - ``owner`` (default ``None``): Optional owner value; the default or a generated value is used when omitted.
        - ``check_in_days`` (default ``None``): Optional day offset/value for check in days; derived from today when omitted.
        - ``nights`` (default ``None``): Optional nights value; the default or a generated value is used when omitted.
        - ``kennel_type`` (default ``None``): Optional kennel type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``stay_id``, ``booking_reference``, ``pet_id``, ``pet_name``, ``pet_type``, ``breed``, ``owner_id``, ``owner_name``, ``owner_phone``, ``kennel_type``, ``kennel_number``, ``check_in_date``, ``check_out_date``, ``nights``, ``rate_per_night``, ``total``, ``deposit_paid``, ``balance_due``, ``currency``, ``food_provided``, ``food_brand``, ``meals_per_day``, ``medication_required``, ``medication_instructions``, ``belongings``, ``emergency_vet_authorization``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Boarding Stay |
        """
        pet = pet or self.generate_pet_profile()
        owner = owner or {"owner_id": None, "full_name": pet.get("owner_name"), "phone": pet.get("owner_phone")}
        check_in = date.today() + timedelta(days=int(check_in_days) if check_in_days is not None else random.choice([0, 1, 2, 5, 10, 20]))
        stay_nights = int(nights) if nights is not None else random.randint(1, 14)
        check_out = check_in + timedelta(days=stay_nights)
        kennel_type = kennel_type or random.choice(self.BOARDING_TYPES)
        if kennel_type not in self.BOARDING_TYPES:
            kennel_type = "Standard Kennel"
        rate_map = {"Standard Kennel": 80, "Deluxe Suite": 150, "Family Room": 180, "Cattery": 90, "Small Pet Room": 60, "VIP Suite": 260}
        nightly = round(rate_map.get(kennel_type, 100) * random.uniform(1.0, 1.2), 2)
        total = round(nightly * stay_nights, 2)
        return {
            "stay_id": f"bds_{secrets.token_hex(4)}",
            "booking_reference": f"BRD-{random.randint(100000, 999999)}",
            "pet_id": pet.get("pet_id"),
            "pet_name": pet.get("pet_name"),
            "pet_type": pet.get("pet_type"),
            "breed": pet.get("breed"),
            "owner_id": owner.get("owner_id"),
            "owner_name": owner.get("full_name") or pet.get("owner_name"),
            "owner_phone": owner.get("phone") or pet.get("owner_phone"),
            "kennel_type": kennel_type,
            "kennel_number": f"K-{random.randint(1, 60):02d}",
            "check_in_date": check_in.isoformat(),
            "check_out_date": check_out.isoformat(),
            "nights": stay_nights,
            "rate_per_night": nightly,
            "total": total,
            "deposit_paid": round(total * 0.25, 2),
            "balance_due": round(total - total * 0.25, 2),
            "currency": "SAR",
            "food_provided": random.choice(["Owner supplies food", "Center provides food", "Mixed"]),
            "food_brand": random.choice(["Royal Canin", "Hill's", "Purina", "Whiskas", "Owner's brand"]),
            "meals_per_day": random.choice([1, 2, 2, 3]),
            "medication_required": random.choice([False, False, True]),
            "medication_instructions": random.choice(["", "", "1 tablet with breakfast", "Insulin injection", "Eye drops twice daily"]),
            "belongings": random.sample(["Blanket", "Toy", "Leash", "Food bowl", "Carrier", "None"], k=random.randint(0, 3)),
            "emergency_vet_authorization": random.choice([True, True, False]),
            "status": status or random.choice(["reserved", "reserved", "checked_in", "checked_in", "checked_out", "cancelled", "no_show"]),
            "notes": random.choice(["", "Needs daily brushing", "Separation anxiety", "Feed separately", "Call with daily update"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 30))),
        }

    @keyword("Generate Dog Walking Session")
    def generate_dog_walking_session(self, pet=None, owner=None, walker_name=None, days_ahead=None, duration_minutes=None):
        """Generates a dog-walking session with route, distance, duration and status.

        Arguments:
        - ``pet`` (default ``None``): Optional pet value; the default or a generated value is used when omitted.
        - ``owner`` (default ``None``): Optional owner value; the default or a generated value is used when omitted.
        - ``walker_name`` (default ``None``): Optional walker name override; a realistic value is chosen when omitted.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.

        Returns:
        Dictionary with keys: ``session_id``, ``pet_id``, ``pet_name``, ``breed``, ``owner_id``, ``owner_name``, ``walker_name``, ``walker_phone``, ``session_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``distance_km``, ``route``, ``leash_used``, ``muzzle_used``, ``water_provided``, ``potty_breaks``, ``paws_cleaned``, ``temperature_c``, ``status``, ``photo_sent``, ``incidents``, ``notes``, ``currency``, ``price``.

        Example:
        | ${result}= | Generate Dog Walking Session |
        """
        pet = pet or self.generate_pet_profile(pet_type="Dog")
        owner = owner or {"owner_id": None, "full_name": pet.get("owner_name"), "phone": pet.get("owner_phone")}
        day = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([0, 0, 1, 2, 3]))
        start_time = random.choice(["06:30", "07:00", "16:00", "17:00", "18:30", "20:00"])
        hour, minute = [int(part) for part in start_time.split(":")]
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([20, 30, 45, 60])
        start_dt = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        distance = round(duration / 60.0 * random.uniform(2.0, 4.5), 2)
        return {
            "session_id": f"walk_{secrets.token_hex(4)}",
            "pet_id": pet.get("pet_id"),
            "pet_name": pet.get("pet_name"),
            "breed": pet.get("breed"),
            "owner_id": owner.get("owner_id"),
            "owner_name": owner.get("full_name") or pet.get("owner_name"),
            "walker_name": walker_name or self._person(),
            "walker_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "session_date": day.isoformat(),
            "start_time": start_time,
            "start_at": self._iso(start_dt),
            "end_at": self._iso(start_dt + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "distance_km": distance,
            "route": random.choice(["Neighborhood loop", "Park route", "Corniche walk", "Wadi trail", "City block"]),
            "leash_used": random.choice([True, True, False]),
            "muzzle_used": random.choice([False, False, True]),
            "water_provided": random.choice([True, True, False]),
            "potty_breaks": random.randint(0, 4),
            "paws_cleaned": random.choice([True, False]),
            "temperature_c": random.randint(18, 42),
            "status": random.choice(["scheduled", "scheduled", "in_progress", "completed", "completed", "cancelled", "no_show"]),
            "photo_sent": random.choice([True, True, False]),
            "incidents": random.choice(["None", "None", "None", "Pulled on leash", "Ate grass", "Barked at another dog", "Tired early"]),
            "notes": random.choice(["", "Great walk", "Needs water breaks", "Avoid other dogs", "Loves the park"]),
            "currency": "SAR",
            "price": round(duration / 30.0 * random.uniform(25, 55), 2),
        }

    @keyword("Generate Training Session")
    def generate_training_session(self, pet=None, owner=None, trainer_name=None, program=None, days_ahead=None, duration_minutes=None):
        """Generates a pet training session with skill, progress, homework and status.

        Arguments:
        - ``pet`` (default ``None``): Optional pet value; the default or a generated value is used when omitted.
        - ``owner`` (default ``None``): Optional owner value; the default or a generated value is used when omitted.
        - ``trainer_name`` (default ``None``): Optional trainer name override; a realistic value is chosen when omitted.
        - ``program`` (default ``None``): Optional program value; the default or a generated value is used when omitted.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.

        Returns:
        Dictionary with keys: ``session_id``, ``pet_id``, ``pet_name``, ``breed``, ``owner_id``, ``owner_name``, ``trainer_name``, ``program``, ``session_number``, ``total_sessions``, ``focus_skill``, ``session_date``, ``start_time``, ``duration_minutes``, ``location``, ``progress_percent``, ``obedience_score``, ``treats_used``, ``distractions_present``, ``homework``, ``owner_participation``, ``status``, ``notes``, ``currency``, ``price``.

        Example:
        | ${result}= | Generate Training Session |
        """
        pet = pet or self.generate_pet_profile(pet_type="Dog")
        owner = owner or {"owner_id": None, "full_name": pet.get("owner_name"), "phone": pet.get("owner_phone")}
        program = program or random.choice(["Puppy Basics", "Obedience Level 1", "Obedience Level 2", "Behavior Modification", "Agility Intro", "Private Coaching"])
        skill = random.choice(self.TRAINING_SKILLS)
        day = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([0, 1, 2, 3, 5, 7]))
        start_time = random.choice(["09:00", "10:30", "16:00", "17:30", "19:00"])
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([30, 45, 60])
        return {
            "session_id": f"trn_{secrets.token_hex(4)}",
            "pet_id": pet.get("pet_id"),
            "pet_name": pet.get("pet_name"),
            "breed": pet.get("breed"),
            "owner_id": owner.get("owner_id"),
            "owner_name": owner.get("full_name") or pet.get("owner_name"),
            "trainer_name": trainer_name or self._person(),
            "program": program,
            "session_number": random.randint(1, 12),
            "total_sessions": random.choice([4, 6, 8, 10, 12]),
            "focus_skill": skill,
            "session_date": day.isoformat(),
            "start_time": start_time,
            "duration_minutes": duration,
            "location": random.choice(["Training center", "Client home", "Park", "Outdoor field"]),
            "progress_percent": random.choice([0, 10, 25, 40, 60, 75, 90, 100]),
            "obedience_score": random.randint(1, 10),
            "treats_used": random.choice(["Yes - high value", "Yes - regular", "No", "Reduced"]),
            "distractions_present": random.sample(["Other dogs", "People", "Noise", "Food", "None"], k=random.randint(1, 2)),
            "homework": random.choice(["Practice 5 minutes twice daily", "Recall games in garden", "Leash walking 15 minutes", "Crate time 10 minutes", "Sit-stay with duration"]),
            "owner_participation": random.choice(["full", "full", "partial", "observer"]),
            "status": random.choice(["scheduled", "scheduled", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Good focus today", "Easily distracted", "Strong improvement", "Needs more consistency at home"]),
            "currency": "SAR",
            "price": round(duration / 60.0 * random.uniform(120, 320), 2),
        }

    @keyword("Generate Pet Care Invoice")
    def generate_pet_care_invoice(self, owner=None, pet=None, services=None, payment_status=None):
        """Generates a pet-care invoice with service lines, VAT and total.

        Arguments:
        - ``owner`` (default ``None``): Optional owner value; the default or a generated value is used when omitted.
        - ``pet`` (default ``None``): Optional pet value; the default or a generated value is used when omitted.
        - ``services`` (default ``None``): Optional services value; the default or a generated value is used when omitted.
        - ``payment_status`` (default ``None``): Optional payment status override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``owner_name``, ``owner_phone``, ``pet_name``, ``pet_type``, ``lines``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``issue_date``, ``due_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pet Care Invoice |
        """
        owner = owner or self.generate_pet_owner(pets=[pet] if pet else [])
        pet = pet or self.generate_pet_profile(owner=owner)
        if services:
            lines = [{"description": str(desc), "quantity": 1, "unit_price": round(float(price), 2), "line_total": round(float(price), 2)} for desc, price in services] if all(isinstance(item, (list, tuple)) for item in services) else [{"description": str(desc), "quantity": 1, "unit_price": round(random.uniform(40, 250), 2), "line_total": 0.0} for desc in services]
        else:
            names = random.sample([s[0] for s in self.GROOMING_SERVICES], k=min(len([s[0] for s in self.GROOMING_SERVICES]), random.randint(1, 3)))
            lines = [{"description": name, "quantity": 1, "unit_price": round(random.uniform(40, 260), 2), "line_total": 0.0} for name in names]
        for line in lines:
            line["line_total"] = round(line["quantity"] * line["unit_price"], 2)
        subtotal = round(sum(line["line_total"] for line in lines), 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        return {
            "invoice_id": f"pinv_{secrets.token_hex(5)}",
            "invoice_number": f"PET-{date.today().year}-{random.randint(100000, 999999)}",
            "owner_name": owner.get("full_name"),
            "owner_phone": owner.get("phone"),
            "pet_name": pet.get("pet_name"),
            "pet_type": pet.get("pet_type"),
            "lines": lines,
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Cash", "Credit Card"]),
            "payment_status": payment_status or random.choice(["paid", "paid", "paid", "pending", "partial"]),
            "issue_date": date.today().isoformat(),
            "due_date": (date.today() + timedelta(days=random.choice([0, 1, 7, 14]))).isoformat(),
            "status": random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Package discount applied", "Includes nail trim", "Paid at pickup"]),
        }

    @keyword("Generate Pet Vaccination Record")
    def generate_pet_vaccination_record(self, pet=None, vaccine=None, given_days_ago=None, valid_months=None):
        """Generates a pet vaccination record with batch, next due date and vet details.

        Arguments:
        - ``pet`` (default ``None``): Optional pet value; the default or a generated value is used when omitted.
        - ``vaccine`` (default ``None``): Optional vaccine value; the default or a generated value is used when omitted.
        - ``given_days_ago`` (default ``None``): Optional day offset/value for given days ago; derived from today when omitted.
        - ``valid_months`` (default ``None``): Optional duration/value for valid months; generated when omitted.

        Returns:
        Dictionary with keys: ``record_id``, ``certificate_number``, ``pet_id``, ``pet_name``, ``pet_type``, ``owner_name``, ``vaccine``, ``manufacturer``, ``batch_number``, ``given_date``, ``next_due_date``, ``days_until_due``, ``valid_months``, ``dose_ml``, ``route``, ``clinic_name``, ``veterinarian``, ``lot_expiry_date``, ``reaction_observed``, ``reaction_notes``, ``certificate_issued``, ``status``.

        Example:
        | ${result}= | Generate Pet Vaccination Record |
        """
        pet = pet or self.generate_pet_profile()
        vaccine = vaccine or random.choice(self.VACCINES)
        if vaccine not in self.VACCINES:
            raise ValueError(f"Unsupported vaccine '{vaccine}'")
        given = date.today() - timedelta(days=int(given_days_ago) if given_days_ago is not None else random.randint(0, 400))
        months = int(valid_months) if valid_months is not None else (36 if vaccine == "Rabies" else 12)
        due = given + timedelta(days=months * 30)
        return {
            "record_id": f"vac_{secrets.token_hex(4)}",
            "certificate_number": f"VC-{random.randint(100000, 999999)}",
            "pet_id": pet.get("pet_id"),
            "pet_name": pet.get("pet_name"),
            "pet_type": pet.get("pet_type"),
            "owner_name": pet.get("owner_name"),
            "vaccine": vaccine,
            "manufacturer": random.choice(["Nobivac", "Vanguard", "Rabvac", "Fel-O-Vax", "Zoetis", "Boehringer"]),
            "batch_number": f"B-{random.randint(10000, 99999)}-{secrets.token_hex(2).upper()}",
            "given_date": given.isoformat(),
            "next_due_date": due.isoformat(),
            "days_until_due": (due - date.today()).days,
            "valid_months": months,
            "dose_ml": random.choice([0.5, 1.0, 2.0]),
            "route": random.choice(["Subcutaneous", "Intramuscular", "Intranasal"]),
            "clinic_name": random.choice(["Riyadh Pet Clinic", "Jeddah Animal Hospital", "Dammam Vet Center", "Kingdom Veterinary"]),
            "veterinarian": f"Dr. {self._person()}",
            "lot_expiry_date": (given + timedelta(days=random.randint(365, 730))).isoformat(),
            "reaction_observed": random.choice([False, False, False, True]),
            "reaction_notes": random.choice(["", "", "Mild swelling", "Lethargy for 24 hours"]),
            "certificate_issued": True,
            "status": "up_to_date" if due >= date.today() else random.choice(["overdue", "expired"]),
        }
