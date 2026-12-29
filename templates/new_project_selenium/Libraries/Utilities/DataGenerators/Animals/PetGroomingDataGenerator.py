import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PetGroomingDataGenerator:
    """
    Robot Framework library for pet-grooming test data: grooming salons,
    groomers, pets, appointments, packages, grooming records, memberships and
    product sales.

    Examples:
    | ${salon}= | Generate Pet Grooming Salon | city=Riyadh |
    | ${groomer}= | Generate Pet Groomer | salon=${salon} |
    | ${appointment}= | Generate Pet Grooming Appointment | salon=${salon} | groomer=${groomer} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PET_TYPES = ["Dog", "Dog", "Dog", "Cat", "Cat", "Rabbit", "Guinea Pig", "Bird", "Hamster"]
    DOG_BREEDS = ["Golden Retriever", "Labrador", "Poodle", "Pomeranian", "Shih Tzu", "Maltese", "German Shepherd", "Husky", "Beagle", "French Bulldog", "Pug", "Cocker Spaniel", "Yorkshire Terrier", "Siberian Husky"]
    CAT_BREEDS = ["Persian", "Siamese", "Maine Coon", "British Shorthair", "Ragdoll", "Scottish Fold", "Turkish Angora", "Domestic Shorthair"]
    COAT_TYPES = ["Short", "Medium", "Long", "Double Coat", "Curly", "Wavy", "Hairless", "Silky"]
    COAT_CONDITIONS = ["Good", "Good", "Matted", "Heavily Matted", "Shedding", "Dirty", "Tangled", "Oily"]
    TEMPERAMENTS = ["Friendly", "Calm", "Playful", "Nervous", "Energetic", "Anxious", "Aggressive", "Senior / slow"]
    GROOMING_SERVICES = ["Full Grooming", "Bath & Blow Dry", "Bath Only", "Haircut", "Breed Trim", "Deshedding Treatment", "Nail Trim", "Ear Cleaning", "Teeth Brushing", "Face Trim", "Paw Trim", "Sanitary Trim", "Flea & Tick Treatment", "Medicated Bath", "De-shedding", "Puppy First Groom", "Cat Grooming", "Hand Stripping", "Coat Conditioning"]
    PACKAGES = ["Bath Basic", "Bath & Cut", "Full Spa", "Deshed Deluxe", "Puppy Package", "Cat Spa", "VIP Groom", "Medicated Package", "Senior Care Package"]
    APPOINTMENT_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "in_grooming", "ready_for_pickup", "completed", "completed", "completed", "cancelled", "no_show", "rescheduled"]
    MEMBERSHIP_TIERS = ["Basic", "Silver", "Gold", "VIP", "Multi-Pet", "Puppy Club"]
    PAYMENT_METHODS = ["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay", "Gift Card"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    SALON_NAMES = ["Paws & Bubbles", "Fluffy Tails Grooming", "Happy Paws Spa", "The Grooming Room", "Pet Glow Studio", "Clean Paws Grooming", "Furry Friends Salon", "Royal Paws Grooming"]
    PRODUCTS = ["Pet Shampoo", "Conditioner", "Detangling Spray", "Paw Balm", "Coat Brush", "De-shedding Tool", "Nail Clipper", "Ear Cleaner", "Pet Cologne", "Dental Gel", "Flea Treatment", "Pet Towel"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(PetGroomingDataGenerator.FIRST_NAMES)} {random.choice(PetGroomingDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _pet_name():
        return random.choice(["Max", "Bella", "Charlie", "Luna", "Rocky", "Milo", "Daisy", "Coco", "Simba", "Lily", "Oscar", "Lucy", "Tiger", "Snowy", "Oreo", "Brownie", "Fluffy", "Toby"])

    @keyword("Get Pet Grooming Packages")
    def get_pet_grooming_packages(self):
        """Returns supported pet grooming package names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Pet Grooming Packages |
        """
        return list(self.PACKAGES)

    @keyword("Get Pet Grooming Breed Types")
    def get_pet_grooming_breed_types(self):
        """Returns supported dog and cat breed names for grooming records.

        Arguments:
        No arguments.

        Returns:
        Supported value(s) returned by the keyword.

        Example:
        | ${values}= | Get Pet Grooming Breed Types |
        """
        return list(self.DOG_BREEDS) + list(self.CAT_BREEDS)

    @keyword("Generate Pet Grooming Salon")
    def generate_pet_grooming_salon(self, name=None, city=None, status=None):
        """Generates a pet grooming salon with stations, services, packages, pricing, amenities and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``salon_id``, ``salon_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``instagram_handle``, ``opened_year``, ``area_sqm``, ``grooming_tables``, ``bathing_tubs``, ``drying_boxes``, ``cages_count``, ``groomers_count``, ``services``, ``packages``, ``accepts_dogs``, ``accepts_cats``, ``max_pet_weight_kg``, ``bath_price_small``, ``bath_price_large``, ``full_groom_price_small``, ``full_groom_price_large``, ``cat_groom_price``, ``nail_trim_price``, ``deshedding_price``, ``average_ticket``, ``currency``, ``walk_ins_welcome``, ``online_booking``, ``mobile_grooming``, ``pickup_dropoff``, ``retail_shelf``, ``webcam_in_room``, ``separate_cat_area``, ``waterless_grooming``, ``medicated_bath``, ``teeth_brushing``, ``flea_treatment``, ``hypoallergenic_products``, ``tools_sterilized_daily``, ``air_filtration``, ``wheelchair_accessible``, ``parking_spaces``, ``loyalty_program``, ``membership_available``, ``opening_hours``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pet Grooming Salon |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.SALON_NAMES)} {city}"
        tables = random.randint(2, 15)
        return {
            "salon_id": f"pgsl_{secrets.token_hex(4)}",
            "salon_code": f"PG-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"hello_{secrets.token_hex(3)}@petgrooming.example.sa",
            "website": f"https://www.petgrooming_{secrets.token_hex(2)}.example.sa",
            "instagram_handle": f"@pawgroom_{city.lower()}_{random.randint(10, 99)}",
            "opened_year": random.randint(2012, 2024),
            "area_sqm": round(random.uniform(50, 450), 1),
            "grooming_tables": tables,
            "bathing_tubs": random.randint(1, max(2, tables // 2 + 1)),
            "drying_boxes": random.randint(0, 4),
            "cages_count": random.randint(4, 40),
            "groomers_count": random.randint(2, 18),
            "services": random.sample(self.GROOMING_SERVICES, k=random.randint(10, 17)),
            "packages": random.sample(self.PACKAGES, k=random.randint(4, 8)),
            "accepts_dogs": True,
            "accepts_cats": random.choice([True, True, False]),
            "max_pet_weight_kg": random.choice([15, 25, 40, 60, 80]),
            "bath_price_small": round(random.uniform(45, 90), 2),
            "bath_price_large": round(random.uniform(110, 220), 2),
            "full_groom_price_small": round(random.uniform(120, 200), 2),
            "full_groom_price_large": round(random.uniform(250, 450), 2),
            "cat_groom_price": round(random.uniform(150, 320), 2),
            "nail_trim_price": round(random.uniform(20, 45), 2),
            "deshedding_price": round(random.uniform(80, 200), 2),
            "average_ticket": round(random.uniform(120, 380), 2),
            "currency": "SAR",
            "walk_ins_welcome": random.choice([True, True, False]),
            "online_booking": random.choice([True, True, False]),
            "mobile_grooming": random.choice([False, False, True]),
            "pickup_dropoff": random.choice([True, True, False]),
            "retail_shelf": random.choice([True, True, False]),
            "webcam_in_room": random.choice([False, True]),
            "separate_cat_area": random.choice([True, False]),
            "waterless_grooming": random.choice([False, True]),
            "medicated_bath": random.choice([True, True, False]),
            "teeth_brushing": random.choice([True, True, False]),
            "flea_treatment": random.choice([True, True, False]),
            "hypoallergenic_products": random.choice([True, False]),
            "tools_sterilized_daily": True,
            "air_filtration": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([False, False, True]),
            "parking_spaces": random.randint(0, 70),
            "loyalty_program": random.choice([True, True, False]),
            "membership_available": random.choice([True, True, False]),
            "opening_hours": random.choice(["08:00-21:00", "09:00-22:00", "09:00-23:00", "08:00-20:00", "10:00-22:00"]),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "reviews_count": random.randint(10, 2500),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Gentle with nervous pets", "Fear-free certified staff", "Great with cats", "Mobile service available", "Free nail trim with bath", "Senior pet specialist"]),
        }

    @keyword("Generate Pet Groomer")
    def generate_pet_groomer(self, salon=None, name=None, specialty=None, status=None):
        """Generates a pet groomer with specialties, certifications, table, schedule, ratings and status.

        Arguments:
        - ``salon`` (default ``None``): Optional salon value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``groomer_id``, ``groomer_code``, ``name``, ``gender``, ``salon_id``, ``salon_name``, ``city``, ``phone``, ``email``, ``specialty``, ``specialties``, ``experience_years``, ``certifications``, ``accepts_cats``, ``accepts_large_breeds``, ``fear_free``, ``owns_tools``, ``table_number``, ``employment_type``, ``commission_percent``, ``hourly_rate``, ``pets_per_day``, ``pets_per_month``, ``pets_total``, ``average_groom_minutes``, ``repeat_client_percent``, ``rating``, ``reviews_count``, ``groomer_notes_style``, ``work_days``, ``shift``, ``languages``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pet Groomer |
        """
        salon = salon or self.generate_pet_grooming_salon()
        name = name or self._person()
        specialty = specialty or random.choice(["Dog Styling", "Cat Grooming", "Deshedding", "Breed Cuts", "Puppy Grooms", "Senior Pets", "Hand Stripping", "Medicated Baths"])
        return {
            "groomer_id": f"pgrm_{secrets.token_hex(4)}",
            "groomer_code": f"GR-{random.randint(100, 999)}",
            "name": name,
            "gender": random.choice(["female", "female", "male", "male"]),
            "salon_id": salon.get("salon_id"),
            "salon_name": salon.get("name"),
            "city": salon.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"groomer_{secrets.token_hex(3)}@petgrooming.example.sa",
            "specialty": specialty,
            "specialties": list(dict.fromkeys([specialty] + random.sample(["Dog Styling", "Cat Grooming", "Deshedding", "Breed Cuts", "Puppy Grooms", "Senior Pets", "Hand Stripping", "Medicated Baths", "Fear-Free Handling"], k=random.randint(2, 4)))),
            "experience_years": random.randint(1, 22),
            "certifications": random.sample(["Certified Pet Groomer", "Fear-Free Grooming", "Canine First Aid & CPR", "Feline Grooming Certificate", "Breed Styling", "Pet Behavior Course"], k=random.randint(2, 5)),
            "accepts_cats": random.choice([True, True, False]),
            "accepts_large_breeds": random.choice([True, True, False]),
            "fear_free": random.choice([True, True, False]),
            "owns_tools": random.choice([True, True, False]),
            "table_number": random.randint(1, int(salon.get("grooming_tables", 6) or 6)),
            "employment_type": random.choice(["Full-time", "Part-time", "Commission", "Contractor"]),
            "commission_percent": random.choice([30, 35, 40, 45, 50]),
            "hourly_rate": round(random.uniform(60, 180), 2),
            "pets_per_day": random.randint(3, 12),
            "pets_per_month": random.randint(30, 300),
            "pets_total": random.randint(50, 5000),
            "average_groom_minutes": random.randint(45, 150),
            "repeat_client_percent": round(random.uniform(50, 95), 1),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 700),
            "groomer_notes_style": random.choice(["Patient and gentle", "Fast and efficient", "Excellent with matted coats", "Great with puppies", "Calm with cats"]),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(4, 6)),
            "shift": random.choice(["Morning", "Afternoon", "Full Day", "Split"]),
            "languages": random.sample(["Arabic", "English", "Tagalog", "Hindi", "Urdu"], k=random.randint(1, 2)),
            "status": status or random.choice(["active", "active", "active", "active", "busy", "on_leave", "inactive"]),
            "notes": random.choice(["", "Breed cut specialist", "Fear-free certified", "Loves cats", "Senior dogs welcome", "Popular with poodles"]),
        }

    @keyword("Generate Grooming Pet")
    def generate_grooming_pet(self, owner_name=None, pet_type=None, breed=None, status=None):
        """Generates a pet profile for grooming with breed, coat, temperament, medical notes and status.

        Arguments:
        - ``owner_name`` (default ``None``): Optional owner name override.
        - ``pet_type`` (default ``None``): Optional pet type override; a realistic value is chosen when omitted.
        - ``breed`` (default ``None``): Optional breed value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``pet_id``, ``pet_code``, ``name``, ``pet_type``, ``breed``, ``gender``, ``neutered``, ``age_years``, ``date_of_birth``, ``weight_kg``, ``color``, ``coat_type``, ``coat_condition``, ``temperament``, ``friendly_with_strangers``, ``bites``, ``anxious_during_grooming``, ``needs_muzzle``, ``microchipped``, ``microchip_number``, ``vaccinated``, ``vaccination_expiry``, ``last_groom_date``, ``grooming_frequency_weeks``, ``skin_conditions``, ``ear_condition``, ``dental_condition``, ``flea_or_tick``, ``matted_coat``, ``senior_pet``, ``puppy``, ``previous_grooming_notes``, ``owner_name``, ``owner_phone``, ``owner_email``, ``vet_name``, ``vet_phone``, ``emergency_contact``, ``emergency_phone``, ``vaccination_certificate_uploaded``, ``photo_url``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Grooming Pet |
        """
        owner_name = owner_name or self._person()
        pet_type = pet_type or random.choice(self.PET_TYPES)
        if pet_type not in self.PET_TYPES:
            pet_type = "Dog"
        if breed is None:
            breed = random.choice(self.DOG_BREEDS) if pet_type == "Dog" else (random.choice(self.CAT_BREEDS) if pet_type == "Cat" else random.choice(["Lionhead Rabbit", "Guinea Pig", "Cockatiel", "Syrian Hamster", "Budgie"]))
        weight = round(random.uniform(1.2, 45.0), 1) if pet_type == "Dog" else round(random.uniform(0.4, 8.5), 1)
        age = random.choice([0.4, 0.8, 1, 2, 3, 4, 5, 6, 8, 10, 12, 14, 16])
        return {
            "pet_id": f"pgpt_{secrets.token_hex(4)}",
            "pet_code": f"PET-{random.randint(100000, 999999)}",
            "name": self._pet_name(),
            "pet_type": pet_type,
            "breed": breed,
            "gender": random.choice(["male", "male", "female"]),
            "neutered": random.choice([True, True, False]),
            "age_years": age,
            "date_of_birth": (date.today() - timedelta(days=int(age * 365))).isoformat(),
            "weight_kg": weight,
            "color": random.choice(["White", "Black", "Brown", "Golden", "Grey", "Cream", "Tri-color", "Ginger", "Tuxedo", "Spotted"]),
            "coat_type": random.choice(self.COAT_TYPES),
            "coat_condition": random.choice(self.COAT_CONDITIONS),
            "temperament": random.choice(self.TEMPERAMENTS),
            "friendly_with_strangers": random.choice([True, True, False]),
            "bites": random.choice([False, False, False, True]),
            "anxious_during_grooming": random.choice([False, False, True]),
            "needs_muzzle": random.choice([False, False, False, True]),
            "microchipped": random.choice([True, True, False]),
            "microchip_number": f"985{random.randint(100000000000, 999999999999)}" if random.choice([True, False]) else None,
            "vaccinated": random.choice([True, True, True, False]),
            "vaccination_expiry": (date.today() + timedelta(days=random.randint(-30, 400))).isoformat(),
            "last_groom_date": (date.today() - timedelta(days=random.randint(7, 120))).isoformat(),
            "grooming_frequency_weeks": random.choice([3, 4, 6, 8]),
            "skin_conditions": random.sample(["None", "None", "Dry skin", "Allergies", "Hot spots", "Sensitive skin", "Eczema", "Lumps"], k=random.randint(1, 2)),
            "ear_condition": random.choice(["clean", "clean", "waxy", "dirty", "sensitive"]),
            "dental_condition": random.choice(["good", "good", "tartar", "missing teeth", "bad breath"]),
            "flea_or_tick": random.choice([False, False, False, True]),
            "matted_coat": random.choice([False, False, False, True]),
            "senior_pet": age >= 9,
            "puppy": age < 1,
            "previous_grooming_notes": random.choice(["", "Does well in bath", "Hates nail trim", "Needs two groomers", "Prefers short cut", "No drying box", "Loves treats", "Matted around ears last time"]),
            "owner_name": owner_name,
            "owner_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "owner_email": f"owner_{secrets.token_hex(3)}@example.sa",
            "vet_name": random.choice(["Dr. Al Noor Vet Clinic", "Pet Care Hospital", "Animal Friends Clinic", "City Vets"]),
            "vet_phone": f"+96611{random.randint(1000000, 9999999)}",
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "vaccination_certificate_uploaded": random.choice([True, True, False]),
            "photo_url": f"https://cdn.petgrooming.example.sa/pets/{secrets.token_hex(4)}.jpg",
            "status": status or random.choice(["active", "active", "active", "new", "inactive", "deceased"]),
            "notes": random.choice(["", "Very friendly", "Needs extra patience", "Coat gets matted easily", "Puppy first groom", "Senior dog - gentle handling"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 700))),
        }

    @keyword("Generate Pet Grooming Package")
    def generate_pet_grooming_package(self, salon=None, package_name=None, pet_type=None, status=None):
        """Generates a grooming package with services, pricing by size, duration, inclusions and status.

        Arguments:
        - ``salon`` (default ``None``): Optional salon value; the default or a generated value is used when omitted.
        - ``package_name`` (default ``None``): Optional package name override; a realistic value is chosen when omitted.
        - ``pet_type`` (default ``None``): Optional pet type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``package_id``, ``package_code``, ``name``, ``salon_id``, ``salon_name``, ``city``, ``pet_type``, ``description``, ``services``, ``services_count``, ``base_price``, ``small_price``, ``medium_price``, ``large_price``, ``extra_large_price``, ``cat_surcharge_percent``, ``matted_coat_surcharge``, ``aggressive_pet_surcharge``, ``nail_trim_included``, ``ear_cleaning_included``, ``teeth_brushing_included``, ``fragrance_free``, ``hypoallergenic_products``, ``duration_minutes_small``, ``duration_minutes_large``, ``currency``, ``active``, ``popular``, ``prepaid_eligible``, ``valid_days``, ``blackout_dates``, ``terms``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pet Grooming Package |
        """
        salon = salon or self.generate_pet_grooming_salon()
        package_name = package_name or random.choice(self.PACKAGES)
        if package_name not in self.PACKAGES:
            package_name = "Full Spa"
        pet_type = pet_type or random.choice(["Dog", "Dog", "Dog", "Cat"])
        base = {"Bath Basic": random.uniform(45, 90), "Bath & Cut": random.uniform(120, 260), "Full Spa": random.uniform(180, 400), "Deshed Deluxe": random.uniform(150, 320), "Puppy Package": random.uniform(80, 150), "Cat Spa": random.uniform(150, 320), "VIP Groom": random.uniform(300, 650), "Medicated Package": random.uniform(130, 280), "Senior Care Package": random.uniform(160, 350)}.get(package_name, 150)
        price = round(base * random.uniform(0.95, 1.15), 2)
        services = {
            "Bath Basic": ["Bath & Blow Dry", "Nail Trim", "Ear Cleaning"],
            "Bath & Cut": ["Bath & Blow Dry", "Haircut", "Nail Trim", "Ear Cleaning"],
            "Full Spa": ["Bath & Blow Dry", "Haircut", "Nail Trim", "Ear Cleaning", "Teeth Brushing", "Coat Conditioning"],
            "Deshed Deluxe": ["Deshedding Treatment", "Bath & Blow Dry", "Nail Trim", "Coat Conditioning"],
            "Puppy Package": ["Puppy First Groom", "Bath & Blow Dry", "Nail Trim", "Face Trim"],
            "Cat Spa": ["Cat Grooming", "Bath & Blow Dry", "Nail Trim", "Ear Cleaning"],
            "VIP Groom": ["Full Grooming", "Breed Trim", "Nail Trim", "Ear Cleaning", "Teeth Brushing", "Face Trim", "Coat Conditioning", "Paw Trim"],
            "Medicated Package": ["Medicated Bath", "Bath & Blow Dry", "Nail Trim", "Ear Cleaning"],
            "Senior Care Package": ["Bath & Blow Dry", "Face Trim", "Paw Trim", "Nail Trim", "Ear Cleaning"],
        }.get(package_name, ["Bath & Blow Dry", "Nail Trim"])
        return {
            "package_id": f"pgpk_{secrets.token_hex(4)}",
            "package_code": f"PKG-{random.randint(100, 999)}",
            "name": package_name,
            "salon_id": salon.get("salon_id"),
            "salon_name": salon.get("name"),
            "city": salon.get("city"),
            "pet_type": pet_type,
            "description": f"{package_name} grooming package for {pet_type.lower()}s.",
            "services": services,
            "services_count": len(services),
            "base_price": price,
            "small_price": round(price * random.uniform(0.75, 0.9), 2),
            "medium_price": round(price, 2),
            "large_price": round(price * random.uniform(1.3, 1.7), 2),
            "extra_large_price": round(price * random.uniform(1.8, 2.3), 2),
            "cat_surcharge_percent": random.choice([0, 10, 20]),
            "matted_coat_surcharge": round(random.uniform(30, 150), 2),
            "aggressive_pet_surcharge": round(random.uniform(20, 100), 2),
            "nail_trim_included": "Nail Trim" in services,
            "ear_cleaning_included": "Ear Cleaning" in services,
            "teeth_brushing_included": "Teeth Brushing" in services,
            "fragrance_free": random.choice([False, False, True]),
            "hypoallergenic_products": random.choice([True, False]),
            "duration_minutes_small": random.choice([45, 60, 75, 90]),
            "duration_minutes_large": random.choice([90, 120, 150, 180]),
            "currency": "SAR",
            "active": random.choice([True, True, True, False]),
            "popular": random.choice([False, False, True]),
            "prepaid_eligible": random.choice([True, True, False]),
            "valid_days": random.choice([30, 60, 90, 180]),
            "blackout_dates": random.sample(["Eid Al Fitr", "Eid Al Adha", "National Day", "Founding Day"], k=random.randint(0, 2)),
            "terms": "Valid for one pet per visit. Advance booking recommended. Surcharge may apply for matted coats.",
            "status": status or random.choice(["active", "active", "active", "active", "seasonal", "hidden", "retired"]),
            "notes": random.choice(["", "Most popular package", "Great for double coats", "Gentle formula", "Best value for large dogs", "Ideal for senior pets"]),
        }

    @keyword("Generate Pet Grooming Appointment")
    def generate_pet_grooming_appointment(self, salon=None, pet=None, groomer=None, package_name=None, days_from_now=None, status=None):
        """Generates a pet grooming appointment with schedule, services, groomer, pricing, payment and status.

        Arguments:
        - ``salon`` (default ``None``): Optional salon value; the default or a generated value is used when omitted.
        - ``pet`` (default ``None``): Optional pet value; the default or a generated value is used when omitted.
        - ``groomer`` (default ``None``): Optional groomer value; the default or a generated value is used when omitted.
        - ``package_name`` (default ``None``): Optional package name override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``booking_reference``, ``salon_id``, ``salon_name``, ``city``, ``pet_id``, ``pet_name``, ``pet_type``, ``pet_breed``, ``pet_weight_kg``, ``owner_name``, ``owner_phone``, ``groomer_id``, ``groomer_name``, ``table_number``, ``package_name``, ``services``, ``service_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``grooming_style``, ``coat_condition_on_arrival``, ``requested_style_notes``, ``groomer_notes``, ``check_in_weight_kg``, ``temperature_c``, ``skin_check``, ``matted_coat``, ``matt_surcharge``, ``deworming_check``, ``vaccination_check``, ``package_price``, ``extras``, ``extras_total``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``deposit_paid``, ``booking_channel``, ``escalation``, ``checked_in``, ``ready_for_pickup``, ``tip_amount``, ``customer_rating``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Pet Grooming Appointment |
        """
        salon = salon or self.generate_pet_grooming_salon()
        pet = pet or self.generate_grooming_pet()
        groomer = groomer or self.generate_pet_groomer(salon)
        package = self.generate_pet_grooming_package(salon, package_name=package_name, pet_type=pet.get("pet_type"))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-7, -1, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.randint(8, 19)
        weight = float(pet.get("weight_kg", 10) or 10)
        size_factor = 0.8 if weight <= 8 else 1.0 if weight <= 18 else 1.35 if weight <= 35 else 1.75
        price = round(float(package.get("base_price", 150)) * size_factor, 2)
        extras = []
        for desc, cost in random.sample([("Nail trim", 35), ("Teeth brushing", 45), ("Ear cleaning", 30), ("Flea treatment", 80), ("Anal gland expression", 60), ("Medicated shampoo", 70), ("Paw balm", 25), ("Specialty cut", 90)], k=random.randint(0, 3)):
            extras.append({"service": desc, "price": float(cost)})
        extra_total = round(sum(e["price"] for e in extras), 2)
        subtotal = round(price + extra_total, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        duration = int(package.get("duration_minutes_small" if size_factor <= 1.0 else "duration_minutes_large", 90))
        start_dt = datetime(day.year, day.month, day.day, hour, random.choice([0, 15, 30, 45]), tzinfo=timezone.utc)
        return {
            "appointment_id": f"pgap_{secrets.token_hex(5)}",
            "booking_reference": f"PGA-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "salon_id": salon.get("salon_id"),
            "salon_name": salon.get("name"),
            "city": salon.get("city"),
            "pet_id": pet.get("pet_id"),
            "pet_name": pet.get("name"),
            "pet_type": pet.get("pet_type"),
            "pet_breed": pet.get("breed"),
            "pet_weight_kg": weight,
            "owner_name": pet.get("owner_name"),
            "owner_phone": pet.get("owner_phone"),
            "groomer_id": groomer.get("groomer_id"),
            "groomer_name": groomer.get("name"),
            "table_number": groomer.get("table_number"),
            "package_name": package.get("name"),
            "services": package.get("services", []),
            "service_date": day.isoformat(),
            "start_time": f"{hour:02d}:{start_dt.minute:02d}",
            "start_at": self._iso(start_dt),
            "end_at": self._iso(start_dt + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "grooming_style": random.choice(["Breed Standard", "Puppy Cut", "Teddy Bear Cut", "Summer Short", "Lion Cut", "Sanitary Cut", "Hand Stripped", "Summer Trim", "Show Trim"]),
            "coat_condition_on_arrival": pet.get("coat_condition", random.choice(self.COAT_CONDITIONS)),
            "requested_style_notes": random.choice(["", "Keep tail fluffy", "Short around eyes", "No perfume", "Breed standard cut", "Max 1 cm body length", "Round face", "Leave eyelashes"]),
            "groomer_notes": random.choice(["", "Pet was calm", "Needs break during drying", "Nervous for nail trim", "Some matting near ears", "Owner wants call if matted", "Use hypoallergenic shampoo"]),
            "check_in_weight_kg": round(weight * random.uniform(0.97, 1.03), 1),
            "temperature_c": round(random.uniform(37.5, 39.0), 1),
            "skin_check": random.choice(["normal", "normal", "normal", "dry", "irritated", "lumps noted"]),
            "matted_coat": pet.get("matted_coat", False) or random.choice([False, False, False, True]),
            "matt_surcharge": round(random.uniform(0, 100), 2) if random.choice([False, True]) else 0.0,
            "deworming_check": random.choice([True, True, False]),
            "vaccination_check": bool(pet.get("vaccinated", True)) and random.choice([True, True, False]),
            "package_price": price,
            "extras": extras,
            "extras_total": extra_total,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "PAW10", "BATH15", "MULTIPET10"]),
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "deposit_paid"]),
            "deposit_paid": round(total * random.choice([0.0, 0.25, 0.5]), 2),
            "booking_channel": random.choice(["Phone", "Website", "WhatsApp", "Walk-in", "App", "Instagram"]),
            "escalation": random.choice([None, None, None, "Urgent", "VIP", "Special handling", "Nervous pet"]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "ready_for_pickup": random.choice([True, False]) if day <= date.today() else False,
            "tip_amount": round(random.uniform(0, 50), 2) if random.choice([False, False, True]) else 0.0,
            "customer_rating": random.randint(3, 5) if random.choice([True, False]) else None,
            "status": status or random.choice(self.APPOINTMENT_STATUSES),
            "notes": random.choice(["", "First groom", "Owner will bring vaccination card", "Prefers same groomer", "Bath only if coat too matted", "Pick-up at 5 PM"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Pet Grooming Record")
    def generate_pet_grooming_record(self, appointment=None, groomer=None, pet=None, status=None):
        """Generates a completed grooming record with coat condition, services, products, behavior, photos and status.

        Arguments:
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``groomer`` (default ``None``): Optional groomer value; the default or a generated value is used when omitted.
        - ``pet`` (default ``None``): Optional pet value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``record_id``, ``record_number``, ``appointment_id``, ``booking_reference``, ``salon_name``, ``city``, ``pet_id``, ``pet_name``, ``pet_breed``, ``pet_type``, ``owner_name``, ``groomer_id``, ``groomer_name``, ``service_date``, ``start_time``, ``duration_minutes``, ``package_name``, ``services_performed``, ``grooming_style``, ``coat_condition_before``, ``coat_condition_after``, ``matted_coat_found``, ``matted_areas``, ``shampoo_used``, ``conditioner_used``, ``fragrance_used``, ``blow_dried``, ``drying_box_minutes``, ``haircut_length_mm``, ``nails_trimmed``, ``ears_cleaned``, ``teeth_brushed``, ``paws_trimmed``, ``flea_treatment_applied``, ``anal_glands_expressed``, ``behavior_notes``, ``skin_issue_noted``, ``weight_at_visit_kg``, ``products_used``, ``retail_products_sold``, ``before_photo_url``, ``after_photo_url``, ``photos_shared_with_permission``, ``satisfaction_rating``, ``rebooked``, ``next_recommended_weeks``, ``next_grooming_notes``, ``tip_amount``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pet Grooming Record |
        """
        appointment = appointment or self.generate_pet_grooming_appointment()
        pet = pet or {"pet_id": appointment.get("pet_id"), "name": appointment.get("pet_name"), "breed": appointment.get("pet_breed"), "pet_type": appointment.get("pet_type")}
        groomer = groomer or {"groomer_id": appointment.get("groomer_id"), "name": appointment.get("groomer_name")}
        return {
            "record_id": f"pgrc_{secrets.token_hex(5)}",
            "record_number": f"PGR-{random.randint(100000, 999999)}",
            "appointment_id": appointment.get("appointment_id"),
            "booking_reference": appointment.get("booking_reference"),
            "salon_name": appointment.get("salon_name"),
            "city": appointment.get("city"),
            "pet_id": pet.get("pet_id"),
            "pet_name": pet.get("name"),
            "pet_breed": pet.get("breed"),
            "pet_type": pet.get("pet_type"),
            "owner_name": appointment.get("owner_name"),
            "groomer_id": groomer.get("groomer_id"),
            "groomer_name": groomer.get("name"),
            "service_date": appointment.get("service_date"),
            "start_time": appointment.get("start_time"),
            "duration_minutes": appointment.get("duration_minutes"),
            "package_name": appointment.get("package_name"),
            "services_performed": appointment.get("services", []),
            "grooming_style": appointment.get("grooming_style"),
            "coat_condition_before": appointment.get("coat_condition_on_arrival", random.choice(self.COAT_CONDITIONS)),
            "coat_condition_after": random.choice(["soft and clean", "silky", "fluffy", "smooth", "healthy shine", "short and neat"]),
            "matted_coat_found": bool(appointment.get("matted_coat", False)) or random.choice([False, False, False, True]),
            "matted_areas": random.sample(["Ears", "Tail", "Belly", "Paws", "Neck", "Back", "Legs"], k=random.randint(0, 3)),
            "shampoo_used": random.choice(["Oatmeal Shampoo", "Hypoallergenic Shampoo", "Whitening Shampoo", "De-shedding Shampoo", "Medicated Shampoo", "Puppy Shampoo", "Cat Shampoo"]),
            "conditioner_used": random.choice([True, True, False]),
            "fragrance_used": random.choice([False, True]),
            "blow_dried": random.choice([True, True, False]),
            "drying_box_minutes": random.choice([0, 0, 10, 15, 20]) if random.choice([False, True]) else 0,
            "haircut_length_mm": random.choice([3, 5, 6, 9, 12, 19, 25, 38, 50]),
            "nails_trimmed": random.choice([True, True, True, False]),
            "ears_cleaned": random.choice([True, True, False]),
            "teeth_brushed": random.choice([True, False]),
            "paws_trimmed": random.choice([True, True, False]),
            "flea_treatment_applied": random.choice([False, False, True]),
            "anal_glands_expressed": random.choice([False, False, True]),
            "behavior_notes": random.choice(["", "Very cooperative", "Nervous but did well", "Needed muzzle for nails", "Took several breaks", "Cried in drying box", "Loved the water"]),
            "skin_issue_noted": random.choice([None, None, None, "Dry patches", "Small lump", "Redness on belly", "Ear wax buildup", "Hot spot"]),
            "weight_at_visit_kg": appointment.get("check_in_weight_kg", round(random.uniform(2, 40), 1)),
            "products_used": random.sample(["Shampoo", "Conditioner", "Detangling spray", "Paw balm", "Ear cleaner", "Cologne", "Dental gel"], k=random.randint(2, 4)),
            "retail_products_sold": random.sample(self.PRODUCTS, k=random.randint(0, 2)),
            "before_photo_url": f"https://cdn.petgrooming.example.sa/grooms/{secrets.token_hex(3)}-before.jpg",
            "after_photo_url": f"https://cdn.petgrooming.example.sa/grooms/{secrets.token_hex(3)}-after.jpg",
            "photos_shared_with_permission": random.choice([True, True, False]),
            "satisfaction_rating": random.choice([None, None, 4, 5, 5, 3]),
            "rebooked": random.choice([True, True, False]),
            "next_recommended_weeks": random.choice([3, 4, 6, 8]),
            "next_grooming_notes": random.choice(["", "Schedule in 4 weeks", "Needs deshedding next visit", "Try oatmeal shampoo again", "Book earlier for holiday", "Keep same style"]),
            "tip_amount": float(appointment.get("tip_amount", 0) or 0),
            "currency": "SAR",
            "status": status or random.choice(["completed", "completed", "completed", "completed", "reviewed", "archived"]),
            "notes": random.choice(["", "Pet smelled great", "Owner very happy", "Great improvement on coat", "Nail trim was difficult", "Photo taken for social media"]),
        }

    @keyword("Generate Pet Grooming Membership")
    def generate_pet_grooming_membership(self, salon=None, pet=None, tier=None, status=None):
        """Generates a pet grooming membership with tier, price, benefits, usage, dates, payments and status.

        Arguments:
        - ``salon`` (default ``None``): Optional salon value; the default or a generated value is used when omitted.
        - ``pet`` (default ``None``): Optional pet value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``salon_id``, ``salon_name``, ``city``, ``pet_id``, ``pet_name``, ``pet_breed``, ``owner_name``, ``owner_phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``full_grooms_included``, ``full_grooms_used``, ``bath_discount_percent``, ``free_nail_trim``, ``free_ear_cleaning``, ``free_deshedding_addon``, ``free_pickup_dropoff``, ``priority_booking``, ``multi_pet_discount``, ``second_pet_discount_percent``, ``food_discount_percent``, ``birthday_gift``, ``guest_pass``, ``payment_method``, ``payment_status``, ``loyalty_points``, ``total_saved``, ``status``, ``notes``, ``created_at``, ``Basic``, ``Silver``, ``Gold``, ``VIP``, ``Multi-Pet``, ``Puppy Club``.

        Example:
        | ${result}= | Generate Pet Grooming Membership |
        """
        salon = salon or self.generate_pet_grooming_salon()
        pet = pet or self.generate_grooming_pet()
        tier = tier or random.choice(self.MEMBERSHIP_TIERS)
        if tier not in self.MEMBERSHIP_TIERS:
            tier = "Basic"
        price_map = {"Basic": 199, "Silver": 349, "Gold": 599, "VIP": 999, "Multi-Pet": 699, "Puppy Club": 249}
        price = round(float(price_map.get(tier, 349)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([30, 90, 180, 365]))
        grooms = {"Basic": 1, "Silver": 1, "Gold": 2, "VIP": 4, "Multi-Pet": 2, "Puppy Club": 1}.get(tier, 1)
        return {
            "membership_id": f"pgms_{secrets.token_hex(5)}",
            "membership_number": f"PGM-{random.randint(100000, 999999)}",
            "salon_id": salon.get("salon_id"),
            "salon_name": salon.get("name"),
            "city": salon.get("city"),
            "pet_id": pet.get("pet_id"),
            "pet_name": pet.get("name"),
            "pet_breed": pet.get("breed"),
            "owner_name": pet.get("owner_name"),
            "owner_phone": pet.get("owner_phone"),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Monthly", "Monthly", "Quarterly", "Annual"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "full_grooms_included": grooms,
            "full_grooms_used": random.randint(0, grooms),
            "bath_discount_percent": {"Basic": 10, "Silver": 15, "Gold": 20, "VIP": 25, "Multi-Pet": 20, "Puppy Club": 15}.get(tier, 10),
            "free_nail_trim": random.choice([True, True, False]),
            "free_ear_cleaning": tier in ("Gold", "VIP") or random.choice([False, True]),
            "free_deshedding_addon": tier == "VIP" or random.choice([False, False, True]),
            "free_pickup_dropoff": tier in ("Gold", "VIP", "Multi-Pet"),
            "priority_booking": tier in ("Gold", "VIP", "Multi-Pet"),
            "multi_pet_discount": tier == "Multi-Pet" or random.choice([False, False, True]),
            "second_pet_discount_percent": random.choice([0, 10, 15, 20]),
            "food_discount_percent": random.choice([0, 5, 10]),
            "birthday_gift": random.choice([True, True, False]),
            "guest_pass": random.randint(0, 2),
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "loyalty_points": random.randint(0, 2500),
            "total_saved": round(random.uniform(0, 900), 2),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Loves full groom", "Multi-pet household", "Puppy club member", "VIP grooming", "Prefers same groomer"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }

    @keyword("Generate Pet Grooming Product Sale")
    def generate_pet_grooming_product_sale(self, salon=None, pet=None, items_count=None, status=None):
        """Generates a pet grooming retail product sale with items, totals, payment and status.

        Arguments:
        - ``salon`` (default ``None``): Optional salon value; the default or a generated value is used when omitted.
        - ``pet`` (default ``None``): Optional pet value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``sale_id``, ``sale_number``, ``salon_id``, ``salon_name``, ``city``, ``pet_id``, ``pet_name``, ``owner_name``, ``owner_phone``, ``items``, ``items_count``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``sold_by_groomer``, ``sold_with_groom``, ``loyalty_points_earned``, ``recommended_product``, ``promotion``, ``returned``, ``return_reason``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Pet Grooming Product Sale |
        """
        salon = salon or self.generate_pet_grooming_salon()
        pet = pet or self.generate_grooming_pet()
        count = int(items_count) if items_count is not None else random.randint(1, 4)
        items = []
        for _ in range(count):
            product = random.choice(self.PRODUCTS)
            qty = random.randint(1, 3)
            price = round(random.uniform(20, 140), 2)
            items.append({"product": product, "quantity": qty, "unit_price": price, "line_total": round(qty * price, 2)})
        subtotal = round(sum(i["line_total"] for i in items), 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        return {
            "sale_id": f"pgps_{secrets.token_hex(5)}",
            "sale_number": f"PGP-{date.today().strftime('%y%m%d')}-{random.randint(100, 999)}",
            "salon_id": salon.get("salon_id"),
            "salon_name": salon.get("name"),
            "city": salon.get("city"),
            "pet_id": pet.get("pet_id"),
            "pet_name": pet.get("name"),
            "owner_name": pet.get("owner_name"),
            "owner_phone": pet.get("owner_phone"),
            "items": items,
            "items_count": sum(i["quantity"] for i in items),
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "sold_by_groomer": self._person(),
            "sold_with_groom": random.choice([True, True, False]),
            "loyalty_points_earned": int(total / 5),
            "recommended_product": random.choice(self.PRODUCTS),
            "promotion": random.choice([None, None, None, "BUY2GET1", "PAWCARE10", "VIP15"]),
            "returned": random.choice([False, False, False, True]),
            "return_reason": random.choice([None, None, None, "Unopened return", "Wrong size", "Pet did not like"]),
            "status": status or random.choice(["completed", "completed", "completed", "completed", "refunded", "cancelled", "pending"]),
            "notes": random.choice(["", "Owner bought shampoo", "Groomer recommended brush", "Gift for another pet", "Restock soon"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 72))),
        }
