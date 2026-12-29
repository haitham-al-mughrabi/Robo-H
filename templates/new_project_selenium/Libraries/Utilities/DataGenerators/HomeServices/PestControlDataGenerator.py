import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PestControlDataGenerator:
    """
    Robot Framework library for pest-control/extermination test data: pests,
    technicians, inspections, treatments, service plans, follow-ups and
    warranties.

    Examples:
    | ${pest}= | Generate Pest Profile | pest_type="Termite" |
    | ${inspection}= | Generate Pest Inspection |
    | ${treatment}= | Generate Pest Treatment | pest=${pest} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PEST_TYPES = ["Cockroaches", "Ants", "Termites", "Mosquitoes", "Rodents (Rats/Mice)", "Bed Bugs", "Fleas", "Ticks", "Spiders", "Flies", "Wasps/Bees", "Scorpions", "Snakes", "Pigeons/Birds", "Stored Product Pests", "Silverfish", "Centipedes", "Geckos"]
    TREATMENT_TYPES = ["Gel Baiting", "Spray Treatment", "Fogging", "Fumigation", "Termite Barrier", "Bait Stations", "Trapping", "Heat Treatment", "Insect Growth Regulator", "Residual Spray", "Biological Control", "Exclusion/Proofing", "Dusting", "Foam Injection"]
    PROPERTY_TYPES = ["Apartment", "Villa", "Office", "Restaurant", "School", "Hospital", "Warehouse", "Hotel", "Factory", "Mosque", "Farm", "Construction Site"]
    INFESTATION_LEVELS = ["low", "low", "moderate", "moderate", "high", "severe"]
    SERVICE_PLANS = {"One-Time": (1, 1), "Quarterly": (4, 3), "Bi-Monthly": (6, 3), "Monthly": (12, 1), "Annual": (12, 1), "Commercial Weekly": (52, 0), "Termite 5-Year": (1, 1), "Bed Bug 3-Visit": (3, 0)}
    FOLLOW_UP_STATUSES = ["scheduled", "scheduled", "completed", "completed", "no_issue", "needs_retreatment", "cancelled"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]
    COMPANIES = ["Saudi Pest Control", "SafeHome Exterminators", "Gulf Pest Services", "Riyadh Pest Solutions", "No Bugs Co.", "Green Shield Pest"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(PestControlDataGenerator.FIRST_NAMES)} {random.choice(PestControlDataGenerator.LAST_NAMES)}"

    @keyword("Get Pest Types")
    def get_pest_types(self):
        """Returns supported pest types.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Pest Types |
        """
        return list(self.PEST_TYPES)

    @keyword("Get Pest Treatment Types")
    def get_pest_treatment_types(self):
        """Returns supported pest treatment types.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Pest Treatment Types |
        """
        return list(self.TREATMENT_TYPES)

    @keyword("Generate Pest Profile")
    def generate_pest_profile(self, pest_type=None, infestation_level=None, habitat=None):
        """Generates a pest profile with description, signs, risks, breeding and recommended treatments.

        Arguments:
        - ``pest_type`` (default ``None``): Optional pest type override; must be one of ``Get Pest Types``.
        - ``infestation_level`` (default ``None``): Optional infestation level override (``low``, ``moderate``, ``high`` or ``severe``).
        - ``habitat`` (default ``None``): Optional pest habitat override.

        Returns:
        Dictionary with keys: ``pest_id``, ``pest_name``, ``scientific_group``, ``category``, ``habitation``, ``common_signs``, ``active_hours``, ``breeding_rate``, ``health_risks``, ``structural_damage``, ``infestation_level``, ``estimated_population``, ``recommended_treatments``, ``treatment_duration_days``, ``requires_vacating``, ``safe_for_pets``, ``safe_for_children``, ``seasonal_peak``, ``prevention_tips``.

        Example:
        | ${result}= | Generate Pest Profile |
        """
        pest_type = pest_type or random.choice(self.PEST_TYPES)
        if pest_type not in self.PEST_TYPES:
            raise ValueError(f"Unsupported pest_type '{pest_type}'")
        level = infestation_level or random.choice(self.INFESTATION_LEVELS)
        if level not in self.INFESTATION_LEVELS:
            level = "moderate"
        return {
            "pest_id": f"pst_{secrets.token_hex(4)}",
            "pest_name": pest_type,
            "scientific_group": {"Cockroaches": "Blattodea", "Ants": "Formicidae", "Termites": "Isoptera", "Mosquitoes": "Culicidae", "Rodents (Rats/Mice)": "Rodentia", "Bed Bugs": "Cimicidae", "Fleas": "Siphonaptera", "Ticks": "Ixodida", "Spiders": "Araneae", "Flies": "Diptera", "Wasps/Bees": "Hymenoptera", "Scorpions": "Scorpiones", "Snakes": "Serpentes", "Pigeons/Birds": "Columbiformes", "Stored Product Pests": "Coleoptera", "Silverfish": "Zygentoma", "Centipedes": "Chilopoda", "Geckos": "Gekkota"}.get(pest_type, "Unknown"),
            "category": random.choice(["Crawling Insect", "Flying Insect", "Rodent", "Stinging Insect", "Reptile", "Bird", "Stored Product Pest", "Biting Pest"]),
            "habitation": habitat or random.choice(["Kitchen", "Cabinets", "Bathroom", "Bedroom", "Garden", "Walls/Cavities", "Sewer/Drains", "Roof/Ceiling", "Storage", "Wood/Furniture", "Lawn", "Drainage"]),
            "common_signs": random.sample(["Droppings", "Bite marks", "Live sightings", "Nests", "Eggs", "Sounds at night", "Damage to wood", "Grease trails", "Shed skins", "Bad odor", "Tunnel/mounds"], k=random.randint(2, 4)),
            "active_hours": random.choice(["Night", "Day", "Dusk/Dawn", "24/7"]),
            "breeding_rate": random.choice(["low", "moderate", "high", "very high"]),
            "health_risks": random.sample(["Disease transmission", "Allergic reactions", "Bites", "Stings", "Food contamination", "Asthma trigger", "Structural damage", "Stings/anaphylaxis", "Property damage", "Psychological stress"], k=random.randint(1, 3)),
            "structural_damage": pest_type == "Termites" or random.choice([False, False, True]),
            "infestation_level": level,
            "estimated_population": {"low": random.randint(1, 20), "moderate": random.randint(20, 200), "high": random.randint(200, 1000), "severe": random.randint(1000, 10000)}.get(level, 100),
            "recommended_treatments": random.sample(self.TREATMENT_TYPES, k=random.randint(2, 4)),
            "treatment_duration_days": random.choice([1, 3, 7, 14, 30, 60, 90]),
            "requires_vacating": random.choice([False, False, False, True]),
            "safe_for_pets": random.choice([True, True, False]),
            "safe_for_children": random.choice([True, True, False]),
            "seasonal_peak": random.choice(["Spring", "Summer", "Summer", "Rainy season", "All year"]),
            "prevention_tips": random.sample(["Seal cracks", "Fix water leaks", "Store food in airtight containers", "Clean drains", "Trim vegetation near walls", "Remove standing water", "Regular inspection"], k=random.randint(2, 4)),
        }

    @keyword("Generate Pest Technician")
    def generate_pest_technician(self, name=None, specialty=None, experience_years=None, city=None, status=None):
        """Generates a pest-control technician with licenses, certifications, specialties and availability.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``experience_years`` (default ``None``): Optional number of years of experience.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``technician_id``, ``employee_number``, ``name``, ``specialty``, ``pest_types_certified``, ``experience_years``, ``licenses``, ``license_expiry``, ``certifications``, ``city``, ``branch``, ``phone``, ``email``, ``service_vehicle``, ``equipment_skills``, ``languages``, ``rating``, ``reviews_count``, ``services_completed``, ``availability``, ``shift``, ``hourly_rate``, ``currency``, ``status``.

        Example:
        | ${result}= | Generate Pest Technician |
        """
        specialty = specialty or random.choice(self.PEST_TYPES)
        years = int(experience_years) if experience_years is not None else random.randint(1, 20)
        name = name or self._person()
        return {
            "technician_id": f"pct_{secrets.token_hex(4)}",
            "employee_number": f"PT-{random.randint(1000, 9999)}",
            "name": name,
            "specialty": specialty,
            "pest_types_certified": list(dict.fromkeys([specialty] + random.sample(self.PEST_TYPES, k=random.randint(1, 4)))),
            "experience_years": years,
            "licenses": random.sample(["Municipal Pest Control License", "Saudi Ministry of Health Approval", "Public Health Pesticide License", "Termite Specialist License", "Fumigation License"], k=random.randint(2, 4)),
            "license_expiry": (date.today() + timedelta(days=random.randint(-30, 900))).isoformat(),
            "certifications": random.sample(["IPM Certified", "Pesticide Safety", "First Aid", "Confined Space", "Working at Height", "Food Safety", "HACCP Pest Control"], k=random.randint(1, 4)),
            "city": city or random.choice(self.CITIES),
            "branch": random.choice(["Riyadh North", "Riyadh South", "Jeddah Central", "Dammam Branch", "Khobar Branch"]),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"technician_{secrets.token_hex(3)}@example.sa",
            "service_vehicle": random.choice(["Truck 1", "Truck 2", "Van 1", "Pickup 1", "Motorbike 1"]),
            "equipment_skills": random.sample(["ULV fogger", "Thermal fogger", "Bait stations", "Sprayer", "Termite injection", "Snake catcher", "Heat treatment", "Exclusion tools", "Fumigation chamber"], k=random.randint(3, 6)),
            "languages": random.sample(["Arabic", "English", "Urdu", "Hindi"], k=random.randint(1, 2)),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 800),
            "services_completed": random.randint(50, 4000),
            "availability": random.choice(["available", "available", "busy", "on_call", "on_leave", "inactive"]),
            "shift": random.choice(["Morning", "Afternoon", "Evening", "On Call 24/7", "Night"]),
            "hourly_rate": round(random.uniform(80, 250), 2),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "available", "inactive"]),
        }

    @keyword("Generate Pest Client")
    def generate_pest_client(self, name=None, property_type=None, city=None, status=None):
        """Generates a pest-control client with property, contact, service plan and preferences.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``client_id``, ``client_number``, ``name``, ``company_name``, ``property_type``, ``city``, ``district``, ``address``, ``property_size_sqm``, ``floors``, ``phone``, ``email``, ``contact_person``, ``service_plan``, ``plan_start_date``, ``plan_end_date``, ``preferred_visit_day``, ``preferred_time``, ``has_pets``, ``has_children``, ``pregnant_occupant``, ``allergies``, ``previous_provider``, ``contract_signed``, ``billing_cycle``, ``payment_method``, ``loyalty_years``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Pest Client |
        """
        property_type = property_type or random.choice(self.PROPERTY_TYPES)
        if property_type not in self.PROPERTY_TYPES:
            property_type = "Villa"
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        plan = random.choice(list(self.SERVICE_PLANS.keys()))
        return {
            "client_id": f"pcli_{secrets.token_hex(4)}",
            "client_number": f"PC-{random.randint(100000, 999999)}",
            "name": name,
            "company_name": random.choice(["Al Noor Restaurant", "Riyadh Cafe", "Green School", "Warehouse Co.", "Hotel Group"]) if property_type in ("Restaurant", "School", "Warehouse", "Hotel", "Factory") else None,
            "property_type": property_type,
            "city": city,
            "district": random.choice(["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel"]),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Corniche Road'])}, {city}",
            "property_size_sqm": random.randint(60, 5000),
            "floors": random.randint(1, 6),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"client_{secrets.token_hex(3)}@example.sa",
            "contact_person": self._person(),
            "service_plan": plan,
            "plan_start_date": (date.today() - timedelta(days=random.randint(1, 400))).isoformat(),
            "plan_end_date": (date.today() + timedelta(days=random.randint(1, 400))).isoformat(),
            "preferred_visit_day": random.choice(["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Saturday"]),
            "preferred_time": random.choice(["Morning", "Afternoon", "Evening"]),
            "has_pets": random.choice([False, False, True]),
            "has_children": random.choice([False, True]),
            "pregnant_occupant": random.choice([False, False, False, True]),
            "allergies": random.choice([None, None, "Asthma", "Pesticide sensitivity", "Food allergy"]),
            "previous_provider": random.choice(["None", "Competitor A", "Competitor B", "DIY treatment"]),
            "contract_signed": random.choice([True, True, False]),
            "billing_cycle": random.choice(["Monthly", "Quarterly", "Per Visit", "Annual"]),
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Bank Transfer", "Credit Card"]),
            "loyalty_years": random.randint(0, 10),
            "status": status or random.choice(["active", "active", "active", "new", "lead", "paused", "inactive"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 1200))),
        }

    @keyword("Generate Pest Inspection")
    def generate_pest_inspection(self, client=None, technician=None, inspection_date_days_from_now=None, status=None):
        """Generates a pest inspection with findings, affected areas, severity and recommended actions.

        Arguments:
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``inspection_date_days_from_now`` (default ``None``): Optional day offset from today for the inspection date.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_number``, ``client_id``, ``client_name``, ``company_name``, ``property_type``, ``city``, ``address``, ``inspection_date``, ``inspection_time``, ``duration_minutes``, ``technician_id``, ``technician_name``, ``inspection_type``, ``areas_inspected``, ``pests_found``, ``pests_count``, ``severity``, ``evidence_photos``, ``sanitation_rating``, ``structural_issues``, ``recommended_treatments``, ``recommended_service_plan``, ``estimate_amount``, ``estimate_valid_until``, ``follow_up_required``, ``follow_up_in_days``, ``client_present``, ``client_signature``, ``report_given``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pest Inspection |
        """
        client = client or self.generate_pest_client()
        technician = technician or self.generate_pest_technician()
        day = date.today() + timedelta(days=int(inspection_date_days_from_now) if inspection_date_days_from_now is not None else random.choice([-7, 0, 1, 2, 3, 5, 7]))
        pests_found = [self.generate_pest_profile(pest_type=pest_type) for pest_type in random.sample(self.PEST_TYPES, k=random.randint(1, 3))]
        return {
            "inspection_id": f"pcin_{secrets.token_hex(4)}",
            "inspection_number": f"INSP-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "company_name": client.get("company_name"),
            "property_type": client.get("property_type"),
            "city": client.get("city"),
            "address": client.get("address"),
            "inspection_date": day.isoformat(),
            "inspection_time": random.choice(["08:00", "09:00", "10:00", "11:00", "13:00", "15:00", "16:00"]),
            "duration_minutes": random.choice([20, 30, 45, 60, 90]),
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "inspection_type": random.choice(["Initial Inspection", "Routine Inspection", "Follow-Up Inspection", "Emergency Inspection", "Real Estate Inspection", "Food Safety Audit"]),
            "areas_inspected": random.sample(["Kitchen", "Bathrooms", "Bedrooms", "Living Room", "Store Room", "Garden", "Roof", "Drains", "Basement", "Parking", "Dining Area", "Warehouse", "Office", "Cafeteria"], k=random.randint(4, 10)),
            "pests_found": [{"pest_name": p["pest_name"], "infestation_level": p["infestation_level"], "habitation": p["habitation"]} for p in pests_found],
            "pests_count": len(pests_found),
            "severity": random.choice(["low", "low", "moderate", "high", "critical"]),
            "evidence_photos": random.randint(0, 15),
            "sanitation_rating": random.choice(["excellent", "good", "fair", "poor"]),
            "structural_issues": random.sample(["None", "Cracks in walls", "Broken window screens", "Leaking pipes", "Gaps under doors", "Holes in roof", "Unsealed storage"], k=random.randint(1, 3)),
            "recommended_treatments": random.sample(self.TREATMENT_TYPES, k=random.randint(1, 3)),
            "recommended_service_plan": random.choice(list(self.SERVICE_PLANS.keys())),
            "estimate_amount": round(random.uniform(200, 6000), 2),
            "estimate_valid_until": (day + timedelta(days=random.choice([7, 14, 30]))).isoformat(),
            "follow_up_required": random.choice([True, True, True, False]),
            "follow_up_in_days": random.choice([7, 14, 21, 30]),
            "client_present": random.choice([True, True, False]),
            "client_signature": random.choice([True, True, False]),
            "report_given": random.choice([True, True, False]),
            "status": status or random.choice(["scheduled", "scheduled", "completed", "completed", "completed", "submitted", "cancelled", "no_access"]),
            "notes": random.choice(["", "Client reported sightings at night", "Kitchen sanitation needs improvement", "Preventive treatment recommended", "Need to treat neighbor unit as precaution"]),
        }

    @keyword("Generate Pest Treatment")
    def generate_pest_treatment(self, client=None, technician=None, inspection=None, pest=None, treatment_type=None, treatment_days_from_now=None, status=None):
        """Generates a pest treatment with chemicals, areas, safety instructions, cost and status.

        Arguments:
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``inspection`` (default ``None``): Optional inspection dictionary used to link findings.
        - ``pest`` (default ``None``): Optional pest profile dictionary used to link pest data.
        - ``treatment_type`` (default ``None``): Optional treatment type override.
        - ``treatment_days_from_now`` (default ``None``): Optional day offset from today for the treatment date.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``treatment_id``, ``treatment_number``, ``client_id``, ``client_name``, ``company_name``, ``property_type``, ``city``, ``address``, ``inspection_id``, ``pest_name``, ``infestation_level``, ``treatment_type``, ``treatment_date``, ``start_time``, ``duration_minutes``, ``technician_id``, ``technician_name``, ``areas_treated``, ``chemicals``, ``application_method``, ``dosage``, ``volume_used_liters``, ``equipment_used``, ``odour_level``, ``safety_instructions``, ``children_safe_after_hours``, ``pets_safe_after_hours``, ``treatment_cost``, ``service_plan_covered``, ``payment_status``, ``currency``, ``warranty_days``, ``follow_up_required``, ``follow_up_date``, ``certificate_issued``, ``certificate_number``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pest Treatment |
        """
        client = client or self.generate_pest_client()
        technician = technician or self.generate_pest_technician()
        inspection = inspection or self.generate_pest_inspection(client=client, technician=technician)
        pest = pest or self.generate_pest_profile(pest_type=random.choice(self.PEST_TYPES))
        treatment_type = treatment_type or random.choice(pest.get("recommended_treatments", self.TREATMENT_TYPES))
        if treatment_type not in self.TREATMENT_TYPES:
            treatment_type = random.choice(self.TREATMENT_TYPES)
        day = date.today() + timedelta(days=int(treatment_days_from_now) if treatment_days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7]))
        duration = random.choice([30, 45, 60, 90, 120, 180])
        chemicals = random.sample(["Pyrethroid emulsion", "Fipronil gel", "Imidacloprid bait", "Borate termiticide", "Larvicide granules", "Permethrin", "Deltamethrin", "Abamectin gel", "Biological larvicide", "Rodenticide block"], k=random.randint(1, 3))
        return {
            "treatment_id": f"pctr_{secrets.token_hex(4)}",
            "treatment_number": f"TRT-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "company_name": client.get("company_name"),
            "property_type": client.get("property_type"),
            "city": client.get("city"),
            "address": client.get("address"),
            "inspection_id": inspection.get("inspection_id"),
            "pest_name": pest.get("pest_name"),
            "infestation_level": pest.get("infestation_level"),
            "treatment_type": treatment_type,
            "treatment_date": day.isoformat(),
            "start_time": random.choice(["08:00", "09:00", "10:00", "13:00", "15:00", "17:00", "20:00"]),
            "duration_minutes": duration,
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "areas_treated": random.sample(["Kitchen", "Bathrooms", "Bedrooms", "Store Room", "Garden", "Drains", "Roof", "Basement", "Warehouse", "Cafeteria", "Perimeter"], k=random.randint(2, 6)),
            "chemicals": chemicals,
            "application_method": random.choice(["Spray", "Gel bait", "Bait stations", "Fogging", "Fumigation", "Injection", "Dusting", "Heat treatment"]),
            "dosage": random.choice(["5 ml/L", "10 ml/L", "50 g/m2", "2 g/m2", "1 station/10m2", "1 bait/5m2", "200 g per meter"]),
            "volume_used_liters": round(random.uniform(0.5, 40), 2),
            "equipment_used": random.sample(["ULV fogger", "Backpack sprayer", "Co2 sprayer", "Bait gun", "Thermal fogger", "Termite rods", "Rodent traps"], k=random.randint(1, 3)),
            "odour_level": random.choice(["none", "low", "low", "moderate"]),
            "safety_instructions": random.sample(["Vacate premises for 2 hours", "Cover food and utensils", "Keep pets away", "Do not mop for 24 hours", "Ventilate after treatment", "Avoid contact with treated surfaces", "Wash hands after handling"], k=random.randint(2, 5)),
            "children_safe_after_hours": random.choice([2, 2, 4, 6, 24]),
            "pets_safe_after_hours": random.choice([2, 4, 4, 6, 24]),
            "treatment_cost": round(random.uniform(150, 4500), 2),
            "service_plan_covered": random.choice([False, False, True]),
            "payment_status": random.choice(["paid", "paid", "pending", "invoiced", "covered_by_plan"]),
            "currency": "SAR",
            "warranty_days": random.choice([0, 14, 30, 45, 60, 90, 180]),
            "follow_up_required": random.choice([True, True, True, False]),
            "follow_up_date": (day + timedelta(days=random.choice([7, 14, 30]))).isoformat() if random.random() < 0.7 else None,
            "certificate_issued": random.choice([True, True, False]),
            "certificate_number": f"PCERT-{random.randint(100000, 999999)}" if random.random() < 0.7 else None,
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "in_progress", "completed", "completed", "completed", "cancelled", "failed"]),
            "notes": random.choice(["", "No odour complaint", "Client requested evening appointment", "Pets moved outside", "Treated affected rooms only"]),
        }

    @keyword("Generate Pest Service Plan")
    def generate_pest_service_plan(self, client=None, plan=None, start_days_ago=None, status=None):
        """Generates a pest-control service contract with plan, visits, pricing, warranty and status.

        Arguments:
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``start_days_ago`` (default ``None``): Optional number of days before today when the record started.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_number``, ``client_id``, ``client_name``, ``property_type``, ``city``, ``plan``, ``visits_included``, ``visits_completed``, ``visits_remaining``, ``price``, ``currency``, ``billing_frequency``, ``start_date``, ``end_date``, ``days_until_expiry``, ``warranty_months``, ``renewal_reminder_days``, ``auto_renew``, ``payment_method``, ``payment_status``, ``discount_percent``, ``signed_contract``, ``emergency_callouts_included``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pest Service Plan |
        """
        client = client or self.generate_pest_client()
        plan = plan or client.get("service_plan", random.choice(list(self.SERVICE_PLANS.keys())))
        if plan not in self.SERVICE_PLANS:
            plan = "Quarterly"
        visits_count, warranty_months = self.SERVICE_PLANS[plan]
        price_map = {"One-Time": 350, "Quarterly": 1200, "Bi-Monthly": 1800, "Monthly": 2800, "Annual": 3500, "Commercial Weekly": 15000, "Termite 5-Year": 4500, "Bed Bug 3-Visit": 1800}
        price = float(price_map.get(plan, 1200))
        start = date.today() - timedelta(days=int(start_days_ago) if start_days_ago is not None else random.randint(0, 300))
        duration_days = 365 if "Monthly" in plan or "Quarterly" in plan or "Annual" in plan or "Commercial" in plan or "5-Year" in plan or "Bi-Monthly" in plan else 30
        end = start + timedelta(days=duration_days)
        return {
            "plan_id": f"pcp_{secrets.token_hex(4)}",
            "plan_number": f"PLAN-{random.randint(100000, 999999)}",
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "property_type": client.get("property_type"),
            "city": client.get("city"),
            "plan": plan,
            "visits_included": visits_count,
            "visits_completed": random.randint(0, max(1, visits_count)),
            "visits_remaining": max(0, visits_count - random.randint(0, visits_count)),
            "price": price,
            "currency": "SAR",
            "billing_frequency": "Monthly" if plan == "Monthly" else ("Weekly" if "Weekly" in plan else ("Annual" if plan == "Annual" else "One-Time")),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_until_expiry": (end - date.today()).days,
            "warranty_months": warranty_months,
            "renewal_reminder_days": random.choice([7, 14, 30]),
            "auto_renew": random.choice([True, True, False]),
            "payment_method": client.get("payment_method", random.choice(["Mada", "Apple Pay", "Cash", "Bank Transfer"])),
            "payment_status": random.choice(["paid", "paid", "pending", "overdue"]),
            "discount_percent": random.choice([0, 0, 5, 10, 15]),
            "signed_contract": random.choice([True, True, False]),
            "emergency_callouts_included": "Commercial" in plan or plan == "Annual" or random.choice([False, False, True]),
            "status": status or ("active" if end >= date.today() else random.choice(["expired", "cancelled", "pending_renewal"])),
            "notes": random.choice(["", "Auto-renew enabled", "Includes 2 emergency callouts", "Downgrade requested", "Customer happy with service"]),
        }

    @keyword("Generate Treatment Follow-Up")
    def generate_treatment_followup(self, treatment=None, client=None, days_after_treatment=None, status=None):
        """Generates a treatment follow-up with effectiveness, pest activity and retreatment decision.

        Arguments:
        - ``treatment`` (default ``None``): Optional treatment dictionary used to link follow-up or invoice fields.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``days_after_treatment`` (default ``None``): Optional number of days after treatment for the follow-up.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``followup_id``, ``followup_number``, ``treatment_id``, ``treatment_number``, ``client_id``, ``client_name``, ``city``, ``pest_name``, ``treatment_date``, ``followup_date``, ``days_after_treatment``, ``technician_name``, ``visit_type``, ``pest_activity_found``, ``live_pests_seen``, ``new_pests_seen``, ``treatment_effective``, ``client_satisfaction_rating``, ``retreatment_required``, ``retreatment_scheduled_date``, ``warranty_claim``, ``additional_charges``, ``currency``, ``client_feedback``, ``status``.

        Example:
        | ${result}= | Generate Treatment Follow-Up |
        """
        treatment = treatment or self.generate_pest_treatment()
        day = date.today() + timedelta(days=int(days_after_treatment) if days_after_treatment is not None else random.choice([1, 3, 7, 14, 30]))
        pest_activity = random.choice(["none", "none", "none", "low", "moderate", "high"])
        effective = pest_activity in ("none", "low") and random.choice([True, True])
        return {
            "followup_id": f"pcfu_{secrets.token_hex(4)}",
            "followup_number": f"FU-{random.randint(100000, 999999)}",
            "treatment_id": treatment.get("treatment_id"),
            "treatment_number": treatment.get("treatment_number"),
            "client_id": (client or {}).get("client_id") or treatment.get("client_id"),
            "client_name": (client or {}).get("name") or treatment.get("client_name"),
            "city": treatment.get("city"),
            "pest_name": treatment.get("pest_name"),
            "treatment_date": treatment.get("treatment_date"),
            "followup_date": day.isoformat(),
            "days_after_treatment": int(days_after_treatment) if days_after_treatment is not None else (day - date.fromisoformat(str(treatment.get("treatment_date", date.today().isoformat()))[:10])).days,
            "technician_name": self._person(),
            "visit_type": random.choice(["Phone Follow-Up", "On-site Inspection", "Re-treatment Visit", "Client Feedback"]),
            "pest_activity_found": pest_activity,
            "live_pests_seen": pest_activity not in ("none", "low"),
            "new_pests_seen": random.choice([False, False, False, True]),
            "treatment_effective": effective,
            "client_satisfaction_rating": random.randint(3, 5) if effective else random.randint(1, 3),
            "retreatment_required": not effective,
            "retreatment_scheduled_date": (day + timedelta(days=random.choice([1, 2, 3, 7]))).isoformat() if not effective else None,
            "warranty_claim": not effective and random.choice([True, False]),
            "additional_charges": 0.0 if effective or random.random() < 0.5 else round(random.uniform(100, 800), 2),
            "currency": "SAR",
            "client_feedback": random.choice(["", "Very pleased with service", "Saw pest activity again", "No more issues", "Technician was professional", "Odour was strong"]),
            "status": status or ("no_issue" if effective else random.choice(["completed", "needs_retreatment", "scheduled", "cancelled"])),
        }

    @keyword("Generate Pest Control Invoice")
    def generate_pest_control_invoice(self, client=None, treatment=None, plan=None, discount_percent=None, status=None):
        """Generates a pest-control invoice with service lines, discount, VAT and payment.

        Arguments:
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``treatment`` (default ``None``): Optional treatment dictionary used to link follow-up or invoice fields.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``client_id``, ``client_name``, ``company_name``, ``city``, ``lines``, ``subtotal``, ``discount_percent``, ``discount``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``issue_date``, ``due_date``, ``payment_method``, ``payment_status``, ``service_date``, ``technician_name``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pest Control Invoice |
        """
        client = client or self.generate_pest_client()
        lines = []
        if plan:
            lines.append({"description": f"{plan} pest control service plan", "quantity": 1, "unit_price": float(random.choice([350, 1200, 1800, 2800, 3500])), "line_total": 0.0})
        elif treatment:
            lines.append({"description": f"{treatment.get('treatment_type')} treatment for {treatment.get('pest_name')}", "quantity": 1, "unit_price": float(treatment.get("treatment_cost", 500)), "line_total": 0.0})
        else:
            for desc, cost in random.sample([("Pest inspection", 150), ("General spray treatment", 450), ("Gel baiting - kitchen", 300), ("Termite bait stations", 1200), ("Rodent proofing", 600), ("Follow-up visit", 200)], k=random.randint(1, 3)):
                lines.append({"description": desc, "quantity": 1, "unit_price": float(cost), "line_total": 0.0})
        for line in lines:
            line["line_total"] = round(line["quantity"] * line["unit_price"], 2)
        subtotal = round(sum(line["line_total"] for line in lines), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0, 15.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = total if random.choice([True, True, False]) else 0.0
        today = date.today()
        return {
            "invoice_id": f"pciv_{secrets.token_hex(5)}",
            "invoice_number": f"PCI-{today.year}-{random.randint(10000, 99999)}",
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "company_name": client.get("company_name"),
            "city": client.get("city"),
            "lines": lines,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(total - paid, 2),
            "currency": "SAR",
            "issue_date": today.isoformat(),
            "due_date": (today + timedelta(days=random.choice([0, 7, 14, 30]))).isoformat(),
            "payment_method": client.get("payment_method", random.choice(["Mada", "Apple Pay", "Cash", "Bank Transfer", "Credit Card"])),
            "payment_status": "paid" if paid >= total else random.choice(["unpaid", "pending", "partial"]),
            "service_date": (today - timedelta(days=random.randint(0, 10))).isoformat(),
            "technician_name": self._person(),
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Warranty 90 days", "Includes 1 follow-up", "Thank you for choosing us", "Service plan member"]),
        }
