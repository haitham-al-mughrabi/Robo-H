import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PetBoardingDataGenerator:
    """
    Robot Framework library for pet-boarding/kennel test data: facilities,
    customers, pets, stays, vaccination checks, invoices and report cards.

    Examples:
    | ${facility}= | Generate Pet Boarding Facility | city=Riyadh |
    | ${pet}= | Generate Boarding Pet | facility=${facility} | pet_type=Dog |
    | ${stay}= | Generate Pet Boarding Stay | pet=${pet} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PET_TYPES = ["Dog", "Cat", "Rabbit", "Bird", "Guinea Pig", "Hamster", "Ferret", "Turtle"]
    DOG_BREEDS = ["Mixed Breed", "Local Breed", "Golden Retriever", "Labrador", "German Shepherd", "Poodle", "Beagle", "Husky", "Pomeranian", "Saluki"]
    CAT_BREEDS = ["Domestic Shorthair", "Domestic Longhair", "Persian", "Siamese", "Maine Coon", "British Shorthair", "Scottish Fold", "Bengal"]
    OTHER_BREEDS = ["Mixed Breed", "Local Breed", "Holland Lop", "Lionhead", "Budgie", "Cockatiel", "Syrian Hamster"]
    CARE_LEVELS = ["Standard Boarding", "Premium Suite", "Luxury Suite", "Day Care", "Doggy Day Care", "Cat Condo", "Medical Boarding", "Puppy Boarding", "Long-Term Boarding"]
    STAY_STATUSES = ["reserved", "confirmed", "checked_in", "active", "active", "ready_for_pickup", "completed", "completed", "cancelled", "no_show"]
    PET_SIZES = ["small", "small", "medium", "medium", "large", "extra_large"]
    TEMPERAMENTS = ["friendly", "friendly", "playful", "shy", "anxious", "energetic", "calm", "protective", "good_with_other_pets"]
    VACCINES = ["Rabies", "DHPP", "Bordetella", "FVRCP", "Leukemia", "Parvovirus", "Distemper"]
    FEEDING_SCHEDULES = ["2x daily", "3x daily", "Once daily", "Free feeding", "Special diet", "Medication with food"]
    SPECIAL_SERVICES = ["Grooming", "Bath & Brush", "Nail Trim", "Training Session", "One-on-One Playtime", "Extra Walk", "Video Call Update", "Photo Update", "Birthday Treat", "Pickup & Dropoff"]
    MESSAGE_TYPES = ["Photo Update", "Video Update", "Eating Well", "Playtime Note", "Medication Given", "Health Concern", "Pickup Reminder"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    FACILITY_NAMES = ["Happy Paws Resort", "Al Noor Pet Hotel", "Riyadh Pet Boarding", "Paws & Claws Care", "Luxury Pet Suites", "Safe Tails Kennel", "Pet Palace", "Furry Friends Retreat"]
    PET_NAMES = ["Bella", "Max", "Luna", "Charlie", "Daisy", "Rocky", "Milo", "Sadie", "Coco", "Simba", "Nala", "Oreo", "Buddy", "Lulu", "Tiger", "Snowy"]
    COLORS = ["Black", "White", "Brown", "Golden", "Ginger", "Grey", "Tabby", "Spotted", "Cream", "Black & White"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(PetBoardingDataGenerator.FIRST_NAMES)} {random.choice(PetBoardingDataGenerator.LAST_NAMES)}"

    @keyword("Get Pet Boarding Pet Types")
    def get_pet_boarding_pet_types(self):
        """Returns supported pet types for boarding.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Pet Boarding Pet Types |
        """
        return list(self.PET_TYPES)

    @keyword("Get Pet Boarding Care Levels")
    def get_pet_boarding_care_levels(self):
        """Returns supported pet-boarding care levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Pet Boarding Care Levels |
        """
        return list(self.CARE_LEVELS)

    @keyword("Generate Pet Boarding Facility")
    def generate_pet_boarding_facility(self, name=None, city=None, capacity=None, status=None):
        """Generates a pet boarding facility with capacity, suites, services, cameras and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``facility_id``, ``facility_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``opened_year``, ``capacity_pets``, ``current_pets``, ``dog_suites``, ``cat_condos``, ``small_pet_rooms``, ``outdoor_play_area``, ``indoor_play_area``, ``climate_controlled``, ``cameras_live``, ``webcam_access``, ``grooming_room``, ``veterinary_partner``, ``care_levels``, ``pet_types_accepted``, ``services``, ``max_pet_weight_kg``, ``feeding_times``, ``staff_count``, ``night_staff``, ``veterinarian_on_call``, ``isolation_room``, ``standard_rate_day``, ``premium_rate_day``, ``luxury_rate_day``, ``currency``, ``pickup_delivery``, ``pickup_fee``, ``cancellation_hours``, ``deposit_percent``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pet Boarding Facility |
        """
        city = city or random.choice(self.CITIES)
        capacity = int(capacity) if capacity is not None else random.choice([20, 40, 60, 100, 150])
        name = name or f"{random.choice(self.FACILITY_NAMES)} {city}"
        return {
            "facility_id": f"pbf_{secrets.token_hex(4)}",
            "facility_code": f"PB-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"care_{secrets.token_hex(3)}@petboarding.example.sa",
            "opened_year": random.randint(2010, 2024),
            "capacity_pets": capacity,
            "current_pets": random.randint(0, capacity),
            "dog_suites": random.randint(5, capacity // 2),
            "cat_condos": random.randint(5, capacity // 2),
            "small_pet_rooms": random.randint(1, 10),
            "outdoor_play_area": random.choice([True, True, False]),
            "indoor_play_area": random.choice([True, True, False]),
            "climate_controlled": random.choice([True, True, False]),
            "cameras_live": random.choice([True, True, False]),
            "webcam_access": random.choice([True, True, False]),
            "grooming_room": random.choice([True, True, False]),
            "veterinary_partner": random.choice(["Al Noor Vet", "PetCare Clinic", "City Vets", "In-house Vet", "On-call Vet"]),
            "care_levels": random.sample(self.CARE_LEVELS, k=random.randint(3, 6)),
            "pet_types_accepted": random.sample(self.PET_TYPES, k=random.randint(3, 6)),
            "services": random.sample(self.SPECIAL_SERVICES, k=random.randint(4, 8)),
            "max_pet_weight_kg": random.choice([15, 30, 50, 80]),
            "feeding_times": random.choice(["07:00, 13:00, 18:00", "08:00, 17:00", "09:00, 19:00", "24/7"]),
            "staff_count": random.randint(3, 25),
            "night_staff": random.choice([True, True, False]),
            "veterinarian_on_call": True,
            "isolation_room": random.choice([True, True, False]),
            "standard_rate_day": round(random.uniform(80, 220), 2),
            "premium_rate_day": round(random.uniform(180, 450), 2),
            "luxury_rate_day": round(random.uniform(350, 850), 2),
            "currency": "SAR",
            "pickup_delivery": random.choice([True, True, False]),
            "pickup_fee": round(random.uniform(0, 150), 2),
            "cancellation_hours": random.choice([12, 24, 48, 72]),
            "deposit_percent": random.choice([0, 20, 25, 30, 50]),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(10, 1800),
            "status": status or random.choice(["open", "open", "open", "open", "full", "renovation", "closed"]),
            "notes": random.choice(["", "Luxury suites available", "Live webcam access", "Large outdoor yard", "Cat-only quiet area", "New grooming room"]),
        }

    @keyword("Generate Boarding Customer")
    def generate_boarding_customer(self, name=None, city=None, status=None):
        """Generates a pet-boarding customer with contact, emergency vet, pets and preferences.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_number``, ``name``, ``phone``, ``email``, ``city``, ``district``, ``address``, ``emergency_contact_name``, ``emergency_contact_phone``, ``veterinarian_name``, ``veterinarian_clinic``, ``veterinarian_phone``, ``pets_count``, ``emergency_authorization``, ``photo_consent``, ``marketing_opt_in``, ``preferred_contact``, ``payment_method``, ``referral_source``, ``loyalty_points``, ``total_stays``, ``lifetime_spend``, ``created_at``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Boarding Customer |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        return {
            "customer_id": f"pbc_{secrets.token_hex(4)}",
            "customer_number": f"PC-{random.randint(100000, 999999)}",
            "name": name,
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"customer_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "emergency_contact_name": self._person(),
            "emergency_contact_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "veterinarian_name": self._person(),
            "veterinarian_clinic": random.choice(["Al Noor Vet", "PetCare Clinic", "City Vets", "Animal Care Hospital"]),
            "veterinarian_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "pets_count": random.randint(1, 4),
            "emergency_authorization": random.choice([True, True, True, False]),
            "photo_consent": random.choice([True, True, False]),
            "marketing_opt_in": random.choice([False, True]),
            "preferred_contact": random.choice(["WhatsApp", "Phone", "SMS", "Email"]),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Bank Transfer"]),
            "referral_source": random.choice(["Google", "Friend", "Vet referral", "Instagram", "Walk-in", "Returning"]),
            "loyalty_points": random.randint(0, 1000),
            "total_stays": random.randint(0, 40),
            "lifetime_spend": round(random.uniform(0, 40000), 2),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 800))),
            "status": status or random.choice(["active", "active", "active", "active", "new", "inactive", "blocked"]),
            "notes": random.choice(["", "Travels frequently", "Prefers webcam updates", "Two dogs - book together", "Cat eats special diet", "VIP client"]),
        }

    @keyword("Generate Boarding Pet")
    def generate_boarding_pet(self, facility=None, customer=None, pet_type=None, pet_name=None, status=None):
        """Generates a boarding pet with breed, size, temperament, vaccinations, feeding and status.

        Arguments:
        - ``facility`` (default ``None``): Optional storage facility dictionary used to link fields.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``pet_type`` (default ``None``): Optional pet type override; a realistic value is chosen when omitted.
        - ``pet_name`` (default ``None``): Optional pet name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``pet_id``, ``pet_code``, ``pet_name``, ``pet_type``, ``breed``, ``gender``, ``color``, ``age_months``, ``age_years``, ``age_group``, ``weight_kg``, ``size``, ``customer_id``, ``customer_name``, ``customer_phone``, ``facility_id``, ``facility_name``, ``microchipped``, ``microchip_number``, ``neutered``, ``vaccines``, ``rabies_valid``, ``vaccination_expiry``, ``flea_tick_treatment``, ``dewormed``, ``health_conditions``, ``medications``, ``allergies``, ``feeding_schedule``, ``food_brand``, ``food_amount_per_day_g``, ``treats_allowed``, ``temperament``, ``energy_level``, ``good_with_other_pets``, ``good_with_children``, ``separation_anxiety``, ``fear_of_thunder``, ``house_trained``, ``crate_trained``, ``favorite_toy``, ``sleeping_habit``, ``grooming_needs``, ``insurance``, ``emergency_authorization``, ``photo_url``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Boarding Pet |
        """
        facility = facility or self.generate_pet_boarding_facility()
        customer = customer or self.generate_boarding_customer(city=facility.get("city"))
        pet_type = pet_type or random.choice(["Dog", "Cat", "Cat", "Rabbit", "Bird"])
        if pet_type not in self.PET_TYPES:
            pet_type = "Dog"
        if pet_type == "Dog":
            breed = random.choice(self.DOG_BREEDS)
        elif pet_type == "Cat":
            breed = random.choice(self.CAT_BREEDS)
        else:
            breed = random.choice(self.OTHER_BREEDS)
        pet_name = pet_name or random.choice(self.PET_NAMES)
        age_months = random.randint(3, 150)
        weight = round(random.uniform(0.3, 55), 1)
        size = "extra_large" if weight > 35 else "large" if weight > 22 else "medium" if weight > 10 else "small"
        return {
            "pet_id": f"pbpet_{secrets.token_hex(4)}",
            "pet_code": f"PET-{random.randint(10000, 99999)}",
            "pet_name": pet_name,
            "pet_type": pet_type,
            "breed": breed,
            "gender": random.choice(["Male", "Female"]),
            "color": random.choice(self.COLORS),
            "age_months": age_months,
            "age_years": round(age_months / 12.0, 1),
            "age_group": "puppy_kitten" if age_months < 12 else "adult" if age_months < 96 else "senior",
            "weight_kg": weight,
            "size": size,
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "facility_id": facility.get("facility_id"),
            "facility_name": facility.get("name"),
            "microchipped": random.choice([True, True, False]),
            "microchip_number": f"9{random.randint(100000000000, 999999999999)}" if random.choice([True, False]) else None,
            "neutered": random.choice([True, True, False]),
            "vaccines": random.sample(self.VACCINES, k=random.randint(2, 5)),
            "rabies_valid": random.choice([True, True, True, False]),
            "vaccination_expiry": (date.today() + timedelta(days=random.randint(-15, 400))).isoformat(),
            "flea_tick_treatment": random.choice([True, True, False]),
            "dewormed": random.choice([True, True, False]),
            "health_conditions": random.sample(["None", "None", "None", "Arthritis", "Allergies", "Diabetes", "Heart condition", "Epilepsy"], k=1),
            "medications": random.sample(["None", "None", "Daily pill", "Joint supplement", "Insulin", "Eye drops", "Antihistamine"], k=1),
            "allergies": random.choice(["None", "None", "Chicken", "Beef", "Dairy", "Pollen", "Fleas"]),
            "feeding_schedule": random.choice(self.FEEDING_SCHEDULES),
            "food_brand": random.choice(["Royal Canin", "Hill's", "Purina Pro Plan", "Whiskas", "Pedigree", "Friskies", "Owner-supplied food", "House food"]),
            "food_amount_per_day_g": random.randint(30, 550),
            "treats_allowed": random.choice([True, True, False]),
            "temperament": random.sample(self.TEMPERAMENTS, k=random.randint(1, 3)),
            "energy_level": random.choice(["low", "moderate", "moderate", "high", "very_high"]),
            "good_with_other_pets": random.choice([True, True, False]),
            "good_with_children": random.choice([True, True, False]),
            "separation_anxiety": random.choice([False, False, True]),
            "fear_of_thunder": random.choice([False, False, False, True]),
            "house_trained": random.choice([True, True, False]),
            "crate_trained": random.choice([True, False]),
            "favorite_toy": random.choice(["Ball", "Rope", "Mouse toy", "Squeaky duck", "Blanket", "None"]),
            "sleeping_habit": random.choice(["Crate", "Bed", "Floor", "Sofa", "With blanket"]),
            "grooming_needs": random.choice(["Minimal", "Brushing weekly", "Professional grooming monthly", "Haircut every 6 weeks"]),
            "insurance": random.choice([False, False, True]),
            "emergency_authorization": bool(customer.get("emergency_authorization", True)),
            "photo_url": f"https://cdn.petboarding.example.sa/pets/{secrets.token_hex(3)}.jpg",
            "status": status or random.choice(["active", "active", "active", "currently_boarding", "on_hold", "deceased", "inactive"]),
            "notes": random.choice(["", "Loves belly rubs", "Needs slow introductions", "Eats quickly", "Prefers quiet area", "Very affectionate"]),
        }

    @keyword("Generate Pet Boarding Stay")
    def generate_boarding_stay(self, pet=None, customer=None, facility=None, days_from_now=None, status=None):
        """Generates a boarding stay with dates, suite, care level, services, pricing, deposit and status.

        Arguments:
        - ``pet`` (default ``None``): Optional pet value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``facility`` (default ``None``): Optional storage facility dictionary used to link fields.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``stay_id``, ``stay_number``, ``pet_id``, ``pet_name``, ``pet_type``, ``pet_breed``, ``pet_size``, ``customer_id``, ``customer_name``, ``customer_phone``, ``facility_id``, ``facility_name``, ``city``, ``care_level``, ``suite_number``, ``suite_type``, ``check_in_date``, ``check_in_time``, ``check_in_at``, ``check_out_date``, ``check_out_time``, ``check_out_at``, ``nights``, ``nightly_rate``, ``lodging_total``, ``extra_services``, ``extra_services_total``, ``subtotal``, ``discount``, ``vat``, ``total``, ``deposit_required``, ``deposit_paid``, ``currency``, ``payment_method``, ``payment_status``, ``food_provided_by_owner``, ``bedding_provided_by_owner``, ``toy_provided``, ``medication_instructions``, ``feeding_instructions``, ``walking_required``, ``walks_per_day``, ``camera_access_enabled``, ``pickup_by``, ``emergency_contact_confirmed``, ``vaccination_verified``, ``waiver_signed``, ``checked_in``, ``checked_out``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Pet Boarding Stay |
        """
        pet = pet or self.generate_boarding_pet()
        customer = customer or self.generate_boarding_customer(city=facility.get("city") if facility else None)
        facility = facility or self.generate_pet_boarding_facility()
        checkin = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-14, -3, 0, 0, 1, 2, 3, 5, 7, 14]))
        nights = random.randint(1, 21)
        checkout = checkin + timedelta(days=nights)
        care_level = random.choice(facility.get("care_levels", self.CARE_LEVELS))
        if care_level not in self.CARE_LEVELS:
            care_level = "Standard Boarding"
        if "Luxury" in care_level:
            nightly = float(facility.get("luxury_rate_day", 550))
        elif "Premium" in care_level or "Suite" in care_level:
            nightly = float(facility.get("premium_rate_day", 280))
        else:
            nightly = float(facility.get("standard_rate_day", 150))
        nightly = round(nightly * random.uniform(0.95, 1.15), 2)
        lodging = round(nightly * nights, 2)
        services = []
        services_total = 0.0
        for service, price in random.sample([("Grooming", 150), ("Bath & Brush", 100), ("Nail Trim", 40), ("Training Session", 120), ("One-on-One Playtime", 50), ("Extra Walk", 35), ("Photo Update", 20), ("Pickup & Dropoff", 80)], k=random.randint(0, 3)):
            services.append({"service": service, "price": float(price)})
            services_total += price
        subtotal = round(lodging + services_total, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        deposit = round(total * int(facility.get("deposit_percent", 25)) / 100.0, 2)
        check_in_dt = datetime(checkin.year, checkin.month, checkin.day, random.choice([8, 9, 10, 11, 14, 16]), random.choice([0, 30]), tzinfo=timezone.utc)
        return {
            "stay_id": f"pbs_{secrets.token_hex(5)}",
            "stay_number": f"STAY-{checkin.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "pet_id": pet.get("pet_id"),
            "pet_name": pet.get("pet_name"),
            "pet_type": pet.get("pet_type"),
            "pet_breed": pet.get("breed"),
            "pet_size": pet.get("size"),
            "customer_id": customer.get("customer_id") or pet.get("customer_id"),
            "customer_name": customer.get("name") or pet.get("customer_name"),
            "customer_phone": customer.get("phone") or pet.get("customer_phone"),
            "facility_id": facility.get("facility_id"),
            "facility_name": facility.get("name"),
            "city": facility.get("city"),
            "care_level": care_level,
            "suite_number": f"{random.choice(['D', 'C', 'S', 'L'])}{random.randint(1, 80):02d}",
            "suite_type": random.choice(["Standard Kennel", "Premium Suite", "Luxury Suite", "Cat Condo", "Small Pet Room"]),
            "check_in_date": checkin.isoformat(),
            "check_in_time": check_in_dt.strftime("%H:%M"),
            "check_in_at": self._iso(check_in_dt),
            "check_out_date": checkout.isoformat(),
            "check_out_time": random.choice(["09:00", "10:00", "11:00", "12:00", "16:00", "18:00"]),
            "check_out_at": self._iso(datetime(checkout.year, checkout.month, checkout.day, random.choice([9, 10, 11, 12, 16, 18]), 0, tzinfo=timezone.utc)),
            "nights": nights,
            "nightly_rate": nightly,
            "lodging_total": lodging,
            "extra_services": services,
            "extra_services_total": round(services_total, 2),
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": total,
            "deposit_required": deposit,
            "deposit_paid": deposit if random.choice([True, False]) else 0.0,
            "currency": "SAR",
            "payment_method": customer.get("payment_method", random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Bank Transfer"])),
            "payment_status": "paid" if random.choice([False, True]) and checkin <= date.today() else random.choice(["pending", "deposit_paid", "unpaid", "paid"]),
            "food_provided_by_owner": random.choice([True, False]),
            "bedding_provided_by_owner": random.choice([True, False]),
            "toy_provided": random.choice([True, False]),
            "medication_instructions": random.choice(["", "Give pill at 8 AM", "Insulin injection twice daily", "Ear drops once daily", "Joint supplement with breakfast"]),
            "feeding_instructions": random.choice(["", "Feed morning and evening", "Owner supplies wet food", "No treats", "Add warm water to kibble"]),
            "walking_required": random.choice([True, True, False]),
            "walks_per_day": random.randint(1, 4) if random.choice([True, True, False]) else 0,
            "camera_access_enabled": random.choice([True, True, False]),
            "pickup_by": random.choice(["Owner", "Family member", "Friend", "Delivery service"]),
            "emergency_contact_confirmed": random.choice([True, True, False]),
            "vaccination_verified": random.choice([True, True, False]),
            "waiver_signed": random.choice([True, True, True, False]),
            "checked_in": random.choice([True, False]) if checkin <= date.today() else False,
            "checked_out": random.choice([True, False]) if checkout <= date.today() else False,
            "status": status or random.choice(self.STAY_STATUSES),
            "notes": random.choice(["", "Pet will arrive fed", "Needs extra attention", "First stay", "Nervous dog", "Long weekend stay"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 20))),
        }

    @keyword("Generate Boarding Vaccination Check")
    def generate_boarding_vaccination_check(self, pet=None, facility=None, status=None):
        """Generates a boarding vaccination/health check with required vaccines, statuses and clearance.

        Arguments:
        - ``pet`` (default ``None``): Optional pet value; the default or a generated value is used when omitted.
        - ``facility`` (default ``None``): Optional storage facility dictionary used to link fields.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``check_id``, ``check_number``, ``pet_id``, ``pet_name``, ``pet_type``, ``pet_breed``, ``customer_name``, ``facility_id``, ``facility_name``, ``check_date``, ``checked_by``, ``check_type``, ``vaccination_records``, ``required_count``, ``valid_count``, ``missing_count``, ``expired_count``, ``rabies_valid``, ``flea_treatment_current``, ``deworming_current``, ``health_conditions``, ``allergies``, ``medications``, ``medication_list_attached``, ``medication_authorization_signed``, ``microchip_verified``, ``weight_kg``, ``body_condition``, ``fever``, ``coughing``, ``parasites_found``, ``contagious_disease_suspected``, ``cleared_for_boarding``, ``required_actions``, ``follow_up_date``, ``photos_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Boarding Vaccination Check |
        """
        pet = pet or self.generate_boarding_pet()
        facility = facility or self.generate_pet_boarding_facility()
        required = ["Rabies", "DHPP", "Bordetella"] if pet.get("pet_type") == "Dog" else ["Rabies", "FVRCP"] if pet.get("pet_type") == "Cat" else ["Rabies"]
        checks = []
        for vaccine in required:
            status_v = random.choice(["valid", "valid", "valid", "expired", "missing"])
            checks.append({"vaccine": vaccine, "status": status_v, "expiry_date": (date.today() + timedelta(days=random.randint(-40, 450))).isoformat() if status_v != "missing" else None})
        allergies_given = bool(pet.get("allergies") and pet.get("allergies") != "None")
        meds_given = bool(pet.get("medications") and pet.get("medications") != "None")
        cleared = all(c["status"] == "valid" for c in checks)
        checked = date.today() - timedelta(days=random.randint(0, 10))
        return {
            "check_id": f"pbvc_{secrets.token_hex(4)}",
            "check_number": f"VAC-{checked.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "pet_id": pet.get("pet_id"),
            "pet_name": pet.get("pet_name"),
            "pet_type": pet.get("pet_type"),
            "pet_breed": pet.get("breed"),
            "customer_name": pet.get("customer_name"),
            "facility_id": facility.get("facility_id"),
            "facility_name": facility.get("name"),
            "check_date": checked.isoformat(),
            "checked_by": self._person(),
            "check_type": random.choice(["Pre-Boarding Check", "Vaccination Review", "Annual Health Declaration", "Vet Clearance", "Check-In Health Check"]),
            "vaccination_records": checks,
            "required_count": len(required),
            "valid_count": sum(1 for c in checks if c["status"] == "valid"),
            "missing_count": sum(1 for c in checks if c["status"] == "missing"),
            "expired_count": sum(1 for c in checks if c["status"] == "expired"),
            "rabies_valid": any(c["vaccine"] == "Rabies" and c["status"] == "valid" for c in checks),
            "flea_treatment_current": random.choice([True, True, False]),
            "deworming_current": random.choice([True, True, False]),
            "health_conditions": pet.get("health_conditions", ["None"]),
            "allergies": pet.get("allergies", "None"),
            "medications": pet.get("medications", "None"),
            "medication_list_attached": random.choice([True, False]),
            "medication_authorization_signed": random.choice([True, True, False]),
            "microchip_verified": random.choice([True, True, False]),
            "weight_kg": pet.get("weight_kg"),
            "body_condition": random.choice(["ideal", "ideal", "slightly_overweight", "underweight"]),
            "fever": random.choice([False, False, False, True]),
            "coughing": random.choice([False, False, False, True]),
            "parasites_found": random.choice([False, False, False, True]),
            "contagious_disease_suspected": random.choice([False, False, False, True]),
            "cleared_for_boarding": cleared and random.choice([True, True, True, False]),
            "required_actions": random.sample(["Provide vaccine certificate", "Booster required before stay", "Vet health letter needed", "Flea treatment required", "None"], k=random.randint(1, 2)),
            "follow_up_date": (date.today() + timedelta(days=random.choice([1, 2, 3, 7]))).isoformat() if not cleared else None,
            "photos_count": random.randint(0, 4),
            "status": status or random.choice(["pending", "pending", "under_review", "cleared", "cleared", "cleared", "failed", "expired"]),
            "notes": random.choice(["", "Owner will email certificate", "Vet confirmed expiry date", "Vaccinations updated today", "Requires clearance before check-in"]),
        }

    @keyword("Generate Pet Boarding Invoice")
    def generate_pet_boarding_invoice(self, stay=None, discount_percent=None, status=None):
        """Generates a boarding invoice with lodging, services, discount, VAT, deposit and status.

        Arguments:
        - ``stay`` (default ``None``): Optional stay value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``stay_id``, ``stay_number``, ``pet_id``, ``pet_name``, ``pet_type``, ``customer_id``, ``customer_name``, ``customer_phone``, ``facility_name``, ``check_in_date``, ``check_out_date``, ``nights``, ``lines``, ``subtotal``, ``discount_percent``, ``discount``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``issue_date``, ``due_date``, ``payment_method``, ``payment_status``, ``deposit_applied``, ``receipt_number``, ``staff_member``, ``tax_invoice``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pet Boarding Invoice |
        """
        stay = stay or self.generate_boarding_stay()
        nights = int(stay.get("nights", 1))
        nightly = float(stay.get("nightly_rate", 150))
        lodging_total = round(float(stay.get("lodging_total", nightly * nights)), 2)
        lines = [{"description": f"{stay.get('care_level', 'Boarding')} - {nights} night(s)", "quantity": 1, "unit_price": lodging_total, "line_total": lodging_total}]
        for s in stay.get("extra_services", []):
            lines.append({"description": s["service"], "quantity": 1, "unit_price": float(s["price"]), "line_total": float(s["price"])})
        if random.choice([True, False]):
            fee = round(random.uniform(25, 100), 2)
            lines.append({"description": "Late checkout fee", "quantity": 1, "unit_price": fee, "line_total": fee})
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = round(total if random.choice([True, True, False]) else float(stay.get("deposit_paid", 0) or 0), 2)
        today = date.today()
        return {
            "invoice_id": f"pbinv_{secrets.token_hex(5)}",
            "invoice_number": f"PBI-{today.year}-{random.randint(10000, 99999)}",
            "stay_id": stay.get("stay_id"),
            "stay_number": stay.get("stay_number"),
            "pet_id": stay.get("pet_id"),
            "pet_name": stay.get("pet_name"),
            "pet_type": stay.get("pet_type"),
            "customer_id": stay.get("customer_id"),
            "customer_name": stay.get("customer_name"),
            "customer_phone": stay.get("customer_phone"),
            "facility_name": stay.get("facility_name"),
            "check_in_date": stay.get("check_in_date"),
            "check_out_date": stay.get("check_out_date"),
            "nights": nights,
            "lines": lines,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(max(0.0, total - paid), 2),
            "currency": "SAR",
            "issue_date": today.isoformat(),
            "due_date": today.isoformat(),
            "payment_method": stay.get("payment_method", random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Bank Transfer"])),
            "payment_status": "paid" if paid >= total else ("partial" if paid > 0 else random.choice(["unpaid", "pending", "overdue"])),
            "deposit_applied": float(stay.get("deposit_paid", 0) or 0),
            "receipt_number": f"RCPT-{random.randint(100000, 999999)}",
            "staff_member": self._person(),
            "tax_invoice": random.choice([True, True, False]),
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Thank you for boarding with us", "Includes 2 play sessions", "Deposit applied", "Balance due at pickup", "Grooming completed"]),
        }

    @keyword("Generate Pet Boarding Report Card")
    def generate_pet_boarding_report_card(self, stay=None, status=None):
        """Generates a daily boarding report card with eating, play, mood, photos, notes and status.

        Arguments:
        - ``stay`` (default ``None``): Optional stay value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``report_card_id``, ``report_number``, ``stay_id``, ``pet_id``, ``pet_name``, ``pet_type``, ``care_level``, ``customer_name``, ``facility_name``, ``report_date``, ``day_number``, ``time_of_report``, ``staff_member``, ``mood``, ``energy_level``, ``appetite``, ``ate_breakfast``, ``ate_dinner``, ``drank_water``, ``toilet_habits``, ``medication_given``, ``walk_minutes``, ``play_sessions``, ``play_type``, ``socialized_with_pets``, ``rested_well``, ``sleep_notes``, ``grooming_done``, ``bath_given``, ``photos_count``, ``photo_url``, ``video_sent``, ``message_sent_to_owner``, ``concerns``, ``follow_up_required``, ``vaccination_verified_on_stay``, ``overall_rating``, ``staff_notes``, ``status``.

        Example:
        | ${result}= | Generate Pet Boarding Report Card |
        """
        stay = stay or self.generate_boarding_stay()
        report_date = date.fromisoformat(str(stay.get("check_in_date", date.today().isoformat()))[:10]) + timedelta(days=random.randint(0, max(0, int(stay.get("nights", 1)) - 1)))
        mood = random.choice(["happy", "happy", "relaxed", "playful", "shy", "missing_home", "energetic"])
        return {
            "report_card_id": f"pbrc_{secrets.token_hex(5)}",
            "report_number": f"RC-{report_date.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "stay_id": stay.get("stay_id"),
            "pet_id": stay.get("pet_id"),
            "pet_name": stay.get("pet_name"),
            "pet_type": stay.get("pet_type"),
            "care_level": stay.get("care_level"),
            "customer_name": stay.get("customer_name"),
            "facility_name": stay.get("facility_name"),
            "report_date": report_date.isoformat(),
            "day_number": random.randint(1, max(1, int(stay.get("nights", 1)))),
            "time_of_report": random.choice(["09:00", "12:00", "17:00", "20:00"]),
            "staff_member": self._person(),
            "mood": mood,
            "energy_level": random.choice(["low", "normal", "normal", "high"]),
            "appetite": random.choice(["excellent", "good", "good", "fair", "poor"]),
            "ate_breakfast": random.choice([True, True, True, False]),
            "ate_dinner": random.choice([True, True, False]),
            "drank_water": random.choice(["normal", "normal", "normal", "more than usual", "less than usual"]),
            "toilet_habits": random.choice(["normal", "normal", "normal", "soft stool", "no bowel movement"]),
            "medication_given": random.choice([True, False]) if "medication" in str(stay.get("medication_instructions", "")).lower() else None,
            "walk_minutes": random.choice([0, 15, 20, 30, 45, 60]),
            "play_sessions": random.randint(0, 4),
            "play_type": random.sample(["Fetch", "Tug", "Ball", "One-on-one", "Group play", "Cat wand", "Puzzle toy"], k=random.randint(1, 2)),
            "socialized_with_pets": random.choice([True, False]),
            "rested_well": random.choice([True, True, False]),
            "sleep_notes": random.choice(["Slept through night", "Slight restlessness", "Settled quickly", "Cried briefly"]),
            "grooming_done": random.choice([True, False]),
            "bath_given": random.choice([True, False]),
            "photos_count": random.randint(1, 8),
            "photo_url": f"https://cdn.petboarding.example.sa/updates/{secrets.token_hex(3)}.jpg",
            "video_sent": random.choice([False, False, True]),
            "message_sent_to_owner": random.choice([True, True, False]),
            "concerns": random.choice(["None", "None", "None", "Mild itching", "Slight limp", "Vomited once", "Not eating all food"]),
            "follow_up_required": random.choice([False, False, False, True]),
            "vaccination_verified_on_stay": random.choice([True, True, False]),
            "overall_rating": random.choice(["A+", "A", "A", "B", "C"]),
            "staff_notes": random.choice(["", "Having a great time!", "Very playful today", "Making new friends", "Enjoyed extra cuddles", "Missing home a little", "Ate all meals"]),
            "status": status or random.choice(["draft", "sent", "sent", "sent", "viewed", "acknowledged"]),
        }
