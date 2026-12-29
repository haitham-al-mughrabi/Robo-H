import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class AutoRepairDataGenerator:
    """
    Robot Framework library for auto-repair garage test data: shops, customers,
    serviced vehicles, estimates, work orders, technicians, part orders,
    inspections and invoices.

    Examples:
    | ${shop}= | Generate Auto Repair Shop | city=Riyadh |
    | ${vehicle}= | Generate Serviced Vehicle | make=Toyota |
    | ${estimate}= | Generate Repair Estimate | vehicle=${vehicle} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SERVICE_TYPES = ["Oil Change", "Brake Service", "Tire Replacement", "Wheel Alignment", "Battery Replacement", "Engine Diagnostics", "Transmission Service", "AC Service", "Suspension Repair", "Bodywork & Paint", "Dent Removal", "Windshield Replacement", "Annual Inspection", "Clutch Repair", "Electrical Repair"]
    PART_CATEGORIES = ["Engine Parts", "Brake System", "Suspension", "Electrical", "Filters", "Belts & Hoses", "Tires", "Body Panels", "Lighting", "Cooling System", "Exhaust", "Interior", "Fluids & Oils"]
    VEHICLE_BODY_TYPES = ["Sedan", "SUV", "Pickup", "Hatchback", "Van", "Minibus", "Truck", "Coupe", "Convertible"]
    TRANSMISSIONS = ["Automatic", "Manual", "CVT", "DCT"]
    FUEL_TYPES = ["Petrol", "Diesel", "Hybrid", "Electric"]
    ESTIMATE_STATUSES = ["draft", "issued", "sent", "approved", "partially_approved", "declined", "expired", "convert_to_order"]
    WORK_ORDER_STATUSES = ["open", "scheduled", "in_progress", "waiting_parts", "inspection", "quality_check", "ready_for_pickup", "completed", "completed", "cancelled"]
    MAKES = ["Toyota", "Hyundai", "Nissan", "Kia", "Honda", "Chevrolet", "Ford", "BMW", "Mercedes-Benz", "Audi", "Lexus", "GMC", "Mazda", "Isuzu"]
    MODELS = ["Corolla", "Camry", "Yaris", "Elantra", "Sunny", "Sportage", "Accord", "Malibu", "Explorer", "X5", "E-Class", "A4", "Land Cruiser", "Tahoe", "Hilux"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Industrial Area", "Al Sahafah"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    SHOP_NAMES = ["Al Noor Auto Center", "Riyadh Auto Fix", "Gulf Motors Garage", "SpeedFix Workshop", "City Car Care", "Pro Auto Service", "Desert Motors", "Precision Auto"]
    COLORS = ["White", "Silver", "Grey", "Black", "Blue", "Red", "Beige", "Brown"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(AutoRepairDataGenerator.FIRST_NAMES)} {random.choice(AutoRepairDataGenerator.LAST_NAMES)}"

    @keyword("Get Auto Repair Service Types")
    def get_auto_repair_service_types(self):
        """Returns supported auto-repair service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Auto Repair Service Types |
        """
        return list(self.SERVICE_TYPES)

    @keyword("Get Auto Repair Part Categories")
    def get_auto_repair_part_categories(self):
        """Returns supported auto-parts categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Auto Repair Part Categories |
        """
        return list(self.PART_CATEGORIES)

    @keyword("Generate Auto Repair Shop")
    def generate_auto_repair_shop(self, name=None, city=None, status=None):
        """Generates an auto-repair shop with bays, services, technicians, certifications and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``shop_id``, ``shop_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``founded_year``, ``service_bays``, ``lifts``, ``alignment_machine``, ``diagnostic_scanner``, ``paint_booth``, ``tire_machine``, ``ev_certified``, ``services``, ``specialties``, ``technicians_count``, ``opening_hours``, ``working_days``, ``pickup_delivery``, ``loaner_car``, ``warranty_months``, ``warranty_km``, ``hourly_labor_rate``, ``min_diagnostic_fee``, ``currency``, ``insurance_approved``, ``approved_insurers``, ``accredited``, ``accreditation_number``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Auto Repair Shop |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.SHOP_NAMES)} {city}"
        return {
            "shop_id": f"arshop_{secrets.token_hex(4)}",
            "shop_code": f"ARS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Industrial Road', 'Tahlia Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"service_{secrets.token_hex(3)}@autorepair.example.sa",
            "founded_year": random.randint(2005, 2023),
            "service_bays": random.randint(2, 20),
            "lifts": random.randint(1, 15),
            "alignment_machine": random.choice([True, True, False]),
            "diagnostic_scanner": random.choice([True, True, False]),
            "paint_booth": random.choice([False, False, True]),
            "tire_machine": random.choice([True, True, False]),
            "ev_certified": random.choice([False, False, True]),
            "services": random.sample(self.SERVICE_TYPES, k=random.randint(4, 9)),
            "specialties": random.sample(["Toyota", "Hyundai", "Nissan", "German cars", "American cars", "Hybrid & EV", "Diesel", "Fleet vehicles"], k=random.randint(1, 4)),
            "technicians_count": random.randint(2, 25),
            "opening_hours": random.choice(["08:00-20:00", "08:00-22:00", "09:00-21:00", "07:00-19:00", "24/7"]),
            "working_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(5, 7)),
            "pickup_delivery": random.choice([True, False]),
            "loaner_car": random.choice([False, False, True]),
            "warranty_months": random.choice([3, 6, 12, 24]),
            "warranty_km": random.choice([5000, 10000, 20000, 30000]),
            "hourly_labor_rate": round(random.uniform(120, 380), 2),
            "min_diagnostic_fee": round(random.uniform(100, 350), 2),
            "currency": "SAR",
            "insurance_approved": random.choice([True, True, False]),
            "approved_insurers": random.sample(["Tawuniya", "Bupa", "MedGulf", "Walaa", "Al Rajhi Takaful"], k=random.randint(0, 3)),
            "accredited": random.choice([True, True, False]),
            "accreditation_number": f"AR-{random.randint(10000, 99999)}",
            "rating": round(random.uniform(3.8, 5.0), 1),
            "reviews_count": random.randint(10, 1800),
            "status": status or random.choice(["active", "active", "active", "busy", "expanding", "temporarily_closed", "inactive"]),
            "notes": random.choice(["", "Specializes in fleet maintenance", "New diagnostic equipment", "Fast tire service", "Approved by major insurers", "EV service available"]),
        }

    @keyword("Generate Repair Customer")
    def generate_repair_customer(self, name=None, city=None, customer_type=None, status=None):
        """Generates an auto-repair customer with contact, address, vehicles, payment terms and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_number``, ``name``, ``customer_type``, ``company_name``, ``gender``, ``phone``, ``email``, ``city``, ``district``, ``address``, ``national_id``, ``vehicles_count``, ``preferred_contact``, ``marketing_opt_in``, ``payment_method``, ``credit_limit``, ``payment_terms``, ``loyalty_points``, ``total_visits``, ``lifetime_spend``, ``preferred_shop_id``, ``referred_by``, ``created_at``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Repair Customer |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        customer_type = customer_type or random.choice(["Individual", "Individual", "Corporate", "Fleet", "Government", "Insurance Company"])
        return {
            "customer_id": f"arcus_{secrets.token_hex(4)}",
            "customer_number": f"AC-{random.randint(100000, 999999)}",
            "name": name,
            "customer_type": customer_type,
            "company_name": random.choice(["Al Noor Trading", "Saudi Tech Co.", "Gulf Logistics", "City Taxi", "Government Fleet", "Private Owner"]) if customer_type != "Individual" else None,
            "gender": random.choice(["male", "female"]),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"customer_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "national_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "vehicles_count": random.randint(1, 20) if customer_type in ("Corporate", "Fleet") else random.randint(1, 3),
            "preferred_contact": random.choice(["Phone", "WhatsApp", "SMS", "Email"]),
            "marketing_opt_in": random.choice([True, False]),
            "payment_method": random.choice(["Cash", "Mada", "Credit Card", "Bank Transfer", "Insurance", "Credit Account"]),
            "credit_limit": round(random.uniform(0, 200000), 2) if customer_type in ("Corporate", "Fleet", "Insurance Company") else 0.0,
            "payment_terms": random.choice(["Pay on completion", "Net 15", "Net 30", "Insurance direct billing", "Deposit required"]),
            "loyalty_points": random.randint(0, 5000),
            "total_visits": random.randint(1, 60),
            "lifetime_spend": round(random.uniform(200, 300000), 2),
            "preferred_shop_id": f"arshop_{secrets.token_hex(3)}",
            "referred_by": random.choice(["Google", "Friend", "Insurance", "Fleet contract", "Walk-in", "Social Media"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 900))),
            "status": status or random.choice(["active", "active", "active", "active", "new", "inactive", "blocked"]),
            "notes": random.choice(["", "Prefers morning drop-off", "Fleet account", "Price sensitive", "VIP customer", "Always requests quote first"]),
        }

    @keyword("Generate Serviced Vehicle")
    def generate_serviced_vehicle(self, customer=None, make=None, model=None, year=None, status=None):
        """Generates a customer vehicle for repair with plate, VIN, mileage, service history and status.

        Arguments:
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``make`` (default ``None``): Optional vehicle make override.
        - ``model`` (default ``None``): Optional model override.
        - ``year`` (default ``None``): Optional vehicle model year.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``vehicle_id``, ``vehicle_code``, ``customer_id``, ``customer_name``, ``make``, ``model``, ``year``, ``trim``, ``body_type``, ``color``, ``plate_number``, ``vin``, ``engine_size``, ``cylinders``, ``transmission``, ``fuel_type``, ``mileage_km``, ``ownership``, ``purchase_year``, ``warranty_active``, ``warranty_expiry``, ``insurance_company``, ``insurance_policy``, ``insurance_expiry``, ``registration_expiry``, ``inspection_expiry``, ``last_service_date``, ``last_service_km``, ``next_service_km``, ``service_history``, ``known_issues``, ``modifications``, ``estimated_value``, ``currency``, ``dropoff_contact``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Serviced Vehicle |
        """
        customer = customer or self.generate_repair_customer()
        make = make or random.choice(self.MAKES)
        model = model or random.choice(self.MODELS)
        year = int(year) if year is not None else random.randint(2010, 2026)
        return {
            "vehicle_id": f"arveh_{secrets.token_hex(4)}",
            "vehicle_code": f"ARV-{random.randint(10000, 99999)}",
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "make": make,
            "model": model,
            "year": year,
            "trim": random.choice(["Standard", "Sport", "Luxury", "LE", "SE", "XLE", "Platinum", "Limited"]),
            "body_type": random.choice(self.VEHICLE_BODY_TYPES),
            "color": random.choice(self.COLORS),
            "plate_number": f"{random.randint(1000, 9999)} {random.choice(['أ', 'ب', 'ج', 'د', 'ر', 'س'])}",
            "vin": f"{secrets.token_hex(8).upper()}{random.randint(100000, 999999)}",
            "engine_size": random.choice(["1.4L", "1.5L", "1.6L", "2.0L", "2.5L", "3.0L", "3.5L", "5.7L"]),
            "cylinders": random.choice([3, 4, 4, 6, 6, 8]),
            "transmission": random.choice(self.TRANSMISSIONS),
            "fuel_type": random.choice(self.FUEL_TYPES),
            "mileage_km": random.randint(1000, 350000),
            "ownership": random.choice(["Owned", "Financed", "Leased", "Company vehicle"]),
            "purchase_year": random.choice([None, year, year + 1]),
            "warranty_active": random.choice([False, False, True]),
            "warranty_expiry": (date.today() + timedelta(days=random.randint(-30, 500))).isoformat() if random.random() < 0.4 else None,
            "insurance_company": random.choice(["Tawuniya", "Bupa", "MedGulf", "Walaa", "Al Rajhi Takaful", "Self-insured"]),
            "insurance_policy": f"POL-{random.randint(1000000, 9999999)}",
            "insurance_expiry": (date.today() + timedelta(days=random.randint(-10, 365))).isoformat(),
            "registration_expiry": (date.today() + timedelta(days=random.randint(-10, 365))).isoformat(),
            "inspection_expiry": (date.today() + timedelta(days=random.randint(-10, 365))).isoformat(),
            "last_service_date": (date.today() - timedelta(days=random.randint(10, 500))).isoformat(),
            "last_service_km": random.randint(0, 340000),
            "next_service_km": random.randint(5000, 360000),
            "service_history": random.sample(["Oil change", "Brake pads", "Tires", "Battery", "AC service", "Transmission", "Timing belt", "Suspension"], k=random.randint(1, 5)),
            "known_issues": random.sample(["None", "Minor oil leak", "Squeaky brakes", "AC weak", "Check engine light", "Worn tires", "Battery weak"], k=random.randint(1, 2)),
            "modifications": random.choice(["None", "None", "None", "Aftermarket wheels", "Tinted windows", "Roof rack", "Performance exhaust"]),
            "estimated_value": round(random.uniform(15000, 280000), 2),
            "currency": "SAR",
            "dropoff_contact": self._person(),
            "status": status or random.choice(["active", "active", "active", "in_service", "awaiting_parts", "ready_for_pickup", "sold", "total_loss"]),
            "notes": random.choice(["", "Customer reports noise when braking", "Check engine light on", "New vehicle", "Fleet vehicle", "Needs annual inspection"]),
        }

    @keyword("Generate Repair Estimate")
    def generate_repair_estimate(self, vehicle=None, service_type=None, status=None):
        """Generates a repair estimate with labor, parts, fluids, tax, authorization and status.

        Arguments:
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``estimate_id``, ``estimate_number``, ``customer_id``, ``customer_name``, ``vehicle_id``, ``vehicle_description``, ``plate_number``, ``vin``, ``service_type``, ``complaint``, ``diagnosis``, ``estimated_repair_time_hours``, ``checklist``, ``parts``, ``parts_total``, ``labor_hours``, ``labor_rate``, ``labor_cost``, ``fluids_cost``, ``disposal_fee``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``diagnostic_fee``, ``diagnostic_fee_waived_if_repaired``, ``warranty_months``, ``warranty_km``, ``valid_until``, ``issue_date``, ``advisor_name``, ``insurance_claim``, ``insurance_claim_number``, ``customer_approved``, ``approval_date``, ``approval_method``, ``alternate_repairs_offered``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Repair Estimate |
        """
        vehicle = vehicle or self.generate_serviced_vehicle()
        service_type = service_type or random.choice(self.SERVICE_TYPES)
        if service_type not in self.SERVICE_TYPES:
            service_type = "Oil Change"
        labor_hours = round(random.uniform(0.5, 12), 1)
        labor_rate = round(random.uniform(120, 380), 2)
        labor_cost = round(labor_hours * labor_rate, 2)
        parts = []
        parts_total = 0.0
        for part, base in random.sample([("Oil filter", 45), ("Brake pads front", 450), ("Brake pads rear", 400), ("Brake discs", 900), ("Battery", 550), ("Tire", 650), ("Shock absorber", 800), ("AC compressor", 2200), ("Radiator", 1400), ("Headlight", 1200), ("Windshield", 1800), ("Spark plugs", 300), ("Belts", 280), ("Coolant", 120)], k=random.randint(1, 4)):
            cost = round(base * random.uniform(0.9, 1.25), 2)
            parts.append({"part": part, "cost": cost})
            parts_total += cost
        parts_total = round(parts_total, 2)
        fluids = round(random.uniform(0, 450), 2)
        disposal = round(random.uniform(0, 80), 2)
        subtotal = round(labor_cost + parts_total + fluids + disposal, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        today = date.today()
        return {
            "estimate_id": f"arest_{secrets.token_hex(5)}",
            "estimate_number": f"EST-{today.year}-{random.randint(10000, 99999)}",
            "customer_id": vehicle.get("customer_id"),
            "customer_name": vehicle.get("customer_name"),
            "vehicle_id": vehicle.get("vehicle_id"),
            "vehicle_description": f"{vehicle.get('year')} {vehicle.get('make')} {vehicle.get('model')}",
            "plate_number": vehicle.get("plate_number"),
            "vin": vehicle.get("vin"),
            "service_type": service_type,
            "complaint": random.choice(["Customer requested service", "Noise when braking", "Check engine light", "AC not cooling", "Vehicle pulling to side", "Battery warning", "Oil leak noticed", "Tire damage"]),
            "diagnosis": random.choice(["Normal wear", "Worn brake pads", "Low refrigerant", "Faulty sensor", "Damaged tire", "Leaking gasket", "Battery failed load test"]),
            "estimated_repair_time_hours": labor_hours,
            "checklist": random.sample(["Inspect brakes", "Check tires", "Test battery", "Scan fault codes", "Check fluids", "Inspect belts", "Road test", "Alignment check"], k=random.randint(2, 5)),
            "parts": parts,
            "parts_total": parts_total,
            "labor_hours": labor_hours,
            "labor_rate": labor_rate,
            "labor_cost": labor_cost,
            "fluids_cost": fluids,
            "disposal_fee": disposal,
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "diagnostic_fee": round(random.uniform(100, 350), 2),
            "diagnostic_fee_waived_if_repaired": random.choice([True, True, False]),
            "warranty_months": random.choice([3, 6, 12, 24]),
            "warranty_km": random.choice([5000, 10000, 20000, 30000]),
            "valid_until": (today + timedelta(days=random.choice([7, 14, 30]))).isoformat(),
            "issue_date": today.isoformat(),
            "advisor_name": self._person(),
            "insurance_claim": random.choice([False, False, True]),
            "insurance_claim_number": f"CLM-{random.randint(100000, 999999)}" if random.choice([False, False, True]) else None,
            "customer_approved": random.choice([True, True, False]),
            "approval_date": today.isoformat() if random.choice([True, False]) else None,
            "approval_method": random.choice(["SMS", "WhatsApp", "Email", "In-person", "Phone"]),
            "alternate_repairs_offered": random.sample(["Used parts option", "Temporary repair", "Defer to next service", "Aftermarket part option"], k=random.randint(0, 2)),
            "status": status or random.choice(self.ESTIMATE_STATUSES),
            "notes": random.choice(["", "Customer to approve parts", "Insurance pre-approved", "Recommended urgent repair", "Customer declined additional work"]),
        }

    @keyword("Generate Repair Work Order")
    def generate_repair_work_order(self, estimate=None, vehicle=None, days_from_now=None, status=None):
        """Generates a repair work order with schedule, assigned technician, labor, parts, status and totals.

        Arguments:
        - ``estimate`` (default ``None``): Optional estimate value; the default or a generated value is used when omitted.
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``work_order_id``, ``work_order_number``, ``estimate_id``, ``estimate_number``, ``customer_id``, ``customer_name``, ``vehicle_id``, ``vehicle_description``, ``plate_number``, ``service_type``, ``complaint``, ``diagnosis``, ``appointment_date``, ``appointment_time``, ``promised_time``, ``promised_date``, ``service_advisor``, ``assigned_technician``, ``technician_certification``, ``bay_number``, ``status_checklist``, ``labor_hours_estimated``, ``labor_hours_actual``, ``parts_status``, ``parts_eta``, ``parts_cost``, ``labor_cost``, ``fluids_cost``, ``subtotal``, ``vat``, ``total``, ``currency``, ``warranty_months``, ``warranty_km``, ``loaner_car_provided``, ``customer_waiting``, ``pickup_arranged``, ``estimated_completion``, ``completed_at``, ``road_test_performed``, ``quality_check_passed``, ``additional_work_found``, ``photos_count``, ``customer_notified``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Repair Work Order |
        """
        estimate = estimate or self.generate_repair_estimate()
        vehicle = vehicle or self.generate_serviced_vehicle()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-5, -1, 0, 0, 1, 2, 3, 5, 7]))
        technician = self._person()
        return {
            "work_order_id": f"arwo_{secrets.token_hex(5)}",
            "work_order_number": f"WO-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "estimate_id": estimate.get("estimate_id"),
            "estimate_number": estimate.get("estimate_number"),
            "customer_id": vehicle.get("customer_id") or estimate.get("customer_id"),
            "customer_name": vehicle.get("customer_name") or estimate.get("customer_name"),
            "vehicle_id": vehicle.get("vehicle_id"),
            "vehicle_description": estimate.get("vehicle_description") or f"{vehicle.get('year')} {vehicle.get('make')} {vehicle.get('model')}",
            "plate_number": vehicle.get("plate_number") or estimate.get("plate_number"),
            "service_type": estimate.get("service_type", "General Repair"),
            "complaint": estimate.get("complaint"),
            "diagnosis": estimate.get("diagnosis"),
            "appointment_date": day.isoformat(),
            "appointment_time": random.choice(["08:00", "09:00", "10:00", "11:00", "12:00", "13:00", "14:00", "15:00", "16:00"]),
            "promised_time": random.choice(["12:00", "16:00", "18:00", "20:00"]),
            "promised_date": (day + timedelta(days=random.choice([0, 0, 1, 1, 2, 3]))).isoformat(),
            "service_advisor": self._person(),
            "assigned_technician": technician,
            "technician_certification": random.choice(["ASE Certified", "Manufacturer Certified", "Senior Technician", "Apprentice", "EV Certified"]),
            "bay_number": random.randint(1, 20),
            "status_checklist": random.sample(["Vehicle checked in", "Customer authorization signed", "Parts pulled", "Diagnostic completed", "Repair completed", "Road tested", "Quality checked", "Cleaned", "Ready for pickup"], k=random.randint(2, 6)),
            "labor_hours_estimated": estimate.get("labor_hours", 2.0),
            "labor_hours_actual": round(float(estimate.get("labor_hours", 2.0)) * random.uniform(0.9, 1.4), 1) if random.choice([True, False]) else None,
            "parts_status": random.choice(["in_stock", "in_stock", "ordered", "backorder", "arrived"]),
            "parts_eta": (day + timedelta(days=random.choice([1, 2, 3, 5, 7]))).isoformat() if random.random() < 0.4 else None,
            "parts_cost": estimate.get("parts_total", 0),
            "labor_cost": estimate.get("labor_cost", 0),
            "fluids_cost": estimate.get("fluids_cost", 0),
            "subtotal": estimate.get("subtotal", 0),
            "vat": estimate.get("vat", 0),
            "total": estimate.get("total", 0),
            "currency": "SAR",
            "warranty_months": estimate.get("warranty_months", 6),
            "warranty_km": estimate.get("warranty_km", 10000),
            "loaner_car_provided": random.choice([False, False, True]),
            "customer_waiting": random.choice([False, False, True]),
            "pickup_arranged": random.choice([False, True]),
            "estimated_completion": self._iso(self._now() + timedelta(hours=random.randint(1, 72))),
            "completed_at": self._iso(self._now() - timedelta(hours=random.randint(1, 48))) if status in ("completed", "ready_for_pickup", "delivered") else None,
            "road_test_performed": random.choice([True, True, False]),
            "quality_check_passed": random.choice([True, True, False]),
            "additional_work_found": random.sample(["Worn serpentine belt", "Tires near limit", "Battery weak", "Brake fluid old", "Wipers worn", "None"], k=random.randint(1, 2)),
            "photos_count": random.randint(0, 12),
            "customer_notified": random.choice([True, True, False]),
            "status": status or random.choice(self.WORK_ORDER_STATUSES),
            "notes": random.choice(["", "Customer waiting in lounge", "Parts arriving tomorrow", "Road test required", "Customer approved additional work by phone", "Fleet vehicle - bill to account"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 120))),
        }

    @keyword("Generate Repair Technician")
    def generate_repair_technician(self, shop=None, name=None, specialty=None, status=None):
        """Generates an auto-repair technician with specialties, certifications, productivity, rates and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``technician_id``, ``employee_number``, ``name``, ``shop_id``, ``shop_name``, ``specialty``, ``secondary_specialties``, ``certifications``, ``experience_years``, ``languages``, ``hourly_rate``, ``labor_rate_charged``, ``shift``, ``work_days``, ``staff_status``, ``jobs_completed``, ``average_job_hours``, ``comeback_rate_percent``, ``productivity_percent``, ``customer_rating``, ``reviews_count``, ``emergency_roadside``, ``ev_qualified``, ``inspection_license_valid``, ``signed_by_shop``, ``start_date``, ``salary_monthly``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Repair Technician |
        """
        shop = shop or self.generate_auto_repair_shop()
        name = name or self._person()
        specialty = specialty or random.choice(self.SERVICE_TYPES)
        if specialty not in self.SERVICE_TYPES:
            specialty = "Engine Diagnostics"
        return {
            "technician_id": f"artech_{secrets.token_hex(4)}",
            "employee_number": f"TECH-{random.randint(1000, 9999)}",
            "name": name,
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "specialty": specialty,
            "secondary_specialties": random.sample([s for s in self.SERVICE_TYPES if s != specialty], k=min(len([s for s in self.SERVICE_TYPES if s != specialty]), random.randint(1, 3))),
            "certifications": random.sample(["ASE Master Technician", "Toyota Certified", "Hyundai Certified", "EV High Voltage Safety", "Hybrid Specialist", "AC Refrigerant License", "Body Paint Certification", "Diesel Technician"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 25),
            "languages": random.sample(["Arabic", "English", "Urdu", "Hindi", "Filipino"], k=random.randint(1, 2)),
            "hourly_rate": round(random.uniform(60, 220), 2),
            "labor_rate_charged": round(random.uniform(150, 380), 2),
            "shift": random.choice(["Morning", "Afternoon", "Evening", "Full Day", "Rotating"]),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(5, 7)),
            "staff_status": random.choice(["available", "available", "busy", "on_job", "on_leave", "training"]),
            "jobs_completed": random.randint(20, 5000),
            "average_job_hours": round(random.uniform(1.0, 12.0), 1),
            "comeback_rate_percent": round(random.uniform(0, 8), 1),
            "productivity_percent": round(random.uniform(65, 115), 1),
            "customer_rating": round(random.uniform(3.8, 5.0), 1),
            "reviews_count": random.randint(5, 600),
            "emergency_roadside": random.choice([True, False]),
            "ev_qualified": random.choice([False, False, True]),
            "inspection_license_valid": random.choice([True, True, False]),
            "signed_by_shop": random.choice([True, True, False]),
            "start_date": (date.today() - timedelta(days=random.randint(30, 2000))).isoformat(),
            "salary_monthly": round(random.uniform(4000, 14000), 2),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "probation", "on_leave", "inactive"]),
            "notes": random.choice(["", "Top diagnostic technician", "Great with German cars", "EV certified", "Mentors apprentices", "Available weekends"]),
        }

    @keyword("Generate Repair Part Order")
    def generate_repair_part_order(self, work_order=None, parts_count=None, status=None):
        """Generates a repair part order with parts, supplier, pricing, delivery, warranty and status.

        Arguments:
        - ``work_order`` (default ``None``): Optional work order value; the default or a generated value is used when omitted.
        - ``parts_count`` (default ``None``): Optional number of parts items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``part_order_id``, ``order_number``, ``work_order_id``, ``work_order_number``, ``vehicle_description``, ``plate_number``, ``customer_name``, ``supplier_name``, ``supplier_phone``, ``supplier_invoice_number``, ``order_date``, ``requested_by``, ``approved_by``, ``parts``, ``parts_count``, ``lines_count``, ``parts_total``, ``shipping_fee``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``order_type``, ``part_condition``, ``delivery_method``, ``eta_date``, ``received``, ``received_date``, ``warranty_months``, ``warranty_km``, ``return_required``, ``core_return_required``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Repair Part Order |
        """
        work_order = work_order or self.generate_repair_work_order()
        count = int(parts_count) if parts_count is not None else random.randint(1, 5)
        parts = []
        parts_total = 0.0
        for _ in range(count):
            name = random.choice(["Oil filter", "Air filter", "Cabin filter", "Brake pads", "Brake discs", "Spark plugs", "Ignition coil", "Battery", "Alternator", "Radiator", "Radiator hose", "AC compressor", "Shock absorber", "Control arm", "Tire", "Wheel bearing", "Headlight", "Fog light", "Side mirror", "Windshield", "Wiper blades", "Serpentine belt", "Water pump", "Thermostat"])
            qty = random.randint(1, 4)
            unit = round(random.uniform(25, 2600), 2)
            parts.append({"part": name, "part_number": f"PN-{random.randint(100000, 999999)}", "quantity": qty, "unit_price": unit, "line_total": round(qty * unit, 2)})
            parts_total += parts[-1]["line_total"]
        parts_total = round(parts_total, 2)
        shipping = round(random.uniform(0, 180), 2) if random.choice([True, False]) else 0.0
        vat = round((parts_total + shipping) * 0.15, 2)
        total = round(parts_total + shipping + vat, 2)
        order_day = date.today() - timedelta(days=random.randint(0, 5))
        return {
            "part_order_id": f"arpo_{secrets.token_hex(5)}",
            "order_number": f"PO-{order_day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "work_order_id": work_order.get("work_order_id"),
            "work_order_number": work_order.get("work_order_number"),
            "vehicle_description": work_order.get("vehicle_description"),
            "plate_number": work_order.get("plate_number"),
            "customer_name": work_order.get("customer_name"),
            "supplier_name": random.choice(["Al Noor Auto Parts", "Gulf Spare Parts", "Original Parts KSA", "Fast Parts", "Manufacturer Dealer", "Local Parts Market"]),
            "supplier_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "supplier_invoice_number": f"SUP-{random.randint(100000, 999999)}",
            "order_date": order_day.isoformat(),
            "requested_by": self._person(),
            "approved_by": self._person(),
            "parts": parts,
            "parts_count": sum(p["quantity"] for p in parts),
            "lines_count": len(parts),
            "parts_total": parts_total,
            "shipping_fee": shipping,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Bank Transfer", "Credit Account", "Cash", "Cheque", "Supplier Portal"]),
            "payment_status": random.choice(["paid", "paid", "pending", "credit", "overdue"]),
            "order_type": random.choice(["Standard", "Express", "Urgent", "OEM Original", "Aftermarket", "Used Part"]),
            "part_condition": random.choice(["New OEM", "New OEM", "New Aftermarket", "Used / Salvage"]),
            "delivery_method": random.choice(["Supplier Delivery", "Shop Pickup", "Courier", "Emergency Dispatch"]),
            "eta_date": (order_day + timedelta(days=random.choice([0, 1, 2, 3, 5, 7]))).isoformat(),
            "received": random.choice([True, True, False]),
            "received_date": (order_day + timedelta(days=random.randint(1, 5))).isoformat() if random.choice([True, False]) else None,
            "warranty_months": random.choice([3, 6, 12, 24]),
            "warranty_km": random.choice([5000, 10000, 20000]),
            "return_required": random.choice([False, False, False, True]),
            "core_return_required": random.choice([False, False, True]),
            "status": status or random.choice(["draft", "ordered", "ordered", "confirmed", "shipped", "in_transit", "received", "received", "installed", "backorder", "cancelled"]),
            "notes": random.choice(["", "Customer waiting", "OEM part requested", "Check part number before installation", "Supplier offers 12-month warranty", "Delivered to shop"]),
        }

    @keyword("Generate Repair Inspection")
    def generate_repair_inspection(self, vehicle=None, work_order=None, inspection_type=None, status=None):
        """Generates a vehicle inspection with check results, measurements, findings, recommendation and status.

        Arguments:
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``work_order`` (default ``None``): Optional work order value; the default or a generated value is used when omitted.
        - ``inspection_type`` (default ``None``): Optional inspection type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_number``, ``vehicle_id``, ``vehicle_description``, ``plate_number``, ``customer_name``, ``work_order_id``, ``inspection_type``, ``inspection_date``, ``inspector_name``, ``shop_name``, ``odometer_km``, ``items_checked``, ``results``, ``pass_count``, ``attention_count``, ``fail_count``, ``passed``, ``brake_pad_remaining_percent``, ``brake_disc_condition``, ``tire_tread_mm``, ``tire_min_tread_mm``, ``battery_voltage``, ``battery_health_percent``, ``engine_oil_condition``, ``coolant_level``, ``fluid_topping_up``, ``recommendations``, ``estimated_repair_cost``, ``priority``, ``customer_notified``, ``photos_count``, ``report_url``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Repair Inspection |
        """
        vehicle = vehicle or self.generate_serviced_vehicle()
        work_order = work_order or self.generate_repair_work_order(vehicle=vehicle)
        inspection_type = inspection_type or random.choice(["Multi-Point Inspection", "Pre-Purchase Inspection", "Annual Inspection", "Brake Inspection", "Tire Inspection", "Pre-Delivery Inspection", "Insurance Inspection", "Roadworthy Check"])
        items = ["Brakes", "Tires", "Battery", "Engine oil", "Coolant", "Belts & hoses", "Lights", "Wipers", "Air filter", "Cabin filter", "Suspension", "Steering", "Exhaust", "Transmission", "AC", "Spare tire", "Jack & tools", "First aid kit"]
        results = []
        for item in random.sample(items, k=min(len(items), random.randint(8, 14))):
            results.append({"item": item, "result": random.choice(["pass", "pass", "pass", "pass", "attention", "fail"]), "note": random.choice(["", "", "Monitor at next service", "Replace soon", "Needs immediate attention"])})
        fails = sum(1 for r in results if r["result"] == "fail")
        attentions = sum(1 for r in results if r["result"] == "attention")
        passed = fails == 0
        return {
            "inspection_id": f"arin_{secrets.token_hex(4)}",
            "inspection_number": f"VI-{date.today().strftime('%y%m%d')}-{random.randint(100, 999)}",
            "vehicle_id": vehicle.get("vehicle_id"),
            "vehicle_description": f"{vehicle.get('year')} {vehicle.get('make')} {vehicle.get('model')}",
            "plate_number": vehicle.get("plate_number"),
            "customer_name": vehicle.get("customer_name"),
            "work_order_id": work_order.get("work_order_id"),
            "inspection_type": inspection_type,
            "inspection_date": date.today().isoformat(),
            "inspector_name": self._person(),
            "shop_name": random.choice(["Al Noor Auto Center", "Pro Auto Service", "City Car Care"]),
            "odometer_km": vehicle.get("mileage_km", random.randint(1000, 300000)),
            "items_checked": len(results),
            "results": results,
            "pass_count": sum(1 for r in results if r["result"] == "pass"),
            "attention_count": attentions,
            "fail_count": fails,
            "passed": passed,
            "brake_pad_remaining_percent": random.randint(5, 95),
            "brake_disc_condition": random.choice(["good", "good", "worn", "replace"]),
            "tire_tread_mm": [round(random.uniform(1.5, 8.0), 1) for _ in range(4)],
            "tire_min_tread_mm": round(random.uniform(1.5, 6.0), 1),
            "battery_voltage": round(random.uniform(11.8, 14.4), 1),
            "battery_health_percent": random.randint(35, 100),
            "engine_oil_condition": random.choice(["good", "fair", "overdue"]),
            "coolant_level": random.choice(["full", "normal", "low"]),
            "fluid_topping_up": random.choice([True, False]),
            "recommendations": random.sample(["Brake pads soon", "Tire rotation", "Oil change due", "Battery replacement", "AC service", "Wheel alignment", "Wiper replacement", "No action required"], k=random.randint(1, 3)),
            "estimated_repair_cost": round(random.uniform(0, 6500), 2) if (not passed or attentions) else 0.0,
            "priority": "urgent" if not passed else "routine",
            "customer_notified": random.choice([True, True, False]),
            "photos_count": random.randint(0, 16),
            "report_url": f"https://autorepair.example.sa/reports/{secrets.token_hex(4)}.pdf",
            "currency": "SAR",
            "status": status or random.choice(["scheduled", "completed", "completed", "completed", "reviewed", "sent_to_customer", "cancelled"]),
            "notes": random.choice(["", "Customer advised to return", "Urgent repair recommended", "Vehicle in good condition", "Needs follow-up service"]),
        }

    @keyword("Generate Repair Invoice")
    def generate_repair_invoice(self, work_order=None, discount_percent=None, status=None):
        """Generates a repair invoice with labor, parts, fees, discount, VAT, payment and status.

        Arguments:
        - ``work_order`` (default ``None``): Optional work order value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``work_order_id``, ``work_order_number``, ``customer_id``, ``customer_name``, ``vehicle_description``, ``plate_number``, ``odometer_km``, ``lines``, ``subtotal``, ``discount_percent``, ``discount``, ``diagnostic_fee``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``issue_date``, ``due_date``, ``payment_method``, ``payment_status``, ``insurance_claim``, ``insurance_claim_number``, ``insurance_approved_amount``, ``warranty_months``, ``warranty_km``, ``service_advisor``, ``technician``, ``tax_invoice``, ``branch_name``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Repair Invoice |
        """
        work_order = work_order or self.generate_repair_work_order()
        labor = round(float(work_order.get("labor_cost", 0) or random.uniform(200, 2500)), 2)
        parts = round(float(work_order.get("parts_cost", 0) or random.uniform(100, 6000)), 2)
        fluids = round(float(work_order.get("fluids_cost", 0) or random.uniform(0, 350)), 2)
        disposal = round(random.uniform(0, 80), 2)
        shop_supplies = round(random.uniform(0, 120), 2)
        lines = [
            {"description": f"Labor - {work_order.get('service_type', 'Repair')}", "quantity": 1, "unit_price": labor, "line_total": labor},
            {"description": "Parts", "quantity": 1, "unit_price": parts, "line_total": parts},
            {"description": "Fluids & consumables", "quantity": 1, "unit_price": fluids, "line_total": fluids},
            {"description": "Disposal & shop supplies", "quantity": 1, "unit_price": round(disposal + shop_supplies, 2), "line_total": round(disposal + shop_supplies, 2)},
        ]
        subtotal = round(labor + parts + fluids + disposal + shop_supplies, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 0.0, 5.0, 10.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = round(total if random.choice([True, True, False]) else 0.0, 2)
        today = date.today()
        return {
            "invoice_id": f"arinv_{secrets.token_hex(5)}",
            "invoice_number": f"ARI-{today.year}-{random.randint(10000, 99999)}",
            "work_order_id": work_order.get("work_order_id"),
            "work_order_number": work_order.get("work_order_number"),
            "customer_id": work_order.get("customer_id"),
            "customer_name": work_order.get("customer_name"),
            "vehicle_description": work_order.get("vehicle_description"),
            "plate_number": work_order.get("plate_number"),
            "odometer_km": random.randint(1000, 320000),
            "lines": lines,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "diagnostic_fee": round(random.uniform(0, 350), 2),
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(total - paid, 2),
            "currency": "SAR",
            "issue_date": today.isoformat(),
            "due_date": (today + timedelta(days=random.choice([0, 7, 15, 30]))).isoformat(),
            "payment_method": random.choice(["Mada", "Credit Card", "Cash", "Bank Transfer", "Insurance", "Credit Account"]),
            "payment_status": "paid" if paid >= total else random.choice(["unpaid", "pending", "partial", "insurance_pending", "overdue"]),
            "insurance_claim": random.choice([False, False, True]),
            "insurance_claim_number": f"CLM-{random.randint(100000, 999999)}" if random.choice([False, False, True]) else None,
            "insurance_approved_amount": round(total * random.uniform(0.5, 1.0), 2) if random.choice([False, False, True]) else 0.0,
            "warranty_months": work_order.get("warranty_months", 6),
            "warranty_km": work_order.get("warranty_km", 10000),
            "service_advisor": work_order.get("service_advisor", self._person()),
            "technician": work_order.get("assigned_technician", self._person()),
            "tax_invoice": random.choice([True, True, False]),
            "branch_name": random.choice(["Riyadh Main", "Jeddah Branch", "Dammam Branch"]),
            "status": status or random.choice(["draft", "issued", "issued", "sent", "paid", "paid", "paid", "partial", "overdue", "void"]),
            "notes": random.choice(["", "Thank you for your business", "Warranty 6 months / 10,000 km", "Next service due in 5,000 km", "Insurance claim submitted", "Paid in full"]),
        }
