import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class DataRecoveryDataGenerator:
    """
    Robot Framework library for data-recovery test data: companies, engineers,
    recovery cases, devices, imaging jobs, quotes, verification reports,
    deliveries, lab equipment and invoices.

    Generators are dynamic, derive recovery success rates, quote totals and
    verified file counts from case records and accept optional explicit arguments
    plus an ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Data Recovery Company | city=Riyadh |
    | ${case}= | Generate Data Recovery Case | media_type=Hard Drive |
    | ${quote}= | Generate Data Recovery Quote | case=${case} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    MEDIA_TYPES = ["Hard Drive", "SSD", "NVMe", "RAID Array", "USB Flash", "SD Card", "Smartphone", "Laptop", "Server", "Tape", "Optical Disc", "Memory Card"]
    CASE_TYPES = ["Accidental Deletion", "Formatted Drive", "Water Damage", "Fire Damage", "Physical Crash", "Ransomware", "Corrupted Partition", "Failed RAID", "Logical Corruption", "Firmware Failure"]
    RECOVERY_METHODS = ["Clean Room", "Chip-off", "PCB Repair", "Logical Recovery", "RAID Reconstruction", "Database Repair", "Virtualization", "Forensic Imaging"]
    PRIORITIES = ["Standard", "Priority", "Expedited", "Emergency"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Diplomatic Quarter"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANY_NAMES = ["DataRescue Labs", "Recovery House", "SafeData", "Drive Savers", "Digital Lifeline", "Data Knights", "Secure Restore", "Chip & Bytes"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(DataRecoveryDataGenerator.FIRST_NAMES)} {random.choice(DataRecoveryDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Data Recovery Media Types")
    def get_data_recovery_media_types(self):
        """Returns supported storage media types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Data Recovery Media Types |
        """
        return list(self.MEDIA_TYPES)

    @keyword("Get Data Recovery Case Types")
    def get_data_recovery_case_types(self):
        """Returns supported data-loss case types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Data Recovery Case Types |
        """
        return list(self.CASE_TYPES)

    @keyword("Generate Data Recovery Company")
    def generate_data_recovery_company(self, name=None, city=None, status=None, overrides=None):
        """Generates a data-recovery company with lab capabilities, engineers, certifications and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``lab_manager``, ``lead_engineer``, ``city``, ``district``, ``address``, ``phone``, ``emergency_phone``, ``email``, ``website``, ``media_types``, ``case_types``, ``recovery_methods``, ``clean_room_iso_class``, ``clean_room``, ``engineers_count``, ``imaging_stations``, ``donor_parts_stock``, ``success_rate_percent``, ``no_recovery_no_fee``, ``free_evaluation``, ``emergency_service``, ``onsite_service``, ``forensic_certified``, ``certifications``, ``average_turnaround_days``, ``logical_case_from``, ``physical_case_from``, ``success_fee_percent``, ``confidentiality_agreement``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Data Recovery Company |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COMPANY_NAMES)} {city}"
        record = {
            "company_id": f"drc_{secrets.token_hex(4)}",
            "company_code": f"DRC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "lab_manager": self._person(),
            "lead_engineer": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Tech Park Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "emergency_phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"rescue_{secrets.token_hex(3)}@datarecovery.example.sa",
            "website": f"https://www.datarecovery_{secrets.token_hex(2)}.example.sa",
            "media_types": random.sample(self.MEDIA_TYPES, k=random.randint(6, 11)),
            "case_types": random.sample(self.CASE_TYPES, k=random.randint(6, 10)),
            "recovery_methods": random.sample(self.RECOVERY_METHODS, k=random.randint(4, 8)),
            "clean_room_iso_class": random.choice(["ISO 5", "ISO 6", "ISO 7", "ISO 8", "Not certified"]),
            "clean_room": random.choice([True, True, False]),
            "engineers_count": random.randint(2, 30),
            "imaging_stations": random.randint(2, 20),
            "donor_parts_stock": random.randint(50, 5000),
            "success_rate_percent": round(random.uniform(72, 98), 1),
            "no_recovery_no_fee": random.choice([True, True, False]),
            "free_evaluation": random.choice([True, True, False]),
            "emergency_service": random.choice([True, True, False]),
            "onsite_service": random.choice([True, False]),
            "forensic_certified": random.choice([True, False]),
            "certifications": random.sample(["ISO 27001", "ISO 9001", "SASO", "Forensic Lab", "Clean Room Certified", "Data Privacy"], k=random.randint(1, 4)),
            "average_turnaround_days": random.choice([1, 2, 3, 5, 7, 10]),
            "logical_case_from": round(random.uniform(500, 1500), 2),
            "physical_case_from": round(random.uniform(2500, 9000), 2),
            "success_fee_percent": random.choice([10, 15, 20, 25, 30]),
            "confidentiality_agreement": True,
            "staff_count": random.randint(8, 120),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 900),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "busy", "lab_audit", "closed"]),
            "notes": random.choice(["", "No recovery no fee", "Clean room on site", "Emergency 24/7 service", "Forensic certified"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Data Recovery Engineer")
    def generate_data_recovery_engineer(self, company=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a data-recovery engineer with specialty, certifications, experience and contact.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``engineer_id``, ``engineer_code``, ``company_id``, ``company_name``, ``name``, ``phone``, ``email``, ``specialty``, ``certifications``, ``experience_years``, ``cases_completed``, ``success_rate_percent``, ``languages``, ``shift``, ``rating``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Data Recovery Engineer |
        """
        company = company or self.generate_data_recovery_company()
        name = name or self._person()
        record = {
            "engineer_id": f"dre_{secrets.token_hex(4)}",
            "engineer_code": f"ENG-{random.randint(10000, 99999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@engineer.example.sa",
            "specialty": specialty or random.choice(["HDD", "SSD/NVMe", "RAID", "Database", "Mobile", "Forensics", "Chip-off", "PCB Repair", "Tape", "Firmware"]),
            "certifications": random.sample(["ACE Certified", "EnCE", "Clean Room Technician", "CompTIA A+", "Network+", "Data Privacy", "Soldering Certified"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 25),
            "cases_completed": random.randint(20, 3500),
            "success_rate_percent": round(random.uniform(65, 99), 1),
            "languages": random.sample(["Arabic", "English", "French", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "shift": random.choice(["Day", "Evening", "Night", "Rotating", "On-call"]),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "company": company,
            "status": status or random.choice(["active", "active", "active", "in_lab", "on_call", "on_leave", "inactive"]),
            "notes": random.choice(["", "Chip-off specialist", "RAID expert", "Forensic engineer", "Mobile recovery"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Data Recovery Device")
    def generate_data_recovery_device(self, case=None, media_type=None, brand=None, capacity_gb=None, status=None, overrides=None):
        """Generates a storage device record with brand, model, serial, capacity, encryption and damage.

        Arguments:
        - ``case`` (default ``None``): Optional existing recovery case record to link or reuse.
        - ``media_type`` (default ``None``): Optional media type override; a realistic value is chosen when omitted.
        - ``brand`` (default ``None``): Optional brand override.
        - ``capacity_gb`` (default ``None``): Optional capacity gb value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``device_id``, ``device_code``, ``case_id``, ``media_type``, ``brand``, ``model``, ``serial_number``, ``capacity_gb``, ``interface``, ``form_factor``, ``encrypted``, ``encryption_type``, ``power_on_hours``, ``smart_status``, ``physical_damage``, ``previous_recovery_attempt``, ``case``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Data Recovery Device |
        """
        case = case or self.generate_data_recovery_case()
        media_type = media_type or random.choice(self.MEDIA_TYPES)
        brand = brand or random.choice(["Seagate", "Western Digital", "Samsung", "SanDisk", "Toshiba", "Kingston", "Crucial", "Apple", "Dell", "HP", "Synology"])
        capacity = float(capacity_gb) if capacity_gb is not None else random.choice([32, 64, 128, 256, 500, 1000, 2000, 4000, 8000, 12000, 16000, 32000])
        record = {
            "device_id": f"drd_{secrets.token_hex(4)}",
            "device_code": f"DEV-{random.randint(1000, 9999)}",
            "case_id": case.get("case_id"),
            "media_type": media_type,
            "brand": brand,
            "model": f"{brand[:3].upper()}-{random.randint(100, 9999)}",
            "serial_number": f"SN-{secrets.token_hex(5).upper()}",
            "capacity_gb": capacity,
            "interface": random.choice(["SATA", "NVMe", "USB 3.0", "USB-C", "SAS", "iSCSI", "Thunderbolt", "SD", "PCIe"]),
            "form_factor": random.choice(["3.5 inch", "2.5 inch", "M.2", "microSD", "Portable", "Rack"]),
            "encrypted": random.choice([True, True, False]),
            "encryption_type": random.choice(["None", "BitLocker", "FileVault", "LUKS", "Hardware AES", "Unknown"]),
            "power_on_hours": random.randint(10, 50000),
            "smart_status": random.choice(["Healthy", "Caution", "Failed", "Unknown", "Not applicable"]),
            "physical_damage": random.choice(["None", "Dropped", "Water damage", "Burnt PCB", "Clicking noise", "Broken connector", "Overheated"]),
            "previous_recovery_attempt": random.choice([False, False, True]),
            "case": case,
            "status": status or random.choice(["received", "diagnosed", "imaging", "recovered", "partial", "unrecoverable", "returned"]),
            "notes": random.choice(["", "Do not power on", "Original parts required", "Device sealed", "Client priority"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Data Recovery Case")
    def generate_data_recovery_case(self, company=None, customer_name=None, media_type=None, case_type=None, received_date=None, capacity_gb=None, priority=None, status=None, overrides=None):
        """Generates a recovery case with media, cause, priority, quoted estimate, dates and status.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``media_type`` (default ``None``): Optional media type override; a realistic value is chosen when omitted.
        - ``case_type`` (default ``None``): Optional case type override; a realistic value is chosen when omitted.
        - ``received_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``capacity_gb`` (default ``None``): Optional capacity gb value; the default or a generated value is used when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``case_id``, ``case_number``, ``company_id``, ``company_name``, ``customer_name``, ``phone``, ``email``, ``organization``, ``media_type``, ``case_type``, ``received_date``, ``priority``, ``capacity_gb``, ``data_type``, ``estimated_cost``, ``estimated_days``, ``deadline``, ``data_sensitivity``, ``contract_signed``, ``nda_signed``, ``device_count``, ``initial_diagnosis``, ``recovery_probability_percent``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Data Recovery Case |
        """
        company = company or self.generate_data_recovery_company()
        customer_name = customer_name or self._person()
        media_type = media_type or random.choice(self.MEDIA_TYPES)
        case_type = case_type or random.choice(self.CASE_TYPES)
        day = date.fromisoformat(str(received_date)) if received_date else self._date_from_days(0)
        capacity = float(capacity_gb) if capacity_gb is not None else random.choice([64, 256, 500, 1000, 2000, 4000, 8000, 16000])
        priority = priority or random.choice(self.PRIORITIES)
        estimate = round(random.uniform(800, 9500) * (1.5 if priority in ("Expedited", "Emergency") else 1.0), 2)
        record = {
            "case_id": f"drcase_{secrets.token_hex(4)}",
            "case_number": f"CASE-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "customer_name": customer_name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{customer_name.lower().replace(' ', '.')}_{random.randint(10, 99)}@customer.example.sa",
            "organization": random.choice(["Personal", "Company", "Government", "Hospital", "University", "Law Firm", "Media Company"]),
            "media_type": media_type,
            "case_type": case_type,
            "received_date": day.isoformat(),
            "priority": priority,
            "capacity_gb": capacity,
            "data_type": random.sample(["Photos", "Documents", "Databases", "Email", "Videos", "Spreadsheets", "Accounting", "Design files"], k=random.randint(1, 4)),
            "estimated_cost": estimate,
            "estimated_days": random.choice([1, 2, 3, 5, 7, 10]),
            "deadline": (day + timedelta(days=random.choice([1, 2, 3, 5, 7, 10]))).isoformat(),
            "data_sensitivity": random.choice(["Low", "Medium", "High", "Confidential"]),
            "contract_signed": random.choice([True, True, False]),
            "nda_signed": random.choice([True, True, False]),
            "device_count": random.randint(1, 8),
            "initial_diagnosis": random.choice(["Readable", "Firmware issue", "Head crash", "PCB fault", "Bad sectors", "Logical corruption", "RAID degraded", "Water damage"]),
            "recovery_probability_percent": random.randint(35, 96),
            "company": company,
            "currency": "SAR",
            "status": status or random.choice(["received", "evaluating", "quoted", "approved", "in_progress", "recovered", "partial", "unrecoverable", "returned"]),
            "notes": random.choice(["", "Urgent business data", "Confidential case", "No previous attempt", "Client approved evaluation"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Data Recovery Imaging Job")
    def generate_data_recovery_imaging_job(self, company=None, case=None, engineer=None, start_date=None, method=None, status=None, overrides=None):
        """Generates an imaging job with engineer, method, duration, image size, verification and status.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``case`` (default ``None``): Optional existing recovery case record to link or reuse.
        - ``engineer`` (default ``None``): Optional engineer value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``method`` (default ``None``): Optional method value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``job_id``, ``job_code``, ``company_id``, ``case_id``, ``case_number``, ``engineer_id``, ``engineer_name``, ``date``, ``start_time``, ``method``, ``source_device``, ``destination_media``, ``duration_hours``, ``capacity_gb``, ``image_size_gb``, ``compression``, ``bad_sectors``, ``read_errors``, ``image_verified``, ``md5_hash``, ``write_blocked``, ``original_preserved``, ``company``, ``case``, ``engineer``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Data Recovery Imaging Job |
        """
        company = company or self.generate_data_recovery_company()
        case = case or self.generate_data_recovery_case(company=company)
        engineer = engineer or self.generate_data_recovery_engineer(company=company)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        method = method or random.choice(company.get("recovery_methods", self.RECOVERY_METHODS))
        capacity = float(case.get("capacity_gb", 1000.0) or 1000.0)
        duration = round(random.uniform(1.5, 24.0), 1)
        image_size = round(capacity * random.uniform(0.65, 1.0), 1)
        record = {
            "job_id": f"drimg_{secrets.token_hex(4)}",
            "job_code": f"IMG-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "case_id": case.get("case_id"),
            "case_number": case.get("case_number"),
            "engineer_id": engineer.get("engineer_id"),
            "engineer_name": engineer.get("name"),
            "date": day.isoformat(),
            "start_time": random.choice(["08:00", "09:00", "10:00", "13:00", "18:00", "22:00"]),
            "method": method,
            "source_device": random.choice(["Hard Drive", "SSD", "NVMe", "RAID Array", "USB Flash", "SD Card", "Server", "Tape"]),
            "destination_media": random.choice(["Forensic Image", "Clean Drive", "RAID", "NAS", "Encrypted SSD", "Cloud Vault"]),
            "duration_hours": duration,
            "capacity_gb": capacity,
            "image_size_gb": image_size,
            "compression": random.choice(["None", "Low", "Medium", "High"]),
            "bad_sectors": random.randint(0, 450),
            "read_errors": random.randint(0, 120),
            "image_verified": random.choice([True, True, False]),
            "md5_hash": secrets.token_hex(16),
            "write_blocked": True,
            "original_preserved": True,
            "company": company,
            "case": case,
            "engineer": engineer,
            "status": status or random.choice(["queued", "imaging", "imaging", "completed", "verified", "failed", "retry"]),
            "notes": random.choice(["", "Source write-blocked", "Imaging completed", "Multiple read retries", "Forensic hash recorded"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Data Recovery Quote")
    def generate_data_recovery_quote(self, company=None, case=None, quote_date=None, discount_percent=None, status=None, overrides=None):
        """Generates a recovery quote with labor, parts, urgency fee, discount, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``case`` (default ``None``): Optional existing recovery case record to link or reuse.
        - ``quote_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``quote_id``, ``quote_number``, ``company_id``, ``case_id``, ``case_number``, ``customer_name``, ``date``, ``valid_until``, ``labor_cost``, ``parts_cost``, ``urgency_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``success_fee_percent``, ``estimated_days``, ``no_recovery_no_fee``, ``approved``, ``approval_date``, ``company``, ``case``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Data Recovery Quote |
        """
        company = company or self.generate_data_recovery_company()
        case = case or self.generate_data_recovery_case(company=company)
        day = date.fromisoformat(str(quote_date)) if quote_date else self._date_from_days(0)
        priority = case.get("priority", "Standard")
        base = float(case.get("estimated_cost", 2500.0))
        labor = round(base * 0.65, 2)
        parts = round(base * 0.2, 2)
        urgency = round(base * (0.45 if priority == "Emergency" else (0.25 if priority == "Expedited" else (0.1 if priority == "Priority" else 0.0))), 2)
        subtotal = round(labor + parts + urgency, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        approved = random.choice([True, True, False])
        record = {
            "quote_id": f"drq_{secrets.token_hex(4)}",
            "quote_number": f"QUO-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "case_id": case.get("case_id"),
            "case_number": case.get("case_number"),
            "customer_name": case.get("customer_name"),
            "date": day.isoformat(),
            "valid_until": (day + timedelta(days=random.choice([7, 14, 30]))).isoformat(),
            "labor_cost": labor,
            "parts_cost": parts,
            "urgency_fee": urgency,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "success_fee_percent": int(company.get("success_fee_percent", 20) or 20),
            "estimated_days": int(case.get("estimated_days", 5) or 5),
            "no_recovery_no_fee": bool(company.get("no_recovery_no_fee")),
            "approved": approved,
            "approval_date": (day + timedelta(days=random.randint(0, 3))).isoformat() if approved else None,
            "company": company,
            "case": case,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["draft", "sent", "sent", "approved", "accepted", "declined", "expired"]),
            "notes": random.choice(["", "Includes clean room work", "Parts required", "Quote valid for 14 days", "Customer requested invoice"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Data Recovery Verification Report")
    def generate_data_recovery_verification_report(self, case=None, engineer=None, report_date=None, status=None, overrides=None):
        """Generates a verification report with files found/recovered, recoverable percent and integrity result.

        Arguments:
        - ``case`` (default ``None``): Optional existing recovery case record to link or reuse.
        - ``engineer`` (default ``None``): Optional engineer value; the default or a generated value is used when omitted.
        - ``report_date`` (default ``None``): Optional report date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``report_id``, ``report_code``, ``case_id``, ``case_number``, ``engineer_id``, ``engineer_name``, ``date``, ``files_found``, ``files_recovered``, ``files_corrupted``, ``recoverable_percent``, ``directories_found``, ``data_types_recovered``, ``bad_sectors``, ``checksum_verified``, ``preview_available``, ``preview_file_count``, ``result``, ``delivery_ready``, ``case``, ``engineer``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Data Recovery Verification Report |
        """
        case = case or self.generate_data_recovery_case()
        engineer = engineer or self.generate_data_recovery_engineer(company=case.get("company"))
        day = date.fromisoformat(str(report_date)) if report_date else self._date_from_days(0)
        files_found = random.randint(100, 500000)
        percent = round(random.uniform(35, 99), 1)
        files_recovered = int(files_found * percent / 100.0)
        record = {
            "report_id": f"drv_{secrets.token_hex(4)}",
            "report_code": f"VER-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "case_id": case.get("case_id"),
            "case_number": case.get("case_number"),
            "engineer_id": engineer.get("engineer_id"),
            "engineer_name": engineer.get("name"),
            "date": day.isoformat(),
            "files_found": files_found,
            "files_recovered": files_recovered,
            "files_corrupted": files_found - files_recovered,
            "recoverable_percent": percent,
            "directories_found": random.randint(10, 5000),
            "data_types_recovered": random.sample(["Photos", "Documents", "Videos", "Databases", "Emails", "Spreadsheets", "Music"], k=random.randint(2, 5)),
            "bad_sectors": random.randint(0, 500),
            "checksum_verified": random.choice([True, True, False]),
            "preview_available": random.choice([True, True, False]),
            "preview_file_count": random.randint(1, 30),
            "result": "complete" if percent >= 90 else ("partial" if percent >= 40 else "limited"),
            "delivery_ready": percent >= 40,
            "case": case,
            "engineer": engineer,
            "status": status or random.choice(["draft", "completed", "completed", "verified", "approved", "rejected"]),
            "notes": random.choice(["", "Client preview approved", "Most files intact", "Some corruption found", "Ready for delivery"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Data Recovery Delivery")
    def generate_data_recovery_delivery(self, case=None, customer_name=None, delivery_date=None, status=None, overrides=None):
        """Generates a recovered-data delivery with method, media, encryption, chain of custody and status.

        Arguments:
        - ``case`` (default ``None``): Optional existing recovery case record to link or reuse.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``delivery_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``delivery_id``, ``delivery_code``, ``case_id``, ``case_number``, ``customer_name``, ``date``, ``delivery_method``, ``delivery_medium``, ``size_gb``, ``encrypted``, ``password_provided_separately``, ``chain_of_custody_signed``, ``identity_verified``, ``courier_tracking``, ``delivery_fee``, ``received_by``, ``follow_up_days``, ``case``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Data Recovery Delivery |
        """
        case = case or self.generate_data_recovery_case()
        customer_name = customer_name or case.get("customer_name") or self._person()
        day = date.fromisoformat(str(delivery_date)) if delivery_date else self._date_from_days(0)
        method = random.choice(["Encrypted Drive", "Cloud Link", "On-site Handover", "Courier", "Customer Drive"])
        record = {
            "delivery_id": f"drdl_{secrets.token_hex(4)}",
            "delivery_code": f"DLV-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "case_id": case.get("case_id"),
            "case_number": case.get("case_number"),
            "customer_name": customer_name,
            "date": day.isoformat(),
            "delivery_method": method,
            "delivery_medium": random.choice(["Encrypted SSD", "Encrypted HDD", "Cloud Download", "Original Drive", "USB Drive"]),
            "size_gb": round(float(case.get("capacity_gb", 1000.0)) * random.uniform(0.5, 0.95), 1),
            "encrypted": method in ("Encrypted Drive", "Cloud Link"),
            "password_provided_separately": True,
            "chain_of_custody_signed": random.choice([True, True, False]),
            "identity_verified": True,
            "courier_tracking": f"TRK-{secrets.token_hex(4).upper()}" if method == "Courier" else None,
            "delivery_fee": round(random.uniform(0, 350), 2),
            "received_by": self._person(),
            "follow_up_days": random.choice([3, 7, 14]),
            "case": case,
            "status": status or random.choice(["scheduled", "shipped", "in_transit", "delivered", "delivered", "returned", "failed"]),
            "notes": random.choice(["", "Signature captured", "Media encrypted", "Cloud link expires in 7 days", "Client confirmed files"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Data Recovery Lab Equipment")
    def generate_data_recovery_lab_equipment(self, company=None, name=None, category=None, status=None, overrides=None):
        """Generates lab equipment with category, serial, calibration dates, condition and cost.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``equipment_id``, ``equipment_code``, ``company_id``, ``company_name``, ``name``, ``category``, ``model``, ``serial_number``, ``quantity``, ``condition``, ``last_calibration_date``, ``next_calibration_date``, ``calibration_passed``, ``firmware_version``, ``location``, ``purchase_price``, ``replacement_cost``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Data Recovery Lab Equipment |
        """
        company = company or self.generate_data_recovery_company()
        category = category or random.choice(["Imaging", "Clean Room", "Soldering", "Diagnostic", "Storage", "Forensic", "Power"])
        name = name or f"{category} {random.choice(['Station', 'Tool Kit', 'Analyzer', 'Chamber', 'Bench'])} {random.randint(1, 40)}"
        last_cal = self._now().date() - timedelta(days=random.randint(10, 300))
        cost = round(random.uniform(500, 45000), 2)
        record = {
            "equipment_id": f"dreq_{secrets.token_hex(4)}",
            "equipment_code": f"EQ-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "name": name,
            "category": category,
            "model": f"{category[:3].upper()}-{random.randint(100, 999)}",
            "serial_number": f"SN-{secrets.token_hex(5).upper()}",
            "quantity": random.randint(1, 10),
            "condition": random.choice(["New", "Excellent", "Good", "Good", "Fair", "Needs calibration"]),
            "last_calibration_date": last_cal.isoformat(),
            "next_calibration_date": (last_cal + timedelta(days=random.choice([90, 180, 365]))).isoformat(),
            "calibration_passed": random.choice([True, True, False]),
            "firmware_version": f"{random.randint(1, 6)}.{random.randint(0, 12)}.{random.randint(0, 8)}",
            "location": random.choice(["Lab 1", "Lab 2", "Clean Room", "Bench A", "Bench B", "Storage Room"]),
            "purchase_price": cost,
            "replacement_cost": round(cost * random.uniform(0.85, 1.15), 2),
            "company": company,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["ready", "ready", "in_use", "maintenance", "calibration_due", "retired"]),
            "notes": random.choice(["", "Calibrated recently", "Reserved for urgent cases", "Needs firmware update", "Backup unit available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Data Recovery Invoice")
    def generate_data_recovery_invoice(self, company=None, recovery_case=None, quote=None, delivery=None, lab_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled data-recovery invoice from cases, quotes, deliveries and lab fees.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``recovery_case`` (default ``None``): Optional recovery case value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``delivery`` (default ``None``): Optional delivery value; the default or a generated value is used when omitted.
        - ``lab_fee`` (default ``None``): Optional lab fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``case_id``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Data Recovery Invoice |
        """
        company = company or self.generate_data_recovery_company()
        items = []
        if quote:
            items.append({"description": f"Data recovery service {quote.get('quote_number', '')}", "quantity": 1, "unit_price": float(quote.get("subtotal", 0.0))})
        elif recovery_case:
            items.append({"description": f"Data recovery case {recovery_case.get('case_number', '')}", "quantity": 1, "unit_price": float(recovery_case.get("estimated_cost", 0.0))})
        if delivery:
            items.append({"description": f"Delivery via {delivery.get('delivery_method', 'secure media')}", "quantity": 1, "unit_price": float(delivery.get("delivery_fee", 0.0))})
        if lab_fee is not None:
            items.append({"description": "Clean room lab fee", "quantity": 1, "unit_price": float(lab_fee)})
        if not items:
            items.append({"description": "Data recovery evaluation", "quantity": 1, "unit_price": 500.0})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"dri_{secrets.token_hex(4)}",
            "invoice_number": f"INV-DRC-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "case_id": (recovery_case or quote.get("case") or {}).get("case_id") if isinstance(recovery_case or quote, dict) else None,
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": company.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Bank Transfer", "Apple Pay", "Cash", "Corporate Account"]),
            "company": company,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Case closed", "No recovery no fee applied", "Delivery included"]),
        }
        return self._merge_overrides(record, overrides)
