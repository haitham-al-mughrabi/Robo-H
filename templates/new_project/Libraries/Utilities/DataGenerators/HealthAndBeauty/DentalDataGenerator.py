import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class DentalDataGenerator:
    """
    Robot Framework library for dental-clinic test data: patients, dental
    charts, procedures, appointments, treatment plans, invoices and insurance
    claims.

    Examples:
    | ${patient}= | Generate Dental Patient |
    | ${procedure}= | Generate Dental Procedure | category="Restorative" |
    | ${invoice}= | Generate Dental Invoice | patient=${patient} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PROCEDURES = [
        ("Dental Checkup", "Diagnostic", 150, 30), ("Dental X-Ray", "Diagnostic", 120, 15),
        ("Scaling & Polishing", "Preventive", 250, 45), ("Fluoride Application", "Preventive", 100, 15),
        ("Composite Filling", "Restorative", 350, 45), ("Amalgam Filling", "Restorative", 280, 45),
        ("Root Canal Treatment", "Endodontic", 950, 90), ("Tooth Extraction", "Surgical", 400, 45),
        ("Wisdom Tooth Extraction", "Surgical", 900, 75), ("Porcelain Crown", "Prosthodontic", 1800, 90),
        ("Dental Implant", "Implantology", 4500, 120), ("Teeth Whitening", "Cosmetic", 1200, 60),
        ("Orthodontic Consultation", "Orthodontic", 250, 30), ("Braces Adjustment", "Orthodontic", 450, 30),
        ("Veneer", "Cosmetic", 1600, 75), ("Denture Fitting", "Prosthodontic", 2200, 90),
    ]
    CONDITIONS = ["Healthy", "Mild Gingivitis", "Periodontitis", "Caries", "Missing Teeth", "Malocclusion", "Sensitivity", "Fractured Tooth", "Impacted Wisdom Tooth"]
    TOOTH_SURFACES = ["Occlusal", "Mesial", "Distal", "Buccal", "Lingual", "Incisal", "Root"]
    INSURERS = ["Bupa Arabia", "Tawuniya", "MedGulf", "Al Rajhi Takaful", "Walaa", "Gulf Union", "Self-Pay"]
    APPOINTMENT_TYPES = ["Checkup", "Cleaning", "Filling", "Root Canal", "Extraction", "Crown Fitting", "Implant Surgery", "Orthodontic Adjustment", "Whitening", "Consultation", "Follow-Up"]
    STATUSES = ["scheduled", "scheduled", "confirmed", "checked_in", "in_chair", "completed", "completed", "no_show", "cancelled"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Dosari"]
    DENTISTS = ["Dr. Ahmed Al-Harbi", "Dr. Sara Al-Qahtani", "Dr. Khalid Al-Otaibi", "Dr. Noura Al-Ghamdi", "Dr. Omar Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Dental Procedures")
    def get_dental_procedures(self):
        """Returns supported dental procedures with category, base price and duration.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``procedure``, ``category``, ``price``, ``duration_minutes``, ``currency``.

        Example:
        | ${values}= | Get Dental Procedures |
        """
        return [{"procedure": name, "category": cat, "price": price, "duration_minutes": dur, "currency": "SAR"} for name, cat, price, dur in self.PROCEDURES]

    @keyword("Get Dental Conditions")
    def get_dental_conditions(self):
        """Returns supported dental conditions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Dental Conditions |
        """
        return list(self.CONDITIONS)

    @keyword("Generate Dental Patient")
    def generate_dental_patient(self, name=None, age=None, gender=None, insurance=None, city=None):
        """Generates a dental patient with contact, medical history, insurance and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``age`` (default ``None``): Optional age in years.
        - ``gender`` (default ``None``): Optional gender override (``male`` or ``female``).
        - ``insurance`` (default ``None``): Optional insurance value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.

        Returns:
        Dictionary with keys: ``patient_id``, ``file_number``, ``name``, ``gender``, ``birth_date``, ``age``, ``phone``, ``email``, ``city``, ``address``, ``national_id``, ``insurance``, ``insurance_policy``, ``insurance_coverage_percent``, ``medical_history``, ``allergies``, ``smoker``, ``pregnant``, ``bleeding_disorder``, ``primary_dentist``, ``visits_count``, ``last_visit_date``, ``next_recall_months``, ``outstanding_balance``, ``currency``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Dental Patient |
        """
        gender = gender or random.choice(["male", "female"])
        age = int(age) if age is not None else random.randint(5, 80)
        first = random.choice(self.FIRST_NAMES)
        last = random.choice(self.LAST_NAMES)
        name = name or f"{first} {last}"
        birth = date.today() - timedelta(days=age * 365 + random.randint(0, 364))
        insurance = insurance or random.choice(self.INSURERS)
        visits = random.randint(0, 40)
        return {
            "patient_id": f"dpat_{secrets.token_hex(4)}",
            "file_number": f"DF-{random.randint(100000, 999999)}",
            "name": name,
            "gender": gender,
            "birth_date": birth.isoformat(),
            "age": age,
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"patient_{secrets.token_hex(3)}@example.sa",
            "city": city or random.choice(self.CITIES),
            "address": f"{random.choice(['Olaya Street', 'King Fahd Road', 'Tahlia Street'])}, {city or random.choice(self.CITIES)}",
            "national_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "insurance": insurance,
            "insurance_policy": f"POL-{random.randint(10000000, 99999999)}" if insurance != "Self-Pay" else None,
            "insurance_coverage_percent": random.choice([60, 70, 80, 90, 100]) if insurance != "Self-Pay" else 0,
            "medical_history": random.sample(["None", "None", "Diabetes", "Hypertension", "Heart condition", "Pregnancy", "Asthma", "Blood thinner", "Allergy to penicillin"], k=random.randint(1, 2)),
            "allergies": random.sample(["Penicillin", "Latex", "Lidocaine", "Ibuprofen", "None"], k=1),
            "smoker": random.choice([False, False, False, True]),
            "pregnant": gender == "female" and age < 45 and random.choice([False, False, True]),
            "bleeding_disorder": random.choice([False, False, False, True]),
            "primary_dentist": random.choice(self.DENTISTS),
            "visits_count": visits,
            "last_visit_date": (date.today() - timedelta(days=random.randint(1, 365))).isoformat() if visits else None,
            "next_recall_months": random.choice([6, 6, 12]),
            "outstanding_balance": round(random.uniform(0, 4000), 2) if random.random() < 0.3 else 0.0,
            "currency": "SAR",
            "status": random.choice(["active", "active", "active", "new", "inactive", "transferred", "blocked"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 1500))),
        }

    @keyword("Generate Dental Chart")
    def generate_dental_chart(self, patient=None, chart_date=None, condition=None):
        """Generates a dental chart entry with tooth conditions, surfaces, notes and dentist.

        Arguments:
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``chart_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``chart_id``, ``patient_id``, ``patient_name``, ``chart_date``, ``dentist_name``, ``dentition``, ``teeth_checked``, ``findings``, ``missing_teeth``, ``third_molars_status``, ``gum_condition``, ``plaque_index``, ``bite_status``, ``tmj_findings``, ``oral_hygiene``, ``recommended_treatment``, ``next_follow_up_date``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Dental Chart |
        """
        patient = patient or self.generate_dental_patient()
        day = date.fromisoformat(str(chart_date)[:10]) if chart_date else date.today() - timedelta(days=random.randint(0, 180))
        teeth = random.sample(range(11, 49), k=min(len(range(11, 49)), random.randint(2, 8)))
        findings = []
        for tooth in teeth:
            tooth_state = condition or random.choice(self.CONDITIONS + ["Healthy", "Healthy"])
            findings.append({
                "tooth_number": tooth,
                "condition": tooth_state if tooth_state in self.CONDITIONS else "Healthy",
                "surfaces": random.sample(self.TOOTH_SURFACES, k=random.randint(0, 2)),
                "mobility": random.choice([None, "normal", "mild", "moderate"]),
                "sensitivity": random.choice([False, False, False, True]),
                "existing_restoration": random.choice([None, None, "Composite filling", "Amalgam filling", "Crown", "Implant"]),
                "notes": random.choice(["", "Monitor", "Requires treatment", "Stable", "Recheck next visit"]),
            })
        return {
            "chart_id": f"dch_{secrets.token_hex(4)}",
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "chart_date": day.isoformat(),
            "dentist_name": random.choice(self.DENTISTS),
            "dentition": random.choice(["Permanent", "Mixed", "Primary"]),
            "teeth_checked": len(findings),
            "findings": findings,
            "missing_teeth": random.sample([18, 28, 38, 48, 36, 46], k=random.randint(0, 2)),
            "third_molars_status": random.choice(["Fully erupted", "Partially erupted", "Impacted", "Agenesis", "Removed"]),
            "gum_condition": random.choice(["Healthy", "Mild gingivitis", "Moderate periodontitis", "Severe periodontitis"]),
            "plaque_index": random.randint(10, 80),
            "bite_status": random.choice(["Normal", "Overbite", "Underbite", "Crossbite", "Open bite"]),
            "tmj_findings": random.choice(["Normal", "Clicking", "Tenderness", "Limited opening"]),
            "oral_hygiene": random.choice(["excellent", "good", "fair", "poor"]),
            "recommended_treatment": random.sample([p[0] for p in self.PROCEDURES], k=min(len([p[0] for p in self.PROCEDURES]), random.randint(0, 3))),
            "next_follow_up_date": (day + timedelta(days=random.choice([30, 90, 180]))).isoformat(),
            "notes": random.choice(["", "Patient informed about hygiene", "Recommend night guard", "Monitor sensitive tooth"]),
            "status": random.choice(["completed", "completed", "reviewed", "updated"]),
        }

    @keyword("Generate Dental Procedure")
    def generate_dental_procedure(self, patient=None, procedure_name=None, category=None, price=None):
        """Generates a dental procedure record with category, duration, cost and consent.

        Arguments:
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``procedure_name`` (default ``None``): Optional procedure name override; a realistic value is chosen when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``price`` (default ``None``): Optional price override (SAR).

        Returns:
        Dictionary with keys: ``procedure_id``, ``procedure_code``, ``name``, ``category``, ``description``, ``standard_price``, ``duration_minutes``, ``tooth_number``, ``surfaces``, ``requires_anesthesia``, ``requires_xray``, ``sessions_required``, ``warranty_months``, ``active``, ``insurance_covered``, ``pre_authorization_required``, ``notes``.

        Example:
        | ${result}= | Generate Dental Procedure |
        """
        if procedure_name:
            found = next((p for p in self.PROCEDURES if procedure_name.lower() in p[0].lower()), None)
            name, proc_category, base_price, duration = found or (procedure_name, category or "General", random.uniform(150, 1500), random.choice([30, 45, 60]))
        elif category:
            pool = [p for p in self.PROCEDURES if p[1].lower() == str(category).lower()] or self.PROCEDURES
            name, proc_category, base_price, duration = random.choice(pool)
        else:
            name, proc_category, base_price, duration = random.choice(self.PROCEDURES)
        procedure_price = round(float(price), 2) if price is not None else round(float(base_price) * random.uniform(0.95, 1.25), 2)
        code = f"{random.randint(1000, 9999)}{random.choice(['A', 'B', 'C', 'D'])}"
        return {
            "procedure_id": f"dpr_{secrets.token_hex(4)}",
            "procedure_code": f"CDT-{code}",
            "name": name,
            "category": proc_category,
            "description": f"{name} performed under local anesthesia where required",
            "standard_price": procedure_price,
            "duration_minutes": int(duration),
            "tooth_number": random.choice([None, 11, 14, 16, 21, 26, 36, 37, 46, 47]),
            "surfaces": random.sample(self.TOOTH_SURFACES, k=random.randint(0, 2)),
            "requires_anesthesia": proc_category in ("Surgical", "Endodontic", "Implantology") or random.choice([False, False, True]),
            "requires_xray": proc_category in ("Diagnostic", "Endodontic", "Surgical", "Implantology") or random.choice([True, False]),
            "sessions_required": random.choice([1, 1, 1, 2, 3, 4]),
            "warranty_months": random.choice([0, 3, 6, 12, 24]) if proc_category in ("Restorative", "Prosthodontic", "Implantology") else 0,
            "active": random.choice([True, True, True, False]),
            "insurance_covered": random.choice([True, True, False]),
            "pre_authorization_required": procedure_price > 1500 and random.choice([True, False]),
            "notes": random.choice(["", "Patient prefers morning appointments", "Requires follow-up check", "Second session needed"]),
        }

    @keyword("Generate Dental Appointment")
    def generate_dental_appointment(self, patient=None, appointment_type=None, dentist_name=None, days_ahead=None, time=None, status=None):
        """Generates a dental appointment with chair, procedure, duration and reminder status.

        Arguments:
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``dentist_name`` (default ``None``): Optional dentist name override; a realistic value is chosen when omitted.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``time`` (default ``None``): Optional time value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``booking_reference``, ``patient_id``, ``patient_name``, ``patient_phone``, ``appointment_type``, ``dentist_name``, ``appointment_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``clinic_branch``, ``chair_number``, ``procedure_planned``, ``estimated_fee``, ``insurance_used``, ``coverage_percent``, ``patient_share``, ``currency``, ``reminder_sent``, ``reminder_channel``, ``xray_required``, ``premedication_required``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Dental Appointment |
        """
        patient = patient or self.generate_dental_patient()
        appointment_type = appointment_type or random.choice(self.APPOINTMENT_TYPES)
        if appointment_type not in self.APPOINTMENT_TYPES:
            appointment_type = random.choice(self.APPOINTMENT_TYPES)
        day = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14, 30]))
        slot = time or random.choice(["09:00", "10:00", "10:30", "11:00", "12:00", "14:00", "15:30", "16:30", "18:00", "19:00"])
        hour, minute = [int(part) for part in slot.split(":")[:2]]
        duration = random.choice([15, 30, 30, 45, 60, 90])
        start_dt = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        base_fee = round(random.uniform(100, 1200), 2)
        return {
            "appointment_id": f"dapt_{secrets.token_hex(4)}",
            "booking_reference": f"DNT-{random.randint(100000, 999999)}",
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "patient_phone": patient.get("phone"),
            "appointment_type": appointment_type,
            "dentist_name": dentist_name or patient.get("primary_dentist", random.choice(self.DENTISTS)),
            "appointment_date": day.isoformat(),
            "start_time": f"{hour:02d}:{minute:02d}",
            "start_at": self._iso(start_dt),
            "end_at": self._iso(start_dt + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "clinic_branch": random.choice(["Riyadh Olaya Clinic", "Riyadh Malqa Clinic", "Jeddah Tahlia Clinic", "Dammam Corniche Clinic", "Khobar Mall Clinic"]),
            "chair_number": f"Chair {random.randint(1, 12)}",
            "procedure_planned": random.sample([p[0] for p in self.PROCEDURES], k=min(len([p[0] for p in self.PROCEDURES]), random.randint(1, 2))),
            "estimated_fee": base_fee,
            "insurance_used": patient.get("insurance") != "Self-Pay" and random.choice([True, True, False]),
            "coverage_percent": patient.get("insurance_coverage_percent", 0),
            "patient_share": round(base_fee * (1 - patient.get("insurance_coverage_percent", 0) / 100.0), 2),
            "currency": "SAR",
            "reminder_sent": random.choice([True, True, False]),
            "reminder_channel": random.choice(["SMS", "WhatsApp", "Email", "Call"]),
            "xray_required": random.choice([True, False]),
            "premedication_required": "Heart condition" in str(patient.get("medical_history")) and random.choice([True, False]),
            "status": status or random.choice(self.STATUSES),
            "notes": random.choice(["", "Patient nervous - explain procedure", "Needs panoramic X-ray", "Check insurance approval", "Arriving from school"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 200))),
        }

    @keyword("Generate Treatment Plan")
    def generate_treatment_plan(self, patient=None, dentist_name=None, phases=None, status=None):
        """Generates a phased dental treatment plan with items, costs and insurance share.

        Arguments:
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``dentist_name`` (default ``None``): Optional dentist name override; a realistic value is chosen when omitted.
        - ``phases`` (default ``None``): Optional phases value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_number``, ``patient_id``, ``patient_name``, ``dentist_name``, ``diagnosis``, ``created_date``, ``phases``, ``phases_count``, ``estimated_visits``, ``total_cost``, ``insurance_share``, ``patient_share``, ``currency``, ``valid_until``, ``alternatives_discussed``, ``consent_signed``, ``priority``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Treatment Plan |
        """
        patient = patient or self.generate_dental_patient()
        phases_count = int(phases) if phases is not None else random.randint(1, 3)
        phase_names = ["Phase 1 - Urgent Care", "Phase 2 - Restorative", "Phase 3 - Cosmetic / Orthodontic", "Phase 4 - Maintenance"]
        plan_phases = []
        total_cost = 0.0
        for index in range(min(phases_count, len(phase_names))):
            items = []
            for item in random.sample(self.PROCEDURES, k=random.randint(1, 3)):
                qty = random.randint(1, 2)
                cost = round(item[2] * qty * random.uniform(0.95, 1.2), 2)
                total_cost += cost
                items.append({"procedure": item[0], "tooth_number": random.choice([None, 11, 16, 21, 26, 36, 46]), "quantity": qty, "unit_price": round(cost / qty, 2), "cost": cost, "sessions": random.choice([1, 1, 2, 3])})
            plan_phases.append({"phase": index + 1, "name": phase_names[index], "items": items, "estimated_visits": random.randint(1, 4), "duration_weeks": random.randint(1, 8), "cost": round(sum(i["cost"] for i in items), 2)})
        total_cost = round(total_cost, 2)
        insurance_share = round(total_cost * patient.get("insurance_coverage_percent", 0) / 100.0, 2)
        valid_until = date.today() + timedelta(days=random.choice([30, 60, 90]))
        return {
            "plan_id": f"dtp_{secrets.token_hex(4)}",
            "plan_number": f"TP-{random.randint(100000, 999999)}",
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "dentist_name": dentist_name or patient.get("primary_dentist", random.choice(self.DENTISTS)),
            "diagnosis": random.choice(self.CONDITIONS),
            "created_date": date.today().isoformat(),
            "phases": plan_phases,
            "phases_count": len(plan_phases),
            "estimated_visits": sum(p["estimated_visits"] for p in plan_phases),
            "total_cost": total_cost,
            "insurance_share": insurance_share,
            "patient_share": round(total_cost - insurance_share, 2),
            "currency": "SAR",
            "valid_until": valid_until.isoformat(),
            "alternatives_discussed": random.sample(["Extraction vs root canal", "Implant vs bridge", "Composite vs amalgam", "Braces vs aligners", "No treatment option"], k=random.randint(1, 3)),
            "consent_signed": random.choice([True, True, False]),
            "priority": random.choice(["low", "normal", "normal", "high", "urgent"]),
            "status": status or random.choice(["proposed", "presented", "accepted", "accepted", "in_progress", "completed", "declined", "expired"]),
            "notes": random.choice(["", "Patient considering options", "Needs insurance pre-approval", "Start with urgent phase", "Payment plan discussed"]),
        }

    @keyword("Generate Dental Invoice")
    def generate_dental_invoice(self, patient=None, appointment=None, items=None, discount_percent=None, status=None):
        """Generates a dental invoice with procedures, insurance share, VAT and balance.

        Arguments:
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``items`` (default ``None``): List of item texts/values to process.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``patient_id``, ``patient_name``, ``appointment_id``, ``dentist_name``, ``issue_date``, ``lines``, ``items_count``, ``subtotal``, ``discount_percent``, ``discount``, ``insurance``, ``insurance_coverage_percent``, ``insurance_share``, ``patient_share``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``due_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dental Invoice |
        """
        patient = patient or self.generate_dental_patient()
        if items:
            item_list = list(items)
        else:
            subset = random.sample(self.PROCEDURES, k=random.randint(1, 3))
            item_list = [{"description": name, "category": category, "quantity": 1, "unit_price": round(price * random.uniform(0.95, 1.2), 2)} for name, category, price, _ in subset]
        lines = []
        subtotal = 0.0
        for item in item_list:
            qty = int(item.get("quantity", 1))
            unit = float(item.get("unit_price", item.get("price", 200)))
            line = round(qty * unit, 2)
            subtotal += line
            lines.append({"description": item.get("description", item.get("name", "Dental service")), "category": item.get("category", "General"), "quantity": qty, "unit_price": unit, "line_total": line})
        subtotal = round(subtotal, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        after = round(subtotal - discount, 2)
        insurance_share = round(after * patient.get("insurance_coverage_percent", 0) / 100.0, 2)
        patient_share = round(after - insurance_share, 2)
        vat = round(patient_share * 0.15, 2) if random.choice([False, False, True]) else 0.0
        total = round(patient_share + vat, 2)
        paid = round(min(total, total * random.choice([0.0, 0.5, 1.0, 1.0])), 2)
        today = date.today()
        return {
            "invoice_id": f"dinv_{secrets.token_hex(5)}",
            "invoice_number": f"DN-{today.year}-{random.randint(100000, 999999)}",
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "appointment_id": (appointment or {}).get("appointment_id"),
            "dentist_name": (appointment or {}).get("dentist_name") or patient.get("primary_dentist"),
            "issue_date": today.isoformat(),
            "lines": lines,
            "items_count": len(lines),
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "insurance": patient.get("insurance"),
            "insurance_coverage_percent": patient.get("insurance_coverage_percent", 0),
            "insurance_share": insurance_share,
            "patient_share": patient_share,
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(total - paid, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Cash", "Credit Card", "Bank Transfer"]),
            "payment_status": "paid" if paid >= total else ("partial" if paid > 0 else "unpaid"),
            "due_date": (today + timedelta(days=random.choice([0, 7, 14, 30]))).isoformat(),
            "status": status or ("paid" if paid >= total else random.choice(["issued", "issued", "partial", "overdue", "void"])),
            "notes": random.choice(["", "Insurance claim submitted", "VAT exempt medical service", "Balance due at next visit"]),
        }

    @keyword("Generate Dental Insurance Claim")
    def generate_dental_insurance_claim(self, patient=None, invoice=None, insurer=None, status=None):
        """Generates a dental insurance claim with procedure codes, approval and payment.

        Arguments:
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``invoice`` (default ``None``): Optional invoice value; the default or a generated value is used when omitted.
        - ``insurer`` (default ``None``): Optional insurer value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``claim_id``, ``claim_number``, ``patient_id``, ``patient_name``, ``invoice_id``, ``invoice_number``, ``insurer``, ``policy_number``, ``member_id``, ``procedure_codes``, ``claim_total``, ``coverage_percent``, ``covered_amount``, ``approved_amount``, ``patient_responsibility``, ``currency``, ``submitted_date``, ``approved_date``, ``paid_date``, ``pre_authorization``, ``xray_attached``, ``rejection_reason``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dental Insurance Claim |
        """
        patient = patient or self.generate_dental_patient()
        invoice = invoice or self.generate_dental_invoice(patient=patient)
        insurer = insurer or (patient.get("insurance") if patient.get("insurance") != "Self-Pay" else random.choice(self.INSURERS[:-1]))
        total = float(invoice.get("subtotal", 500))
        coverage = float(patient.get("insurance_coverage_percent", random.choice([60, 70, 80, 90])) or 70)
        covered = round(total * coverage / 100.0, 2)
        submitted = date.today() - timedelta(days=random.randint(0, 20))
        approved_status = random.choice(["approved", "approved", "approved", "partially_approved", "pending", "rejected"])
        approved_amount = covered if approved_status == "approved" else (round(covered * 0.7, 2) if approved_status == "partially_approved" else 0.0)
        return {
            "claim_id": f"dcl_{secrets.token_hex(4)}",
            "claim_number": f"DCLM-{submitted.year}-{random.randint(100000, 999999)}",
            "patient_id": patient.get("patient_id"),
            "patient_name": patient.get("name"),
            "invoice_id": invoice.get("invoice_id"),
            "invoice_number": invoice.get("invoice_number"),
            "insurer": insurer,
            "policy_number": patient.get("insurance_policy") or f"POL-{random.randint(10000000, 99999999)}",
            "member_id": f"MEM-{random.randint(100000, 999999)}",
            "procedure_codes": [f"D{random.randint(1000, 9999)}" for _ in range(random.randint(1, 4))],
            "claim_total": total,
            "coverage_percent": coverage,
            "covered_amount": covered,
            "approved_amount": approved_amount,
            "patient_responsibility": round(total - approved_amount, 2),
            "currency": "SAR",
            "submitted_date": submitted.isoformat(),
            "approved_date": (submitted + timedelta(days=random.randint(1, 14))).isoformat() if approved_status in ("approved", "partially_approved") else None,
            "paid_date": (submitted + timedelta(days=random.randint(15, 45))).isoformat() if approved_status == "approved" and random.random() < 0.6 else None,
            "pre_authorization": random.choice([True, False]),
            "xray_attached": random.choice([True, True, False]),
            "rejection_reason": random.choice(["Missing X-ray", "Procedure not covered", "Pre-authorization required", "Annual limit reached", "Waiting period"]) if approved_status == "rejected" else None,
            "status": status or approved_status,
            "notes": random.choice(["", "Additional documents requested", "Patient informed", "Resubmission planned", "Partial approval due to fee schedule"]),
        }
