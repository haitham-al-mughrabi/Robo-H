import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CourierDataGenerator:
    """
    Robot Framework library for courier/parcel-delivery test data: courier
    companies, couriers, parcels, bookings, pickups, tracking events, delivery
    attempts and invoices.

    Examples:
    | ${company}= | Generate Courier Company | city=Riyadh |
    | ${parcel}= | Generate Parcel | size_category=Small |
    | ${tracking}= | Generate Parcel Tracking Event | parcel=${parcel} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SERVICE_TYPES = ["Same-Day Delivery", "Next-Day Delivery", "Standard Parcel", "Express Courier", "Cash on Delivery", "Document Delivery", "Cold Chain Delivery", "Heavy Freight", "E-Commerce Returns", "International Courier", "Scheduled Pickup", "Business Bulk"]
    SIZE_CATEGORIES = ["Envelope", "Small", "Medium", "Large", "Extra Large", "Bulky", "Document", "Pallet"]
    PARCEL_TYPES = ["Document", "Small Parcel", "Medium Box", "Large Box", "Fragile Item", "Electronics", "Food Delivery", "Medicine", "Clothing", "Books", "Auto Parts", "Furniture", "Flowers", "Perishable"]
    DELIVERY_STATUSES = ["created", "picked_up", "in_transit", "at_hub", "out_for_delivery", "delivered", "delivered", "failed_attempt", "returned", "cancelled"]
    TRACKING_EVENTS = ["Shipment created", "Label printed", "Picked up by courier", "Arrived at sorting hub", "Departed sorting hub", "Out for delivery", "Delivered", "Delivery attempted", "Recipient unavailable", "Held at branch", "Return initiated"]
    ATTEMPT_OUTCOMES = ["delivered", "delivered", "recipient_absent", "wrong_address", "refused", "business_closed", "no_answer", "gate_locked", "payment_issue"]
    PAYMENT_TYPES = ["Prepaid", "Cash on Delivery", "Account Billing", "Credit Card", "Wallet", "Monthly Invoice"]
    VEHICLE_TYPES = ["Motorcycle", "Car", "Van", "Pickup", "Truck", "Bicycle", "Electric Scooter", "Walking Courier"]
    COURIER_STATUSES = ["available", "available", "on_route", "on_pickup", "on_break", "off_duty", "training", "inactive"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANY_NAMES = ["SpeedEx KSA", "Al Noor Express", "Gulf Parcel", "Fast Track Logistics", "City Courier", "Panda Delivery", "SwiftShip", "Desert Express"]
    HUBS = ["Riyadh Central Hub", "Jeddah Sorting Center", "Dammam Hub", "Makkah Branch", "Madinah Hub", "Khobar Depot"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(CourierDataGenerator.FIRST_NAMES)} {random.choice(CourierDataGenerator.LAST_NAMES)}"

    @keyword("Get Courier Service Types")
    def get_courier_service_types(self):
        """Returns supported courier service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Courier Service Types |
        """
        return list(self.SERVICE_TYPES)

    @keyword("Get Parcel Size Categories")
    def get_parcel_size_categories(self):
        """Returns supported parcel size categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Parcel Size Categories |
        """
        return list(self.SIZE_CATEGORIES)

    @keyword("Generate Courier Company")
    def generate_courier_company(self, name=None, city=None, status=None):
        """Generates a courier company with fleet, hubs, services, coverage, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``ops_manager``, ``city``, ``district``, ``address``, ``phone``, ``hotline``, ``email``, ``website``, ``founded_year``, ``license_number``, ``coverage_cities``, ``hubs_count``, ``hubs``, ``couriers_count``, ``fleet_size``, ``fleet_types``, ``services``, ``size_categories``, ``max_parcel_weight_kg``, ``same_day_available``, ``scheduled_pickup``, ``cold_chain``, ``cod_supported``, ``tracking_app``, ``api_integration``, ``insurance_available``, ``insurance_max_value``, ``base_fee_local``, ``per_kg_fee``, ``same_day_surcharge``, ``cod_fee_percent``, ``currency``, ``delivery_sla_hours``, ``on_time_rate_percent``, ``lost_parcel_rate_percent``, ``damage_rate_percent``, ``customer_rating``, ``reviews_count``, ``working_hours``, ``status``, ``notes``, ``Same-Day``, ``Next-Day``, ``Standard``.

        Example:
        | ${result}= | Generate Courier Company |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COMPANY_NAMES)} {city}"
        return {
            "company_id": f"coco_{secrets.token_hex(4)}",
            "company_code": f"CO-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "ops_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['Industrial Road', 'King Fahd Road', 'Olaya Street', 'Al Kharj Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "hotline": f"9{random.randint(1000, 9999)}",
            "email": f"ops_{secrets.token_hex(3)}@courier.example.sa",
            "website": f"https://www.courier_{secrets.token_hex(2)}.example.sa",
            "founded_year": random.randint(2010, 2024),
            "license_number": f"TC-{random.randint(10000, 99999)}",
            "coverage_cities": random.sample(self.CITIES, k=random.randint(1, 5)),
            "hubs_count": random.randint(1, 8),
            "hubs": random.sample(self.HUBS, k=random.randint(1, 3)),
            "couriers_count": random.randint(5, 500),
            "fleet_size": random.randint(5, 400),
            "fleet_types": random.sample(self.VEHICLE_TYPES, k=random.randint(2, 5)),
            "services": random.sample(self.SERVICE_TYPES, k=random.randint(4, 8)),
            "size_categories": random.sample(self.SIZE_CATEGORIES, k=random.randint(4, 7)),
            "max_parcel_weight_kg": random.choice([10, 25, 50, 100, 500]),
            "same_day_available": random.choice([True, True, False]),
            "scheduled_pickup": random.choice([True, True, False]),
            "cold_chain": random.choice([False, False, True]),
            "cod_supported": random.choice([True, True, False]),
            "tracking_app": random.choice([True, True, False]),
            "api_integration": random.choice([True, True, False]),
            "insurance_available": random.choice([True, True, False]),
            "insurance_max_value": round(random.uniform(1000, 100000), 2),
            "base_fee_local": round(random.uniform(15, 45), 2),
            "per_kg_fee": round(random.uniform(2, 12), 2),
            "same_day_surcharge": round(random.uniform(10, 40), 2),
            "cod_fee_percent": round(random.uniform(1, 3), 1),
            "currency": "SAR",
            "delivery_sla_hours": {"Same-Day": 6, "Next-Day": 24, "Standard": 72}.get(random.choice(["Same-Day", "Next-Day", "Standard"]), 24),
            "on_time_rate_percent": round(random.uniform(85, 99), 1),
            "lost_parcel_rate_percent": round(random.uniform(0.0, 1.5), 2),
            "damage_rate_percent": round(random.uniform(0.0, 1.2), 2),
            "customer_rating": round(random.uniform(3.5, 5.0), 1),
            "reviews_count": random.randint(10, 2500),
            "working_hours": random.choice(["08:00-22:00", "08:00-23:00", "07:00-23:00", "24/7", "09:00-21:00"]),
            "status": status or random.choice(["active", "active", "active", "active", "expanding", "limited_service", "inactive"]),
            "notes": random.choice(["", "Fast same-day network", "Strong e-commerce clients", "New Riyadh hub", "Cold chain certified", "24/7 operations"]),
        }

    @keyword("Generate Courier")
    def generate_courier(self, company=None, name=None, vehicle_type=None, status=None):
        """Generates a courier with vehicle, zone, capacity, performance, documents and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``vehicle_type`` (default ``None``): Optional vehicle type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``courier_id``, ``courier_code``, ``name``, ``company_id``, ``company_name``, ``city``, ``hub``, ``zone``, ``phone``, ``email``, ``national_id``, ``iqama_number``, ``employment_type``, ``vehicle_type``, ``vehicle_make``, ``vehicle_plate``, ``vehicle_ownership``, ``license_valid``, ``license_expiry``, ``training_completed``, ``background_check``, ``max_weight_kg``, ``max_parcels_capacity``, ``deliveries_per_day``, ``deliveries_total``, ``on_time_rate_percent``, ``average_delivery_minutes``, ``failed_delivery_rate_percent``, ``customer_rating``, ``reviews_count``, ``shift``, ``work_days``, ``current_latitude``, ``current_longitude``, ``last_location_update``, ``cash_in_hand``, ``cod_limit``, ``currency``, ``emergency_contact``, ``emergency_phone``, ``rating_badge``, ``status``, ``notes``, ``Motorcycle``, ``Car``, ``Van``, ``Pickup``, ``Truck``, ``Bicycle``, ``Electric Scooter``, ``Walking Courier``.

        Example:
        | ${result}= | Generate Courier |
        """
        company = company or self.generate_courier_company()
        name = name or self._person()
        vehicle_type = vehicle_type or random.choice(company.get("fleet_types", self.VEHICLE_TYPES))
        if vehicle_type not in self.VEHICLE_TYPES:
            vehicle_type = "Motorcycle"
        return {
            "courier_id": f"cour_{secrets.token_hex(4)}",
            "courier_code": f"CR-{random.randint(1000, 9999)}",
            "name": name,
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "city": company.get("city"),
            "hub": random.choice(company.get("hubs", self.HUBS)),
            "zone": random.choice(["North Zone", "South Zone", "East Zone", "West Zone", "Central Zone", "Airport Zone", "Industrial Zone"]),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"courier_{secrets.token_hex(3)}@courier.example.sa",
            "national_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "iqama_number": f"2{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}" if random.choice([False, True]) else None,
            "employment_type": random.choice(["Full-time", "Part-time", "Freelance", "Contractor", "Third-party"]),
            "vehicle_type": vehicle_type,
            "vehicle_make": random.choice(["Toyota", "Honda", "Yamaha", "Suzuki", "Hyundai", "Kia", "Nissan", "Honda", "Piaggio"]),
            "vehicle_plate": f"{random.randint(1000, 9999)} {random.choice(['أ', 'ب', 'ج', 'د', 'ر'])}",
            "vehicle_ownership": random.choice(["Company", "Personal", "Leased"]),
            "license_valid": random.choice([True, True, True, False]),
            "license_expiry": (date.today() + timedelta(days=random.randint(-20, 800))).isoformat(),
            "training_completed": random.choice([True, True, False]),
            "background_check": random.choice([True, True, False]),
            "max_weight_kg": {"Motorcycle": 20, "Car": 60, "Van": 300, "Pickup": 500, "Truck": 2000, "Bicycle": 15, "Electric Scooter": 12, "Walking Courier": 10}.get(vehicle_type, 50),
            "max_parcels_capacity": random.randint(5, 80),
            "deliveries_per_day": random.randint(5, 80),
            "deliveries_total": random.randint(50, 12000),
            "on_time_rate_percent": round(random.uniform(82, 99.5), 1),
            "average_delivery_minutes": random.randint(25, 180),
            "failed_delivery_rate_percent": round(random.uniform(0.5, 6), 1),
            "customer_rating": round(random.uniform(3.8, 5.0), 1),
            "reviews_count": random.randint(5, 800),
            "shift": random.choice(["Morning", "Afternoon", "Evening", "Night", "Full Day", "Flexible"]),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(5, 7)),
            "current_latitude": round(random.uniform(18.0, 31.0), 5),
            "current_longitude": round(random.uniform(35.0, 50.0), 5),
            "last_location_update": self._iso(self._now() - timedelta(minutes=random.randint(1, 30))),
            "cash_in_hand": round(random.uniform(0, 3000), 2),
            "cod_limit": round(random.uniform(500, 5000), 2),
            "currency": "SAR",
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "rating_badge": random.choice(["Rookie", "Bronze", "Silver", "Gold", "Platinum", "Top Performer"]),
            "status": status or random.choice(self.COURIER_STATUSES),
            "notes": random.choice(["", "Top performer", "Fast in central zone", "Owns motorcycle", "Available weekends", "Handles fragile items"]),
        }

    @keyword("Generate Parcel")
    def generate_parcel(self, sender_name=None, recipient_name=None, city=None, size_category=None, status=None):
        """Generates a parcel with sender/recipient, dimensions, weight, contents, value, COD and status.

        Arguments:
        - ``sender_name`` (default ``None``): Optional sender name override; a realistic value is chosen when omitted.
        - ``recipient_name`` (default ``None``): Optional recipient name override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``size_category`` (default ``None``): Optional size category value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``parcel_id``, ``tracking_number``, ``waybill_number``, ``sender_name``, ``sender_phone``, ``sender_address``, ``sender_city``, ``recipient_name``, ``recipient_phone``, ``recipient_address``, ``recipient_city``, ``recipient_email``, ``parcel_type``, ``size_category``, ``contents_description``, ``quantity``, ``weight_kg``, ``declared_weight_kg``, ``dimensions_cm``, ``length_cm``, ``width_cm``, ``height_cm``, ``volumetric_weight_kg``, ``chargeable_weight_kg``, ``fragile``, ``perishable``, ``requires_signature``, ``insurance_required``, ``declared_value``, ``cash_on_delivery``, ``currency``, ``special_handling``, ``created_at``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Parcel |
        """
        city = city or random.choice(self.CITIES)
        sender_name = sender_name or self._person()
        recipient_name = recipient_name or self._person()
        size_category = size_category or random.choice(self.SIZE_CATEGORIES)
        if size_category not in self.SIZE_CATEGORIES:
            size_category = "Small"
        parcel_type = random.choice(self.PARCEL_TYPES)
        weight = round(random.uniform(0.2, 30.0), 2)
        if size_category == "Bulky":
            weight = round(random.uniform(25, 150), 1)
        elif size_category == "Pallet":
            weight = round(random.uniform(100, 800), 1)
        dims = {"Envelope": (32, 24, 2), "Document": (33, 24, 1), "Small": (30, 20, 10), "Medium": (40, 30, 20), "Large": (60, 45, 35), "Extra Large": (80, 60, 50), "Bulky": (120, 80, 70), "Pallet": (120, 100, 150)}.get(size_category, (40, 30, 20))
        declared = round(random.uniform(50, 5000), 2)
        cod = round(random.uniform(50, 2500), 2) if random.choice([False, False, True]) else 0.0
        return {
            "parcel_id": f"prcl_{secrets.token_hex(5)}",
            "tracking_number": f"CO{random.randint(1000000000, 9999999999)}",
            "waybill_number": f"WB-{random.randint(10000000, 99999999)}",
            "sender_name": sender_name,
            "sender_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "sender_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {random.choice(self.DISTRICTS)}, {city}",
            "sender_city": city,
            "recipient_name": recipient_name,
            "recipient_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "recipient_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Corniche Road', 'Al Malqa Street'])}, {random.choice(self.DISTRICTS)}, {random.choice(self.CITIES)}",
            "recipient_city": random.choice(self.CITIES),
            "recipient_email": f"recipient_{secrets.token_hex(3)}@example.sa",
            "parcel_type": parcel_type,
            "size_category": size_category,
            "contents_description": random.choice(["Documents", "Clothing", "Electronics", "Books", "Cosmetics", "Auto spare part", "Medicine", "Food items", "Gift box", "Samples"]),
            "quantity": random.randint(1, 3),
            "weight_kg": weight,
            "declared_weight_kg": round(weight * random.uniform(0.9, 1.1), 2),
            "dimensions_cm": f"{dims[0]}x{dims[1]}x{dims[2]}",
            "length_cm": dims[0],
            "width_cm": dims[1],
            "height_cm": dims[2],
            "volumetric_weight_kg": round(dims[0] * dims[1] * dims[2] / 5000.0, 2),
            "chargeable_weight_kg": round(max(weight, dims[0] * dims[1] * dims[2] / 5000.0), 2),
            "fragile": parcel_type in ("Fragile Item", "Electronics", "Flowers") or random.choice([False, False, True]),
            "perishable": parcel_type in ("Food Delivery", "Perishable"),
            "requires_signature": random.choice([True, True, False]),
            "insurance_required": declared > 2000 and random.choice([True, False]),
            "declared_value": declared,
            "cash_on_delivery": cod,
            "currency": "SAR",
            "special_handling": random.sample(["Keep upright", "Do not stack", "Temperature controlled", "Fragile", "This side up", "Keep dry", "None"], k=random.randint(1, 2)),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 10))),
            "status": status or random.choice(self.DELIVERY_STATUSES),
            "notes": random.choice(["", "Customer requested call before delivery", "Leave with security", "Gift - do not show price", "Fragile electronics"]),
        }

    @keyword("Generate Parcel Booking")
    def generate_parcel_booking(self, parcel=None, company=None, service_type=None, days_from_now=None, status=None):
        """Generates a parcel booking with service, pickup/delivery schedule, charges, payment and status.

        Arguments:
        - ``parcel`` (default ``None``): Optional parcel value; the default or a generated value is used when omitted.
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_number``, ``parcel_id``, ``tracking_number``, ``sender_name``, ``recipient_name``, ``recipient_city``, ``company_id``, ``company_name``, ``service_type``, ``booking_channel``, ``pickup_date``, ``pickup_window_start``, ``pickup_window_end``, ``expected_delivery_date``, ``base_charge``, ``weight_charge``, ``same_day_surcharge``, ``cod_fee``, ``insurance_fee``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``currency``, ``payment_type``, ``payment_method``, ``payment_status``, ``sender_pays``, ``pickup_attempts``, ``pickup_instructions``, ``delivery_instructions``, ``fragile``, ``scheduled_pickup``, ``return_pickup_required``, ``packaging_service``, ``packaging_fee``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Parcel Booking |
        """
        parcel = parcel or self.generate_parcel()
        company = company or self.generate_courier_company(city=parcel.get("sender_city"))
        service_type = service_type or random.choice(company.get("services", self.SERVICE_TYPES))
        if service_type not in self.SERVICE_TYPES:
            service_type = "Standard Parcel"
        pickup_day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3]))
        base = float(company.get("base_fee_local", 25))
        weight_charge = round(float(parcel.get("chargeable_weight_kg", 1)) * float(company.get("per_kg_fee", 5)), 2)
        same_day_fee = float(company.get("same_day_surcharge", 20)) if service_type == "Same-Day Delivery" else 0.0
        cod_fee = round(float(parcel.get("cash_on_delivery", 0)) * float(company.get("cod_fee_percent", 2)) / 100.0, 2)
        insurance_fee = round(float(parcel.get("declared_value", 100)) * 0.02, 2) if parcel.get("insurance_required") else 0.0
        subtotal = round(base + weight_charge + same_day_fee + cod_fee + insurance_fee, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        return {
            "booking_id": f"cobk_{secrets.token_hex(5)}",
            "booking_number": f"BK-{pickup_day.strftime('%y%m%d')}-{random.randint(10000, 99999)}",
            "parcel_id": parcel.get("parcel_id"),
            "tracking_number": parcel.get("tracking_number"),
            "sender_name": parcel.get("sender_name"),
            "recipient_name": parcel.get("recipient_name"),
            "recipient_city": parcel.get("recipient_city"),
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "service_type": service_type,
            "booking_channel": random.choice(["Mobile App", "Website", "Business Portal", "Phone", "WhatsApp", "Walk-in Branch", "API"]),
            "pickup_date": pickup_day.isoformat(),
            "pickup_window_start": random.choice(["08:00", "09:00", "10:00", "11:00", "13:00", "15:00", "17:00"]),
            "pickup_window_end": random.choice(["11:00", "12:00", "13:00", "14:00", "16:00", "18:00", "20:00"]),
            "expected_delivery_date": (pickup_day + timedelta(days=0 if service_type == "Same-Day Delivery" else 1 if service_type in ("Next-Day Delivery", "Express Courier") else random.randint(2, 4))).isoformat(),
            "base_charge": base,
            "weight_charge": weight_charge,
            "same_day_surcharge": same_day_fee,
            "cod_fee": cod_fee,
            "insurance_fee": insurance_fee,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, "SAVE10", "FIRST15", "SHIP20"]),
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_type": random.choice(self.PAYMENT_TYPES),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Wallet", "Account Billing"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "cod_collect", "unpaid"]),
            "sender_pays": random.choice([True, True, False]),
            "pickup_attempts": random.randint(0, 2),
            "pickup_instructions": random.choice(["", "Reception desk", "Call on arrival", "Gate code provided", "Warehouse loading dock"]),
            "delivery_instructions": random.choice(["", "Call before delivery", "Leave at reception", "Deliver to office", "Recipient available after 5 PM", "Fragile"]),
            "fragile": bool(parcel.get("fragile")),
            "scheduled_pickup": random.choice([True, True, False]),
            "return_pickup_required": random.choice([False, False, True]),
            "packaging_service": random.choice([False, False, True]),
            "packaging_fee": round(random.uniform(0, 30), 2) if random.choice([False, True]) else 0.0,
            "status": status or random.choice(["pending", "pending", "confirmed", "confirmed", "pickup_scheduled", "picked_up", "in_transit", "delivered", "cancelled", "failed"]),
            "notes": random.choice(["", "Urgent delivery", "Business account", "Cash on delivery", "Fragile item", "Gift"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(0, 48))),
        }

    @keyword("Generate Parcel Pickup")
    def generate_parcel_pickup(self, booking=None, parcel=None, courier=None, status=None):
        """Generates a pickup record with courier, time window, parcels collected, weight and status.

        Arguments:
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``parcel`` (default ``None``): Optional parcel value; the default or a generated value is used when omitted.
        - ``courier`` (default ``None``): Optional courier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``pickup_id``, ``pickup_number``, ``booking_id``, ``booking_number``, ``parcel_id``, ``tracking_number``, ``company_name``, ``courier_id``, ``courier_name``, ``courier_phone``, ``vehicle_type``, ``vehicle_plate``, ``pickup_address``, ``city``, ``pickup_date``, ``pickup_time``, ``scheduled_window``, ``arrived_at``, ``departed_at``, ``wait_minutes``, ``parcels_collected``, ``total_weight_kg``, ``packages_scanned``, ``pickup_photo_taken``, ``sender_signature``, ``label_printed``, ``packaging_checked``, ``pickup_fee``, ``currency``, ``pickup_issues``, ``route_sequence``, ``hub_received``, ``hub_received_at``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Parcel Pickup |
        """
        booking = booking or self.generate_parcel_booking()
        parcel = parcel or self.generate_parcel(sender_name=booking.get("sender_name"), recipient_name=booking.get("recipient_name"))
        courier = courier or self.generate_courier()
        pickup = self._now() - timedelta(hours=random.randint(1, 24))
        return {
            "pickup_id": f"copk_{secrets.token_hex(5)}",
            "pickup_number": f"PKP-{pickup.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "booking_id": booking.get("booking_id"),
            "booking_number": booking.get("booking_number"),
            "parcel_id": parcel.get("parcel_id"),
            "tracking_number": parcel.get("tracking_number"),
            "company_name": booking.get("company_name"),
            "courier_id": courier.get("courier_id"),
            "courier_name": courier.get("name"),
            "courier_phone": courier.get("phone"),
            "vehicle_type": courier.get("vehicle_type"),
            "vehicle_plate": courier.get("vehicle_plate"),
            "pickup_address": parcel.get("sender_address"),
            "city": parcel.get("sender_city"),
            "pickup_date": pickup.date().isoformat(),
            "pickup_time": pickup.strftime("%H:%M"),
            "scheduled_window": f"{booking.get('pickup_window_start')}-{booking.get('pickup_window_end')}",
            "arrived_at": self._iso(pickup - timedelta(minutes=random.randint(0, 40))),
            "departed_at": self._iso(pickup + timedelta(minutes=random.randint(5, 30))),
            "wait_minutes": random.randint(0, 25),
            "parcels_collected": random.randint(1, 8),
            "total_weight_kg": round(random.uniform(0.5, 50), 1),
            "packages_scanned": True,
            "pickup_photo_taken": random.choice([True, False]),
            "sender_signature": random.choice([True, True, False]),
            "label_printed": random.choice([True, True, False]),
            "packaging_checked": random.choice([True, True, False]),
            "pickup_fee": round(random.uniform(0, 25), 2),
            "currency": "SAR",
            "pickup_issues": random.choice(["None", "None", "None", "Address unclear", "Sender not ready", "Parcel not packed", "Wrong parcel count", "Payment pending"]),
            "route_sequence": random.randint(1, 25),
            "hub_received": random.choice([True, True, False]),
            "hub_received_at": self._iso(pickup + timedelta(hours=random.randint(1, 4))) if random.choice([True, False]) else None,
            "status": status or random.choice(["scheduled", "scheduled", "assigned", "en_route", "arrived", "collected", "collected", "completed", "completed", "failed", "cancelled"]),
            "notes": random.choice(["", "Sender gave extra parcel", "Wait 10 minutes", "International shipment", "COD collected", "Business pickup"]),
        }

    @keyword("Generate Parcel Tracking Event")
    def generate_parcel_tracking_event(self, parcel=None, event=None, status=None):
        """Generates a parcel tracking event with location, hub, courier, timestamp, details and status.

        Arguments:
        - ``parcel`` (default ``None``): Optional parcel value; the default or a generated value is used when omitted.
        - ``event`` (default ``None``): Optional event value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``event_id``, ``event_code``, ``parcel_id``, ``tracking_number``, ``waybill_number``, ``event_type``, ``event_description``, ``event_time``, ``location``, ``city``, ``facility_hub``, ``courier_name``, ``courier_phone``, ``scanned_by``, ``scan_method``, ``destination_city``, ``latitude``, ``longitude``, ``temperature_c``, ``proof_of_delivery``, ``signature_captured``, ``photo_captured``, ``recipient_name``, ``next_step``, ``exception_code``, ``exception_note``, ``status``.

        Example:
        | ${result}= | Generate Parcel Tracking Event |
        """
        parcel = parcel or self.generate_parcel()
        event = event or random.choice(self.TRACKING_EVENTS)
        if event not in self.TRACKING_EVENTS:
            event = "Picked up by courier"
        occurred = self._now() - timedelta(hours=random.randint(0, 72), minutes=random.randint(0, 59))
        city = parcel.get("sender_city") if event in ("Shipment created", "Label printed", "Picked up by courier") else parcel.get("recipient_city")
        return {
            "event_id": f"cotr_{secrets.token_hex(5)}",
            "event_code": f"EVT-{random.randint(1000000, 9999999)}",
            "parcel_id": parcel.get("parcel_id"),
            "tracking_number": parcel.get("tracking_number"),
            "waybill_number": parcel.get("waybill_number"),
            "event_type": event,
            "event_description": f"Parcel status updated: {event}",
            "event_time": self._iso(occurred),
            "location": random.choice(["Riyadh Central Hub", "Jeddah Sorting Center", "Dammam Hub", "Courier Van", "Delivery Branch", "Recipient Address", "Customer Service Center"]),
            "city": city,
            "facility_hub": random.choice(self.HUBS + ["On Route", "Customer Address"]),
            "courier_name": self._person() if event in ("Picked up by courier", "Out for delivery", "Delivered", "Delivery attempted") else None,
            "courier_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if event in ("Out for delivery", "Delivered", "Delivery attempted") else None,
            "scanned_by": self._person(),
            "scan_method": random.choice(["Barcode scan", "QR scan", "Manual entry", "Driver app", "Warehouse scanner"]),
            "destination_city": parcel.get("recipient_city"),
            "latitude": round(random.uniform(18.0, 31.0), 5),
            "longitude": round(random.uniform(35.0, 50.0), 5),
            "temperature_c": round(random.uniform(18, 42), 1) if parcel.get("perishable") else None,
            "proof_of_delivery": random.choice([True, False]) if event == "Delivered" else None,
            "signature_captured": random.choice([True, False]) if event == "Delivered" and random.choice([True, False]) else None,
            "photo_captured": random.choice([True, False]) if event in ("Delivered", "Delivery attempted") else None,
            "recipient_name": parcel.get("recipient_name") if event == "Delivered" else None,
            "next_step": random.choice(["Out for delivery", "Delivered", "Return to hub", "Retry tomorrow", "Hold at branch", "None"]),
            "exception_code": random.choice([None, None, None, "RECIPIENT_ABSENT", "WRONG_ADDRESS", "GATE_LOCKED", "DELAY_TRANSPORT"]),
            "exception_note": random.choice([None, None, None, "Recipient did not answer", "Address incomplete", "Building access restricted", "Vehicle delay"]),
            "status": status or random.choice(["recorded", "recorded", "recorded", "current", "completed"]),
        }

    @keyword("Generate Courier Delivery Attempt")
    def generate_delivery_attempt(self, parcel=None, courier=None, outcome=None, status=None):
        """Generates a delivery attempt with outcome, timestamp, proof, reschedule and status.

        Arguments:
        - ``parcel`` (default ``None``): Optional parcel value; the default or a generated value is used when omitted.
        - ``courier`` (default ``None``): Optional courier value; the default or a generated value is used when omitted.
        - ``outcome`` (default ``None``): Optional outcome value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``attempt_id``, ``attempt_number``, ``parcel_id``, ``tracking_number``, ``courier_id``, ``courier_name``, ``courier_phone``, ``recipient_name``, ``recipient_phone``, ``delivery_address``, ``city``, ``attempt_datetime``, ``attempt_number_count``, ``outcome``, ``delivered``, ``failure_reason``, ``time_spent_minutes``, ``contact_attempts``, ``phone_call_made``, ``sms_sent``, ``customer_instructions``, ``id_checked``, ``signature_obtained``, ``photo_proof_taken``, ``proof_url``, ``delivered_to``, ``reschedule_requested``, ``reschedule_date``, ``return_to_hub``, ``second_attempt_required``, ``extra_attempt_fee``, ``currency``, ``cod_collected``, ``courier_remarks``, ``customer_satisfaction``, ``status``.

        Example:
        | ${result}= | Generate Courier Delivery Attempt |
        """
        parcel = parcel or self.generate_parcel()
        courier = courier or self.generate_courier()
        outcome = outcome or random.choice(self.ATTEMPT_OUTCOMES)
        if outcome not in self.ATTEMPT_OUTCOMES:
            outcome = "delivered"
        attempted = self._now() - timedelta(hours=random.randint(1, 24))
        delivered = outcome == "delivered"
        return {
            "attempt_id": f"coat_{secrets.token_hex(5)}",
            "attempt_number": f"AT-{random.randint(100000, 999999)}",
            "parcel_id": parcel.get("parcel_id"),
            "tracking_number": parcel.get("tracking_number"),
            "courier_id": courier.get("courier_id"),
            "courier_name": courier.get("name") or self._person(),
            "courier_phone": courier.get("phone"),
            "recipient_name": parcel.get("recipient_name"),
            "recipient_phone": parcel.get("recipient_phone"),
            "delivery_address": parcel.get("recipient_address"),
            "city": parcel.get("recipient_city"),
            "attempt_datetime": self._iso(attempted),
            "attempt_number_count": random.choice([1, 1, 1, 2, 3]),
            "outcome": outcome,
            "delivered": delivered,
            "failure_reason": None if delivered else outcome.replace("_", " ").capitalize(),
            "time_spent_minutes": random.randint(1, 20),
            "contact_attempts": random.randint(0, 3),
            "phone_call_made": random.choice([True, True, False]),
            "sms_sent": random.choice([True, False]),
            "customer_instructions": random.choice(["", "Leave at door", "Call on arrival", "Deliver to guard", "Office working hours only"]),
            "id_checked": random.choice([True, True, False]),
            "signature_obtained": random.choice([True, True, False]) if delivered else False,
            "photo_proof_taken": random.choice([True, True, False]) if delivered else random.choice([True, False]),
            "proof_url": f"https://cdn.courier.example.sa/pod/{secrets.token_hex(4)}.jpg" if random.choice([True, False]) else None,
            "delivered_to": random.choice(["Recipient", "Family member", "Security guard", "Reception", "Neighbor", "Mailbox"]) if delivered else None,
            "reschedule_requested": random.choice([True, True, False]) if not delivered else False,
            "reschedule_date": (attempted.date() + timedelta(days=1)).isoformat() if not delivered and random.choice([True, False]) else None,
            "return_to_hub": not delivered and random.choice([True, True, False]),
            "second_attempt_required": not delivered and outcome in ("recipient_absent", "no_answer", "gate_locked", "business_closed"),
            "extra_attempt_fee": 0.0 if delivered or random.choice([True, False]) else round(random.uniform(10, 25), 2),
            "currency": "SAR",
            "cod_collected": float(parcel.get("cash_on_delivery", 0)) if delivered and float(parcel.get("cash_on_delivery", 0)) > 0 else 0.0,
            "courier_remarks": random.choice(["", "Recipient requested evening delivery", "Gate was locked", "Phone not answered", "Delivered to reception", "Address not found", "Business was closed"]),
            "customer_satisfaction": random.choice([None, None, 3, 4, 5]) if delivered else None,
            "status": status or random.choice(["completed", "completed", "failed", "rescheduled", "pending_retry"]),
        }

    @keyword("Generate Courier Invoice")
    def generate_courier_invoice(self, company=None, parcel=None, bookings_count=None, discount_percent=None, status=None):
        """Generates a courier invoice with shipment lines, surcharges, COD fees, VAT, payment and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``parcel`` (default ``None``): Optional parcel value; the default or a generated value is used when omitted.
        - ``bookings_count`` (default ``None``): Optional number of bookings items; randomized when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``city``, ``account_name``, ``account_number``, ``account_type``, ``lines``, ``shipments_count``, ``subtotal``, ``fuel_surcharge``, ``cod_fees``, ``adjustments``, ``discount_percent``, ``discount``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``issue_date``, ``due_date``, ``payment_method``, ``payment_status``, ``billing_period_start``, ``billing_period_end``, ``tax_invoice``, ``vat_number``, ``account_manager``, ``on_time_rate_percent``, ``late_deliveries``, ``failed_deliveries``, ``loss_claims``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Courier Invoice |
        """
        company = company or self.generate_courier_company()
        lines = []
        count = int(bookings_count) if bookings_count is not None else random.randint(1, 10)
        for _ in range(count):
            booking = self.generate_parcel_booking(company=company)
            lines.append({"description": f"{booking.get('service_type')} - {booking.get('tracking_number')}", "date": booking.get("pickup_date"), "quantity": 1, "unit_price": float(booking.get("subtotal", 0)), "line_total": float(booking.get("subtotal", 0))})
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        fuel_surcharge = round(subtotal * random.choice([0.0, 0.02, 0.03, 0.05]), 2)
        cod_fees = round(subtotal * random.choice([0.0, 0.0, 0.01, 0.02]), 2)
        adjustments = round(random.uniform(-500, 500), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0, 15.0])
        base_total = round(subtotal + fuel_surcharge + cod_fees + adjustments, 2)
        discount = round(base_total * discount_pct / 100.0, 2)
        vat = round((base_total - discount) * 0.15, 2)
        total = round(base_total - discount + vat, 2)
        paid = round(total if random.choice([True, True, False]) else 0.0, 2)
        today = date.today()
        return {
            "invoice_id": f"coinv_{secrets.token_hex(5)}",
            "invoice_number": f"COI-{today.year}-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "city": company.get("city"),
            "account_name": random.choice(["Al Noor Ecommerce", "Gulf Retail", "City Pharmacy", "Saudi Marketplace", "Riyadh Store", "Individual Business"]),
            "account_number": f"ACC-{random.randint(100000, 999999)}",
            "account_type": random.choice(["Business Account", "E-Commerce Merchant", "Corporate", "Pay-as-you-go"]),
            "lines": lines,
            "shipments_count": len(lines),
            "subtotal": subtotal,
            "fuel_surcharge": fuel_surcharge,
            "cod_fees": cod_fees,
            "adjustments": adjustments,
            "discount_percent": discount_pct,
            "discount": discount,
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(total - paid, 2),
            "currency": "SAR",
            "issue_date": today.isoformat(),
            "due_date": (today + timedelta(days=random.choice([7, 14, 30]))).isoformat(),
            "payment_method": random.choice(["Bank Transfer", "Credit Card", "Mada", "Cheque", "Account Debit"]),
            "payment_status": "paid" if paid >= total else random.choice(["unpaid", "pending", "partial", "overdue"]),
            "billing_period_start": (today - timedelta(days=random.randint(7, 30))).isoformat(),
            "billing_period_end": today.isoformat(),
            "tax_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "account_manager": self._person(),
            "on_time_rate_percent": random.uniform(85, 99) if False else round(random.uniform(85, 99), 1),
            "late_deliveries": random.randint(0, 15),
            "failed_deliveries": random.randint(0, 8),
            "loss_claims": random.randint(0, 2),
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "paid", "overdue", "disputed", "void"]),
            "notes": random.choice(["", "Thank you for your business", "Payment due within 14 days", "Surcharges included", "Credit note applied", "For billing inquiries contact account manager"]),
        }
