import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class EvChargingDataGenerator:
    """
    Robot Framework library for EV-charging test data: charging stations,
    chargers, customers, charging sessions, reservations, memberships,
    maintenance records and invoices.

    Examples:
    | ${station}= | Generate EV Charging Station | city=Riyadh |
    | ${charger}= | Generate EV Charger | station=${station} |
    | ${session}= | Generate EV Charging Session | station=${station} | charger=${charger} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CONNECTOR_TYPES = ["Type 2", "CCS2", "CHAdeMO", "Type 1", "Tesla Supercharger", "GB/T", "NACS", "Type 2 + CCS2", "CCS2 + CHAdeMO"]
    STATION_TYPES = ["DC Fast Charging Hub", "AC Destination Charger", "Highway Fast Charger", "Mall Charging Station", "Parking Garage Chargers", "Fleet Depot Charger", "Home Charger", "Ultra-Fast Charging Hub", "Workplace Charger", "Hotel Charger"]
    CHARGER_LEVELS = ["Level 1 AC", "Level 2 AC", "DC Fast", "DC Ultra-Fast", "HPC", "Wireless"]
    SESSION_STATUSES = ["pending", "initiated", "charging", "charging", "completed", "completed", "completed", "stopped_by_user", "failed", "cancelled"]
    CONNECTOR_STATUSES = ["available", "available", "available", "occupied", "reserved", "faulted", "offline", "maintenance"]
    MEMBERSHIP_TIERS = ["Basic", "Silver", "Gold", "VIP", "Fleet", "Business", "Student", "Pay-as-you-go"]
    VEHICLE_TYPES = ["Sedan", "SUV", "Pickup", "Hatchback", "Luxury Car", "Electric Van", "Electric Bus", "Electric Truck", "Motorcycle"]
    PAYMENT_METHODS = ["App Wallet", "Mada", "Credit Card", "Apple Pay", "Fleet Card", "Charging Card", "Bank Transfer", "Subscription"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    NETWORKS = ["ChargeKSA", "EV Gate", "PlugShare Arabia", "GreenDrive", "Electra", "PowerUp", "VoltNet", "EcoCharge"]
    OPERATORS = ["Saudi Electricity EV", "Aramco Charging", "ChargePoint Arabia", "EV Solutions", "Green Mobility", "FastVolt", "EcoCharge"]
    VEHICLE_MAKES = ["Tesla", "BYD", "Lucid", "Porsche", "BMW", "Mercedes-Benz", "Audi", "Rivian", "Nissan", "Chevrolet", "Hyundai", "Kia", "Ford", "MG", "Polestar"]
    VEHICLE_MODELS = ["Model 3", "Model Y", "Atto 3", "Air", "Taycan", "i4", "EQS", "e-tron", "R1T", "Leaf", "Bolt EUV", "Ioniq 5", "EV6", "Mustang Mach-E", "Polestar 2"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(EvChargingDataGenerator.FIRST_NAMES)} {random.choice(EvChargingDataGenerator.LAST_NAMES)}"

    @keyword("Get EV Charging Connector Types")
    def get_ev_charging_connector_types(self):
        """Returns supported EV charging connector types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get EV Charging Connector Types |
        """
        return list(self.CONNECTOR_TYPES)

    @keyword("Get EV Charging Station Types")
    def get_ev_charging_station_types(self):
        """Returns supported EV charging station types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get EV Charging Station Types |
        """
        return list(self.STATION_TYPES)

    @keyword("Generate EV Charging Station")
    def generate_ev_charging_station(self, name=None, city=None, status=None):
        """Generates an EV charging station with chargers, connectors, power, pricing, amenities and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``station_id``, ``station_code``, ``name``, ``network_name``, ``operator_name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``location_type``, ``latitude``, ``longitude``, ``station_type``, ``accessible_24_7``, ``charging_plaza_covered``, ``solar_canopy``, ``battery_storage``, ``grid_capacity_kw``, ``chargers_total``, ``dc_fast_chargers``, ``ac_chargers``, ``ultra_fast_chargers``, ``connector_types``, ``max_power_kw``, ``parking_spaces``, ``charging_spaces``, ``ev_parking_only``, ``idle_fee_per_minute``, ``session_fee``, ``price_per_kwh``, ``dc_price_per_kwh``, ``currency``, ``payment_methods``, ``app_payment``, ``rfid_card``, ``qr_code_start``, ``plug_and_charge``, ``waitlist_enabled``, ``reservation_available``, ``reservation_fee``, ``restrooms``, ``cafe``, ``restaurant``, ``wifi``, ``shade_seating``, ``car_wash``, ``tire_service``, ``wiper_fluid_service``, ``staff_on_site``, ``support_phone``, ``network_reliability_percent``, ``average_wait_minutes``, ``price_display``, ``grid_voltage_kv``, ``commissioning_date``, ``last_inspection_date``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate EV Charging Station |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.NETWORKS)} {city} {random.choice(['Central', 'North', 'Mall', 'Highway', 'Business Park'])}"
        chargers = random.randint(2, 40)
        return {
            "station_id": f"evst_{secrets.token_hex(4)}",
            "station_code": f"EV-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "network_name": random.choice(self.NETWORKS),
            "operator_name": random.choice(self.OPERATORS),
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "location_type": random.choice(["Mall Parking", "Highway Rest Stop", "Office Building", "Hotel", "Airport", "Fuel Station", "Parking Garage", "Residential Compound", "Supermarket", "Fleet Depot"]),
            "latitude": round(random.uniform(18.0, 31.0), 6),
            "longitude": round(random.uniform(35.0, 50.0), 6),
            "station_type": random.choice(self.STATION_TYPES),
            "accessible_24_7": random.choice([True, True, False]),
            "charging_plaza_covered": random.choice([True, True, False]),
            "solar_canopy": random.choice([False, False, True]),
            "battery_storage": random.choice([False, False, True]),
            "grid_capacity_kw": random.choice([100, 250, 500, 1000, 2500, 5000]),
            "chargers_total": chargers,
            "dc_fast_chargers": random.randint(0, chargers),
            "ac_chargers": random.randint(0, chargers),
            "ultra_fast_chargers": random.randint(0, max(1, chargers // 3)),
            "connector_types": random.sample(self.CONNECTOR_TYPES, k=random.randint(2, 5)),
            "max_power_kw": random.choice([22, 50, 100, 150, 180, 240, 350, 480]),
            "parking_spaces": random.randint(2, 120),
            "charging_spaces": chargers,
            "ev_parking_only": True,
            "idle_fee_per_minute": round(random.uniform(0, 2.0), 2),
            "session_fee": round(random.uniform(0, 15), 2),
            "price_per_kwh": round(random.uniform(0.55, 1.6), 2),
            "dc_price_per_kwh": round(random.uniform(0.9, 2.2), 2),
            "currency": "SAR",
            "payment_methods": random.sample(self.PAYMENT_METHODS, k=random.randint(4, 7)),
            "app_payment": random.choice([True, True, True, False]),
            "rfid_card": random.choice([True, True, False]),
            "qr_code_start": random.choice([True, True, False]),
            "plug_and_charge": random.choice([False, False, True]),
            "waitlist_enabled": random.choice([True, True, False]),
            "reservation_available": random.choice([True, True, False]),
            "reservation_fee": round(random.uniform(0, 15), 2),
            "restrooms": random.choice([True, True, False]),
            "cafe": random.choice([True, False]),
            "restaurant": random.choice([False, False, True]),
            "wifi": random.choice([True, True, False]),
            "shade_seating": random.choice([True, True, False]),
            "car_wash": random.choice([False, False, True]),
            "tire_service": random.choice([False, False, True]),
            "wiper_fluid_service": random.choice([False, False, True]),
            "staff_on_site": random.choice([False, False, True]),
            "support_phone": f"920{random.randint(100000, 999999)}",
            "network_reliability_percent": round(random.uniform(90, 99.9), 1),
            "average_wait_minutes": random.randint(0, 45),
            "price_display": random.choice(["App only", "Station display", "Both"]),
            "grid_voltage_kv": random.choice([11, 13.8, 22, 33, 110]),
            "commissioning_date": (date.today() - timedelta(days=random.randint(30, 1800))).isoformat(),
            "last_inspection_date": (date.today() - timedelta(days=random.randint(1, 30))).isoformat(),
            "rating": round(random.uniform(3.8, 4.9), 1),
            "reviews_count": random.randint(10, 2500),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "limited", "maintenance", "offline"]),
            "notes": random.choice(["", "Fast charging hub", "Solar powered", "Near highway", "Mall parking", "Fleet depot", "New ultra-fast chargers"]),
        }

    @keyword("Generate EV Charger")
    def generate_ev_charger(self, station=None, charger_level=None, status=None):
        """Generates an EV charger with model, connectors, power, pricing, availability, telemetry and status.

        Arguments:
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``charger_level`` (default ``None``): Optional charger level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``charger_id``, ``charger_code``, ``station_id``, ``station_name``, ``city``, ``charger_level``, ``charger_type``, ``manufacturer``, ``model``, ``serial_number``, ``connector_type``, ``connectors_count``, ``max_power_kw``, ``max_voltage_v``, ``max_amperage_a``, ``cable_length_m``, ``cable_type``, ``protocol``, ``display_screen``, ``screen_size_inch``, ``payment_terminal``, ``rfid_reader``, ``qr_scanner``, ``emergency_stop_button``, ``global_meter``, ``ip_rating``, ``operating_temp_min_c``, ``operating_temp_max_c``, ``cooling_type``, ``firmware_version``, ``firmware_update_available``, ``network_connected``, ``signal_strength_percent``, ``utilization_percent``, ``sessions_today``, ``sessions_total``, ``energy_delivered_kwh``, ``last_session_at``, ``current_session_id``, ``reserved_until``, ``last_inspection_date``, ``next_maintenance_date``, ``error_code``, ``error_description``, ``price_per_kwh``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate EV Charger |
        """
        station = station or self.generate_ev_charging_station()
        charger_level = charger_level or random.choice(self.CHARGER_LEVELS)
        if charger_level not in self.CHARGER_LEVELS:
            charger_level = "DC Fast"
        connector = random.choice(self.CONNECTOR_TYPES)
        power = random.choice([7, 11, 22, 50, 100, 150, 180, 240, 350, 480])
        if charger_level == "Level 1 AC":
            power = 3.6
        elif charger_level == "Level 2 AC":
            power = random.choice([7, 11, 22])
        elif charger_level == "DC Ultra-Fast" or charger_level == "HPC":
            power = random.choice([240, 350, 480])
        status_val = status or random.choice(self.CONNECTOR_STATUSES)
        return {
            "charger_id": f"evch_{secrets.token_hex(4)}",
            "charger_code": f"CH-{random.randint(1, 999):03d}",
            "station_id": station.get("station_id"),
            "station_name": station.get("name"),
            "city": station.get("city"),
            "charger_level": charger_level,
            "charger_type": random.choice(["Wall-mounted", "Pedestal", "Floor-standing", "Tower", "Portable"]),
            "manufacturer": random.choice(["ABB", "Tesla", "Alpitronic", "Kempower", "Siemens", "Delta", "Schneider Electric", "Autel", "Wallbox"]),
            "model": random.choice(["Terra HP", "V3 Supercharger", "Kempower C-Series", "ABB Terra", "Hypercharger", "EVBox", "Alpitronic HYC"]),
            "serial_number": f"EVS-{secrets.token_hex(5).upper()}",
            "connector_type": connector,
            "connectors_count": 2 if "+" in connector or random.choice([False, True]) else 1,
            "max_power_kw": power,
            "max_voltage_v": random.choice([230, 400, 800, 920, 1000]),
            "max_amperage_a": random.choice([16, 32, 64, 125, 200, 400, 500]),
            "cable_length_m": random.choice([2.5, 3, 4, 5, 7, 8]),
            "cable_type": random.choice(["Tethered", "Tethered", "Socket", "Cooled cable"]),
            "protocol": random.choice(["OCPP 1.6J", "OCPP 2.0.1", "CHAdeMO", "ISO 15118", "Plug & Charge"]),
            "display_screen": random.choice([True, True, False]),
            "screen_size_inch": random.choice([5, 7, 10, 15, 21]) if random.choice([False, True]) else None,
            "payment_terminal": random.choice([True, True, False]),
            "rfid_reader": random.choice([True, True, False]),
            "qr_scanner": random.choice([True, False]),
            "emergency_stop_button": True,
            "global_meter": True,
            "ip_rating": random.choice(["IP54", "IP55", "IP65", "IP67"]),
            "operating_temp_min_c": -20,
            "operating_temp_max_c": random.choice([45, 50, 55, 60]),
            "cooling_type": random.choice(["Air cooled", "Liquid cooled", "Fan cooled"]),
            "firmware_version": f"v{random.randint(1, 6)}.{random.randint(0, 9)}.{random.randint(0, 9)}",
            "firmware_update_available": random.choice([False, False, True]),
            "network_connected": random.choice([True, True, True, False]),
            "signal_strength_percent": random.randint(30, 100),
            "utilization_percent": random.randint(0, 95),
            "sessions_today": random.randint(0, 12),
            "sessions_total": random.randint(10, 12000),
            "energy_delivered_kwh": random.randint(100, 500000),
            "last_session_at": self._iso(self._now() - timedelta(minutes=random.randint(1, 300))),
            "current_session_id": f"evse_{secrets.token_hex(3)}" if status_val == "occupied" else None,
            "reserved_until": self._iso(self._now() + timedelta(minutes=random.randint(5, 30))) if status_val == "reserved" else None,
            "last_inspection_date": (date.today() - timedelta(days=random.randint(1, 30))).isoformat(),
            "next_maintenance_date": (date.today() + timedelta(days=random.randint(1, 60))).isoformat(),
            "error_code": random.choice([None, None, None, "E01", "E12", "E24", "E33", "E45"]),
            "error_description": random.choice([None, None, None, "Ground fault", "Connector lock fault", "Over-temperature", "Door open", "Contactor stuck"]),
            "price_per_kwh": round(random.uniform(0.55, 2.2), 2),
            "currency": "SAR",
            "status": status_val,
            "notes": random.choice(["", "Fast charger", "Liquid cooled cable", "Near entrance", "CCS2 primary", "New firmware", "Faulty screen"]),
        }

    @keyword("Generate EV Charging Customer")
    def generate_ev_charging_customer(self, name=None, city=None, status=None):
        """Generates an EV charging customer with vehicle, connector, wallet, membership, history and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_number``, ``name``, ``gender``, ``age``, ``phone``, ``email``, ``city``, ``district``, ``vehicle_make``, ``vehicle_model``, ``vehicle_year``, ``vehicle_type``, ``battery_capacity_kwh``, ``current_soc_percent``, ``range_km``, ``vehicle_connector``, ``license_plate``, ``vin``, ``has_home_charger``, ``home_charger_power_kw``, ``has_charging_card``, ``charging_card_number``, ``rfid_tag``, ``wallet_balance``, ``auto_reload``, ``auto_reload_threshold``, ``auto_reload_amount``, ``preferred_network``, ``preferred_connector``, ``preferred_charging_level``, ``is_fleet_driver``, ``fleet_company``, ``has_membership``, ``membership_tier``, ``loyalty_points``, ``sessions_count``, ``total_energy_kwh``, ``total_spent``, ``average_session_kwh``, ``favorite_station``, ``notifications_enabled``, ``preferred_contact``, ``referral_source``, ``birthday``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate EV Charging Customer |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        vehicle_make = random.choice(self.VEHICLE_MAKES)
        capacity = random.choice([40, 50, 58, 60, 75, 82, 100, 110, 131])
        return {
            "customer_id": f"evcu_{secrets.token_hex(4)}",
            "customer_number": f"EVC-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female", "female"]),
            "age": random.randint(20, 70),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"customer_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "vehicle_make": vehicle_make,
            "vehicle_model": random.choice(self.VEHICLE_MODELS),
            "vehicle_year": random.randint(2018, 2026),
            "vehicle_type": random.choice(self.VEHICLE_TYPES),
            "battery_capacity_kwh": capacity,
            "current_soc_percent": random.randint(10, 100),
            "range_km": random.randint(150, 650),
            "vehicle_connector": random.choice(self.CONNECTOR_TYPES),
            "license_plate": f"{random.randint(1000, 9999)} {random.choice(['أ', 'ب', 'ج', 'د', 'ر', 'س', 'ص', 'ط'])}",
            "vin": f"EV{random.randint(100000000000000, 999999999999999)}",
            "has_home_charger": random.choice([True, True, False]),
            "home_charger_power_kw": random.choice([7, 11, 22]) if random.choice([False, True]) else None,
            "has_charging_card": random.choice([True, True, False]),
            "charging_card_number": f"EV-{random.randint(10000000, 99999999)}" if random.choice([False, True]) else None,
            "rfid_tag": f"RF-{secrets.token_hex(4).upper()}",
            "wallet_balance": round(random.uniform(0, 500), 2),
            "auto_reload": random.choice([True, True, False]),
            "auto_reload_threshold": round(random.uniform(20, 100), 2),
            "auto_reload_amount": round(random.uniform(100, 500), 2),
            "preferred_network": random.choice(self.NETWORKS),
            "preferred_connector": random.choice(self.CONNECTOR_TYPES),
            "preferred_charging_level": random.choice(["DC Fast", "Level 2 AC", "Ultra-Fast", "Any"]),
            "is_fleet_driver": random.choice([False, False, True]),
            "fleet_company": random.choice([None, None, "Gulf Logistics", "Saudi Delivery Co.", "City Fleet"]) if random.choice([False, True]) else None,
            "has_membership": random.choice([False, False, True]),
            "membership_tier": random.choice(self.MEMBERSHIP_TIERS) if random.choice([False, True]) else None,
            "loyalty_points": random.randint(0, 5000),
            "sessions_count": random.randint(1, 300),
            "total_energy_kwh": round(random.uniform(50, 25000), 1),
            "total_spent": round(random.uniform(50, 15000), 2),
            "average_session_kwh": round(random.uniform(15, 65), 1),
            "favorite_station": random.choice(self.NETWORKS),
            "notifications_enabled": random.choice([True, True, False]),
            "preferred_contact": random.choice(["App", "SMS", "Email", "WhatsApp"]),
            "referral_source": random.choice(["App Store", "Friend", "Dealer", "Website", "Charging Station QR", "Corporate"]),
            "birthday": (date.today() - timedelta(days=random.randint(0, 365))).isoformat(),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "new", "inactive", "blocked"]),
            "notes": random.choice(["", "Charges at home mostly", "Highway commuter", "Fleet driver", "VIP member", "Uses RFID card", "Prefers ultra-fast chargers"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 1000))),
        }

    @keyword("Generate EV Charging Session")
    def generate_ev_charging_session(self, station=None, charger=None, customer=None, status=None):
        """Generates an EV charging session with energy, duration, power, SoC, cost, payment and status.

        Arguments:
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``charger`` (default ``None``): Optional charger value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_number``, ``station_id``, ``station_name``, ``city``, ``charger_id``, ``charger_code``, ``charger_level``, ``connector_type``, ``customer_id``, ``customer_name``, ``customer_phone``, ``vehicle_make``, ``vehicle_model``, ``vehicle_plate``, ``battery_capacity_kwh``, ``started_at``, ``ended_at``, ``duration_minutes``, ``energy_kwh``, ``start_soc_percent``, ``end_soc_percent``, ``soc_added_percent``, ``average_power_kw``, ``max_power_kw``, ``min_power_kw``, ``temperature_c``, ``price_per_kwh``, ``energy_cost``, ``session_fee``, ``idle_minutes``, ``idle_fee``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``start_method``, ``charging_protocol``, ``stop_reason``, ``stopped_by``, ``fault_code``, ``fault_description``, ``co2_saved_kg``, ``fuel_cost_saved``, ``receipt_emailed``, ``receipt_url``, ``rating``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate EV Charging Session |
        """
        station = station or self.generate_ev_charging_station()
        charger = charger or self.generate_ev_charger(station)
        customer = customer or self.generate_ev_charging_customer(city=station.get("city"))
        started = self._now() - timedelta(hours=random.randint(1, 72), minutes=random.randint(0, 59))
        duration = random.randint(15, 120)
        ended = started + timedelta(minutes=duration)
        power = float(charger.get("max_power_kw", 100) or 100)
        avg_power = round(power * random.uniform(0.45, 0.85), 1)
        energy = round(avg_power * (duration / 60.0), 2)
        battery = float(customer.get("battery_capacity_kwh", 60) or 60)
        start_soc = random.randint(5, 40)
        added_soc = min(100 - start_soc, int(round(energy / max(1, battery) * 100)))
        end_soc = start_soc + max(1, added_soc)
        price_per_kwh = float(charger.get("price_per_kwh", 1.2) or 1.2)
        energy_cost = round(energy * price_per_kwh, 2)
        session_fee = round(random.uniform(0, 15), 2)
        idle_minutes = random.choice([0, 0, 0, 5, 10, 15])
        idle_fee = round(idle_minutes * float(station.get("idle_fee_per_minute", 0.5) or 0.5), 2)
        subtotal = round(energy_cost + session_fee + idle_fee, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        return {
            "session_id": f"evse_{secrets.token_hex(5)}",
            "session_number": f"CHG-{started.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "station_id": station.get("station_id"),
            "station_name": station.get("name"),
            "city": station.get("city"),
            "charger_id": charger.get("charger_id"),
            "charger_code": charger.get("charger_code"),
            "charger_level": charger.get("charger_level"),
            "connector_type": charger.get("connector_type"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "vehicle_make": customer.get("vehicle_make"),
            "vehicle_model": customer.get("vehicle_model"),
            "vehicle_plate": customer.get("license_plate"),
            "battery_capacity_kwh": battery,
            "started_at": self._iso(started),
            "ended_at": self._iso(ended),
            "duration_minutes": duration,
            "energy_kwh": energy,
            "start_soc_percent": start_soc,
            "end_soc_percent": end_soc,
            "soc_added_percent": end_soc - start_soc,
            "average_power_kw": avg_power,
            "max_power_kw": power,
            "min_power_kw": round(avg_power * random.uniform(0.3, 0.6), 1),
            "temperature_c": round(random.uniform(25, 45), 1),
            "price_per_kwh": price_per_kwh,
            "energy_cost": energy_cost,
            "session_fee": session_fee,
            "idle_minutes": idle_minutes,
            "idle_fee": idle_fee,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "EV10", "FIRSTCHARGE"]),
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "paid", "pending", "unpaid", "refunded"]),
            "start_method": random.choice(["App", "RFID Card", "QR Code", "Plug & Charge", "Auto-start"]),
            "charging_protocol": charger.get("protocol", "OCPP 1.6J"),
            "stop_reason": random.choice(["Battery full", "User stopped", "Target reached", "Session limit", "Remote stop", "Fault", "Idle timeout"]),
            "stopped_by": random.choice(["User", "User", "Charger", "System", "Vehicle"]),
            "fault_code": random.choice([None, None, None, "E12", "E24", "E45"]),
            "fault_description": random.choice([None, None, None, "Connector lock fault", "Over-temperature", "Contactor stuck"]),
            "co2_saved_kg": round(energy * random.uniform(0.35, 0.65), 2),
            "fuel_cost_saved": round(energy * random.uniform(1.2, 2.5), 2),
            "receipt_emailed": random.choice([True, True, False]),
            "receipt_url": f"https://receipts.evcharge.example.sa/{secrets.token_hex(4)}.pdf",
            "rating": random.choice([None, None, 4, 5, 5]) if random.choice([False, True]) else None,
            "notes": random.choice(["", "Fast session", "Convenient location", "Charger worked well", "Wait time was long", "Cheap off-peak rate", "Battery pre-conditioned"]),
            "status": status or random.choice(self.SESSION_STATUSES),
        }

    @keyword("Generate EV Charging Reservation")
    def generate_ev_charging_reservation(self, station=None, charger=None, customer=None, days_from_now=None, status=None):
        """Generates an EV charger reservation with slot, connector, fee, check-in, vehicle and status.

        Arguments:
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``charger`` (default ``None``): Optional charger value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``reservation_id``, ``reservation_number``, ``station_id``, ``station_name``, ``city``, ``charger_id``, ``charger_code``, ``charger_level``, ``connector_type``, ``customer_id``, ``customer_name``, ``customer_phone``, ``vehicle_make``, ``vehicle_model``, ``vehicle_plate``, ``reservation_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``expected_energy_kwh``, ``reservation_fee``, ``fee_waived``, ``currency``, ``status_check``, ``grace_period_minutes``, ``expires_if_not_checked_in``, ``reminder_sent``, ``checked_in``, ``checked_in_at``, ``session_started``, ``no_show_fee``, ``payment_method``, ``payment_status``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate EV Charging Reservation |
        """
        station = station or self.generate_ev_charging_station()
        charger = charger or self.generate_ev_charger(station)
        customer = customer or self.generate_ev_charging_customer(city=station.get("city"))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5]))
        hour = random.randint(6, 23)
        duration = random.choice([30, 45, 60, 90])
        fee = round(float(station.get("reservation_fee", 5)), 2)
        start = datetime(day.year, day.month, day.day, hour, random.choice([0, 15, 30, 45]), tzinfo=timezone.utc)
        checked_in = random.choice([True, False]) if day <= date.today() else False
        return {
            "reservation_id": f"evrs_{secrets.token_hex(5)}",
            "reservation_number": f"EVR-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "station_id": station.get("station_id"),
            "station_name": station.get("name"),
            "city": station.get("city"),
            "charger_id": charger.get("charger_id"),
            "charger_code": charger.get("charger_code"),
            "charger_level": charger.get("charger_level"),
            "connector_type": charger.get("connector_type", customer.get("preferred_connector", "CCS2")),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "vehicle_make": customer.get("vehicle_make"),
            "vehicle_model": customer.get("vehicle_model"),
            "vehicle_plate": customer.get("license_plate"),
            "reservation_date": day.isoformat(),
            "start_time": f"{hour:02d}:{start.minute:02d}",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "expected_energy_kwh": round(random.uniform(10, 70), 1),
            "reservation_fee": fee,
            "fee_waived": random.choice([False, False, True]),
            "currency": "SAR",
            "status_check": random.choice(["available", "available", "occupied", "faulted"]),
            "grace_period_minutes": random.choice([10, 15, 20]),
            "expires_if_not_checked_in": random.choice([True, True, False]),
            "reminder_sent": random.choice([True, False]),
            "checked_in": checked_in,
            "checked_in_at": self._iso(self._now() - timedelta(minutes=random.randint(1, 20))) if checked_in else None,
            "session_started": checked_in and random.choice([False, True]),
            "no_show_fee": round(fee, 2) if (day < date.today() and not checked_in) else 0.0,
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "waived"]),
            "notes": random.choice(["", "Needs CCS2", "Arriving after work", "Fleet reservation", "VIP priority", "Will arrive in 15 min"]),
            "status": status or random.choice(["pending", "confirmed", "confirmed", "confirmed", "checked_in", "completed", "completed", "no_show", "cancelled", "expired"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 7))),
        }

    @keyword("Generate EV Charging Membership")
    def generate_ev_charging_membership(self, customer=None, tier=None, status=None):
        """Generates an EV charging membership with tier, price, benefits, usage, dates and status.

        Arguments:
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``customer_id``, ``customer_name``, ``phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``discount_percent``, ``free_sessions_included``, ``free_sessions_used``, ``free_charging_credits_kwh``, ``credits_used_kwh``, ``priority_reservations``, ``reservation_fee_waived``, ``idle_fee_waived``, ``free_rfid_card``, ``free_cable_lock``, ``fleet_billing``, ``monthly_billing``, ``home_charger_support``, ``loyalty_points``, ``total_saved``, ``energy_delivered_kwh``, ``payment_method``, ``payment_status``, ``status``, ``notes``, ``created_at``, ``Basic``, ``Silver``, ``Gold``, ``VIP``, ``Fleet``, ``Business``, ``Student``, ``Pay-as-you-go``.

        Example:
        | ${result}= | Generate EV Charging Membership |
        """
        customer = customer or self.generate_ev_charging_customer()
        tier = tier or random.choice(self.MEMBERSHIP_TIERS)
        if tier not in self.MEMBERSHIP_TIERS:
            tier = "Basic"
        price_map = {"Basic": 0, "Silver": 99, "Gold": 199, "VIP": 399, "Fleet": 499, "Business": 299, "Student": 49, "Pay-as-you-go": 0}
        price = round(float(price_map.get(tier, 99)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([30, 90, 180, 365]))
        return {
            "membership_id": f"evms_{secrets.token_hex(5)}",
            "membership_number": f"EVM-{random.randint(100000, 999999)}",
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "phone": customer.get("phone"),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Monthly", "Monthly", "Annual", "One-time"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "discount_percent": {"Basic": 0, "Silver": 5, "Gold": 10, "VIP": 15, "Fleet": 20, "Business": 15, "Student": 10, "Pay-as-you-go": 0}.get(tier, 5),
            "free_sessions_included": {"Basic": 0, "Silver": 1, "Gold": 3, "VIP": 6, "Fleet": 20, "Business": 8, "Student": 2, "Pay-as-you-go": 0}.get(tier, 0),
            "free_sessions_used": random.randint(0, 3),
            "free_charging_credits_kwh": {"Basic": 0, "Silver": 20, "Gold": 60, "VIP": 150, "Fleet": 500, "Business": 200, "Student": 30, "Pay-as-you-go": 0}.get(tier, 20),
            "credits_used_kwh": round(random.uniform(0, 50), 1),
            "priority_reservations": tier in ("Gold", "VIP", "Fleet", "Business"),
            "reservation_fee_waived": tier in ("Gold", "VIP", "Fleet", "Business") or random.choice([False, True]),
            "idle_fee_waived": tier == "VIP" or random.choice([False, False, True]),
            "free_rfid_card": tier in ("Gold", "VIP", "Fleet", "Business", "Silver") or random.choice([False, True]),
            "free_cable_lock": random.choice([False, False, True]),
            "fleet_billing": tier == "Fleet",
            "monthly_billing": tier in ("Fleet", "Business") or random.choice([False, False, True]),
            "home_charger_support": random.choice([False, False, True]),
            "loyalty_points": random.randint(0, 6000),
            "total_saved": round(random.uniform(0, 2500), 2),
            "energy_delivered_kwh": round(random.uniform(0, 3000), 1),
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due", "free"]),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Daily commuter", "VIP member", "Fleet account", "Home charging user", "Student discount", "Uses public charging often"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }

    @keyword("Generate EV Charging Maintenance Record")
    def generate_ev_charging_maintenance_record(self, station=None, charger=None, maintenance_type=None, status=None):
        """Generates an EV charging maintenance record with tasks, parts, technician, downtime, cost and status.

        Arguments:
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``charger`` (default ``None``): Optional charger value; the default or a generated value is used when omitted.
        - ``maintenance_type`` (default ``None``): Optional maintenance type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``maintenance_id``, ``work_order_number``, ``station_id``, ``station_name``, ``city``, ``charger_id``, ``charger_code``, ``charger_level``, ``maintenance_type``, ``priority``, ``scheduled_date``, ``started_at``, ``completed_at``, ``technician_name``, ``technician_certification``, ``tasks``, ``parts``, ``parts_total``, ``labor_hours``, ``labor_rate``, ``labor_total``, ``subtotal``, ``vat``, ``total``, ``currency``, ``downtime_hours``, ``charger_offline``, ``fault_code``, ``issue_found``, ``issue_resolved``, ``parts_ordered``, ``parts_eta_days``, ``test_session_passed``, ``safety_inspection_passed``, ``next_maintenance_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate EV Charging Maintenance Record |
        """
        station = station or self.generate_ev_charging_station()
        charger = charger or self.generate_ev_charger(station)
        maintenance_type = maintenance_type or random.choice(["Preventive Maintenance", "Connector Replacement", "Cable Repair", "Firmware Update", "Payment Terminal Service", "Cooling System Service", "Display Repair", "Breaker Inspection", "Emergency Stop Check", "Grounding Inspection", "Full Diagnostics"])
        scheduled = date.today() + timedelta(days=random.choice([-7, 0, 0, 1, 2, 5, 14]))
        hours = round(random.uniform(0.5, 8.0), 1)
        parts = []
        for part, qty, unit in random.sample([("CCS2 connector", 1, random.uniform(800, 2500)), ("Coolant", 2, random.uniform(80, 250)), ("Contactor", 1, random.uniform(400, 1200)), ("Display screen", 1, random.uniform(1000, 3000)), ("Payment terminal", 1, random.uniform(1200, 3500)), ("Cable gland", 2, random.uniform(50, 150)), ("Filter", 1, random.uniform(80, 200))], k=random.randint(0, 3)):
            parts.append({"part": part, "quantity": qty, "unit_price": round(unit, 2), "line_total": round(qty * unit, 2)})
        parts_total = round(sum(p["line_total"] for p in parts), 2)
        labor_rate = round(random.uniform(150, 450), 2)
        labor_total = round(hours * labor_rate, 2)
        subtotal = round(parts_total + labor_total, 2)
        vat = round(subtotal * 0.15, 2)
        total = round(subtotal + vat, 2)
        return {
            "maintenance_id": f"evmn_{secrets.token_hex(5)}",
            "work_order_number": f"EVM-{scheduled.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "station_id": station.get("station_id"),
            "station_name": station.get("name"),
            "city": station.get("city"),
            "charger_id": charger.get("charger_id"),
            "charger_code": charger.get("charger_code"),
            "charger_level": charger.get("charger_level"),
            "maintenance_type": maintenance_type,
            "priority": random.choice(["Low", "Normal", "Normal", "High", "Urgent"]),
            "scheduled_date": scheduled.isoformat(),
            "started_at": self._iso(self._now() - timedelta(hours=random.randint(1, 72))),
            "completed_at": self._iso(self._now() - timedelta(hours=random.randint(0, 24))) if random.choice([False, True]) else None,
            "technician_name": self._person(),
            "technician_certification": random.choice(["EV Charging Technician", "High Voltage Technician", "Electrical Engineer", "Network Technician", "Field Service Engineer"]),
            "tasks": random.sample(["Inspect connector pins", "Test ground fault", "Clean cooling filters", "Update firmware", "Check emergency stop", "Torque terminal bolts", "Test payment terminal", "Inspect cables", "Run diagnostics", "Test session start/stop"], k=random.randint(2, 5)),
            "parts": parts,
            "parts_total": parts_total,
            "labor_hours": hours,
            "labor_rate": labor_rate,
            "labor_total": labor_total,
            "subtotal": subtotal,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "downtime_hours": round(hours * random.uniform(1.0, 2.0), 1),
            "charger_offline": random.choice([False, False, True]),
            "fault_code": charger.get("error_code") or random.choice([None, None, "E12", "E24", "E45"]),
            "issue_found": random.choice([None, None, None, "Worn connector pins", "Cooling fan noisy", "Payment terminal offline", "Display flicker", "Loose cable gland", "Firmware outdated"]),
            "issue_resolved": random.choice([True, True, True, False]),
            "parts_ordered": random.choice([False, False, True]),
            "parts_eta_days": random.randint(1, 14) if random.choice([False, True]) else None,
            "test_session_passed": random.choice([True, True, True, False]),
            "safety_inspection_passed": random.choice([True, True, True, False]),
            "next_maintenance_date": (scheduled + timedelta(days=random.choice([30, 60, 90, 180]))).isoformat(),
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "waiting_parts", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Charger back online", "Test session passed", "Needs new connector", "Firmware updated", "High priority repair", "Routine inspection"]),
        }

    @keyword("Generate EV Charging Invoice")
    def generate_ev_charging_invoice(self, customer=None, session=None, sessions_count=None, discount_percent=None, status=None):
        """Generates an EV charging invoice with session lines, energy, fees, discount, VAT, payment and status.

        Arguments:
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``session`` (default ``None``): Optional session value; the default or a generated value is used when omitted.
        - ``sessions_count`` (default ``None``): Optional number of sessions items; randomized when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``customer_id``, ``customer_name``, ``customer_phone``, ``customer_email``, ``fleet_company``, ``vehicle_plate``, ``billing_period_start``, ``billing_period_end``, ``invoice_date``, ``due_date``, ``lines``, ``lines_count``, ``sessions_count``, ``total_energy_kwh``, ``subtotal``, ``discount_percent``, ``discount``, ``promo_code``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``membership_applied``, ``membership_tier``, ``fleet_billing``, ``tax_invoice``, ``vat_number``, ``prepared_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate EV Charging Invoice |
        """
        customer = customer or self.generate_ev_charging_customer()
        lines = []
        count = int(sessions_count) if sessions_count is not None else random.randint(1, 6)
        if session is not None:
            sessions = [session]
        else:
            sessions = [self.generate_ev_charging_session(customer=customer) for _ in range(count)]
        for item in sessions:
            lines.append({"description": f"Charging session {item.get('session_number')} - {item.get('station_name')} ({item.get('energy_kwh')} kWh)", "date": str(item.get("started_at", ""))[:10], "quantity": round(float(item.get("energy_kwh", 0) or 0), 2), "unit_price": float(item.get("price_per_kwh", 0) or 0), "line_total": round(float(item.get("energy_cost", 0) or 0), 2)})
            if float(item.get("session_fee", 0) or 0) > 0:
                lines.append({"description": "Session fee", "date": str(item.get("started_at", ""))[:10], "quantity": 1, "unit_price": float(item.get("session_fee", 0)), "line_total": round(float(item.get("session_fee", 0)), 2)})
            if float(item.get("idle_fee", 0) or 0) > 0:
                lines.append({"description": "Idle fee", "date": str(item.get("started_at", ""))[:10], "quantity": 1, "unit_price": float(item.get("idle_fee", 0)), "line_total": round(float(item.get("idle_fee", 0)), 2)})
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0, 15.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = round(total if random.choice([True, True, False]) else 0.0, 2)
        today = date.today()
        return {
            "invoice_id": f"evinv_{secrets.token_hex(5)}",
            "invoice_number": f"EVI-{today.year}-{random.randint(100000, 999999)}",
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "customer_email": customer.get("email"),
            "fleet_company": customer.get("fleet_company"),
            "vehicle_plate": customer.get("license_plate"),
            "billing_period_start": (today - timedelta(days=random.randint(7, 30))).isoformat(),
            "billing_period_end": today.isoformat(),
            "invoice_date": today.isoformat(),
            "due_date": (today + timedelta(days=random.choice([0, 7, 15, 30]))).isoformat(),
            "lines": lines,
            "lines_count": len(lines),
            "sessions_count": len(sessions),
            "total_energy_kwh": round(sum(float(s.get("energy_kwh", 0) or 0) for s in sessions), 2),
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "EV10", "FLEET15"]),
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(max(0.0, total - paid), 2),
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": "paid" if paid >= total else random.choice(["unpaid", "pending", "partial", "overdue"]),
            "membership_applied": bool(customer.get("has_membership", False)),
            "membership_tier": customer.get("membership_tier"),
            "fleet_billing": bool(customer.get("fleet_company")),
            "tax_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "prepared_by": self._person(),
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "paid", "overdue", "disputed", "void"]),
            "notes": random.choice(["", "Thank you for charging with us", "Fleet billing", "Member discount applied", "Paid via wallet", "Monthly charging statement"]),
        }
