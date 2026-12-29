import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class GuideDogDataGenerator:
    """
    Robot Framework library for guide-dog test data: organizations, trainers,
    puppies, puppy raisers, handlers, training sessions, assessments, matches,
    placements and invoices.

    Generators are dynamic, derive assessment results and costs from linked dog
    and training records and accept explicit optional arguments plus an
    ``overrides`` dictionary.

    Examples:
    | ${org}= | Generate Guide Dog Organization | city=Riyadh |
    | ${puppy}= | Generate Guide Dog Puppy | breed=Labrador Retriever |
    | ${assessment}= | Generate Guide Dog Assessment | dog=${puppy} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    BREEDS = ["Labrador Retriever", "Golden Retriever", "German Shepherd", "Labrador-Golden Cross", "Standard Poodle", "Bernese Mountain Dog", "Australian Shepherd", "Collie"]
    STAGES = ["Puppy Raiser", "Basic Obedience", "Socialization", "Guide Dog Training", "Harness Training", "Public Access", "Advanced Skills", "Team Matching", "Graduated"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    ORG_NAMES = ["Guide Dogs Foundation", "Bright Tails Academy", "Safe Steps Guide Dogs", "Companion Canines", "Vision Paws", "Guardian Guide Dogs", "Desert Guide Dogs"]
    PUPPY_NAMES = ["Luna", "Max", "Bella", "Charlie", "Daisy", "Rocky", "Milo", "Sadie", "Toby", "Nala", "Buddy", "Ruby"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(GuideDogDataGenerator.FIRST_NAMES)} {random.choice(GuideDogDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Guide Dog Breeds")
    def get_guide_dog_breeds(self):
        """Returns supported guide dog breeds.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Guide Dog Breeds |
        """
        return list(self.BREEDS)

    @keyword("Get Guide Dog Training Stages")
    def get_guide_dog_training_stages(self):
        """Returns supported guide dog training stages.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Guide Dog Training Stages |
        """
        return list(self.STAGES)

    @keyword("Generate Guide Dog Organization")
    def generate_guide_dog_organization(self, name=None, city=None, status=None, overrides=None):
        """Generates a guide-dog organization with trainers, kennels, programs, partners and funding.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``organization_id``, ``organization_code``, ``name``, ``executive_director``, ``head_trainer``, ``veterinarian``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``kennels_count``, ``dog_capacity``, ``dogs_in_program``, ``trainers_count``, ``puppy_raisers_count``, ``veterinary_clinic``, ``breeding_program``, ``training_center``, ``breeding_stock``, ``service_types``, ``breeds``, ``stages``, ``accredited``, ``accreditation_body``, ``volunteer_program``, ``donation_required``, ``training_cost_per_dog``, ``waitlist_count``, ``operating_hours``, ``staff_count``, ``rating``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Guide Dog Organization |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.ORG_NAMES)} {city}"
        record = {
            "organization_id": f"gdo_{secrets.token_hex(4)}",
            "organization_code": f"GDO-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "executive_director": self._person(),
            "head_trainer": self._person(),
            "veterinarian": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Park Road', 'North Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@guidedogs.example.sa",
            "website": f"https://www.guidedogs_{secrets.token_hex(2)}.example.sa",
            "kennels_count": random.randint(1, 8),
            "dog_capacity": random.randint(10, 120),
            "dogs_in_program": random.randint(8, 90),
            "trainers_count": random.randint(2, 25),
            "puppy_raisers_count": random.randint(10, 250),
            "veterinary_clinic": random.choice([True, True, False]),
            "breeding_program": random.choice([True, True, False]),
            "training_center": True,
            "breeding_stock": random.randint(2, 25),
            "service_types": random.sample(["Guide Dogs", "Orientation & Mobility", "Puppy Raising", "Public Access Training", "White Cane Training", "Family Support"], k=random.randint(3, 5)),
            "breeds": random.sample(self.BREEDS, k=random.randint(3, 6)),
            "stages": list(self.STAGES),
            "accredited": random.choice([True, True, False]),
            "accreditation_body": random.choice(["IGDF", "Ministry of Social Affairs", "Assistance Dogs International", "Local Authority"]),
            "volunteer_program": True,
            "donation_required": round(random.uniform(15000, 60000), 2),
            "training_cost_per_dog": round(random.uniform(8000, 35000), 2),
            "waitlist_count": random.randint(10, 300),
            "operating_hours": random.choice(["07:00-18:00", "08:00-17:00", "07:30-19:00"]),
            "staff_count": random.randint(8, 120),
            "rating": round(random.uniform(4.2, 5.0), 1),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "training", "fundraising", "expansion", "closed"]),
            "notes": random.choice(["", "Accredited program", "Volunteer puppy raisers needed", "Community funded", "Guide dog graduates employed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Guide Dog Trainer")
    def generate_guide_dog_trainer(self, organization=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a guide-dog trainer with specialty, certifications, experience and caseload.

        Arguments:
        - ``organization`` (default ``None``): Optional organization record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``trainer_id``, ``trainer_code``, ``organization_id``, ``organization_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``dogs_trained``, ``active_dogs``, ``languages``, ``hourly_rate``, ``rating``, ``organization``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Guide Dog Trainer |
        """
        organization = organization or self.generate_guide_dog_organization()
        name = name or self._person()
        record = {
            "trainer_id": f"gdt_{secrets.token_hex(4)}",
            "trainer_code": f"TRN-{random.randint(10000, 99999)}",
            "organization_id": organization.get("organization_id"),
            "organization_name": organization.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@trainer.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Guide Dog Training", "Puppy Development", "Harness Training", "Public Access", "Assessment", "Behavior Modification", "Handler Training"]),
            "certifications": random.sample(["Certified Guide Dog Trainer", "Animal Behaviorist", "First Aid", "Canine Health", "Orientation & Mobility", "Puppy Evaluator"], k=random.randint(2, 4)),
            "experience_years": random.randint(1, 25),
            "dogs_trained": random.randint(5, 250),
            "active_dogs": random.randint(1, 12),
            "languages": random.sample(["Arabic", "English", "French", "Urdu"], k=random.randint(1, 3)),
            "hourly_rate": round(random.uniform(80, 250), 2),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "organization": organization,
            "status": status or random.choice(["active", "active", "active", "training", "on_leave", "inactive"]),
            "notes": random.choice(["", "Puppy specialist", "Lead assessor", "Bilingual", "Handler trainer"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Guide Dog Puppy")
    def generate_guide_dog_puppy(self, organization=None, name=None, breed=None, birth_date=None, status=None, overrides=None):
        """Generates a guide-dog puppy with breed, age, litter, health, stage and current raiser.

        Arguments:
        - ``organization`` (default ``None``): Optional organization record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``breed`` (default ``None``): Optional breed value; the default or a generated value is used when omitted.
        - ``birth_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``dog_id``, ``dog_code``, ``organization_id``, ``organization_name``, ``name``, ``breed``, ``gender``, ``birth_date``, ``age_days``, ``age_months``, ``litter_id``, ``microchip``, ``color``, ``weight_kg``, ``health_status``, ``vaccinated``, ``neutered``, ``hip_score``, ``temperament``, ``stage``, ``trainer_id``, ``puppy_raiser_name``, ``training_weeks``, ``progress_score``, ``sponsored_by``, ``organization``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Guide Dog Puppy |
        """
        organization = organization or self.generate_guide_dog_organization()
        name = name or random.choice(self.PUPPY_NAMES)
        breed = breed or random.choice(organization.get("breeds", self.BREEDS))
        born = date.fromisoformat(str(birth_date)) if birth_date else self._date_from_days(-random.randint(60, 700))
        age_days = max(1, (self._now().date() - born).days)
        record = {
            "dog_id": f"gdd_{secrets.token_hex(4)}",
            "dog_code": f"DOG-{random.randint(1000, 9999)}",
            "organization_id": organization.get("organization_id"),
            "organization_name": organization.get("name"),
            "name": name,
            "breed": breed,
            "gender": random.choice(["Male", "Female"]),
            "birth_date": born.isoformat(),
            "age_days": age_days,
            "age_months": round(age_days / 30.4, 1),
            "litter_id": f"LIT-{random.randint(100, 999)}",
            "microchip": f"CHIP-{secrets.token_hex(5).upper()}",
            "color": random.choice(["Yellow", "Black", "Chocolate", "Golden", "Sable", "Cream"]),
            "weight_kg": round(random.uniform(4, 38), 1),
            "health_status": random.choice(["Healthy", "Healthy", "Healthy", "Under observation", "Vaccination due"]),
            "vaccinated": random.choice([True, True, False]),
            "neutered": random.choice([True, True, False]),
            "hip_score": random.choice(["Excellent", "Good", "Good", "Fair", "Pending"]),
            "temperament": random.choice(["Calm", "Confident", "Energetic", "Gentle", "Curious", "Focused"]),
            "stage": random.choice(["Puppy Raiser", "Basic Obedience", "Socialization", "Guide Dog Training", "Assessment", "Advanced Skills", "Matched", "Placed"]),
            "trainer_id": None,
            "puppy_raiser_name": self._person(),
            "training_weeks": max(0, int(age_days / 7)),
            "progress_score": random.randint(40, 100),
            "sponsored_by": random.choice(["Individual Donor", "Corporate Sponsor", "Zakat Fund", "Foundation Grant", "Community Fund"]),
            "organization": organization,
            "status": status or random.choice(["available", "in_training", "in_training", "matched", "placed", "career_change", "inactive"]),
            "notes": random.choice(["", "Fast learner", "Calm with crowds", "Loves treats", "Needs confidence work"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Guide Dog Puppy Raiser")
    def generate_guide_dog_puppy_raiser(self, organization=None, name=None, city=None, status=None, overrides=None):
        """Generates a volunteer puppy raiser with home details, experience, training and contact.

        Arguments:
        - ``organization`` (default ``None``): Optional organization record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``raiser_id``, ``raiser_code``, ``organization_id``, ``name``, ``phone``, ``email``, ``city``, ``district``, ``home_type``, ``has_yard``, ``has_children``, ``has_other_pets``, ``experience_years``, ``puppies_raised``, ``current_puppies``, ``training_attended``, ``home_visit_completed``, ``availability``, ``languages``, ``rating``, ``organization``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Guide Dog Puppy Raiser |
        """
        organization = organization or self.generate_guide_dog_organization()
        name = name or self._person()
        record = {
            "raiser_id": f"gdr_{secrets.token_hex(4)}",
            "raiser_code": f"RAISE-{random.randint(1000, 9999)}",
            "organization_id": organization.get("organization_id"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@raiser.example.sa",
            "city": city or random.choice(self.CITIES),
            "district": random.choice(self.DISTRICTS),
            "home_type": random.choice(["Apartment", "Villa", "Townhouse", "Farmhouse", "Compound"]),
            "has_yard": random.choice([True, True, False]),
            "has_children": random.choice([True, False]),
            "has_other_pets": random.choice([True, False]),
            "experience_years": random.randint(0, 15),
            "puppies_raised": random.randint(0, 12),
            "current_puppies": random.randint(0, 2),
            "training_attended": random.choice([True, True, False]),
            "home_visit_completed": random.choice([True, True, False]),
            "availability": random.choice(["Weekdays", "Weekends", "Evenings", "Full-time", "Flexible"]),
            "languages": random.sample(["Arabic", "English", "French", "Urdu"], k=random.randint(1, 3)),
            "rating": round(random.uniform(4.2, 5.0), 1),
            "organization": organization,
            "status": status or random.choice(["active", "active", "active", "available", "assigned", "on_break", "inactive"]),
            "notes": random.choice(["", "Experienced raiser", "Weekend driver", "Loves community events", "Available next month"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Guide Dog Training Session")
    def generate_guide_dog_training_session(self, organization=None, dog=None, trainer=None, session_date=None, duration_minutes=None, status=None, overrides=None):
        """Generates a training session with dog, trainer, skills, duration, score and notes.

        Arguments:
        - ``organization`` (default ``None``): Optional organization record to link or reuse.
        - ``dog`` (default ``None``): Optional dog value; the default or a generated value is used when omitted.
        - ``trainer`` (default ``None``): Optional trainer value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``organization_id``, ``dog_id``, ``dog_name``, ``trainer_id``, ``trainer_name``, ``date``, ``start_time``, ``duration_minutes``, ``location``, ``focus_skill``, ``skills_practiced``, ``score``, ``passed``, ``distractions``, ``homework_assigned``, ``notes``, ``hours``, ``organization``, ``dog``, ``trainer``, ``status``.

        Example:
        | ${result}= | Generate Guide Dog Training Session |
        """
        organization = organization or self.generate_guide_dog_organization()
        dog = dog or self.generate_guide_dog_puppy(organization=organization)
        trainer = trainer or self.generate_guide_dog_trainer(organization=organization)
        day = date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([30, 45, 60, 90])
        score = random.randint(55, 100)
        record = {
            "session_id": f"gds_{secrets.token_hex(4)}",
            "session_code": f"GS-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "organization_id": organization.get("organization_id"),
            "dog_id": dog.get("dog_id"),
            "dog_name": dog.get("name"),
            "trainer_id": trainer.get("trainer_id"),
            "trainer_name": trainer.get("name"),
            "date": day.isoformat(),
            "start_time": random.choice(["08:00", "09:00", "10:00", "11:00", "14:00", "15:00", "16:00"]),
            "duration_minutes": duration,
            "location": random.choice(["Training Center", "Public Mall", "Street Route", "Bus Route", "Home Visit", "Park", "Office Building"]),
            "focus_skill": random.choice(["Harness Walking", "Directional Commands", "Obstacle Navigation", "Public Access", "Distraction Control", "Curb Work", "Transport", "Recall"]),
            "skills_practiced": random.sample(["Forward", "Left", "Right", "Stop", "Find Door", "Find Seat", "Cross Street", "Ignore Distractions", "Board Bus"], k=random.randint(2, 5)),
            "score": score,
            "passed": score >= 75,
            "distractions": random.choice(["None", "Traffic", "Crowd", "Food", "Other dogs", "Noise"]),
            "homework_assigned": random.choice([True, True, False]),
            "notes": random.choice(["", "Steady focus", "Improved harness work", "Needs crowd practice", "Excellent curb work"]),
            "hours": round(duration / 60.0, 2),
            "organization": organization,
            "dog": dog,
            "trainer": trainer,
            "status": status or random.choice(["scheduled", "completed", "completed", "completed", "missed", "cancelled"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Guide Dog Assessment")
    def generate_guide_dog_assessment(self, organization=None, dog=None, trainer=None, assessment_date=None, status=None, overrides=None):
        """Generates a dog assessment with obedience, temperament, health and work scores and result.

        Arguments:
        - ``organization`` (default ``None``): Optional organization record to link or reuse.
        - ``dog`` (default ``None``): Optional dog value; the default or a generated value is used when omitted.
        - ``trainer`` (default ``None``): Optional trainer value; the default or a generated value is used when omitted.
        - ``assessment_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``assessment_id``, ``assessment_code``, ``organization_id``, ``dog_id``, ``dog_name``, ``trainer_id``, ``trainer_name``, ``date``, ``assessment_type``, ``obedience_score``, ``temperament_score``, ``health_score``, ``overall_score``, ``passed``, ``result``, ``recommended_stage``, ``public_access_test``, ``stress_level``, ``handler_notes``, ``next_assessment_date``, ``organization``, ``dog``, ``trainer``, ``status``.

        Example:
        | ${result}= | Generate Guide Dog Assessment |
        """
        organization = organization or self.generate_guide_dog_organization()
        dog = dog or self.generate_guide_dog_puppy(organization=organization)
        trainer = trainer or self.generate_guide_dog_trainer(organization=organization)
        day = date.fromisoformat(str(assessment_date)) if assessment_date else self._date_from_days(0)
        obedience = random.randint(55, 100)
        temperament = random.randint(55, 100)
        health = random.randint(65, 100)
        overall = round((obedience + temperament + health) / 3.0, 1)
        passed = overall >= 75
        record = {
            "assessment_id": f"gda_{secrets.token_hex(4)}",
            "assessment_code": f"ASM-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "organization_id": organization.get("organization_id"),
            "dog_id": dog.get("dog_id"),
            "dog_name": dog.get("name"),
            "trainer_id": trainer.get("trainer_id"),
            "trainer_name": trainer.get("name"),
            "date": day.isoformat(),
            "assessment_type": random.choice(["Puppy Evaluation", "Mid-Program Review", "Pre-Matching Assessment", "Public Access Test", "Final Assessment", "Reassessment"]),
            "obedience_score": obedience,
            "temperament_score": temperament,
            "health_score": health,
            "overall_score": overall,
            "passed": passed,
            "result": "pass" if passed else "needs_more_training",
            "recommended_stage": random.choice(["Continue Training", "Advanced Skills", "Team Matching", "Public Access Test", "Career Change"]),
            "public_access_test": random.choice([True, False]),
            "stress_level": random.choice(["Low", "Low", "Moderate", "High"]),
            "handler_notes": random.choice(["Strong focus", "Very responsive", "Needs confidence", "Calm under pressure", "Excellent recall"]),
            "next_assessment_date": (day + timedelta(days=random.choice([14, 30, 60, 90]))).isoformat(),
            "organization": organization,
            "dog": dog,
            "trainer": trainer,
            "status": status or random.choice(["scheduled", "completed", "completed", "passed", "failed", "archived"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Guide Dog Handler")
    def generate_guide_dog_handler(self, organization=None, name=None, city=None, status=None, overrides=None):
        """Generates a guide-dog handler/client profile with vision needs, mobility goals and training status.

        Arguments:
        - ``organization`` (default ``None``): Optional organization record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``handler_id``, ``handler_code``, ``organization_id``, ``name``, ``phone``, ``email``, ``city``, ``district``, ``age_group``, ``vision_condition``, ``uses_white_cane``, ``mobility_goals``, ``living_situation``, ``orientation_mobility_training``, ``employment_status``, ``waitlist_date``, ``preferred_dog_size``, ``home_has_stairs``, ``support_person``, ``organization``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Guide Dog Handler |
        """
        organization = organization or self.generate_guide_dog_organization()
        name = name or self._person()
        record = {
            "handler_id": f"gdh_{secrets.token_hex(4)}",
            "handler_code": f"HDLR-{random.randint(100000, 999999)}",
            "organization_id": organization.get("organization_id"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@handler.example.sa",
            "city": city or random.choice(self.CITIES),
            "district": random.choice(self.DISTRICTS),
            "age_group": random.choice(["Young Adult", "Adult", "Senior"]),
            "vision_condition": random.choice(["Complete blindness", "Low vision", "Progressive vision loss", "Legal blindness"]),
            "uses_white_cane": random.choice([True, True, False]),
            "mobility_goals": random.sample(["Work commute", "Independence outdoors", "Public transport", "University", "Shopping", "Social activities", "Daily walks"], k=random.randint(2, 4)),
            "living_situation": random.choice(["Lives alone", "With family", "With spouse", "Shared housing"]),
            "orientation_mobility_training": random.choice([True, True, False]),
            "employment_status": random.choice(["Employed", "Student", "Self-employed", "Unemployed", "Retired"]),
            "waitlist_date": self._date_from_days(-random.randint(30, 900)).isoformat(),
            "preferred_dog_size": random.choice(["Medium", "Large", "No preference"]),
            "home_has_stairs": random.choice([True, False]),
            "support_person": self._person(),
            "organization": organization,
            "status": status or random.choice(["waitlisted", "assessing", "training", "matched", "placed", "inactive"]),
            "notes": random.choice(["", "Works in city center", "Needs quiet dog", "Regular bus commuter", "Family support available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Guide Dog Matching")
    def generate_guide_dog_matching(self, organization=None, dog=None, handler=None, matching_date=None, status=None, overrides=None):
        """Generates a dog-handler matching with compatibility score, trial dates and status.

        Arguments:
        - ``organization`` (default ``None``): Optional organization record to link or reuse.
        - ``dog`` (default ``None``): Optional dog value; the default or a generated value is used when omitted.
        - ``handler`` (default ``None``): Optional handler value; the default or a generated value is used when omitted.
        - ``matching_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``matching_id``, ``matching_code``, ``organization_id``, ``dog_id``, ``dog_name``, ``handler_id``, ``handler_name``, ``date``, ``compatibility_score``, ``matching_factors``, ``trial_start_date``, ``trial_days``, ``trial_end_date``, ``handler_training_hours``, ``trainer_name``, ``trial_passed``, ``organization``, ``dog``, ``handler``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Guide Dog Matching |
        """
        organization = organization or self.generate_guide_dog_organization()
        dog = dog or self.generate_guide_dog_puppy(organization=organization)
        handler = handler or self.generate_guide_dog_handler(organization=organization)
        day = date.fromisoformat(str(matching_date)) if matching_date else self._date_from_days(0)
        score = round(random.uniform(65, 100), 1)
        record = {
            "matching_id": f"gdm_{secrets.token_hex(4)}",
            "matching_code": f"MATCH-{random.randint(1000, 9999)}",
            "organization_id": organization.get("organization_id"),
            "dog_id": dog.get("dog_id"),
            "dog_name": dog.get("name"),
            "handler_id": handler.get("handler_id"),
            "handler_name": handler.get("name"),
            "date": day.isoformat(),
            "compatibility_score": score,
            "matching_factors": random.sample(["Walking pace", "Home environment", "Personality fit", "Mobility needs", "Family support", "Work routine", "Dog energy"], k=random.randint(3, 5)),
            "trial_start_date": day.isoformat(),
            "trial_days": random.choice([7, 10, 14, 21]),
            "trial_end_date": (day + timedelta(days=random.choice([7, 10, 14, 21]))).isoformat(),
            "handler_training_hours": random.choice([20, 30, 40, 60]),
            "trainer_name": self._person(),
            "trial_passed": random.choice([True, True, False]),
            "organization": organization,
            "dog": dog,
            "handler": handler,
            "status": status or random.choice(["proposed", "trial", "trial", "approved", "matched", "rejected"]),
            "notes": random.choice(["", "Strong match", "Trial successful", "Needs extra training", "Handler very confident"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Guide Dog Placement")
    def generate_guide_dog_placement(self, organization=None, dog=None, handler=None, matching=None, placement_date=None, status=None, overrides=None):
        """Generates a guide-dog placement with graduation, follow-up dates, equipment and status.

        Arguments:
        - ``organization`` (default ``None``): Optional organization record to link or reuse.
        - ``dog`` (default ``None``): Optional dog value; the default or a generated value is used when omitted.
        - ``handler`` (default ``None``): Optional handler value; the default or a generated value is used when omitted.
        - ``matching`` (default ``None``): Optional matching value; the default or a generated value is used when omitted.
        - ``placement_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``placement_id``, ``placement_code``, ``organization_id``, ``dog_id``, ``dog_name``, ``handler_id``, ``handler_name``, ``matching_id``, ``placement_date``, ``graduation_date``, ``follow_up_days``, ``follow_up_date``, ``harness_issued``, ``leash_issued``, ``id_card_issued``, ``handler_training_completed``, ``family_orientation``, ``veterinary_insurance``, ``support_phone_provided``, ``organization``, ``dog``, ``handler``, ``matching``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Guide Dog Placement |
        """
        organization = organization or self.generate_guide_dog_organization()
        dog = dog or self.generate_guide_dog_puppy(organization=organization)
        handler = handler or self.generate_guide_dog_handler(organization=organization)
        matching = matching or self.generate_guide_dog_matching(organization=organization, dog=dog, handler=handler)
        day = date.fromisoformat(str(placement_date)) if placement_date else self._date_from_days(0)
        record = {
            "placement_id": f"gdp_{secrets.token_hex(4)}",
            "placement_code": f"PLACE-{random.randint(1000, 9999)}",
            "organization_id": organization.get("organization_id"),
            "dog_id": dog.get("dog_id"),
            "dog_name": dog.get("name"),
            "handler_id": handler.get("handler_id"),
            "handler_name": handler.get("name"),
            "matching_id": matching.get("matching_id"),
            "placement_date": day.isoformat(),
            "graduation_date": day.isoformat(),
            "follow_up_days": random.choice([30, 60, 90]),
            "follow_up_date": (day + timedelta(days=random.choice([30, 60, 90]))).isoformat(),
            "harness_issued": True,
            "leash_issued": True,
            "id_card_issued": True,
            "handler_training_completed": True,
            "family_orientation": random.choice([True, True, False]),
            "veterinary_insurance": random.choice([True, True, False]),
            "support_phone_provided": True,
            "organization": organization,
            "dog": dog,
            "handler": handler,
            "matching": matching,
            "status": status or random.choice(["scheduled", "completed", "completed", "active", "follow_up_due", "returned"]),
            "notes": random.choice(["", "Graduation ceremony held", "Follow-up booked", "Handler confident", "Family attended training"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Guide Dog Organization Invoice")
    def generate_guide_dog_organization_invoice(self, organization=None, training=None, assessment=None, placement=None, sponsorship_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled organization invoice for training, assessment, placement and sponsorship services.

        Arguments:
        - ``organization`` (default ``None``): Optional organization record to link or reuse.
        - ``training`` (default ``None``): Optional training value; the default or a generated value is used when omitted.
        - ``assessment`` (default ``None``): Optional assessment value; the default or a generated value is used when omitted.
        - ``placement`` (default ``None``): Optional body placement override.
        - ``sponsorship_fee`` (default ``None``): Optional sponsorship fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``organization_id``, ``organization_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``organization``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Guide Dog Organization Invoice |
        """
        organization = organization or self.generate_guide_dog_organization()
        items = []
        if training:
            items.append({"description": f"Training session ({training.get('duration_minutes', 60)} min)", "quantity": 1, "unit_price": float(training.get("score", 0)) + 100.0})
        if assessment:
            items.append({"description": f"{assessment.get('assessment_type', 'Assessment')}", "quantity": 1, "unit_price": 250.0})
        if placement:
            items.append({"description": "Guide dog placement support", "quantity": 1, "unit_price": float(organization.get("training_cost_per_dog", 15000.0))})
        if sponsorship_fee is not None:
            items.append({"description": "Program sponsorship", "quantity": 1, "unit_price": float(sponsorship_fee)})
        if not items:
            items.append({"description": "Guide dog program support", "quantity": 1, "unit_price": float(organization.get("donation_required", 25000.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"gdi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-GDO-{random.randint(100000, 999999)}",
            "organization_id": organization.get("organization_id"),
            "organization_name": organization.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": organization.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=14)).isoformat(),
            "payment_method": random.choice(["Bank Transfer", "Card", "Donation Portal", "Grant", "Cash"]),
            "organization": organization,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Program support invoice", "Donor receipt available", "Training included"]),
        }
        return self._merge_overrides(record, overrides)
