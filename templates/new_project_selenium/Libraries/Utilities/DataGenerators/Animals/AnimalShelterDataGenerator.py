import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class AnimalShelterDataGenerator:
    """
    Robot Framework library for animal-shelter test data: shelters, animals,
    adoption applications, foster homes, veterinary exams, adoptions, donations
    and volunteer shifts.

    Examples:
    | ${shelter}= | Generate Animal Shelter | city=Riyadh |
    | ${animal}= | Generate Shelter Animal | shelter=${shelter} | species=Dog |
    | ${application}= | Generate Adoption Application | animal=${animal} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    ANIMAL_TYPES = ["Dog", "Cat", "Rabbit", "Bird", "Hamster", "Guinea Pig", "Turtle", "Ferret", "Parrot", "Kitten", "Puppy"]
    DOG_BREEDS = ["Mixed Breed", "Local Breed", "Golden Retriever", "Labrador", "German Shepherd", "Husky", "Poodle", "Beagle", "Chihuahua", "Bulldog", "Saluki"]
    CAT_BREEDS = ["Domestic Shorthair", "Domestic Longhair", "Persian", "Siamese", "Maine Coon", "British Shorthair", "Scottish Fold", "Bengal", "Mixed Breed"]
    OTHER_BREEDS = ["Mixed Breed", "Local Breed", "Holland Lop", "Lionhead", "Budgie", "Cockatiel", "Syrian Hamster", "Dwarf Rabbit"]
    GENDERS = ["Male", "Female"]
    ANIMAL_STATUSES = ["intake", "available", "available", "reserved", "adopted", "fostered", "medical_hold", "quarantine", "behavior_review", "transferred", "euthanized"]
    APPLICATION_STATUSES = ["submitted", "submitted", "screening", "interview", "home_check", "approved", "approved", "adopted", "rejected", "withdrawn"]
    HEALTH_STATUSES = ["healthy", "healthy", "healthy", "minor_issue", "under_treatment", "recovering", "special_needs"]
    TEMPERAMENTS = ["friendly", "friendly", "playful", "calm", "shy", "energetic", "protective", "independent", "good_with_kids", "good_with_dogs", "good_with_cats"]
    FOSTER_REASONS = ["Recovering from surgery", "Kittens/puppies needing round-the-clock care", "Behavioral rehabilitation", "Shelter overcrowding", "Hospice foster", "Trial adoption"]
    VOLUNTEER_ROLES = ["Dog Walker", "Cat Care", "Adoption Counselor", "Foster Coordinator", "Event Helper", "Transport Driver", "Photographer", "Cleaner", "Social Media"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    SHELTER_NAMES = ["Riyadh Animal Rescue", "Al Noor Shelter", "Paws & Hope", "Gulf Pet Rescue", "Safe Paws Shelter", "City Animal Care", "Desert Paws", "Second Chance Shelter"]
    ANIMAL_NAMES = ["Luna", "Max", "Bella", "Charlie", "Daisy", "Rocky", "Milo", "Sadie", "Tiger", "Simba", "Nala", "Oreo", "Cookie", "Snowy", "Brownie", "Leo", "Lulu", "Zeus", "Coco", "Buddy"]
    COLORS = ["Black", "White", "Brown", "Ginger", "Grey", "Tabby", "Calico", "Spotted", "Cream", "Golden"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(AnimalShelterDataGenerator.FIRST_NAMES)} {random.choice(AnimalShelterDataGenerator.LAST_NAMES)}"

    @keyword("Get Shelter Animal Types")
    def get_shelter_animal_types(self):
        """Returns supported shelter animal types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Shelter Animal Types |
        """
        return list(self.ANIMAL_TYPES)

    @keyword("Get Adoption Application Statuses")
    def get_adoption_application_statuses(self):
        """Returns supported adoption application statuses.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Adoption Application Statuses |
        """
        return list(self.APPLICATION_STATUSES)

    @keyword("Generate Animal Shelter")
    def generate_animal_shelter(self, name=None, city=None, capacity=None, status=None):
        """Generates an animal shelter with capacity, animals, services, facilities and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``shelter_id``, ``shelter_code``, ``name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``manager_name``, ``founded_year``, ``capacity_animals``, ``current_animals``, ``dogs_count``, ``cats_count``, ``other_animals_count``, ``kennel_units``, ``cattery_units``, ``quarantine_units``, ``isolation_room``, ``clinic_on_site``, ``surgery_room``, ``grooming_room``, ``play_yards``, ``visiting_hours``, ``adoption_fee_dog``, ``adoption_fee_cat``, ``adoption_fee_other``, ``currency``, ``services``, ``adoption_rate_percent``, ``donations_monthly_sar``, ``volunteers_count``, ``foster_families_count``, ``licensed``, ``license_number``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Animal Shelter |
        """
        city = city or random.choice(self.CITIES)
        capacity = int(capacity) if capacity is not None else random.choice([50, 80, 120, 200, 300])
        return {
            "shelter_id": f"ash_{secrets.token_hex(4)}",
            "shelter_code": f"SH-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name or f"{random.choice(self.SHELTER_NAMES)} {city}",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"info_{secrets.token_hex(3)}@shelter.example.sa",
            "manager_name": self._person(),
            "founded_year": random.randint(2005, 2023),
            "capacity_animals": capacity,
            "current_animals": random.randint(0, capacity),
            "dogs_count": random.randint(0, capacity // 2),
            "cats_count": random.randint(0, capacity // 2),
            "other_animals_count": random.randint(0, 40),
            "kennel_units": random.randint(10, capacity),
            "cattery_units": random.randint(5, capacity // 2),
            "quarantine_units": random.randint(2, 15),
            "isolation_room": random.choice([True, True, False]),
            "clinic_on_site": random.choice([True, True, False]),
            "surgery_room": random.choice([False, False, True]),
            "grooming_room": random.choice([True, False]),
            "play_yards": random.randint(0, 5),
            "visiting_hours": random.choice(["10:00-14:00, 16:00-20:00", "09:00-17:00", "12:00-21:00", "10:00-18:00"]),
            "adoption_fee_dog": round(random.uniform(100, 350), 2),
            "adoption_fee_cat": round(random.uniform(50, 250), 2),
            "adoption_fee_other": round(random.uniform(30, 150), 2),
            "currency": "SAR",
            "services": random.sample(["Adoption", "Foster Program", "Veterinary Clinic", "Vaccination", "Sterilization", "Microchipping", "Rescue", "Community Education", "Volunteer Program"], k=random.randint(3, 7)),
            "adoption_rate_percent": round(random.uniform(55, 95), 1),
            "donations_monthly_sar": round(random.uniform(10000, 300000), 2),
            "volunteers_count": random.randint(5, 180),
            "foster_families_count": random.randint(3, 120),
            "licensed": random.choice([True, True, False]),
            "license_number": f"ASL-{random.randint(10000, 99999)}",
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 900),
            "status": status or random.choice(["open", "open", "open", "at_capacity", "renovation", "limited_services", "closed"]),
            "notes": random.choice(["", "New vet clinic opened", "Foster program expanding", "High intake this month", "Weekend adoption events", "Looking for volunteers"]),
        }

    @keyword("Generate Shelter Animal")
    def generate_shelter_animal(self, shelter=None, species=None, breed=None, status=None):
        """Generates a shelter animal with breed, age, health, temperament, microchip and status.

        Arguments:
        - ``shelter`` (default ``None``): Optional shelter value; the default or a generated value is used when omitted.
        - ``species`` (default ``None``): Optional fish species override.
        - ``breed`` (default ``None``): Optional breed value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``animal_id``, ``animal_code``, ``name``, ``species``, ``breed``, ``gender``, ``color``, ``age_months``, ``age_years``, ``age_group``, ``weight_kg``, ``size``, ``shelter_id``, ``shelter_name``, ``city``, ``intake_date``, ``intake_type``, ``intake_reason``, ``microchipped``, ``microchip_number``, ``vaccinated``, ``vaccinations``, ``sterilized``, ``sterilization_date``, ``dewormed``, ``flea_treatment_date``, ``health_status``, ``medical_notes``, ``temperament``, ``energy_level``, ``good_with_kids``, ``good_with_dogs``, ``good_with_cats``, ``house_trained``, ``leash_trained``, ``special_needs``, ``behavior_notes``, ``photo_url``, ``weight_at_intake_kg``, ``adoption_fee``, ``currency``, ``days_in_shelter``, ``foster_id``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Shelter Animal |
        """
        shelter = shelter or self.generate_animal_shelter()
        species = species or random.choice(["Dog", "Cat", "Cat", "Rabbit", "Bird"])
        if species not in self.ANIMAL_TYPES:
            species = "Dog"
        if species == "Dog" or species == "Puppy":
            breed = breed or random.choice(self.DOG_BREEDS)
        elif species == "Cat" or species == "Kitten":
            breed = breed or random.choice(self.CAT_BREEDS)
        else:
            breed = breed or random.choice(self.OTHER_BREEDS)
        age_months = random.randint(2, 120)
        intake = date.today() - timedelta(days=random.randint(1, 180))
        return {
            "animal_id": f"asha_{secrets.token_hex(4)}",
            "animal_code": f"A-{random.randint(10000, 99999)}",
            "name": random.choice(self.ANIMAL_NAMES),
            "species": species,
            "breed": breed,
            "gender": random.choice(self.GENDERS),
            "color": random.choice(self.COLORS),
            "age_months": age_months,
            "age_years": round(age_months / 12.0, 1),
            "age_group": "baby" if age_months < 6 else "young" if age_months < 24 else "adult" if age_months < 96 else "senior",
            "weight_kg": round(random.uniform(0.3, 42), 1),
            "size": random.choice(["small", "medium", "medium", "large"]),
            "shelter_id": shelter.get("shelter_id"),
            "shelter_name": shelter.get("name"),
            "city": shelter.get("city"),
            "intake_date": intake.isoformat(),
            "intake_type": random.choice(["Stray", "Owner Surrender", "Rescue", "Transfer", "Born in Shelter", "Abandoned"]),
            "intake_reason": random.choice(["Found on street", "Family unable to care", "Allergic family member", "Moving abroad", "Too many kittens/puppies", "Transferred from another shelter"]),
            "microchipped": random.choice([True, True, False]),
            "microchip_number": f"9{random.randint(100000000000, 999999999999)}" if random.choice([True, False]) else None,
            "vaccinated": random.choice([True, True, True, False]),
            "vaccinations": random.sample(["Rabies", "DHPP", "FVRCP", "Bordetella", "Leukemia", "Parvovirus"], k=random.randint(1, 4)),
            "sterilized": random.choice([True, True, False]),
            "sterilization_date": (intake + timedelta(days=random.randint(1, 45))).isoformat() if random.choice([True, False]) else None,
            "dewormed": random.choice([True, True, False]),
            "flea_treatment_date": (date.today() - timedelta(days=random.randint(0, 60))).isoformat(),
            "health_status": random.choice(self.HEALTH_STATUSES),
            "medical_notes": random.choice(["", "Healthy and active", "Needs dental cleaning", "Recovering from kennel cough", "Mild skin allergy", "Special diet required", "Needs heartworm test"]),
            "temperament": random.sample(self.TEMPERAMENTS, k=random.randint(1, 3)),
            "energy_level": random.choice(["low", "moderate", "moderate", "high", "very_high"]),
            "good_with_kids": random.choice([True, True, False]),
            "good_with_dogs": random.choice([True, True, False]),
            "good_with_cats": random.choice([True, True, False]),
            "house_trained": random.choice([True, True, False]),
            "leash_trained": random.choice([True, True, False]),
            "special_needs": random.choice([False, False, False, True]),
            "behavior_notes": random.choice(["", "Loves belly rubs", "Shy at first", "Very playful", "Needs slow introductions", "Knows basic commands"]),
            "photo_url": f"https://cdn.shelter.example.sa/animals/{secrets.token_hex(3)}.jpg",
            "weight_at_intake_kg": round(random.uniform(0.3, 42), 1),
            "adoption_fee": round(random.uniform(50, 400), 2),
            "currency": "SAR",
            "days_in_shelter": (date.today() - intake).days,
            "foster_id": None,
            "status": status or random.choice(self.ANIMAL_STATUSES),
            "notes": random.choice(["", "Urgent adoption needed", "Great with children", "Quiet and calm", "Needs regular medication", "Rescue from street"]),
        }

    @keyword("Generate Adoption Application")
    def generate_adoption_application(self, animal=None, adopter_name=None, status=None):
        """Generates an adoption application with adopter details, home, experience, references and status.

        Arguments:
        - ``animal`` (default ``None``): Optional animal value; the default or a generated value is used when omitted.
        - ``adopter_name`` (default ``None``): Optional adopter name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``application_id``, ``application_number``, ``animal_id``, ``animal_code``, ``animal_name``, ``species``, ``breed``, ``shelter_id``, ``shelter_name``, ``adopter_name``, ``adopter_age``, ``adopter_gender``, ``adopter_phone``, ``adopter_email``, ``adopter_national_id``, ``city``, ``housing_type``, ``owns_home``, ``landlord_allows_pets``, ``has_yard``, ``yard_fenced``, ``household_adults``, ``household_children``, ``children_ages``, ``other_pets``, ``previous_pets``, ``previous_pet_experience``, ``hours_alone_per_day``, ``pet_experience_years``, ``vet_name``, ``vet_phone``, ``reference_1``, ``reference_2``, ``adoption_fee_acknowledged``, ``pet_allowed_by_lease``, ``willing_home_check``, ``willing_follow_up``, ``adoption_reason``, ``preferred_animal``, ``application_date``, ``home_visit_scheduled``, ``home_visit_date``, ``interview_notes``, ``screening_score``, ``decision``, ``decision_notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Adoption Application |
        """
        animal = animal or self.generate_shelter_animal()
        adopter_name = adopter_name or self._person()
        return {
            "application_id": f"asapp_{secrets.token_hex(5)}",
            "application_number": f"APP-{date.today().year}-{random.randint(10000, 99999)}",
            "animal_id": animal.get("animal_id"),
            "animal_code": animal.get("animal_code"),
            "animal_name": animal.get("name"),
            "species": animal.get("species"),
            "breed": animal.get("breed"),
            "shelter_id": animal.get("shelter_id"),
            "shelter_name": animal.get("shelter_name"),
            "adopter_name": adopter_name,
            "adopter_age": random.randint(19, 75),
            "adopter_gender": random.choice(["male", "female"]),
            "adopter_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "adopter_email": f"adopter_{secrets.token_hex(3)}@example.sa",
            "adopter_national_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "city": random.choice(self.CITIES),
            "housing_type": random.choice(["Villa", "Apartment", "Townhouse", "Farm", "Compound"]),
            "owns_home": random.choice([True, False]),
            "landlord_allows_pets": random.choice([True, True, False]) if not random.choice([True, False]) else None,
            "has_yard": random.choice([True, False]),
            "yard_fenced": random.choice([True, False]) if random.random() < 0.6 else None,
            "household_adults": random.randint(1, 5),
            "household_children": random.randint(0, 4),
            "children_ages": random.sample(["Under 5", "5-10", "11-15", "16+"], k=random.randint(0, 3)),
            "other_pets": random.sample(["Dog", "Cat", "Bird", "Rabbit", "None"], k=1),
            "previous_pets": random.choice([True, True, False]),
            "previous_pet_experience": random.choice(["First-time owner", "Owned pets before", "Experienced with large dogs", "Experienced with cats", "Fostered before"]),
            "hours_alone_per_day": random.choice([0, 2, 4, 6, 8, 10]),
            "pet_experience_years": random.randint(0, 30),
            "vet_name": self._person(),
            "vet_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "reference_1": self._person(),
            "reference_2": self._person(),
            "adoption_fee_acknowledged": random.choice([True, True, True, False]),
            "pet_allowed_by_lease": random.choice([True, True, False]),
            "willing_home_check": random.choice([True, True, True, False]),
            "willing_follow_up": random.choice([True, True, False]),
            "adoption_reason": random.choice(["Companionship", "Family pet for children", "Looking for a rescue pet", "Wanted a cat/dog for years", "Companion for existing pet", "Retired and home often"]),
            "preferred_animal": f"{animal.get('species')} - {animal.get('breed')}",
            "application_date": date.today().isoformat(),
            "home_visit_scheduled": random.choice([False, False, True]),
            "home_visit_date": (date.today() + timedelta(days=random.randint(1, 10))).isoformat() if random.random() < 0.5 else None,
            "interview_notes": random.choice(["", "Great match for family", "Needs fenced yard", "Concern about long work hours", "Very prepared", "Prefers calm pet"]),
            "screening_score": random.randint(45, 100),
            "decision": random.choice(["pending", "pending", "pending", "approved", "approved", "rejected"]),
            "decision_notes": random.choice([None, None, None, "Approved for adoption", "Home check passed", "Rejected - housing restriction", "Waiting for landlord approval"]),
            "status": status or random.choice(self.APPLICATION_STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 20))),
        }

    @keyword("Generate Foster Home")
    def generate_foster_home(self, animal=None, foster_name=None, status=None):
        """Generates a foster placement with foster parent, animal, dates, supplies, costs and status.

        Arguments:
        - ``animal`` (default ``None``): Optional animal value; the default or a generated value is used when omitted.
        - ``foster_name`` (default ``None``): Optional foster name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``foster_id``, ``foster_number``, ``animal_id``, ``animal_code``, ``animal_name``, ``species``, ``breed``, ``shelter_id``, ``shelter_name``, ``foster_name``, ``foster_phone``, ``foster_email``, ``foster_city``, ``foster_housing``, ``has_other_pets``, ``has_children``, ``experience_years``, ``start_date``, ``planned_end_date``, ``planned_days``, ``actual_end_date``, ``reason``, ``supplies_provided``, ``food_provided_by_shelter``, ``medical_care_provided_by_shelter``, ``monthly_stipend``, ``reimbursed_expenses``, ``currency``, ``foster_notes``, ``progress_rating``, ``follow_up_calls``, ``home_visit_done``, ``photos_shared``, ``adoption_recommended``, ``status``.

        Example:
        | ${result}= | Generate Foster Home |
        """
        animal = animal or self.generate_shelter_animal()
        foster_name = foster_name or self._person()
        start = date.today() - timedelta(days=random.randint(0, 60))
        duration = random.randint(7, 120)
        return {
            "foster_id": f"asfst_{secrets.token_hex(5)}",
            "foster_number": f"FST-{random.randint(10000, 99999)}",
            "animal_id": animal.get("animal_id"),
            "animal_code": animal.get("animal_code"),
            "animal_name": animal.get("name"),
            "species": animal.get("species"),
            "breed": animal.get("breed"),
            "shelter_id": animal.get("shelter_id"),
            "shelter_name": animal.get("shelter_name"),
            "foster_name": foster_name,
            "foster_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "foster_email": f"foster_{secrets.token_hex(3)}@example.sa",
            "foster_city": random.choice(self.CITIES),
            "foster_housing": random.choice(["Villa", "Apartment", "Townhouse", "Farm"]),
            "has_other_pets": random.choice([False, False, True]),
            "has_children": random.choice([False, True]),
            "experience_years": random.randint(0, 15),
            "start_date": start.isoformat(),
            "planned_end_date": (start + timedelta(days=duration)).isoformat(),
            "planned_days": duration,
            "actual_end_date": (start + timedelta(days=random.randint(5, duration))) .isoformat() if status == "completed" else None,
            "reason": random.choice(self.FOSTER_REASONS),
            "supplies_provided": random.sample(["Food", "Litter", "Bedding", "Crate", "Leash", "Medication", "Toys", "Carrier"], k=random.randint(2, 5)),
            "food_provided_by_shelter": random.choice([True, True, False]),
            "medical_care_provided_by_shelter": random.choice([True, True, False]),
            "monthly_stipend": round(random.uniform(0, 500), 2),
            "reimbursed_expenses": round(random.uniform(0, 1200), 2),
            "currency": "SAR",
            "foster_notes": random.choice(["", "Animal adjusting well", "Needs medication twice daily", "Loves children", "Foster family interested in adopting", "Shy but improving"]),
            "progress_rating": random.choice(["excellent", "good", "good", "fair", "needs_support"]),
            "follow_up_calls": random.randint(1, 8),
            "home_visit_done": random.choice([True, False]),
            "photos_shared": random.randint(0, 12),
            "adoption_recommended": random.choice([False, True]),
            "status": status or random.choice(["active", "active", "active", "extended", "completed", "returned", "cancelled"]),
        }

    @keyword("Generate Shelter Veterinary Exam")
    def generate_shelter_veterinary_exam(self, animal=None, exam_type=None, status=None):
        """Generates a shelter vet exam with vitals, diagnosis, vaccines, treatment and status.

        Arguments:
        - ``animal`` (default ``None``): Optional animal value; the default or a generated value is used when omitted.
        - ``exam_type`` (default ``None``): Optional exam type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``exam_id``, ``exam_number``, ``animal_id``, ``animal_code``, ``animal_name``, ``species``, ``breed``, ``shelter_id``, ``shelter_name``, ``exam_type``, ``exam_date``, ``veterinarian``, ``vet_clinic``, ``temperature_c``, ``weight_kg``, ``heart_rate_bpm``, ``respiratory_rate_bpm``, ``body_condition_score``, ``dehydration_percent``, ``pain_score``, ``diagnosis``, ``findings``, ``procedures``, ``vaccinations_given``, ``medications``, ``treatment_plan``, ``surgery_performed``, ``microchip_implanted``, ``weight_gain_goal_kg``, ``isolation_required``, ``adoption_clearance``, ``follow_up_required``, ``follow_up_date``, ``cost``, ``currency``, ``paid_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Shelter Veterinary Exam |
        """
        animal = animal or self.generate_shelter_animal()
        exam_type = exam_type or random.choice(["Intake Exam", "Vaccination", "Sterilization Surgery", "Dental Check", "Skin Check", "Injury Check", "Follow-up Exam", "Pre-Adoption Exam", "Parasite Check"])
        exam_date = date.today() - timedelta(days=random.randint(0, 30)) if random.random() < 0.8 else date.today() + timedelta(days=random.randint(1, 7))
        return {
            "exam_id": f"asex_{secrets.token_hex(4)}",
            "exam_number": f"VET-{exam_date.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "animal_id": animal.get("animal_id"),
            "animal_code": animal.get("animal_code"),
            "animal_name": animal.get("name"),
            "species": animal.get("species"),
            "breed": animal.get("breed"),
            "shelter_id": animal.get("shelter_id"),
            "shelter_name": animal.get("shelter_name"),
            "exam_type": exam_type,
            "exam_date": exam_date.isoformat(),
            "veterinarian": self._person(),
            "vet_clinic": random.choice(["Shelter Clinic", "Al Noor Veterinary", "PetCare Clinic", "City Vets", "Mobile Vet Unit"]),
            "temperature_c": round(random.uniform(37.5, 39.5), 1),
            "weight_kg": animal.get("weight_kg"),
            "heart_rate_bpm": random.randint(60, 180),
            "respiratory_rate_bpm": random.randint(12, 45),
            "body_condition_score": random.choice([2, 3, 3, 4, 5, 6]),
            "dehydration_percent": random.choice([0, 0, 0, 2, 5, 8]),
            "pain_score": random.randint(0, 5),
            "diagnosis": random.choice(["Healthy", "Healthy", "Healthy", "Mild dehydration", "Ear infection", "Skin allergy", "Dental tartar", "Upper respiratory infection", "Recovering from surgery", "Parasites", "Undernourished"]),
            "findings": random.choice(["", "Within normal limits", "Mild ear debris", "Small wound on left front paw", "Needs dental cleaning", "Slight dehydration - fluids given", "No signs of infectious disease"]),
            "procedures": random.sample(["Physical exam", "Blood panel", "Fecal test", "Deworming", "Vaccination", "Microchip", "Sterilization", "Ear cleaning", "Wound cleaning", "Fluids", "X-ray"], k=random.randint(1, 4)),
            "vaccinations_given": random.sample(["Rabies", "DHPP", "FVRCP", "Bordetella", "Leukemia"], k=random.randint(0, 3)) if animal.get("species") in ("Dog", "Cat", "Puppy", "Kitten") else [],
            "medications": random.sample(["Antibiotic", "Pain relief", "Eye drops", "Ear drops", "Antiparasitic", "Probiotic", "None"], k=random.randint(1, 2)),
            "treatment_plan": random.choice(["Observation only", "Medication for 7 days", "Isolation for 10 days", "Surgery recovery", "Special diet", "Recheck in 2 weeks"]),
            "surgery_performed": exam_type == "Sterilization Surgery",
            "microchip_implanted": random.choice([True, False]),
            "weight_gain_goal_kg": round(random.uniform(0, 3), 1),
            "isolation_required": random.choice([False, False, True]),
            "adoption_clearance": random.choice([True, True, False]),
            "follow_up_required": random.choice([True, True, False]),
            "follow_up_date": (exam_date + timedelta(days=random.randint(3, 30))).isoformat() if random.random() < 0.4 else None,
            "cost": round(random.uniform(50, 2200), 2),
            "currency": "SAR",
            "paid_by": random.choice(["Shelter", "Shelter", "Donation Fund", "New Owner", "Rescue Partner"]),
            "status": status or ("completed" if exam_date <= date.today() else random.choice(["scheduled", "scheduled", "confirmed"])),
            "notes": random.choice(["", "Animal handled well", "Needs meds with food", "Recheck weight next week", "Healthy for adoption", "Keep isolated until next exam"]),
        }

    @keyword("Generate Adoption")
    def generate_adoption(self, application=None, animal=None, adopter_name=None, status=None):
        """Generates a completed adoption with animal, adopter, fees, contract, follow-up and status.

        Arguments:
        - ``application`` (default ``None``): Optional application value; the default or a generated value is used when omitted.
        - ``animal`` (default ``None``): Optional animal value; the default or a generated value is used when omitted.
        - ``adopter_name`` (default ``None``): Optional adopter name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``adoption_id``, ``adoption_number``, ``application_id``, ``application_number``, ``animal_id``, ``animal_code``, ``animal_name``, ``species``, ``breed``, ``adopter_name``, ``adopter_phone``, ``adopter_email``, ``adopter_national_id``, ``city``, ``shelter_id``, ``shelter_name``, ``adoption_date``, ``adoption_fee``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``adoption_fee_waived``, ``contract_signed``, ``id_verified``, ``home_check_completed``, ``adoption_counselor``, ``microchip_transferred``, ``vaccination_records_given``, ``sterilization_contract``, ``starter_kit_included``, ``starter_kit_items``, ``follow_up_due_date``, ``follow_up_status``, ``follow_up_rating``, ``return_risk``, ``returned``, ``return_date``, ``return_reason``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Adoption |
        """
        application = application or self.generate_adoption_application()
        animal = animal or self.generate_shelter_animal(species=application.get("species"))
        adopter_name = adopter_name or application.get("adopter_name")
        fee = float(animal.get("adoption_fee", 150))
        discount = round(fee * random.choice([0.0, 0.0, 1.0, 0.5]), 2) if random.random() < 0.2 else 0.0
        paid = round(fee - discount, 2)
        vat = round(paid * 0.15, 2) if random.choice([False, True]) else 0.0
        total = round(paid + vat, 2)
        adopted = date.today() - timedelta(days=random.randint(0, 60))
        return {
            "adoption_id": f"asadp_{secrets.token_hex(5)}",
            "adoption_number": f"ADP-{adopted.year}-{random.randint(10000, 99999)}",
            "application_id": application.get("application_id"),
            "application_number": application.get("application_number"),
            "animal_id": animal.get("animal_id") or application.get("animal_id"),
            "animal_code": animal.get("animal_code") or application.get("animal_code"),
            "animal_name": animal.get("name") or application.get("animal_name"),
            "species": animal.get("species") or application.get("species"),
            "breed": animal.get("breed") or application.get("breed"),
            "adopter_name": adopter_name,
            "adopter_phone": application.get("adopter_phone"),
            "adopter_email": application.get("adopter_email"),
            "adopter_national_id": application.get("adopter_national_id"),
            "city": application.get("city"),
            "shelter_id": animal.get("shelter_id"),
            "shelter_name": animal.get("shelter_name"),
            "adoption_date": adopted.isoformat(),
            "adoption_fee": fee,
            "discount": discount,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Bank Transfer", "Credit Card"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "waived"]),
            "adoption_fee_waived": discount >= fee,
            "contract_signed": random.choice([True, True, True, False]),
            "id_verified": random.choice([True, True, False]),
            "home_check_completed": random.choice([True, True, False]),
            "adoption_counselor": self._person(),
            "microchip_transferred": random.choice([True, True, False]),
            "vaccination_records_given": random.choice([True, True, False]),
            "sterilization_contract": random.choice([True, True, False]),
            "starter_kit_included": random.choice([True, False]),
            "starter_kit_items": random.sample(["Food sample", "Toy", "Blanket", "Leash", "Collar", "Litter"], k=random.randint(0, 3)),
            "follow_up_due_date": (adopted + timedelta(days=random.choice([7, 14, 30]))).isoformat(),
            "follow_up_status": random.choice(["pending", "pending", "completed", "completed", "no_answer"]),
            "follow_up_rating": random.choice([None, None, 4, 5, 5]),
            "return_risk": random.choice(["low", "low", "low", "medium", "high"]),
            "returned": random.choice([False, False, False, False, True]),
            "return_date": (adopted + timedelta(days=random.randint(5, 60))).isoformat() if random.random() < 0.08 else None,
            "return_reason": random.choice([None, None, None, "Allergy", "Moving", "Behavior issue", "Financial difficulty"]) if random.random() < 0.1 else None,
            "status": status or random.choice(["pending", "completed", "completed", "completed", "completed", "cancelled", "returned"]),
            "notes": random.choice(["", "Perfect match", "Family very happy", "Follow-up call positive", "Needs training support", "Adoption event same day"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 10))),
        }

    @keyword("Generate Shelter Donation")
    def generate_shelter_donation(self, shelter=None, donor_name=None, amount=None, status=None):
        """Generates a shelter donation with donor, channel, purpose, receipt and status.

        Arguments:
        - ``shelter`` (default ``None``): Optional shelter value; the default or a generated value is used when omitted.
        - ``donor_name`` (default ``None``): Optional donor name override; a realistic value is chosen when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``donation_id``, ``donation_number``, ``donor_name``, ``donor_type``, ``donor_email``, ``donor_phone``, ``is_anonymous``, ``shelter_id``, ``shelter_name``, ``amount``, ``currency``, ``donation_type``, ``purpose``, ``channel``, ``payment_method``, ``payment_status``, ``donated_at``, ``recurring``, ``recurring_monthly``, ``zakat_eligible``, ``receipt_number``, ``receipt_sent``, ``tax_deductible``, ``acknowledgement_sent``, ``thank_you_call``, ``public_acknowledgement``, ``matching_gift``, ``campaign_name``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Shelter Donation |
        """
        shelter = shelter or self.generate_animal_shelter()
        donor_name = donor_name or self._person()
        value = round(float(amount), 2) if amount is not None else random.choice([50, 100, 250, 500, 1000, 2500, 5000, 10000])
        donated = self._now() - timedelta(days=random.randint(0, 60))
        return {
            "donation_id": f"asdon_{secrets.token_hex(4)}",
            "donation_number": f"DON-{donated.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "donor_name": donor_name,
            "donor_type": random.choice(["Individual", "Individual", "Corporate", "Foundation", "Anonymous", "School", "Community Group"]),
            "donor_email": f"donor_{secrets.token_hex(3)}@example.sa",
            "donor_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "is_anonymous": random.choice([False, False, False, True]),
            "shelter_id": shelter.get("shelter_id"),
            "shelter_name": shelter.get("name"),
            "amount": value,
            "currency": "SAR",
            "donation_type": random.choice(["One-time", "Monthly", "Sponsorship", "In-kind", "Event", "Emergency Appeal", "Zakat"]),
            "purpose": random.choice(["General Fund", "Food", "Medical Care", "Sterilization", "Shelter Maintenance", "Rescue Transport", "Vaccination", "Where Needed Most"]),
            "channel": random.choice(["Website", "Bank Transfer", "SADAD", "Point of Sale", "Fundraising Event", "Company Matching", "Cash"]),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash"]),
            "payment_status": random.choice(["completed", "completed", "completed", "pending", "failed", "refunded"]),
            "donated_at": self._iso(donated),
            "recurring": random.choice([False, False, True]),
            "recurring_monthly": value if random.choice([False, True]) else 0.0,
            "zakat_eligible": random.choice([False, False, True]),
            "receipt_number": f"RCPT-{donated.year}-{random.randint(10000, 99999)}",
            "receipt_sent": random.choice([True, True, False]),
            "tax_deductible": random.choice([True, False]),
            "acknowledgement_sent": random.choice([True, True, False]),
            "thank_you_call": random.choice([False, False, True]),
            "public_acknowledgement": random.choice([False, False, True]),
            "matching_gift": random.choice([False, False, False, True]),
            "campaign_name": random.choice([None, None, "Winter Warmth", "Emergency Veterinary Fund", "Sterilization Campaign", "New Kennels"]),
            "notes": random.choice(["", "Monthly donor", "Sponsoring a specific animal", "Corporate social responsibility", "Donated in memory of a pet", "Requested anonymous"]),
            "status": status or random.choice(["completed", "completed", "completed", "completed", "pending", "recurring", "cancelled"]),
        }

    @keyword("Generate Animal Shelter Volunteer Shift")
    def generate_volunteer_shift(self, shelter=None, volunteer_name=None, days_from_now=None, status=None):
        """Generates a shelter volunteer shift with role, date, hours, tasks, hours logged and status.

        Arguments:
        - ``shelter`` (default ``None``): Optional shelter value; the default or a generated value is used when omitted.
        - ``volunteer_name`` (default ``None``): Optional volunteer name override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``shift_id``, ``shift_number``, ``shelter_id``, ``shelter_name``, ``city``, ``volunteer_name``, ``volunteer_phone``, ``volunteer_email``, ``role``, ``shift_date``, ``start_time``, ``duration_hours``, ``tasks``, ``animals_handled``, ``dogs_walked``, ``training_completed``, ``orientation_completed``, ``safety_briefing``, ``hours_logged``, ``check_in_at``, ``check_out_at``, ``supervisor``, ``incident``, ``incident_note``, ``cancellation_reason``, ``rating``, ``total_hours_volunteer``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Animal Shelter Volunteer Shift |
        """
        shelter = shelter or self.generate_animal_shelter()
        volunteer_name = volunteer_name or self._person()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-7, 0, 0, 1, 2, 3, 5, 7, 14]))
        role = random.choice(self.VOLUNTEER_ROLES)
        return {
            "shift_id": f"assh_{secrets.token_hex(4)}",
            "shift_number": f"VOL-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "shelter_id": shelter.get("shelter_id"),
            "shelter_name": shelter.get("name"),
            "city": shelter.get("city"),
            "volunteer_name": volunteer_name,
            "volunteer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "volunteer_email": f"volunteer_{secrets.token_hex(3)}@example.sa",
            "role": role,
            "shift_date": day.isoformat(),
            "start_time": random.choice(["08:00", "09:00", "10:00", "11:00", "14:00", "16:00", "17:00"]),
            "duration_hours": random.choice([2, 3, 4, 5, 6, 8]),
            "tasks": random.sample(["Walk dogs", "Feed animals", "Clean kennels", "Clean cattery", "Socialize kittens", "Photograph animals", "Answer phone", "Greet visitors", "Assist vet", "Transport animal", "Organize donations", "Update adoption board"], k=random.randint(2, 5)),
            "animals_handled": random.randint(0, 25),
            "dogs_walked": random.randint(0, 12) if role == "Dog Walker" else random.randint(0, 4),
            "training_completed": random.choice([True, True, False]),
            "orientation_completed": random.choice([True, True, False]),
            "safety_briefing": random.choice([True, True, False]),
            "hours_logged": random.choice([0, 2, 3, 4, 5, 6, 8]) if day <= date.today() else 0,
            "check_in_at": self._iso(self._now() - timedelta(hours=random.randint(1, 8))) if day <= date.today() and random.random() < 0.7 else None,
            "check_out_at": None,
            "supervisor": self._person(),
            "incident": random.choice([False, False, False, True]),
            "incident_note": random.choice([None, None, None, "Scratch from nervous cat", "Dog slipped leash briefly", "Minor cut while cleaning"]),
            "cancellation_reason": random.choice([None, None, None, "Personal", "Sick", "Weather", "Transport issue"]),
            "rating": random.choice([None, None, 4, 5, 5]),
            "total_hours_volunteer": random.randint(0, 300),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "checked_in", "completed", "completed", "completed", "no_show", "cancelled"]),
            "notes": random.choice(["", "Great with shy dogs", "Available weekends", "Needs training on cattery", "Team from local school", "Brought donation supplies"]),
        }
