import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class VeterinaryDataGenerator:
    """
    Robot Framework library for veterinary/pet-care test data: owners, pets,
    vet appointments, vaccinations, treatments and health checks.

    Examples:
    | ${owner}= | Generate Pet Owner |
    | ${pet}= | Generate Pet | owner=${owner} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SPECIES = ["Dog", "Cat", "Bird", "Rabbit", "Hamster", "Horse", "Turtle"]
    BREEDS = {
        "Dog": ["Labrador", "German Shepherd", "Poodle", "Golden Retriever", "Husky", "Saudi Saluki", "Mixed"],
        "Cat": ["Persian", "Siamese", "British Shorthair", "Maine Coon", "Domestic Shorthair"],
        "Bird": ["Parrot", "Canary", "Budgie", "Cockatiel"],
        "Rabbit": ["Holland Lop", "Netherland Dwarf", "Lionhead"],
        "Hamster": ["Syrian", "Roborovski"],
        "Horse": ["Arabian", "Thoroughbred", "Warmblood"],
        "Turtle": ["Red-eared Slider", "Greek Tortoise"],
    }
    APPOINTMENT_TYPES = ["Checkup", "Vaccination", "Dental", "Surgery", "Emergency", "Follow-up", "Grooming"]
    APPOINTMENT_STATUSES = ["scheduled", "checked_in", "in_progress", "completed", "cancelled", "no_show"]
    VACCINES = {
        "Dog": ["Rabies", "DHPP", "Bordetella", "Leptospirosis"],
        "Cat": ["Rabies", "FVRCP", "FeLV"],
        "Horse": ["Rabies", "Tetanus", "Influenza", "EHV"],
    }
    DEFAULT_VACCINES = ["Rabies", "Distemper", "Parvovirus"]
    CONDITIONS = ["Healthy", "Dermatitis", "Dental disease", "Ear infection", "Arthritis", "Obesity", "Gastroenteritis"]
    VETS = ["Dr. Ahmed", "Dr. Sara", "Dr. Khalid", "Dr. Noura", "Dr. Omar"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Pet Species")
    def get_pet_species(self):
        """Returns supported pet species.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Pet Species |
        """
        return list(self.SPECIES)

    @keyword("Get Appointment Types")
    def get_appointment_types(self):
        """Returns supported veterinary appointment types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Appointment Types |
        """
        return list(self.APPOINTMENT_TYPES)

    @keyword("Generate Pet Owner")
    def generate_pet_owner(self, name=None, city=None):
        """Generates a pet owner profile.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.

        Returns:
        Dictionary with keys: ``owner_id``, ``name``, ``email``, ``phone``, ``city``, ``address``, ``emergency_contact``, ``created_at``.

        Example:
        | ${result}= | Generate Pet Owner |
        """
        return {
            "owner_id": f"own_{secrets.token_hex(4)}",
            "name": name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi', 'Al-Dosari'])}",
            "email": f"owner_{secrets.token_hex(3)}@example.com",
            "phone": f"+9665{''.join(random.choices('0123456789', k=8))}",
            "city": city or random.choice(self.CITIES),
            "address": f"{random.choice(['Al Olaya', 'Al Malqa', 'Al Hamra', 'Al Yasmin'])} {random.randint(1, 20)}",
            "emergency_contact": f"+9665{''.join(random.choices('0123456789', k=8))}",
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 800))),
        }

    @keyword("Generate Pet")
    def generate_pet(self, owner=None, species=None, breed=None):
        """Generates a pet profile with weight and microchip.

        Arguments:
        - ``owner`` (default ``None``): Optional owner value; the default or a generated value is used when omitted.
        - ``species`` (default ``None``): Optional fish species override.
        - ``breed`` (default ``None``): Optional breed value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``pet_id``, ``owner_id``, ``name``, ``species``, ``breed``, ``gender``, ``birth_date``, ``age_months``, ``color``, ``weight_kg``, ``microchip_number``, ``neutered``, ``insurance_policy``, ``status``.

        Example:
        | ${result}= | Generate Pet |
        """
        owner = owner or self.generate_pet_owner()
        species = species or random.choice(self.SPECIES)
        if species not in self.SPECIES:
            raise ValueError(f"Unsupported species '{species}'")
        breed = breed or random.choice(self.BREEDS.get(species, ["Mixed"]))
        birth = date.today() - timedelta(days=random.randint(60, 5000))
        return {
            "pet_id": f"pet_{secrets.token_hex(4)}",
            "owner_id": owner.get("owner_id"),
            "name": random.choice(["Max", "Luna", "Bella", "Charlie", "Simba", "Milo", "Coco", "Rocky", "Sultan", "Mishmish"]),
            "species": species,
            "breed": breed,
            "gender": random.choice(["male", "female"]),
            "birth_date": birth.isoformat(),
            "age_months": (date.today() - birth).days // 30,
            "color": random.choice(["White", "Black", "Brown", "Golden", "Grey", "Orange", "Tabby", "Spotted"]),
            "weight_kg": round(random.uniform(0.3, 45) if species != "Horse" else random.uniform(250, 550), 1),
            "microchip_number": f"985{random.randint(100000000000, 999999999999)}",
            "neutered": random.choice([True, False]),
            "insurance_policy": f"PET-{random.randint(100000, 999999)}" if random.random() < 0.4 else None,
            "status": random.choice(["active", "active", "active", "deceased", "transferred"]),
        }

    @keyword("Generate Vet Appointment")
    def generate_vet_appointment(self, pet=None, appointment_type=None, status=None):
        """Generates a veterinary appointment.

        Arguments:
        - ``pet`` (default ``None``): Optional pet value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``pet_id``, ``owner_id``, ``vet_name``, ``clinic``, ``appointment_type``, ``status``, ``scheduled_at``, ``duration_minutes``, ``reason``, ``notes``.

        Example:
        | ${result}= | Generate Vet Appointment |
        """
        pet = pet or self.generate_pet()
        appointment_type = appointment_type or random.choice(self.APPOINTMENT_TYPES)
        if appointment_type not in self.APPOINTMENT_TYPES:
            raise ValueError(f"Unsupported appointment_type '{appointment_type}'")
        slot = self._now() + timedelta(days=random.randint(-5, 21), hours=random.randint(0, 8))
        duration = random.choice([15, 20, 30, 45, 60])
        return {
            "appointment_id": f"vap_{secrets.token_hex(5)}",
            "pet_id": pet.get("pet_id"),
            "owner_id": pet.get("owner_id"),
            "vet_name": random.choice(self.VETS),
            "clinic": f"{random.choice(self.CITIES)} Animal Clinic",
            "appointment_type": appointment_type,
            "status": status or random.choice(self.APPOINTMENT_STATUSES),
            "scheduled_at": self._iso(slot),
            "duration_minutes": duration,
            "reason": random.choice(["Annual checkup", "Limping", "Not eating", "Vaccination due", "Follow-up", "Skin issue"]),
            "notes": random.choice(["", "Bring previous records", "Fasting required", "Owner requested morning slot"]),
        }

    @keyword("Generate Vaccination Record")
    def generate_vaccination_record(self, pet=None, vaccine_name=None):
        """Generates a vaccination record with next-due date.

        Arguments:
        - ``pet`` (default ``None``): Optional pet value; the default or a generated value is used when omitted.
        - ``vaccine_name`` (default ``None``): Optional vaccine name override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``vaccination_id``, ``pet_id``, ``vaccine_name``, ``given_date``, ``next_due_date``, ``batch_number``, ``administered_by``, ``clinic``, ``reaction``, ``status``.

        Example:
        | ${result}= | Generate Vaccination Record |
        """
        pet = pet or self.generate_pet()
        vaccines = self.VACCINES.get(pet.get("species"), self.DEFAULT_VACCINES)
        vaccine_name = vaccine_name or random.choice(vaccines)
        given = date.today() - timedelta(days=random.randint(1, 500))
        validity_days = random.choice([365, 365, 730, 1095])
        return {
            "vaccination_id": f"vac_{secrets.token_hex(5)}",
            "pet_id": pet.get("pet_id"),
            "vaccine_name": vaccine_name,
            "given_date": given.isoformat(),
            "next_due_date": (given + timedelta(days=validity_days)).isoformat(),
            "batch_number": f"BATCH-{secrets.token_hex(3).upper()}",
            "administered_by": random.choice(self.VETS),
            "clinic": f"{random.choice(self.CITIES)} Animal Clinic",
            "reaction": random.choice(["none", "none", "none", "mild swelling", "lethargy"]),
            "status": "current" if (given + timedelta(days=validity_days)) >= date.today() else "overdue",
        }

    @keyword("Generate Treatment Plan")
    def generate_treatment_plan(self, pet=None, condition=None):
        """Generates a veterinary treatment plan with medications and follow-up.

        Arguments:
        - ``pet`` (default ``None``): Optional pet value; the default or a generated value is used when omitted.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``pet_id``, ``condition``, ``diagnosis_date``, ``veterinarian``, ``medications``, ``procedures``, ``follow_up_date``, ``estimated_cost``, ``currency``, ``status``.

        Example:
        | ${result}= | Generate Treatment Plan |
        """
        pet = pet or self.generate_pet()
        condition = condition or random.choice(self.CONDITIONS)
        meds = []
        for _ in range(random.randint(0, 3)):
            meds.append(
                {
                    "medication": random.choice(["Amoxicillin", "Meloxicam", "Antihistamine", "Probiotic", "Eye drops", "Pain relief"]),
                    "dosage": random.choice(["1 tablet", "0.5 tablet", "2 ml", "1 drop"]),
                    "frequency": random.choice(["once daily", "twice daily", "every 8 hours"]),
                    "duration_days": random.choice([3, 5, 7, 10, 14]),
                }
            )
        return {
            "plan_id": f"tpl_{secrets.token_hex(5)}",
            "pet_id": pet.get("pet_id"),
            "condition": condition,
            "diagnosis_date": date.today().isoformat(),
            "veterinarian": random.choice(self.VETS),
            "medications": meds,
            "procedures": random.sample(["Blood test", "X-ray", "Ultrasound", "Dental cleaning", "Wound dressing", "IV fluids"], k=random.randint(0, 2)),
            "follow_up_date": (date.today() + timedelta(days=random.randint(3, 30))).isoformat(),
            "estimated_cost": round(random.uniform(100, 4500), 2),
            "currency": "SAR",
            "status": random.choice(["active", "completed", "cancelled"]),
        }

    @keyword("Generate Pet Health Check")
    def generate_pet_health_check(self, pet=None):
        """Generates a pet health check/vital signs record with BCS and weight.

        Arguments:
        - ``pet`` (default ``None``): Optional pet value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``check_id``, ``pet_id``, ``checked_at``, ``weight_kg``, ``temperature_c``, ``heart_rate_bpm``, ``respiratory_rate``, ``body_condition_score``, ``body_condition``, ``condition``, ``notes``.

        Example:
        | ${result}= | Generate Pet Health Check |
        """
        pet = pet or self.generate_pet()
        weight = float(pet.get("weight_kg", 5.0))
        bcs = random.randint(1, 9)
        if bcs <= 3:
            body_condition = "underweight"
        elif bcs <= 5:
            body_condition = "ideal"
        else:
            body_condition = "overweight"
        return {
            "check_id": f"chk_{secrets.token_hex(5)}",
            "pet_id": pet.get("pet_id"),
            "checked_at": self._iso(self._now()),
            "weight_kg": weight,
            "temperature_c": round(random.uniform(37.5, 39.2), 1),
            "heart_rate_bpm": random.randint(60, 180),
            "respiratory_rate": random.randint(12, 40),
            "body_condition_score": bcs,
            "body_condition": body_condition,
            "condition": random.choice(self.CONDITIONS),
            "notes": random.choice(["All vitals normal", "Monitor weight", "Schedule dental cleaning", "Recheck in 2 weeks"]),
        }
