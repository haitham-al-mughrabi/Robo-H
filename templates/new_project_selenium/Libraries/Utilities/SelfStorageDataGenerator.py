import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SelfStorageDataGenerator:
    """
    Robot Framework library for self-storage facility test data: facilities,
    storage units, tenants, rentals, access logs, invoices and unit auctions.

    Examples:
    | ${facility}= | Generate Storage Facility | city="Riyadh" |
    | ${unit}= | Generate Storage Unit | size="10x10 ft" |
    | ${rental}= | Generate Storage Rental | unit=${unit} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    UNIT_SIZES = ["5x5 ft", "5x10 ft", "10x10 ft", "10x15 ft", "10x20 ft", "20x20 ft", "25x30 ft", "Parking Space", "Locker 3x3 ft"]
    UNIT_TYPES = ["Standard", "Climate Controlled", "Drive-Up", "Interior", "Ground Floor", "Upper Floor", "Vehicle Parking", "Business Storage", "Archive Storage"]
    FACILITY_TYPES = ["Self Storage", "Climate Warehouse", "RV & Boat Storage", "Business Storage", "Archive Storage", "Secure Lockers", "Vehicle Storage"]
    TENANT_TYPES = ["Personal", "Household", "Student", "Business", "Small Business", "Office", "Moving Transition", "Vehicle Owner"]
    RENTAL_STATUSES = ["reserved", "active", "active", "active", "paid", "past_due", "pre_lien", "lien", "vacated", "cancelled"]
    ACCESS_TYPES = ["Keypad Code", "Keycard", "Mobile App", "Padlock", "Gate Code", "Biometric", "Reception"]
    ITEM_CATEGORIES = ["Furniture", "Boxes", "Appliances", "Business Inventory", "Seasonal Decor", "Clothing", "Tools", "Documents", "Sports Gear", "Vehicle", "Personal Items", "Documents/Archive"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]
    FACILITY_NAMES = ["SecureSpace Riyadh", "StoreX", "CityVault Storage", "Gulf Self Storage", "ExtraSpace KSA", "Cube Storage", "SafeBox Storage"]
    PLANS = {"Month-to-Month": 1.0, "6 Months": 0.9, "12 Months": 0.82, "Student 3 Months": 0.88, "Business Annual": 0.85}

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(SelfStorageDataGenerator.FIRST_NAMES)} {random.choice(SelfStorageDataGenerator.LAST_NAMES)}"

    @keyword("Get Storage Unit Sizes")
    def get_storage_unit_sizes(self):
        """Returns supported storage unit sizes.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Storage Unit Sizes |
        """
        return list(self.UNIT_SIZES)

    @keyword("Get Storage Unit Types")
    def get_storage_unit_types(self):
        """Returns supported storage unit types.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Storage Unit Types |
        """
        return list(self.UNIT_TYPES)

    @keyword("Generate Storage Facility")
    def generate_storage_facility(self, name=None, facility_type=None, city=None, status=None):
        """Generates a storage facility with units, occupancy, security, access and revenue.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``facility_type`` (default ``None``): Optional facility type override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``facility_id``, ``facility_code``, ``name``, ``facility_type``, ``operator``, ``city``, ``district``, ``address``, ``latitude``, ``longitude``, ``total_units``, ``occupied_units``, ``vacant_units``, ``occupancy_percent``, ``rentable_area_sqm``, ``floors``, ``unit_types``, ``unit_sizes``, ``drive_up_units``, ``climate_controlled_units``, ``elevators``, ``loading_docks``, ``trolleys_available``, ``access_hours``, ``gate_access``, ``unit_alarm``, ``cctv_24h``, ``security_guard``, ``on_site_manager``, ``insurance_available``, ``moving_supplies_shop``, ``free_trolley_use``, ``average_monthly_rate_sqm``, ``currency``, ``monthly_revenue``, ``rating``, ``reviews_count``, ``opened_year``, ``status``.

        Example:
        | ${result}= | Generate Storage Facility |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.FACILITY_NAMES)} {city}"
        facility_type = facility_type or random.choice(self.FACILITY_TYPES)
        if facility_type not in self.FACILITY_TYPES:
            facility_type = "Self Storage"
        units = random.randint(30, 600)
        occupied = int(units * random.uniform(0.45, 0.95))
        return {
            "facility_id": f"ssf_{secrets.token_hex(4)}",
            "facility_code": f"SS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "facility_type": facility_type,
            "operator": random.choice(["StoreX", "SecureSpace", "ExtraSpace", "Local Operator", "REIT Group", "Independent"]),
            "city": city,
            "district": random.choice(["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Industrial Area", "Al Nakheel", "Highway Area"]),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Industrial Road', 'Highway Exit'])}, {city}",
            "latitude": round(random.uniform(18.0, 31.0), 5),
            "longitude": round(random.uniform(35.0, 50.0), 5),
            "total_units": units,
            "occupied_units": occupied,
            "vacant_units": units - occupied,
            "occupancy_percent": round(occupied * 100.0 / max(1, units), 1),
            "rentable_area_sqm": round(random.uniform(500, 25000), 1),
            "floors": random.randint(1, 8),
            "unit_types": random.sample(self.UNIT_TYPES, k=random.randint(2, 5)),
            "unit_sizes": random.sample(self.UNIT_SIZES, k=random.randint(3, 6)),
            "drive_up_units": random.randint(0, units // 3),
            "climate_controlled_units": random.randint(0, units // 2),
            "elevators": random.randint(0, 4),
            "loading_docks": random.randint(0, 4),
            "trolleys_available": random.choice([True, True, False]),
            "access_hours": random.choice(["24/7", "06:00-23:00", "06:00-22:00", "07:00-21:00"]),
            "gate_access": random.choice(["Keypad", "Keycard", "App + Keypad", "License plate recognition"]),
            "unit_alarm": random.choice([True, True, False]),
            "cctv_24h": True,
            "security_guard": random.choice([True, True, False]),
            "on_site_manager": random.choice([True, True, False]),
            "insurance_available": random.choice([True, True, False]),
            "moving_supplies_shop": random.choice([True, False]),
            "free_trolley_use": True,
            "average_monthly_rate_sqm": round(random.uniform(60, 180), 2),
            "currency": "SAR",
            "monthly_revenue": round(occupied * random.uniform(250, 1500), 2),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(10, 1200),
            "opened_year": random.randint(2010, 2025),
            "status": status or random.choice(["operational", "operational", "operational", "expanding", "renovation", "closed"]),
        }

    @keyword("Generate Storage Unit")
    def generate_storage_unit(self, facility=None, size=None, unit_type=None, status=None):
        """Generates a storage unit with size, type, features, pricing and occupancy status.

        Arguments:
        - ``facility`` (default ``None``): Optional storage facility dictionary used to link fields.
        - ``size`` (default ``None``): Optional size override or crew size depending on the keyword.
        - ``unit_type`` (default ``None``): Optional storage unit type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``unit_id``, ``unit_number``, ``facility_id``, ``facility_name``, ``city``, ``size``, ``size_m2``, ``unit_type``, ``floor``, ``indoor``, ``climate_controlled``, ``drive_up``, ``temperature_c``, ``humidity_percent``, ``door_type``, ``lock_required``, ``locker_included``, ``shelving``, ``lighting``, ``power_outlet``, ``sprinkler``, ``alarm_sensor``, ``monthly_price``, ``weekly_price``, ``daily_price``, ``admin_fee``, ``deposit``, ``currency``, ``current_tenant``, ``current_rental_id``, ``occupied_since``, ``occupancy_status``, ``out_of_service``, ``status``.

        Example:
        | ${result}= | Generate Storage Unit |
        """
        facility = facility or self.generate_storage_facility()
        size = size or random.choice(facility.get("unit_sizes", self.UNIT_SIZES))
        if size not in self.UNIT_SIZES:
            size = random.choice(self.UNIT_SIZES)
        unit_type = unit_type or random.choice(facility.get("unit_types", self.UNIT_TYPES))
        if unit_type not in self.UNIT_TYPES:
            unit_type = "Standard"
        base_by_size = {"Locker 3x3 ft": 180, "5x5 ft": 280, "5x10 ft": 450, "10x10 ft": 850, "10x15 ft": 1250, "10x20 ft": 1600, "20x20 ft": 2800, "25x30 ft": 4500, "Parking Space": 400}
        base = float(base_by_size.get(size, 900))
        if unit_type == "Climate Controlled":
            base *= 1.25
        elif unit_type == "Drive-Up":
            base *= 1.15
        occupied = random.choice([True, True, False])
        return {
            "unit_id": f"ssu_{secrets.token_hex(4)}",
            "unit_number": f"{random.choice(['A', 'B', 'C', 'D', 'E', 'F'])}{random.randint(100, 999)}",
            "facility_id": facility.get("facility_id"),
            "facility_name": facility.get("name"),
            "city": facility.get("city"),
            "size": size,
            "size_m2": round({"Locker 3x3 ft": 0.8, "5x5 ft": 2.3, "5x10 ft": 4.6, "10x10 ft": 9.3, "10x15 ft": 13.9, "10x20 ft": 18.6, "20x20 ft": 37.2, "25x30 ft": 69.7, "Parking Space": 12.5}.get(size, 10.0), 1),
            "unit_type": unit_type,
            "floor": random.choice(["Ground Floor", "1st Floor", "2nd Floor", "3rd Floor", "Basement", "Outdoor"]),
            "indoor": unit_type != "Drive-Up" and size != "Parking Space" and random.choice([True, True, False]) or unit_type not in ("Drive-Up",) and size == "Parking Space",
            "climate_controlled": unit_type == "Climate Controlled",
            "drive_up": unit_type == "Drive-Up",
            "temperature_c": round(random.uniform(18, 26), 1) if unit_type == "Climate Controlled" else round(random.uniform(22, 38), 1),
            "humidity_percent": random.randint(35, 60),
            "door_type": random.choice(["Roll-up", "Swing door", "Sliding door", "Keypad locked"]),
            "lock_required": True,
            "locker_included": random.choice([False, False, True]),
            "shelving": random.choice([False, False, True]),
            "lighting": random.choice([True, True, False]),
            "power_outlet": random.choice([False, False, True]),
            "sprinkler": random.choice([True, True, False]),
            "alarm_sensor": random.choice([True, True, False]),
            "monthly_price": round(base * random.uniform(0.9, 1.25), 2),
            "weekly_price": round(base / 4.0 * random.uniform(1.1, 1.4), 2),
            "daily_price": round(base / 30.0 * random.uniform(1.5, 2.2), 2),
            "admin_fee": round(random.uniform(0, 150), 2),
            "deposit": round(random.uniform(0, 500), 2),
            "currency": "SAR",
            "current_tenant": self._person() if occupied else None,
            "current_rental_id": f"ssr_{secrets.token_hex(3)}" if occupied else None,
            "occupied_since": (date.today() - timedelta(days=random.randint(0, 300))).isoformat() if occupied else None,
            "occupancy_status": "occupied" if occupied else "vacant",
            "out_of_service": not occupied and random.choice([False, False, False, True]),
            "status": status or ("occupied" if occupied else random.choice(["vacant", "vacant", "vacant", "reserved", "maintenance", "blocked"])),
        }

    @keyword("Generate Storage Tenant")
    def generate_storage_tenant(self, name=None, tenant_type=None, city=None, status=None):
        """Generates a storage tenant profile with contact, ID, billing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``tenant_type`` (default ``None``): Optional tenant type value used to override the generated default; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tenant_id``, ``tenant_number``, ``name``, ``company_name``, ``tenant_type``, ``phone``, ``email``, ``national_id``, ``id_type``, ``address``, ``city``, ``emergency_contact_name``, ``emergency_contact_phone``, ``unit_id``, ``unit_size``, ``preferred_access_type``, ``autopay``, ``payment_method``, ``billing_day``, ``insurance_plan``, ``military_discount``, ``student_discount``, ``senior_discount``, ``loyalty_points``, ``referral_source``, ``status``.

        Example:
        | ${result}= | Generate Storage Tenant |
        """
        name = name or self._person()
        tenant_type = tenant_type or random.choice(self.TENANT_TYPES)
        if tenant_type not in self.TENANT_TYPES:
            tenant_type = "Personal"
        return {
            "tenant_id": f"sst_{secrets.token_hex(4)}",
            "tenant_number": f"T-{random.randint(100000, 999999)}",
            "name": name,
            "company_name": random.choice(["Al Noor Trading", "Small Business", "Riyadh Events", "E-commerce Seller", "Contractor", "None"]) if tenant_type in ("Business", "Small Business", "Office") else None,
            "tenant_type": tenant_type,
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"tenant_{secrets.token_hex(3)}@example.sa",
            "national_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "id_type": random.choice(["National ID", "Iqama", "Commercial Registration", "Passport"]),
            "address": f"{random.choice(['Olaya Street', 'King Fahd Road', 'Tahlia Street'])}, {city or random.choice(self.CITIES)}",
            "city": city or random.choice(self.CITIES),
            "emergency_contact_name": self._person(),
            "emergency_contact_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "unit_id": f"ssu_{secrets.token_hex(3)}",
            "unit_size": random.choice(self.UNIT_SIZES),
            "preferred_access_type": random.choice(self.ACCESS_TYPES),
            "autopay": random.choice([True, True, False]),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash"]),
            "billing_day": random.choice([1, 5, 10, 15, 20, 25]),
            "insurance_plan": random.choice(["None", "Tenant own", "Basic", "Premium", "Business"]),
            "military_discount": random.choice([False, False, False, True]),
            "student_discount": tenant_type == "Student" and random.choice([True, False]),
            "senior_discount": random.choice([False, False, False, True]),
            "loyalty_points": random.randint(0, 500),
            "referral_source": random.choice(["Google", "Friend", "Walk-in", "Moving company", "Online ad", "Returning tenant"]),
            "status": status or random.choice(["active", "active", "active", "new", "past_due", "inactive", "blacklisted"]),
        }

    @keyword("Generate Storage Rental")
    def generate_storage_rental(self, tenant=None, unit=None, facility=None, start_days_ago=None, plan=None, status=None):
        """Generates a storage rental agreement with dates, plan, rent, deposit, payments and status.

        Arguments:
        - ``tenant`` (default ``None``): Optional storage tenant dictionary used to link fields.
        - ``unit`` (default ``None``): Optional storage unit dictionary used to link fields.
        - ``facility`` (default ``None``): Optional storage facility dictionary used to link fields.
        - ``start_days_ago`` (default ``None``): Optional number of days before today when the record started.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_number``, ``tenant_id``, ``tenant_name``, ``tenant_phone``, ``unit_id``, ``unit_number``, ``unit_size``, ``unit_type``, ``facility_id``, ``facility_name``, ``city``, ``plan``, ``monthly_rent``, ``base_monthly_rent``, ``plan_discount_percent``, ``deposit_paid``, ``admin_fee``, ``total_due_at_move_in``, ``currency``, ``start_date``, ``end_date``, ``autopay``, ``payment_method``, ``billing_day``, ``next_due_date``, ``amount_due``, ``late_fees``, ``paid_current``, ``access_type``, ``access_code``, ``unit_alarm_enabled``, ``insurance_plan``, ``declared_contents_value``, ``estimated_contents``, ``lock_provided``, ``move_in_completed``, ``move_out_date``, ``transfer_allowed``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Storage Rental |
        """
        unit = unit or self.generate_storage_unit(facility=facility)
        tenant = tenant or self.generate_storage_tenant()
        plan = plan or random.choice(list(self.PLANS.keys()))
        if plan not in self.PLANS:
            plan = "Month-to-Month"
        start = date.today() - timedelta(days=int(start_days_ago) if start_days_ago is not None else random.randint(0, 240))
        end = date.today() + timedelta(days=random.choice([1, 10, 30, 60, 90, 180]))
        base_rent = float(unit.get("monthly_price", 800))
        discount = self.PLANS[plan]
        rent = round(base_rent * discount, 2)
        deposit = float(unit.get("deposit", 200))
        admin = float(unit.get("admin_fee", 100))
        paid_until = date.today() + timedelta(days=random.choice([0, 5, 15, 30]))
        balance = round(rent if random.choice([True, False]) else 0.0, 2)
        return {
            "rental_id": f"ssr_{secrets.token_hex(5)}",
            "rental_number": f"RENT-{start.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "tenant_id": tenant.get("tenant_id"),
            "tenant_name": tenant.get("name"),
            "tenant_phone": tenant.get("phone"),
            "unit_id": unit.get("unit_id"),
            "unit_number": unit.get("unit_number"),
            "unit_size": unit.get("size"),
            "unit_type": unit.get("unit_type"),
            "facility_id": unit.get("facility_id") or (facility or {}).get("facility_id"),
            "facility_name": unit.get("facility_name") or (facility or {}).get("name"),
            "city": unit.get("city") or (facility or {}).get("city", random.choice(self.CITIES)),
            "plan": plan,
            "monthly_rent": rent,
            "base_monthly_rent": base_rent,
            "plan_discount_percent": round((1 - discount) * 100, 1),
            "deposit_paid": deposit,
            "admin_fee": admin,
            "total_due_at_move_in": round(rent + deposit + admin, 2),
            "currency": "SAR",
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "autopay": bool(tenant.get("autopay", False)),
            "payment_method": tenant.get("payment_method", random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash"])),
            "billing_day": int(tenant.get("billing_day", 15)),
            "next_due_date": paid_until.isoformat(),
            "amount_due": balance,
            "late_fees": round(balance * 0.1, 2) if random.random() < 0.2 else 0.0,
            "paid_current": balance <= 0,
            "access_type": random.choice(self.ACCESS_TYPES),
            "access_code": f"{random.randint(100000, 999999)}",
            "unit_alarm_enabled": random.choice([True, True, False]),
            "insurance_plan": tenant.get("insurance_plan", "None"),
            "declared_contents_value": round(random.uniform(1000, 120000), 2),
            "estimated_contents": random.sample(self.ITEM_CATEGORIES, k=random.randint(2, 5)),
            "lock_provided": random.choice([True, False]),
            "move_in_completed": random.choice([True, True, False]),
            "move_out_date": None,
            "transfer_allowed": random.choice([True, False]),
            "status": status or random.choice(self.RENTAL_STATUSES),
            "notes": random.choice(["", "Tenant requested gate code for spouse", "Fragile items inside", "Business inventory", "Seasonal storage", "Autopay enrolled"]),
            "created_at": self._iso(self._now() - timedelta(days=(date.today() - start).days)),
        }

    @keyword("Generate Storage Access Log")
    def generate_storage_access_log(self, rental=None, tenant=None, unit=None, access_days_ago=None, access_type=None, status=None):
        """Generates a storage facility access log entry with gate/unit events and validation.

        Arguments:
        - ``rental`` (default ``None``): Optional storage rental dictionary used to link fields.
        - ``tenant`` (default ``None``): Optional storage tenant dictionary used to link fields.
        - ``unit`` (default ``None``): Optional storage unit dictionary used to link fields.
        - ``access_days_ago`` (default ``None``): Optional number of days before today for the access event.
        - ``access_type`` (default ``None``): Optional access type value used to override the generated default; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``log_id``, ``access_reference``, ``facility_id``, ``facility_name``, ``tenant_id``, ``tenant_name``, ``unit_id``, ``unit_number``, ``access_time``, ``access_type``, ``direction``, ``gate``, ``keypad_code_used``, ``keycard_used``, ``mobile_app_used``, ``granted``, ``denial_reason``, ``duration_minutes``, ``accompanied_by``, ``vehicle_plate``, ``alarm_triggered``, ``cctv_clip_available``, ``operator``, ``status``.

        Example:
        | ${result}= | Generate Storage Access Log |
        """
        access_time = self._now() - timedelta(days=int(access_days_ago) if access_days_ago is not None else random.randint(0, 30), hours=random.randint(1, 12))
        return {
            "log_id": f"ssal_{secrets.token_hex(4)}",
            "access_reference": f"ACC-{random.randint(100000000, 999999999)}",
            "facility_id": (rental or {}).get("facility_id") or (unit or {}).get("facility_id"),
            "facility_name": (rental or {}).get("facility_name") or (unit or {}).get("facility_name"),
            "tenant_id": (tenant or {}).get("tenant_id") or (rental or {}).get("tenant_id"),
            "tenant_name": (tenant or {}).get("name") or (rental or {}).get("tenant_name"),
            "unit_id": (unit or {}).get("unit_id") or (rental or {}).get("unit_id"),
            "unit_number": (unit or {}).get("unit_number") or (rental or {}).get("unit_number"),
            "access_time": self._iso(access_time),
            "access_type": access_type or random.choice(self.ACCESS_TYPES),
            "direction": random.choice(["Entry", "Exit", "Unit open", "Unit close"]),
            "gate": random.choice(["Main Gate", "Pedestrian Gate", "Loading Dock Gate", "North Gate", "South Gate"]),
            "keypad_code_used": random.choice([True, True, False]),
            "keycard_used": random.choice([False, False, True]),
            "mobile_app_used": random.choice([False, True]),
            "granted": random.choice([True, True, True, True, False]),
            "denial_reason": None,
            "duration_minutes": random.randint(2, 120),
            "accompanied_by": self._person() if random.random() < 0.2 else None,
            "vehicle_plate": f"{random.randint(1000, 9999)} {random.choice(['أ', 'ب', 'ج'])}" if random.random() < 0.4 else None,
            "alarm_triggered": random.choice([False, False, False, True]),
            "cctv_clip_available": random.choice([True, False]),
            "operator": None if random.random() < 0.8 else self._person(),
            "status": status or random.choice(["granted", "granted", "granted", "granted", "exit", "denied", "alarm", "manual_override"]),
        }

    @keyword("Generate Storage Inventory Record")
    def generate_storage_inventory_record(self, rental=None, items_count=None, inspection_date=None, status=None):
        """Generates a storage unit contents inventory record with categories, value and condition.

        Arguments:
        - ``rental`` (default ``None``): Optional storage rental dictionary used to link fields.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``inventory_id``, ``inventory_number``, ``rental_id``, ``rental_number``, ``tenant_name``, ``unit_number``, ``unit_size``, ``inspection_date``, ``inspected_by``, ``items``, ``items_count``, ``estimated_total_value``, ``currency``, ``occupancy_check``, ``cleanliness``, ``pest_signs``, ``damage_noted``, ``photos_count``, ``compliant_with_rules``, ``prohibited_items_observed``, ``status``.

        Example:
        | ${result}= | Generate Storage Inventory Record |
        """
        rental = rental or self.generate_storage_rental()
        count = int(items_count) if items_count is not None else random.randint(4, 15)
        items = []
        total_value = 0.0
        for index in range(count):
            category = random.choice(self.ITEM_CATEGORIES)
            value = round(random.uniform(100, 12000), 2)
            total_value += value
            items.append({"item_number": index + 1, "category": category, "description": random.choice(["Sofa set", "Boxes of clothes", "Fridge", "Dining table", "Office chairs", "Winter decorations", "Business stock", "Documents archive", "Bicycle", "TV", "Mattress", "Tools"]), "quantity": random.randint(1, 10), "estimated_value": value, "fragile": category in ("Appliances", "Documents") or random.choice([False, False, True]), "stacked": random.choice([True, False])})
        return {
            "inventory_id": f"ssi_{secrets.token_hex(4)}",
            "inventory_number": f"INV-{random.randint(100000, 999999)}",
            "rental_id": rental.get("rental_id"),
            "rental_number": rental.get("rental_number"),
            "tenant_name": rental.get("tenant_name"),
            "unit_number": rental.get("unit_number"),
            "unit_size": rental.get("unit_size"),
            "inspection_date": date.fromisoformat(str(inspection_date)[:10]).isoformat() if inspection_date else (date.today() - timedelta(days=random.randint(0, 30))).isoformat(),
            "inspected_by": self._person(),
            "items": items,
            "items_count": len(items),
            "estimated_total_value": round(total_value, 2),
            "currency": "SAR",
            "occupancy_check": random.choice(["full", "partially_full", "empty", "overfull"]),
            "cleanliness": random.choice(["clean", "clean", "fair", "dirty"]),
            "pest_signs": random.choice([False, False, False, True]),
            "damage_noted": random.choice([False, False, True]),
            "photos_count": random.randint(0, 12),
            "compliant_with_rules": random.choice([True, True, True, False]),
            "prohibited_items_observed": random.sample(["None", "None", "Flammables", "Food items", "Live animals", "Illegal goods"], k=1),
            "status": status or random.choice(["draft", "completed", "completed", "reviewed", "disputed", "follow_up_required"]),
        }

    @keyword("Generate Storage Invoice")
    def generate_storage_invoice(self, rental=None, tenant=None, period_start=None, discount_percent=None, status=None):
        """Generates a storage invoice with rent, fees, late charges, discount, VAT and payment.

        Arguments:
        - ``rental`` (default ``None``): Optional storage rental dictionary used to link fields.
        - ``tenant`` (default ``None``): Optional storage tenant dictionary used to link fields.
        - ``period_start`` (default ``None``): Optional start date of the billing/report period (ISO date).
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``rental_id``, ``rental_number``, ``tenant_name``, ``tenant_phone``, ``unit_number``, ``unit_size``, ``period_start``, ``period_end``, ``lines``, ``subtotal``, ``discount_percent``, ``discount``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``issue_date``, ``due_date``, ``payment_method``, ``autopay_processed``, ``payment_status``, ``late_fee``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Storage Invoice |
        """
        rental = rental or self.generate_storage_rental()
        tenant = tenant or {"name": rental.get("tenant_name"), "phone": rental.get("tenant_phone")}
        start = date.fromisoformat(str(period_start)[:10]) if period_start else date.today().replace(day=1)
        end = start + timedelta(days=29)
        rent = float(rental.get("monthly_rent", 800))
        lines = [{"description": f"{rental.get('unit_size', '10x10 ft')} unit {rental.get('unit_number', '')} monthly rent", "quantity": 1, "unit_price": rent, "line_total": rent}]
        fees = 0.0
        for desc, cost in random.sample([("Late fee", 80), ("Gate access card", 50), ("Admin fee", 100), ("Lock purchase", 60), ("Insurance - Basic", 95), ("Truck rental", 200)], k=random.randint(0, 3)):
            fees += cost
            lines.append({"description": desc, "quantity": 1, "unit_price": float(cost), "line_total": float(cost)})
        subtotal = round(rent + fees, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = round(total if random.choice([True, True, False]) else total * 0.5, 2)
        return {
            "invoice_id": f"ssiv_{secrets.token_hex(5)}",
            "invoice_number": f"SSI-{start.year}-{random.randint(10000, 99999)}",
            "rental_id": rental.get("rental_id"),
            "rental_number": rental.get("rental_number"),
            "tenant_name": tenant.get("name") or rental.get("tenant_name"),
            "tenant_phone": tenant.get("phone") or rental.get("tenant_phone"),
            "unit_number": rental.get("unit_number"),
            "unit_size": rental.get("unit_size"),
            "period_start": start.isoformat(),
            "period_end": end.isoformat(),
            "lines": lines,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(total - paid, 2),
            "currency": "SAR",
            "issue_date": date.today().isoformat(),
            "due_date": (start + timedelta(days=random.choice([0, 5, 10, 15]))).isoformat(),
            "payment_method": rental.get("payment_method", random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash"])),
            "autopay_processed": bool(rental.get("autopay", False)) and random.choice([True, False]),
            "payment_status": "paid" if paid >= total else ("partial" if paid > 0 else random.choice(["unpaid", "past_due"])),
            "late_fee": 0.0,
            "status": status or random.choice(["draft", "issued", "sent", "paid", "paid", "past_due", "void"]),
            "notes": random.choice(["", "Autopay enabled", "Balance carried forward", "Thank you for storing with us", "Insurance renewal due"]),
        }

    @keyword("Generate Unit Auction Notice")
    def generate_unit_auction_notice(self, rental=None, unit=None, auction_date_days_from_now=None, status=None):
        """Generates a lien/unit auction notice with outstanding balance, key date and status.

        Arguments:
        - ``rental`` (default ``None``): Optional storage rental dictionary used to link fields.
        - ``unit`` (default ``None``): Optional storage unit dictionary used to link fields.
        - ``auction_date_days_from_now`` (default ``None``): Optional day offset from today for the auction date.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``auction_id``, ``auction_number``, ``rental_id``, ``rental_number``, ``tenant_name``, ``tenant_phone``, ``unit_id``, ``unit_number``, ``unit_size``, ``facility_name``, ``notice_date``, ``overdue_since``, ``outstanding_balance``, ``outstanding_rent``, ``outstanding_fees``, ``currency``, ``notice_methods``, ``notice_acknowledged``, ``auction_date``, ``auction_time``, ``auction_location``, ``auctioneer``, ``minimum_bid``, ``estimated_contents_value``, ``deposit_required``, ``paid_to_stop``, ``payment_received``, ``auction_cancelled``, ``sale_proceeds``, ``surplus_to_tenant``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Unit Auction Notice |
        """
        rental = rental or self.generate_storage_rental(status="pre_lien")
        unit = unit or {"unit_id": rental.get("unit_id"), "unit_number": rental.get("unit_number"), "size": rental.get("unit_size")}
        auction_day = date.today() + timedelta(days=int(auction_date_days_from_now) if auction_date_days_from_now is not None else random.choice([14, 21, 30, 45]))
        balance = round(random.uniform(500, 9000), 2)
        return {
            "auction_id": f"ssa_{secrets.token_hex(4)}",
            "auction_number": f"AUC-{auction_day.year}-{random.randint(1000, 9999)}",
            "rental_id": rental.get("rental_id"),
            "rental_number": rental.get("rental_number"),
            "tenant_name": rental.get("tenant_name"),
            "tenant_phone": rental.get("tenant_phone"),
            "unit_id": unit.get("unit_id"),
            "unit_number": unit.get("unit_number"),
            "unit_size": unit.get("size"),
            "facility_name": rental.get("facility_name"),
            "notice_date": date.today().isoformat(),
            "overdue_since": (date.today() - timedelta(days=random.randint(45, 150))).isoformat(),
            "outstanding_balance": balance,
            "outstanding_rent": round(balance * 0.8, 2),
            "outstanding_fees": round(balance * 0.2, 2),
            "currency": "SAR",
            "notice_methods": random.sample(["Email", "SMS", "Registered Mail", "Phone Call", "WhatsApp"], k=random.randint(2, 4)),
            "notice_acknowledged": random.choice([True, False]),
            "auction_date": auction_day.isoformat(),
            "auction_time": random.choice(["10:00", "11:00", "13:00", "15:00"]),
            "auction_location": random.choice(["Facility premises", "Online auction platform", "Public auction yard", "Partner auctioneer"]),
            "auctioneer": self._person(),
            "minimum_bid": round(balance * random.uniform(0.5, 0.9), 2),
            "estimated_contents_value": round(balance * random.uniform(1.0, 4.0), 2),
            "deposit_required": round(random.uniform(100, 1500), 2),
            "paid_to_stop": balance,
            "payment_received": random.choice([False, False, True]),
            "auction_cancelled": False,
            "sale_proceeds": None,
            "surplus_to_tenant": None,
            "status": status or random.choice(["pre_lien", "lien", "auction_scheduled", "auction_scheduled", "auction_completed", "cancelled_paid", "cancelled"]),
            "notes": random.choice(["", "Tenant contacted - promised payment", "Final notice sent", "Unit contents not inspected", "Legal review completed"]),
        }
