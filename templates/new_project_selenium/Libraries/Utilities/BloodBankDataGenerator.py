import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class BloodBankDataGenerator:
    """
    Robot Framework library for blood-bank/transfusion test data: donors,
    donations, blood units, inventory, hospital requests, crossmatching and
    transfusion records.

    Examples:
    | ${donor}= | Generate Blood Donor | blood_type="O-" |
    | ${donation}= | Generate Blood Donation | donor=${donor} |
    | ${unit}= | Generate Blood Unit | donation=${donation} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    BLOOD_TYPES = ["O-", "O+", "A-", "A+", "B-", "B+", "AB-", "AB+"]
    COMPONENTS = ["Whole Blood", "Packed Red Blood Cells", "Fresh Frozen Plasma", "Platelets", "Cryoprecipitate", "Granulocytes", "Plasma", "Cord Blood"]
    DONOR_TYPES = ["Voluntary", "Voluntary", "Returning", "Family Replacement", "Directed", "Apheresis", "Autologous"]
    DONATION_STATUSES = ["registered", "screening", "eligible", "donated", "donated", "deferred", "rejected", "no_show"]
    SCREENING_RESULTS = ["passed", "passed", "passed", "passed", "deferred_low_hemoglobin", "deferred_blood_pressure", "deferred_recent_travel", "deferred_medication", "failed_infectious_marker"]
    UNIT_STATUSES = ["quarantined", "testing", "available", "available", "available", "reserved", "crossmatched", "issued", "transfused", "expired", "discarded", "recalled"]
    URGENCY = ["routine", "routine", "urgent", "urgent", "emergency", "massive_transfusion"]
    REQUEST_STATUSES = ["submitted", "under_review", "approved", "crossmatching", "allocated", "issued", "transfused", "transfused", "partially_fulfilled", "cancelled", "rejected"]
    HOSPITALS = ["King Fahd Medical City", "King Saud University Hospital", "Riyadh Central Hospital", "Jeddah General Hospital", "Dammam Medical Center", "Soliman Fakeeh Hospital", "Al Noor Specialist Hospital"]
    WARDS = ["Emergency", "ICU", "Operating Room", "Maternity", "Pediatrics", "Oncology", "Cardiology", "Surgery", "Internal Medicine", "Trauma", "Neonatal ICU"]
    DEFERRAL_REASONS = ["Low hemoglobin", "Low blood pressure", "High blood pressure", "Recent travel to malaria area", "Recent surgery", "Pregnancy", "Recent tattoo/piercing", "Fever or infection", "Antibiotic use", "Underweight", "Low platelet count", "Recent vaccination"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]
    REACTIONS = ["None", "None", "None", "None", "Mild febrile reaction", "Mild allergic reaction", "Urticaria", "Tachycardia", "Hypotension", "Chills", "Hemolytic reaction", "TRALI"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(BloodBankDataGenerator.FIRST_NAMES)} {random.choice(BloodBankDataGenerator.LAST_NAMES)}"

    @keyword("Get Blood Types")
    def get_blood_types(self):
        """Returns supported ABO/Rh blood types.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Blood Types |
        """
        return list(self.BLOOD_TYPES)

    @keyword("Get Blood Components")
    def get_blood_components(self):
        """Returns supported blood component types.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Blood Components |
        """
        return list(self.COMPONENTS)

    @keyword("Generate Blood Donor")
    def generate_blood_donor(self, name=None, blood_type=None, gender=None, age=None, city=None, status=None):
        """Generates a blood donor profile with blood type, eligibility, history, contact and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``blood_type`` (default ``None``): Optional ABO/Rh blood type override (for example ``O-``).
        - ``gender`` (default ``None``): Optional gender override (``male`` or ``female``).
        - ``age`` (default ``None``): Optional age in years.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``donor_id``, ``donor_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``blood_type``, ``rh_factor``, ``national_id``, ``phone``, ``email``, ``city``, ``donor_type``, ``weight_kg``, ``hemoglobin_g_dl``, ``blood_pressure``, ``pulse_bpm``, ``temperature_c``, ``eligible``, ``deferral_reason``, ``last_donation_date``, ``last_donation_type``, ``total_donations``, ``lifetime_donations``, ``next_eligible_date``, ``days_until_eligible``, ``preferred_center``, ``notifications_opt_in``, ``emergency_donor_list``, ``rare_type``, ``infectious_screening_last``, ``status``.

        Example:
        | ${result}= | Generate Blood Donor |
        """
        gender = gender or random.choice(["male", "female"])
        blood_type = blood_type or random.choice(self.BLOOD_TYPES)
        if blood_type not in self.BLOOD_TYPES:
            blood_type = "O+"
        age = int(age) if age is not None else random.randint(18, 65)
        name = name or self._person()
        last_donation = date.today() - timedelta(days=random.choice([0, 5, 30, 60, 90, 120, 180, 365, 730])) if random.random() < 0.7 else None
        next_eligible = (last_donation + timedelta(days=random.choice([56, 90, 120]))) if last_donation else date.today()
        return {
            "donor_id": f"don_{secrets.token_hex(4)}",
            "donor_number": f"D-{random.randint(100000, 999999)}",
            "name": name,
            "gender": gender,
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 364))).isoformat(),
            "blood_type": blood_type,
            "rh_factor": "Negative" if blood_type.endswith("-") else "Positive",
            "national_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"donor_{secrets.token_hex(3)}@example.sa",
            "city": city or random.choice(self.CITIES),
            "donor_type": random.choice(self.DONOR_TYPES),
            "weight_kg": round(random.uniform(50, 115), 1),
            "hemoglobin_g_dl": round(random.uniform(11.5, 17.5), 1),
            "blood_pressure": f"{random.randint(105, 140)}/{random.randint(65, 90)}",
            "pulse_bpm": random.randint(55, 100),
            "temperature_c": round(random.uniform(36.3, 37.3), 1),
            "eligible": random.choice([True, True, True, False]),
            "deferral_reason": random.choice(self.DEFERRAL_REASONS) if random.random() < 0.15 else None,
            "last_donation_date": last_donation.isoformat() if last_donation else None,
            "last_donation_type": random.choice(self.COMPONENTS) if last_donation else None,
            "total_donations": random.randint(0, 80),
            "lifetime_donations": random.randint(0, 100),
            "next_eligible_date": next_eligible.isoformat(),
            "days_until_eligible": (next_eligible - date.today()).days,
            "preferred_center": random.choice(["Riyadh Blood Bank", "Jeddah Blood Center", "Dammam Blood Bank", "Mobile Donation Bus", "Hospital Blood Bank"]),
            "notifications_opt_in": random.choice([True, True, False]),
            "emergency_donor_list": blood_type in ("O-", "O+") and random.choice([True, False]),
            "rare_type": blood_type in ("AB-", "A-", "B-"),
            "infectious_screening_last": random.choice(["clear", "clear", "clear", "pending"]),
            "status": status or random.choice(["active", "active", "active", "eligible", "temporarily_deferred", "permanently_deferred", "inactive"]),
        }

    @keyword("Generate Blood Donation")
    def generate_blood_donation(self, donor=None, donation_date=None, component=None, volume_ml=None, status=None):
        """Generates a blood donation record with screening, vitals, bag, volume and status.

        Arguments:
        - ``donor`` (default ``None``): Optional donor dictionary used to link donation fields.
        - ``donation_date`` (default ``None``): Optional donation date override (ISO date).
        - ``component`` (default ``None``): Optional blood component override.
        - ``volume_ml`` (default ``None``): Optional blood unit volume in millilitres.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``donation_id``, ``donation_number``, ``donor_id``, ``donor_number``, ``donor_name``, ``blood_type``, ``donor_type``, ``donation_date``, ``donation_time``, ``center``, ``city``, ``component``, ``volume_ml``, ``bag_number``, ``bag_lot``, ``screening_result``, ``eligible``, ``deferral_reason``, ``hemoglobin_g_dl``, ``blood_pressure``, ``pulse_bpm``, ``weight_kg``, ``temperature_c``, ``collection_duration_minutes``, ``phlebotomist``, ``adverse_reaction``, ``pre_donation_snack``, ``post_donation_refreshments``, ``donor_certificate_issued``, ``next_eligible_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Blood Donation |
        """
        donor = donor or self.generate_blood_donor()
        component = component or random.choice(self.COMPONENTS)
        if component not in self.COMPONENTS:
            component = "Whole Blood"
        day = date.fromisoformat(str(donation_date)[:10]) if donation_date else date.today() - timedelta(days=random.randint(0, 30))
        volume = int(volume_ml) if volume_ml is not None else (random.choice([200, 250, 450, 500]) if component == "Whole Blood" else random.choice([150, 200, 250, 300, 400]))
        screening = random.choice(self.SCREENING_RESULTS)
        passed = screening == "passed"
        bag_number = f"BAG-{random.randint(100000, 999999)}"
        return {
            "donation_id": f"dnt_{secrets.token_hex(4)}",
            "donation_number": f"DN-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "donor_id": donor.get("donor_id"),
            "donor_number": donor.get("donor_number"),
            "donor_name": donor.get("name"),
            "blood_type": donor.get("blood_type", random.choice(self.BLOOD_TYPES)),
            "donor_type": donor.get("donor_type", random.choice(self.DONOR_TYPES)),
            "donation_date": day.isoformat(),
            "donation_time": random.choice(["08:00", "09:00", "10:00", "11:00", "13:00", "14:00", "15:00", "17:00"]),
            "center": random.choice(["Riyadh Blood Bank", "King Fahd Blood Center", "Jeddah Blood Center", "Dammam Blood Bank", "Mobile Donation Bus", "Hospital Blood Bank"]),
            "city": donor.get("city", random.choice(self.CITIES)),
            "component": component,
            "volume_ml": volume,
            "bag_number": bag_number,
            "bag_lot": f"LOT-{random.randint(10000, 99999)}",
            "screening_result": screening,
            "eligible": passed,
            "deferral_reason": random.choice(self.DEFERRAL_REASONS) if not passed else None,
            "hemoglobin_g_dl": donor.get("hemoglobin_g_dl", round(random.uniform(11.5, 17.5), 1)),
            "blood_pressure": donor.get("blood_pressure", f"{random.randint(105, 140)}/{random.randint(65, 90)}"),
            "pulse_bpm": donor.get("pulse_bpm", random.randint(55, 100)),
            "weight_kg": donor.get("weight_kg", round(random.uniform(50, 110), 1)),
            "temperature_c": donor.get("temperature_c", round(random.uniform(36.3, 37.3), 1)),
            "collection_duration_minutes": random.randint(4, 15) if passed else None,
            "phlebotomist": self._person() if passed else None,
            "adverse_reaction": random.choice(["None", "None", "None", "None", "Dizziness", "Fainting", "Hematoma", "Nausea"]),
            "pre_donation_snack": random.choice([True, True, False]),
            "post_donation_refreshments": random.choice([True, True, False]),
            "donor_certificate_issued": passed and random.choice([True, True, False]),
            "next_eligible_date": (day + timedelta(days=random.choice([56, 90, 120]))).isoformat() if passed else None,
            "status": status or ("donated" if passed else random.choice(["deferred", "rejected", "registered", "screening"])),
            "notes": random.choice(["", "First-time donor", "Regular donor", "Donor felt dizzy after donation", "Apheresis procedure completed"]),
        }

    @keyword("Generate Blood Unit")
    def generate_blood_unit(self, donation=None, component=None, blood_type=None, status=None, storage_days_ago=None):
        """Generates a blood unit with barcode, component, storage, expiry, tests and status.

        Arguments:
        - ``donation`` (default ``None``): Optional donation dictionary used to link unit fields.
        - ``component`` (default ``None``): Optional blood component override.
        - ``blood_type`` (default ``None``): Optional ABO/Rh blood type override (for example ``O-``).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``storage_days_ago`` (default ``None``): Optional number of days the blood unit has already been in storage.

        Returns:
        Dictionary with keys: ``unit_id``, ``unit_number``, ``barcode``, ``donation_id``, ``donation_number``, ``donor_id``, ``blood_type``, ``component``, ``volume_ml``, ``collection_date``, ``processed_date``, ``expiry_date``, ``shelf_life_days``, ``days_until_expiry``, ``storage_location``, ``storage_temperature_c``, ``infectious_testing``, ``nucleic_acid_test``, ``antibody_screen``, ``irradiated``, ``leukoreduced``, ``washed``, ``tested``, ``released``, ``reserved_for``, ``reserved_until``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Blood Unit |
        """
        donation = donation or self.generate_blood_donation()
        component = component or donation.get("component", random.choice(self.COMPONENTS))
        if component not in self.COMPONENTS:
            component = "Packed Red Blood Cells"
        blood_type = blood_type or donation.get("blood_type", random.choice(self.BLOOD_TYPES))
        if blood_type not in self.BLOOD_TYPES:
            blood_type = "O+"
        collected = date.today() - timedelta(days=int(storage_days_ago) if storage_days_ago is not None else random.randint(0, 28))
        shelf_days = {"Whole Blood": 35, "Packed Red Blood Cells": 42, "Fresh Frozen Plasma": 365, "Platelets": 5, "Cryoprecipitate": 365, "Plasma": 365, "Cord Blood": 3650}.get(component, 42)
        expiry = collected + timedelta(days=shelf_days)
        status_default = "expired" if expiry < date.today() else random.choice(self.UNIT_STATUSES)
        return {
            "unit_id": f"bun_{secrets.token_hex(4)}",
            "unit_number": f"BU-{collected.year}-{random.randint(100000, 999999)}",
            "barcode": f"BB{random.randint(100000000000, 999999999999)}",
            "donation_id": donation.get("donation_id"),
            "donation_number": donation.get("donation_number"),
            "donor_id": donation.get("donor_id"),
            "blood_type": blood_type,
            "component": component,
            "volume_ml": donation.get("volume_ml", random.choice([200, 250, 300, 450, 500])),
            "collection_date": collected.isoformat(),
            "processed_date": (collected + timedelta(days=random.randint(0, 1))).isoformat(),
            "expiry_date": expiry.isoformat(),
            "shelf_life_days": shelf_days,
            "days_until_expiry": (expiry - date.today()).days,
            "storage_location": random.choice(["Blood Bank Fridge 1", "Blood Bank Fridge 2", "Platelet Agitator 1", "Freezer -30C", "Plasma Freezer 1", "Cord Blood Tank", "Quarantine Fridge", "Issued Area"]),
            "storage_temperature_c": -30.0 if component in ("Fresh Frozen Plasma", "Cryoprecipitate", "Plasma") else (22.0 if component in ("Platelets", "Whole Blood") else 4.0),
            "infectious_testing": {"hiv": random.choice(["negative", "negative", "negative", "negative", "pending"]), "hbv": random.choice(["negative", "negative", "negative", "negative", "pending"]), "hcv": random.choice(["negative", "negative", "negative", "negative", "pending"]), "syphilis": random.choice(["negative", "negative", "negative", "negative", "pending"]), "malaria": random.choice(["negative", "negative", "negative", "pending"])},
            "nucleic_acid_test": random.choice(["negative", "negative", "negative", "pending"]),
            "antibody_screen": random.choice(["negative", "negative", "negative", "positive", "pending"]),
            "irradiated": random.choice([False, False, True]),
            "leukoreduced": component in ("Packed Red Blood Cells", "Platelets") and random.choice([True, True, False]),
            "washed": random.choice([False, False, False, True]),
            "tested": random.choice([True, True, False]),
            "released": random.choice([True, True, False]),
            "reserved_for": random.choice([None, None, None, f"REQ-{random.randint(10000, 99999)}", f"Patient {self._person()}"]),
            "reserved_until": (date.today() + timedelta(days=random.randint(1, 5))).isoformat() if random.random() < 0.3 else None,
            "status": status or status_default,
            "notes": random.choice(["", "Rare O negative", "Autologous unit", "Directed donation", "Platelet agitator checked", "Irradiated for oncology patient"]),
        }

    @keyword("Generate Transfusion Request")
    def generate_transfusion_request(self, patient_name=None, blood_type=None, component=None, units_required=None, urgency=None, status=None):
        """Generates a blood transfusion request with patient, indication, units, urgency and status.

        Arguments:
        - ``patient_name`` (default ``None``): Optional patient name override.
        - ``blood_type`` (default ``None``): Optional ABO/Rh blood type override (for example ``O-``).
        - ``component`` (default ``None``): Optional blood component override.
        - ``units_required`` (default ``None``): Optional number of blood units requested.
        - ``urgency`` (default ``None``): Optional transfusion urgency override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``request_id``, ``request_number``, ``patient_id``, ``patient_name``, ``patient_age``, ``patient_gender``, ``blood_type``, ``component``, ``units_required``, ``units_allocated``, ``units_issued``, ``urgency``, ``indication``, ``hospital``, ``ward``, ``room``, ``requesting_physician``, ``contact_number``, ``requested_at``, ``required_by``, ``minutes_to_required``, ``transfusion_history``, ``previous_transfusions_count``, ``pregnancy_history``, ``antibody_history``, ``special_requirements``, ``pre_transfusion_hb_g_dl``, ``crossmatch_required``, ``patient_consent``, ``valid_blood_group_confirmed``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Transfusion Request |
        """
        patient_name = patient_name or self._person()
        blood_type = blood_type or random.choice(self.BLOOD_TYPES)
        if blood_type not in self.BLOOD_TYPES:
            blood_type = "O+"
        component = component or random.choice(["Packed Red Blood Cells", "Packed Red Blood Cells", "Fresh Frozen Plasma", "Platelets", "Cryoprecipitate", "Whole Blood"])
        if component not in self.COMPONENTS:
            component = "Packed Red Blood Cells"
        units = int(units_required) if units_required is not None else random.choice([1, 1, 2, 2, 3, 4, 6, 10])
        urgency = urgency or random.choice(self.URGENCY)
        if urgency not in self.URGENCY:
            urgency = "routine"
        requested = self._now() - timedelta(minutes=random.randint(5, 720))
        required_by = requested + timedelta(minutes={"routine": random.randint(120, 1440), "urgent": random.randint(30, 120), "emergency": random.randint(10, 30), "massive_transfusion": random.randint(5, 20)}.get(urgency, 120))
        return {
            "request_id": f"trq_{secrets.token_hex(5)}",
            "request_number": f"REQ-{requested.year}-{random.randint(100000, 999999)}",
            "patient_id": f"PAT-{random.randint(100000, 999999)}",
            "patient_name": patient_name,
            "patient_age": random.randint(1, 90),
            "patient_gender": random.choice(["male", "female"]),
            "blood_type": blood_type,
            "component": component,
            "units_required": units,
            "units_allocated": 0,
            "units_issued": 0,
            "urgency": urgency,
            "indication": random.choice(["Acute anemia", "Surgery blood loss", "Trauma hemorrhage", "Thrombocytopenia", "Coagulopathy", "Cancer anemia", "Postpartum hemorrhage", "GI bleeding", "Sickle cell crisis", "Exchange transfusion"]),
            "hospital": random.choice(self.HOSPITALS),
            "ward": random.choice(self.WARDS),
            "room": f"{random.randint(100, 999)}",
            "requesting_physician": f"Dr. {self._person()}",
            "contact_number": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "requested_at": self._iso(requested),
            "required_by": self._iso(required_by),
            "minutes_to_required": int((required_by - requested).total_seconds() // 60),
            "transfusion_history": random.choice([False, False, True]),
            "previous_transfusions_count": random.randint(0, 15),
            "pregnancy_history": random.choice(["N/A", "Yes", "No"]),
            "antibody_history": random.choice(["None", "None", "Anti-D", "Anti-K", "Unknown"]),
            "special_requirements": random.sample(["Irradiated", "Leukoreduced", "CMV negative", "Washed", "Pediatric split", "None"], k=random.randint(1, 2)),
            "pre_transfusion_hb_g_dl": round(random.uniform(4.5, 10.5), 1),
            "crossmatch_required": component in ("Whole Blood", "Packed Red Blood Cells"),
            "patient_consent": random.choice([True, True, True, False]),
            "valid_blood_group_confirmed": random.choice([True, True, False]),
            "status": status or random.choice(self.REQUEST_STATUSES),
            "notes": random.choice(["", "Patient stable", "Patient unstable - hypotension", "Check antibody screen", "Urgent theatre request"]),
        }

    @keyword("Generate Blood Inventory Summary")
    def generate_blood_inventory_summary(self, center=None, report_date=None):
        """Generates a blood-bank inventory summary with stock by blood type, components and expiry risk.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``report_date`` (default ``None``): Optional report date override (ISO date).

        Returns:
        Dictionary with keys: ``summary_id``, ``report_number``, ``center``, ``city``, ``report_date``, ``report_time``, ``total_units``, ``total_units_by_blood_type``, ``total_units_by_component``, ``available_units``, ``reserved_units``, ``quarantined_units``, ``expiring_in_7_days``, ``expired_units``, ``o_negative_units``, ``platelets_units``, ``plasma_units``, ``critical_shortages``, ``low_stock_types``, ``requests_today``, ``requests_fulfilled``, ``requests_pending``, ``discarded_units``, ``units_received_today``, ``units_issued_today``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Blood Inventory Summary |
        """
        center = center or random.choice(["Riyadh Blood Bank", "Jeddah Blood Center", "Dammam Blood Bank", "King Fahd Blood Center", "Central Blood Bank"])
        day = date.fromisoformat(str(report_date)[:10]) if report_date else date.today()
        stock = {}
        total_units = 0
        for bt in self.BLOOD_TYPES:
            units = random.randint(0, 80)
            stock[bt] = units
            total_units += units
        components = {comp: random.randint(0, max(1, total_units // 2)) for comp in random.sample(self.COMPONENTS, k=random.randint(3, 6))}
        return {
            "summary_id": f"binv_{secrets.token_hex(4)}",
            "report_number": f"BIS-{day.year}-{random.randint(10000, 99999)}",
            "center": center,
            "city": random.choice(self.CITIES),
            "report_date": day.isoformat(),
            "report_time": random.choice(["06:00", "12:00", "18:00"]),
            "total_units": total_units,
            "total_units_by_blood_type": stock,
            "total_units_by_component": components,
            "available_units": int(total_units * random.uniform(0.7, 0.95)),
            "reserved_units": int(total_units * random.uniform(0.05, 0.2)),
            "quarantined_units": int(total_units * random.uniform(0.0, 0.08)),
            "expiring_in_7_days": random.randint(0, max(1, total_units // 5)),
            "expired_units": random.randint(0, max(1, total_units // 20)),
            "o_negative_units": stock.get("O-", 0),
            "platelets_units": random.randint(0, 40),
            "plasma_units": random.randint(0, 120),
            "critical_shortages": [bt for bt, count in stock.items() if count < 5],
            "low_stock_types": [bt for bt, count in stock.items() if 5 <= count < 15],
            "requests_today": random.randint(5, 80),
            "requests_fulfilled": random.randint(0, 80),
            "requests_pending": random.randint(0, 10),
            "discarded_units": random.randint(0, 8),
            "units_received_today": random.randint(0, 50),
            "units_issued_today": random.randint(0, 45),
            "status": random.choice(["adequate", "adequate", "adequate", "low_stock", "critical_stock", "surplus"]),
            "notes": random.choice(["", "O negative below par level", "Platelet stock declining", "Massive transfusion protocol active", "Mobile blood drive scheduled"]),
        }

    @keyword("Generate Blood Request Allocation")
    def generate_blood_request_allocation(self, request=None, unit=None, status=None):
        """Generates a unit allocation for a transfusion request with crossmatch and issue data.

        Arguments:
        - ``request`` (default ``None``): Optional transfusion request dictionary used to link allocation/record fields.
        - ``unit`` (default ``None``): Optional storage unit dictionary used to link fields.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``allocation_id``, ``allocation_number``, ``request_id``, ``request_number``, ``patient_name``, ``patient_blood_type``, ``unit_id``, ``unit_number``, ``unit_barcode``, ``unit_blood_type``, ``component``, ``crossmatch_result``, ``crossmatch_method``, ``allocated_at``, ``allocated_by``, ``reserved_until``, ``issued``, ``issued_at``, ``issued_by``, ``received_by``, ``transport_box_number``, ``shelf_life_at_issue_days``, ``special_requirements_met``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Blood Request Allocation |
        """
        request = request or self.generate_transfusion_request()
        unit = unit or self.generate_blood_unit(component=request.get("component"), blood_type=request.get("blood_type"))
        crossmatch = random.choice(["compatible", "compatible", "compatible", "incompatible", "pending"])
        issued = crossmatch == "compatible" and random.choice([True, False])
        return {
            "allocation_id": f"ball_{secrets.token_hex(4)}",
            "allocation_number": f"AL-{random.randint(100000, 999999)}",
            "request_id": request.get("request_id"),
            "request_number": request.get("request_number"),
            "patient_name": request.get("patient_name"),
            "patient_blood_type": request.get("blood_type"),
            "unit_id": unit.get("unit_id"),
            "unit_number": unit.get("unit_number"),
            "unit_barcode": unit.get("barcode"),
            "unit_blood_type": unit.get("blood_type"),
            "component": unit.get("component"),
            "crossmatch_result": crossmatch,
            "crossmatch_method": random.choice(["Electronic", "Serological", "Immediate spin", "AHG phase", "Electronic + serological"]),
            "allocated_at": self._iso(self._now() - timedelta(minutes=random.randint(1, 120))),
            "allocated_by": self._person(),
            "reserved_until": (date.today() + timedelta(days=random.randint(1, 3))).isoformat(),
            "issued": issued,
            "issued_at": self._iso(self._now() - timedelta(minutes=random.randint(0, 60))) if issued else None,
            "issued_by": self._person() if issued else None,
            "received_by": self._person() if issued else None,
            "transport_box_number": f"BOX-{random.randint(1, 50)}" if issued else None,
            "shelf_life_at_issue_days": unit.get("days_until_expiry") if issued else None,
            "special_requirements_met": random.choice([True, True, False]),
            "status": status or ("issued" if issued else ("reserved" if crossmatch in ("compatible", "pending") else "compatible" if crossmatch == "compatible" else "incompatible")),
            "notes": random.choice(["", "Urgent request - fast tracked", "Patient has known antibody", "Unit reserved for theatre", "Check expiry before transfusion"]),
        }

    @keyword("Generate Transfusion Record")
    def generate_transfusion_record(self, request=None, allocation=None, patient_name=None, status=None, reaction=None):
        """Generates a transfusion record with unit, start/end, vitals, reaction and outcome.

        Arguments:
        - ``request`` (default ``None``): Optional transfusion request dictionary used to link allocation/record fields.
        - ``allocation`` (default ``None``): Optional allocation dictionary used to link transfusion fields.
        - ``patient_name`` (default ``None``): Optional patient name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``reaction`` (default ``None``): Optional transfusion reaction override; use ``None`` for no reaction.

        Returns:
        Dictionary with keys: ``transfusion_id``, ``transfusion_number``, ``request_id``, ``request_number``, ``allocation_id``, ``unit_id``, ``unit_number``, ``unit_barcode``, ``patient_id``, ``patient_name``, ``blood_type``, ``component``, ``unit_volume_ml``, ``hospital``, ``ward``, ``room``, ``ordered_by``, ``transfused_by``, ``started_at``, ``ended_at``, ``duration_minutes``, ``pre_transfusion_vitals``, ``post_transfusion_vitals``, ``pre_transfusion_hb_g_dl``, ``post_transfusion_hb_g_dl``, ``consent_verified``, ``two_person_verification``, ``reaction``, ``reaction_severity``, ``reaction_onset_minutes``, ``reaction_actions``, ``outcome``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Transfusion Record |
        """
        request = request or self.generate_transfusion_request()
        allocation = allocation or self.generate_blood_request_allocation(request)
        start = self._now() - timedelta(hours=random.randint(1, 12))
        duration = random.randint(60, 240)
        reaction = reaction or random.choice(self.REACTIONS)
        has_reaction = reaction != "None"
        return {
            "transfusion_id": f"trf_{secrets.token_hex(5)}",
            "transfusion_number": f"TRF-{start.year}-{random.randint(100000, 999999)}",
            "request_id": request.get("request_id"),
            "request_number": request.get("request_number"),
            "allocation_id": allocation.get("allocation_id"),
            "unit_id": allocation.get("unit_id"),
            "unit_number": allocation.get("unit_number"),
            "unit_barcode": allocation.get("unit_barcode"),
            "patient_id": request.get("patient_id"),
            "patient_name": patient_name or request.get("patient_name"),
            "blood_type": request.get("blood_type"),
            "component": request.get("component", allocation.get("component")),
            "unit_volume_ml": random.choice([200, 250, 300, 450, 500]),
            "hospital": request.get("hospital"),
            "ward": request.get("ward"),
            "room": request.get("room"),
            "ordered_by": request.get("requesting_physician"),
            "transfused_by": f"Nurse {self._person()}",
            "started_at": self._iso(start),
            "ended_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "pre_transfusion_vitals": {"temperature_c": round(random.uniform(36.5, 38.0), 1), "heart_rate_bpm": random.randint(60, 120), "blood_pressure": f"{random.randint(100, 150)}/{random.randint(60, 95)}", "respiratory_rate": random.randint(12, 24), "oxygen_saturation_percent": random.randint(92, 100)},
            "post_transfusion_vitals": {"temperature_c": round(random.uniform(36.3, 38.5), 1), "heart_rate_bpm": random.randint(60, 125), "blood_pressure": f"{random.randint(95, 155)}/{random.randint(60, 95)}", "respiratory_rate": random.randint(12, 26), "oxygen_saturation_percent": random.randint(90, 100)},
            "pre_transfusion_hb_g_dl": request.get("pre_transfusion_hb_g_dl", round(random.uniform(5.0, 10.0), 1)),
            "post_transfusion_hb_g_dl": round(request.get("pre_transfusion_hb_g_dl", 7.5) + random.uniform(0.8, 2.5), 1),
            "consent_verified": random.choice([True, True, True, False]),
            "two_person_verification": random.choice([True, True, True, False]),
            "reaction": reaction,
            "reaction_severity": random.choice(["mild", "mild", "moderate", "severe"]) if has_reaction else None,
            "reaction_onset_minutes": random.randint(5, 120) if has_reaction else None,
            "reaction_actions": random.sample(["Stopped transfusion", "Maintained IV access", "Notified physician", "Antihistamine given", "Corticosteroid given", "Vitals monitored", "Blood culture sent"], k=random.randint(1, 4)) if has_reaction else [],
            "outcome": random.choice(["completed", "completed", "completed", "completed", "stopped_reaction", "ongoing"]),
            "status": status or ("completed_with_reaction" if has_reaction else random.choice(["in_progress", "completed", "completed", "completed"])),
            "notes": random.choice(["", "Patient tolerated procedure well", "Mild itching reported", "Transfusion stopped per protocol", "Repeat Hb in 24h"]),
        }

    @keyword("Generate Blood Donation Appointment")
    def generate_blood_donation_appointment(self, donor=None, donation_center=None, days_from_now=None, donation_type=None, status=None):
        """Generates a donation appointment with center, date/time, type, screening and status.

        Arguments:
        - ``donor`` (default ``None``): Optional donor dictionary used to link donation fields.
        - ``donation_center`` (default ``None``): Optional donation center override.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``donation_type`` (default ``None``): Optional donation type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``booking_reference``, ``donor_id``, ``donor_name``, ``donor_phone``, ``blood_type``, ``appointment_date``, ``start_time``, ``duration_minutes``, ``center``, ``city``, ``donation_type``, ``slot_type``, ``pre_donation_checklist``, ``reminder_sent``, ``reminder_channel``, ``checked_in``, ``checked_in_at``, ``screening_completed``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Blood Donation Appointment |
        """
        donor = donor or self.generate_blood_donor()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.choice([8, 9, 10, 11, 12, 14, 15, 16, 17])
        return {
            "appointment_id": f"bapp_{secrets.token_hex(4)}",
            "booking_reference": f"BD-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "donor_id": donor.get("donor_id"),
            "donor_name": donor.get("name"),
            "donor_phone": donor.get("phone"),
            "blood_type": donor.get("blood_type"),
            "appointment_date": day.isoformat(),
            "start_time": f"{hour:02d}:{random.choice(['00', '15', '30', '45'])}",
            "duration_minutes": random.choice([30, 45, 60, 90]),
            "center": donation_center or donor.get("preferred_center", random.choice(["Riyadh Blood Bank", "Jeddah Blood Center", "Dammam Blood Bank", "Mobile Donation Bus", "Hospital Blood Bank"])),
            "city": donor.get("city", random.choice(self.CITIES)),
            "donation_type": donation_type or random.choice(["Whole Blood", "Packed Red Blood Cells", "Platelets", "Plasma", "Double Red Cells"]),
            "slot_type": random.choice(["Walk-in", "Scheduled", "Mobile Drive", "Apheresis Appointment", "Group Drive"]),
            "pre_donation_checklist": random.sample(["Drink water", "Eat iron-rich meal", "Bring ID", "Sleep well", "Avoid fatty food", "Take medication list"], k=random.randint(2, 4)),
            "reminder_sent": random.choice([True, True, False]),
            "reminder_channel": random.choice(["SMS", "WhatsApp", "Email", "App Notification", "Call"]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "checked_in_at": self._iso(self._now() - timedelta(minutes=random.randint(5, 60))) if day <= date.today() and random.random() < 0.6 else None,
            "screening_completed": random.choice([True, False]) if day <= date.today() else False,
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "confirmed", "checked_in", "donated", "completed", "no_show", "cancelled", "deferred"]),
            "notes": random.choice(["", "Donor prefers right arm", "Bring previous donor card", "Mobile drive at company", "Apheresis slot"]),
        }
