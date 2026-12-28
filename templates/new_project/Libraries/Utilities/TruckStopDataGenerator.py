import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class TruckStopDataGenerator:
    """
    Robot Framework library for truck-stop test data: truck stops, truck
    drivers, trucks, fuel transactions, parking reservations, showers, repair
    orders and inspections.

    Examples:
    | ${stop}= | Generate Truck Stop | city=Riyadh |
    | ${driver}= | Generate Truck Driver | carrier_name=SpeedCargo |
    | ${fuel}= | Generate Truck Stop Fuel Transaction | stop=${stop} | driver=${driver} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    FUEL_TYPES = ["Diesel", "Diesel", "Diesel", "Gasoline 91", "Gasoline 95", "DEF", "Bio-diesel", "LPG"]
    TRUCK_TYPES = ["Box Truck", "Flatbed", "Reefer", "Tanker", "Semi-Trailer", "Dump Truck", "Pickup Truck", "Delivery Van", "Heavy Hauler"]
    DRIVER_STATUSES = ["off_duty", "sleeping", "driving", "on_duty", "available", "resting", "inactive"]
    PARKING_STATUSES = ["available", "available", "occupied", "reserved", "reserved", "maintenance", "blocked"]
    SERVICE_ITEMS = ["Tire replacement", "Oil change", "Brake inspection", "Air filter", "Battery replacement", "Wheel alignment", "Engine diagnostics", "AC repair", "Electrical repair", "Transmission service"]
    SHOWER_PACKAGES = ["Standard Shower", "Premium Shower", "Private Bathroom", "Shower + Towel Kit", "Shower + Laundry"]
    INSPECTION_TYPES = ["Pre-trip Inspection", "Post-trip Inspection", "DOT Annual Inspection", "Brake Inspection", "Tire Inspection", "Emissions Inspection", "Level 1 Inspection"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    HIGHWAYS = ["Highway 40", "Highway 65", "Highway 5", "Highway 10", "Highway 15", "Highway 80", "Highway 95"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    STOP_NAMES = ["Desert Oasis Travel Center", "Highway King Truck Stop", "Al Noor Truck Plaza", "Riyadh Road Services", "Route 40 Truck Center", "Sunrise Travel Center", "Gulf Truck Stop", "Oasis 24 Truck Stop"]
    CARRIER_NAMES = ["SpeedCargo", "Al Noor Transport", "Saudi Freight Lines", "Desert Movers", "Gulf Heavy Transport", "Riyadh Logistics", "Camel Express", "Kingdom Cargo"]
    TRUCK_MAKES = ["Volvo", "Mercedes-Benz", "MAN", "Scania", "Isuzu", "Hino", "Freightliner", "Kenworth", "Mack"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(TruckStopDataGenerator.FIRST_NAMES)} {random.choice(TruckStopDataGenerator.LAST_NAMES)}"

    @keyword("Get Truck Fuel Types")
    def get_truck_fuel_types(self):
        """Returns supported fuel types for truck stops.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Truck Fuel Types |
        """
        return list(self.FUEL_TYPES)

    @keyword("Get Truck Stop Service Types")
    def get_truck_stop_service_types(self):
        """Returns supported repair/service items at truck stops.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Truck Stop Service Types |
        """
        return list(self.SERVICE_ITEMS)

    @keyword("Generate Truck Stop")
    def generate_truck_stop(self, name=None, city=None, status=None):
        """Generates a truck stop with fuel lanes, parking, amenities, services, prices and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``stop_id``, ``stop_code``, ``name``, ``operator_name``, ``manager_name``, ``city``, ``highway``, ``exit_number``, ``address``, ``latitude``, ``longitude``, ``phone``, ``email``, ``opened_year``, ``area_sqm``, ``fuel_lanes``, ``def_lanes``, ``fuel_types``, ``diesel_price_per_liter``, ``gasoline_91_price``, ``gasoline_95_price``, ``def_price_per_liter``, ``currency``, ``parking_spaces``, ``truck_parking_spaces``, ``rv_spaces``, ``ev_chargers``, ``shower_rooms``, ``restaurant``, ``restaurant_name``, ``convenience_store``, ``repair_shop``, ``repair_bays``, ``tire_shop``, ``truck_wash``, ``weigh_station``, ``atm``, ``laundry``, ``wifi``, ``lounge``, ``driver_fitness_room``, ``truck_rental``, ``scale``, ``currency_exchange``, ``open_24_7``, ``truck_parking_required``, ``reservation_fee_per_night``, ``shower_fee``, ``avg_fuel_sale_liters``, ``trucks_served_daily``, ``fuel_pumps_certified``, ``card_acceptance``, ``fleet_partners_count``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Truck Stop |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.STOP_NAMES)} {city}"
        return {
            "stop_id": f"tstp_{secrets.token_hex(4)}",
            "stop_code": f"TS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "operator_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "highway": random.choice(self.HIGHWAYS),
            "exit_number": f"Exit {random.randint(1, 120)}",
            "address": f"{random.choice(['Highway 40', 'King Fahd Road', 'Industrial Road'])}, {city}",
            "latitude": round(random.uniform(18.0, 31.0), 5),
            "longitude": round(random.uniform(35.0, 50.0), 5),
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"stop_{secrets.token_hex(3)}@truckstop.example.sa",
            "opened_year": random.randint(2000, 2024),
            "area_sqm": round(random.uniform(5000, 60000), 1),
            "fuel_lanes": random.randint(2, 16),
            "def_lanes": random.randint(0, 8),
            "fuel_types": random.sample(self.FUEL_TYPES, k=random.randint(2, 5)),
            "diesel_price_per_liter": round(random.uniform(0.72, 1.15), 2),
            "gasoline_91_price": round(random.uniform(1.40, 2.30), 2),
            "gasoline_95_price": round(random.uniform(1.55, 2.60), 2),
            "def_price_per_liter": round(random.uniform(2.0, 4.5), 2),
            "currency": "SAR",
            "parking_spaces": random.randint(20, 500),
            "truck_parking_spaces": random.randint(10, 350),
            "rv_spaces": random.randint(0, 40),
            "ev_chargers": random.randint(0, 12),
            "shower_rooms": random.randint(2, 24),
            "restaurant": random.choice([True, True, False]),
            "restaurant_name": random.choice([None, "Oasis Diner", "Route 40 Kitchen", "Truckers Grill", "24/7 Cafe"]),
            "convenience_store": random.choice([True, True, False]),
            "repair_shop": random.choice([True, True, False]),
            "repair_bays": random.randint(0, 8),
            "tire_shop": random.choice([False, False, True]),
            "truck_wash": random.choice([True, True, False]),
            "weigh_station": random.choice([False, False, True]),
            "atm": random.choice([True, True, False]),
            "laundry": random.choice([True, False]),
            "wifi": random.choice([True, True, False]),
            "lounge": random.choice([True, True, False]),
            "driver_fitness_room": random.choice([False, True]),
            "truck_rental": random.choice([False, False, True]),
            "scale": random.choice([True, False]),
            "currency_exchange": random.choice([False, False, True]),
            "open_24_7": random.choice([True, True, True, False]),
            "truck_parking_required": True,
            "reservation_fee_per_night": round(random.uniform(0, 60), 2),
            "shower_fee": round(random.uniform(10, 60), 2),
            "avg_fuel_sale_liters": round(random.uniform(200, 3500), 1),
            "trucks_served_daily": random.randint(20, 900),
            "fuel_pumps_certified": random.choice([True, True, False]),
            "card_acceptance": random.sample(["Fleet Card", "Mada", "Credit Card", "Cash", "Fuel Company Card", "App Payment"], k=random.randint(3, 5)),
            "fleet_partners_count": random.randint(0, 50),
            "rating": round(random.uniform(3.8, 4.9), 1),
            "reviews_count": random.randint(10, 2500),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "closed", "renovation"]),
            "notes": random.choice(["", "Clean showers", "Best diesel prices", "Large truck parking", "24/7 repair", "Highway convenience"]),
        }

    @keyword("Generate Truck Driver")
    def generate_truck_driver(self, stop=None, name=None, status=None):
        """Generates a truck driver with license, carrier, truck, hours of service, status and preferences.

        Arguments:
        - ``stop`` (default ``None``): Optional stop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``driver_id``, ``driver_code``, ``name``, ``gender``, ``age``, ``nationality``, ``national_id``, ``phone``, ``email``, ``carrier_name``, ``carrier_id``, ``carrier_status``, ``truck_id``, ``truck_make``, ``truck_model``, ``truck_year``, ``truck_plate``, ``truck_type``, ``trailer_plate``, ``license_number``, ``license_class``, ``license_expiry``, ``license_valid``, ``hazmat_certified``, ``medical_exam_date``, ``medical_valid``, ``experience_years``, ``miles_driven_total``, ``driving_hours_today``, ``on_duty_hours_today``, ``hours_remaining``, ``last_break_at``, ``home_terminal_city``, ``current_city``, ``current_stop``, ``parked_spot``, ``estimated_departure``, ``eld_connected``, ``eld_device_id``, ``cargo_type``, ``hazmat_load``, ``oversize_load``, ``inspections_passed``, ``inspections_failed``, ``accidents_last_3_years``, ``loyalty_points``, ``fleet_fuel_card``, ``shower_credits``, ``preferred_fuel_type``, ``average_fill_liters``, ``favorite_stop_id``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Truck Driver |
        """
        stop = stop or self.generate_truck_stop()
        name = name or self._person()
        carrier = random.choice(self.CARRIER_NAMES)
        driving_hours = round(random.uniform(0, 11), 1)
        on_duty_hours = round(driving_hours + random.uniform(0, 3), 1)
        return {
            "driver_id": f"tdrv_{secrets.token_hex(4)}",
            "driver_code": f"DRV-{random.randint(10000, 99999)}",
            "name": name,
            "gender": random.choice(["male", "male", "male", "female"]),
            "age": random.randint(22, 65),
            "nationality": random.choice(["Saudi", "Saudi", "Saudi", "Egyptian", "Pakistani", "Indian", "Sudanese", "Yemeni"]),
            "national_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"driver_{secrets.token_hex(3)}@example.sa",
            "carrier_name": carrier,
            "carrier_id": f"car_{secrets.token_hex(3)}",
            "carrier_status": random.choice(["active", "active", "active", "pending", "blocked"]),
            "truck_id": f"trk_{secrets.token_hex(4)}",
            "truck_make": random.choice(self.TRUCK_MAKES),
            "truck_model": random.choice(["FH16", "Actros", "TGX", "R 500", "FVR", "700 Series", "Cascadia", "T680", "Anthem"]),
            "truck_year": random.randint(2010, 2025),
            "truck_plate": f"{random.randint(1000, 9999)} {random.choice(['أ', 'ب', 'ج', 'د', 'ر', 'س'])}",
            "truck_type": random.choice(self.TRUCK_TYPES),
            "trailer_plate": f"{random.randint(1000, 9999)} {random.choice(['أ', 'ب', 'ج', 'د', 'ه'])}",
            "license_number": f"DL-{random.randint(100000, 999999)}",
            "license_class": random.choice(["Class A", "Class B", "Class C", "Commercial", "Hazmat"]),
            "license_expiry": (date.today() + timedelta(days=random.randint(-30, 700))).isoformat(),
            "license_valid": random.choice([True, True, True, False]),
            "hazmat_certified": random.choice([False, False, True]),
            "medical_exam_date": (date.today() - timedelta(days=random.randint(10, 300))).isoformat(),
            "medical_valid": random.choice([True, True, False]),
            "experience_years": random.randint(1, 35),
            "miles_driven_total": random.randint(5000, 1500000),
            "driving_hours_today": driving_hours,
            "on_duty_hours_today": on_duty_hours,
            "hours_remaining": round(max(0.0, 11 - driving_hours), 1),
            "last_break_at": self._iso(self._now() - timedelta(hours=random.randint(1, 8))),
            "home_terminal_city": random.choice(self.CITIES),
            "current_city": stop.get("city"),
            "current_stop": stop.get("name"),
            "parked_spot": f"P-{random.randint(1, 300):03d}" if random.choice([False, True]) else None,
            "estimated_departure": self._iso(self._now() + timedelta(hours=random.randint(1, 14))),
            "eld_connected": random.choice([True, True, False]),
            "eld_device_id": f"ELD-{random.randint(10000, 99999)}",
            "cargo_type": random.choice(["General freight", "Perishables", "Refrigerated", "Construction materials", "Fuel", "Chemicals", "Livestock", "Furniture", "Auto parts"]),
            "hazmat_load": random.choice([False, False, False, True]),
            "oversize_load": random.choice([False, False, False, True]),
            "inspections_passed": random.randint(0, 30),
            "inspections_failed": random.randint(0, 3),
            "accidents_last_3_years": random.randint(0, 2),
            "loyalty_points": random.randint(0, 5000),
            "fleet_fuel_card": bool(random.choice([True, True, False])),
            "shower_credits": random.randint(0, 10),
            "preferred_fuel_type": random.choice(self.FUEL_TYPES),
            "average_fill_liters": round(random.uniform(200, 900), 1),
            "favorite_stop_id": stop.get("stop_id"),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(0, 300),
            "status": status or random.choice(self.DRIVER_STATUSES),
            "notes": random.choice(["", "Hazmat certified", "Prefers overnight parking", "Loyal customer", "Needs shower now", "On long haul"]),
        }

    @keyword("Generate Truck")
    def generate_truck(self, carrier=None, truck_type=None, status=None):
        """Generates a truck with specs, identifiers, odometer, fuel, maintenance, compliance and status.

        Arguments:
        - ``carrier`` (default ``None``): Optional carrier value; the default or a generated value is used when omitted.
        - ``truck_type`` (default ``None``): Optional truck type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``truck_id``, ``truck_code``, ``make``, ``model``, ``year``, ``year_model``, ``truck_type``, ``vin``, ``plate_number``, ``engine_number``, ``color``, ``carrier_name``, ``carrier_id``, ``owner_type``, ``gross_weight_kg``, ``payload_kg``, ``tank_capacity_liters``, ``fuel_type``, ``fuel_level_percent``, ``odometer_km``, ``engine_hours``, ``average_km_per_liter``, ``emissions_standard``, ``transmission``, ``horsepower``, ``axle_count``, ``tires_count``, ``registered_city``, ``registration_expiry``, ``insurance_policy``, ``insurance_expiry``, ``inspection_passed``, ``inspection_expiry``, ``last_maintenance_date``, ``next_maintenance_km``, ``maintenance_due``, ``active_dtc_codes``, ``eld_installed``, ``gps_tracker``, ``reefer_unit``, ``cargo_capacity_kg``, ``assigned_driver``, ``current_location``, ``last_updated``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Truck |
        """
        carrier = carrier or random.choice(self.CARRIER_NAMES)
        truck_type = truck_type or random.choice(self.TRUCK_TYPES)
        if truck_type not in self.TRUCK_TYPES:
            truck_type = "Semi-Trailer"
        make = random.choice(self.TRUCK_MAKES)
        model = random.choice(["FH16", "Actros", "TGX", "R 500", "FVR", "700 Series", "Cascadia", "T680", "Anthem"])
        year = random.randint(2008, 2025)
        odometer = random.randint(20000, 1500000)
        return {
            "truck_id": f"trk_{secrets.token_hex(4)}",
            "truck_code": f"TR-{random.randint(10000, 99999)}",
            "make": make,
            "model": model,
            "year": year,
            "year_model": f"{make} {model} {year}",
            "truck_type": truck_type,
            "vin": f"JT{random.randint(100000000000000, 999999999999999)}",
            "plate_number": f"{random.randint(1000, 9999)} {random.choice(['أ', 'ب', 'ج', 'د', 'ر', 'س'])}",
            "engine_number": f"ENG-{secrets.token_hex(4).upper()}",
            "color": random.choice(["White", "White", "Silver", "Blue", "Red", "Grey", "Black"]),
            "carrier_name": carrier,
            "carrier_id": f"car_{secrets.token_hex(3)}",
            "owner_type": random.choice(["Carrier Owned", "Leased", "Owner-Operator", "Rented"]),
            "gross_weight_kg": random.choice([7500, 12000, 18000, 25000, 40000, 65000, 80000]),
            "payload_kg": random.choice([3000, 6000, 10000, 15000, 25000, 40000]),
            "tank_capacity_liters": random.randint(0, 900) if truck_type in ("Tanker", "Box Truck", "Semi-Trailer") else random.randint(50, 200),
            "fuel_type": random.choice(self.FUEL_TYPES),
            "fuel_level_percent": random.randint(5, 100),
            "odometer_km": odometer,
            "engine_hours": random.randint(100, 25000),
            "average_km_per_liter": round(random.uniform(3.0, 14.0), 1),
            "emissions_standard": random.choice(["Euro 3", "Euro 4", "Euro 5", "Euro 6", "EPA 2010"]),
            "transmission": random.choice(["Manual 10-speed", "Manual 12-speed", "Automatic 12-speed", "Automated Manual"]),
            "horsepower": random.choice([210, 280, 320, 400, 500, 600, 750]),
            "axle_count": random.choice([2, 3, 3, 4, 5, 6]),
            "tires_count": random.choice([4, 6, 10, 12, 14, 18]),
            "registered_city": random.choice(self.CITIES),
            "registration_expiry": (date.today() + timedelta(days=random.randint(-20, 400))).isoformat(),
            "insurance_policy": f"INS-{random.randint(100000, 999999)}",
            "insurance_expiry": (date.today() + timedelta(days=random.randint(10, 400))).isoformat(),
            "inspection_passed": random.choice([True, True, True, False]),
            "inspection_expiry": (date.today() + timedelta(days=random.randint(-5, 360))).isoformat(),
            "last_maintenance_date": (date.today() - timedelta(days=random.randint(1, 120))).isoformat(),
            "next_maintenance_km": odometer + random.choice([5000, 10000, 15000, 25000]),
            "maintenance_due": random.choice([False, False, True]),
            "active_dtc_codes": random.sample(["P0420", "P0301", "C1234", "B0055", "U0100", "P2002"], k=random.randint(0, 2)),
            "eld_installed": random.choice([True, True, False]),
            "gps_tracker": random.choice([True, True, False]),
            "reefer_unit": truck_type == "Reefer" or random.choice([False, False, True]),
            "cargo_capacity_kg": random.choice([3000, 8000, 15000, 25000, 40000]),
            "assigned_driver": self._person() if random.choice([True, True, False]) else None,
            "current_location": random.choice(self.CITIES),
            "last_updated": self._iso(self._now() - timedelta(minutes=random.randint(1, 120))),
            "status": status or random.choice(["active", "active", "active", "in_service", "parked", "loading", "unloading", "maintenance", "out_of_service"]),
            "notes": random.choice(["", "Long-haul truck", "New tires", "Refrigerated unit", "Needs oil change", "Fleet flagship"]),
        }

    @keyword("Generate Truck Stop Fuel Transaction")
    def generate_fuel_transaction(self, stop=None, driver=None, fuel_type=None, liters=None, status=None):
        """Generates a fuel transaction with lane, pump, liters, price, fleet card, totals and status.

        Arguments:
        - ``stop`` (default ``None``): Optional stop value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``fuel_type`` (default ``None``): Optional fuel type override; a realistic value is chosen when omitted.
        - ``liters`` (default ``None``): Optional liters value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``transaction_id``, ``receipt_number``, ``stop_id``, ``stop_name``, ``city``, ``driver_id``, ``driver_name``, ``carrier_name``, ``truck_id``, ``truck_plate``, ``fuel_type``, ``lane_number``, ``pump_number``, ``nozzle``, ``transaction_datetime``, ``liters``, ``unit_price_per_liter``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``odometer_km``, ``odometer_entry_method``, ``payment_method``, ``fleet_card_number``, ``fleet_partner``, ``transaction_status``, ``pump_started_at``, ``pump_ended_at``, ``liters_per_minute``, ``tank_fill_confirmed``, ``fill_level_before_percent``, ``missing_liters_reported``, ``attendant_name``, ``receipt_printed``, ``receipt_emailed``, ``fraud_flag``, ``liters_per_100km``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Truck Stop Fuel Transaction |
        """
        stop = stop or self.generate_truck_stop()
        driver = driver or self.generate_driver_for_stop(stop)
        fuel_type = fuel_type or random.choice(stop.get("fuel_types", self.FUEL_TYPES))
        if fuel_type not in self.FUEL_TYPES:
            fuel_type = "Diesel"
        liters = round(float(liters) if liters is not None else random.uniform(30, 800), 2)
        unit_price = round({"Diesel": stop.get("diesel_price_per_liter", 1.0), "Gasoline 91": stop.get("gasoline_91_price", 1.8), "Gasoline 95": stop.get("gasoline_95_price", 2.0), "DEF": stop.get("def_price_per_liter", 3.0)}.get(fuel_type, 2.0), 2)
        subtotal = round(liters * unit_price, 2)
        vat = round(subtotal * 0.15, 2)
        total = round(subtotal + vat, 2)
        txn_time = self._now() - timedelta(hours=random.randint(0, 48), minutes=random.randint(0, 59))
        return {
            "transaction_id": f"tftx_{secrets.token_hex(5)}",
            "receipt_number": f"FUEL-{txn_time.strftime('%y%m%d')}-{random.randint(100000, 999999)}",
            "stop_id": stop.get("stop_id"),
            "stop_name": stop.get("name"),
            "city": stop.get("city"),
            "driver_id": driver.get("driver_id"),
            "driver_name": driver.get("name"),
            "carrier_name": driver.get("carrier_name"),
            "truck_id": driver.get("truck_id"),
            "truck_plate": driver.get("truck_plate"),
            "fuel_type": fuel_type,
            "lane_number": random.randint(1, int(stop.get("fuel_lanes", 8))),
            "pump_number": random.randint(1, 16),
            "nozzle": random.choice(["#1", "#2", "#3", "#4"]),
            "transaction_datetime": self._iso(txn_time),
            "liters": liters,
            "unit_price_per_liter": unit_price,
            "subtotal": subtotal,
            "discount": round(subtotal * random.choice([0.0, 0.0, 0.02, 0.05]), 2),
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "odometer_km": random.randint(50000, 1400000),
            "odometer_entry_method": random.choice(["Manual", "OBD", "App"]),
            "payment_method": random.choice(["Fleet Card", "Fuel Card", "Mada", "Credit Card", "Cash", "App Wallet"]),
            "fleet_card_number": f"FC-****-{random.randint(1000, 9999)}" if random.choice([True, True, False]) else None,
            "fleet_partner": random.choice([None, "SpeedCargo", "FleetFuel", "Saudi Fleet", "PetroApp"]),
            "transaction_status": random.choice(["completed", "completed", "completed", "completed", "pending", "declined", "refunded"]),
            "pump_started_at": self._iso(txn_time - timedelta(seconds=random.randint(10, 30))),
            "pump_ended_at": self._iso(txn_time),
            "liters_per_minute": round(liters / random.uniform(1, 4), 1),
            "tank_fill_confirmed": random.choice([True, True, False]),
            "fill_level_before_percent": random.randint(5, 95),
            "missing_liters_reported": random.choice([False, False, False, True]),
            "attendant_name": self._person(),
            "receipt_printed": random.choice([True, True, False]),
            "receipt_emailed": random.choice([False, False, True]),
            "fraud_flag": random.choice([False, False, False, True]),
            "liters_per_100km": round(random.uniform(18, 65), 1),
            "status": status or random.choice(["completed", "completed", "completed", "completed", "pending", "declined", "refunded"]),
            "notes": random.choice(["", "Filled to full", "Fleet card used", "Driver requested DEF too", "Receipt printed", "Discount applied"]),
        }

    def generate_driver_for_stop(self, stop):
        """Helper to generate a driver tied to a stop.

        Arguments:
        - ``stop`` (required): Stop value.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Driver For Stop | ${STOP} |
        """
        return self.generate_truck_driver(stop=stop)

    @keyword("Generate Truck Parking Reservation")
    def generate_truck_parking_reservation(self, stop=None, driver=None, days_from_now=None, status=None):
        """Generates a parking reservation with spot, vehicle, dates, services, price, payment and status.

        Arguments:
        - ``stop`` (default ``None``): Optional stop value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``reservation_id``, ``reservation_number``, ``stop_id``, ``stop_name``, ``city``, ``driver_id``, ``driver_name``, ``driver_phone``, ``carrier_name``, ``truck_id``, ``truck_plate``, ``truck_type``, ``spot_number``, ``spot_type``, ``spot_length_m``, ``has_power_hookup``, ``has_water_hookup``, ``check_in_date``, ``check_in_time``, ``check_out_date``, ``check_out_time``, ``nights``, ``nightly_rate``, ``parking_fee``, ``extras``, ``extras_total``, ``subtotal``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``reservation_channel``, ``checked_in``, ``checked_in_at``, ``gate_code``, ``overstay_allowed``, ``quiet_zone``, ``requested_spot_near``, ``loyalty_points_earned``, ``cancelled``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Truck Parking Reservation |
        """
        stop = stop or self.generate_truck_stop()
        driver = driver or self.generate_driver_for_stop(stop)
        start = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 0, 1, 2, 3, 5]))
        nights = random.choice([1, 1, 1, 2, 3, 4, 7])
        end = start + timedelta(days=nights)
        rate = float(stop.get("reservation_fee_per_night", 25) or 25)
        parking_fee = round(rate * nights, 2)
        extras = []
        for desc, cost in random.sample([("Shower", float(stop.get("shower_fee", 25) or 25)), ("Electric hookup", 35), ("Reefer plug", 50), ("Truck wash", 120), ("Laundry", 30), ("Driver breakfast", 45)], k=random.randint(0, 3)):
            extras.append({"description": desc, "price": float(cost)})
        extras_total = round(sum(e["price"] for e in extras), 2)
        subtotal = round(parking_fee + extras_total, 2)
        vat = round(subtotal * 0.15, 2)
        total = round(subtotal + vat, 2)
        return {
            "reservation_id": f"tprk_{secrets.token_hex(5)}",
            "reservation_number": f"PRK-{start.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "stop_id": stop.get("stop_id"),
            "stop_name": stop.get("name"),
            "city": stop.get("city"),
            "driver_id": driver.get("driver_id"),
            "driver_name": driver.get("name") or driver.get("driver_name"),
            "driver_phone": driver.get("phone"),
            "carrier_name": driver.get("carrier_name"),
            "truck_id": driver.get("truck_id"),
            "truck_plate": driver.get("truck_plate") or driver.get("truck_plate_number"),
            "truck_type": driver.get("truck_type"),
            "spot_number": f"P-{random.randint(1, 300):03d}",
            "spot_type": random.choice(["Standard Truck Spot", "Oversize Spot", "Reefer Spot", "RV Spot", "Pull-Through Spot", "Back-In Spot"]),
            "spot_length_m": random.choice([15, 18, 20, 25, 30, 40]),
            "has_power_hookup": random.choice([True, True, False]),
            "has_water_hookup": random.choice([False, False, True]),
            "check_in_date": start.isoformat(),
            "check_in_time": random.choice(["12:00", "14:00", "15:00", "16:00", "18:00", "20:00"]),
            "check_out_date": end.isoformat(),
            "check_out_time": random.choice(["08:00", "10:00", "11:00", "12:00"]),
            "nights": nights,
            "nightly_rate": rate,
            "parking_fee": parking_fee,
            "extras": extras,
            "extras_total": extras_total,
            "subtotal": subtotal,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Fleet Card", "Mada", "Credit Card", "Cash", "App Wallet"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pay_on_arrival", "pending"]),
            "reservation_channel": random.choice(["App", "Phone", "Walk-in", "Website", "Fleet Account"]),
            "checked_in": random.choice([True, False]) if start <= date.today() else False,
            "checked_in_at": self._iso(self._now() - timedelta(hours=random.randint(1, 12))) if start <= date.today() and random.choice([False, True]) else None,
            "gate_code": f"{random.randint(1000, 9999)}",
            "overstay_allowed": random.choice([True, True, False]),
            "quiet_zone": random.choice([False, False, True]),
            "requested_spot_near": random.choice(["Restaurant", "Shower", "Fuel Lane", "Exit", "Repair Shop", "None"]),
            "loyalty_points_earned": int(total / 10),
            "cancelled": random.choice([False, False, False, True]),
            "status": status or random.choice(["reserved", "reserved", "reserved", "confirmed", "confirmed", "checked_in", "checked_in", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Driver arriving late", "Reefer needs power", "Oversize load", "Fleet booking", "Requested quiet spot"]),
        }

    @keyword("Generate Truck Shower")
    def generate_truck_shower(self, stop=None, driver=None, package=None, status=None):
        """Generates a shower purchase/usage record with room, package, fee, cleanliness, credits and status.

        Arguments:
        - ``stop`` (default ``None``): Optional stop value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``package`` (default ``None``): Optional lesson package name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``shower_id``, ``shower_number``, ``stop_id``, ``stop_name``, ``city``, ``driver_id``, ``driver_name``, ``carrier_name``, ``package``, ``service_type``, ``room_number``, ``private_bathroom``, ``towel_included``, ``toiletries_included``, ``laundry_included``, ``shower_credits_used``, ``credits_remaining``, ``price``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``entered_at``, ``exited_at``, ``duration_minutes``, ``cleanliness_rating``, ``water_pressure_rating``, ``rooms_available``, ``wait_minutes``, ``room_cleaned``, ``cleaned_by``, ``towel_kit_purchased``, ``lost_item_reported``, ``lost_item_description``, ``feedback``, ``status``.

        Example:
        | ${result}= | Generate Truck Shower |
        """
        stop = stop or self.generate_truck_stop()
        driver = driver or self.generate_driver_for_stop(stop)
        package = package or random.choice(self.SHOWER_PACKAGES)
        if package not in self.SHOWER_PACKAGES:
            package = "Standard Shower"
        prices = {"Standard Shower": float(stop.get("shower_fee", 25) or 25), "Premium Shower": 45, "Private Bathroom": 65, "Shower + Towel Kit": 35, "Shower + Laundry": 55}
        price = round(prices.get(package, 25) * random.uniform(0.9, 1.1), 2)
        vat = round(price * 0.15, 2)
        total = round(price + vat, 2)
        entered = self._now() - timedelta(minutes=random.randint(5, 240))
        return {
            "shower_id": f"tshw_{secrets.token_hex(5)}",
            "shower_number": f"SHR-{random.randint(100000, 999999)}",
            "stop_id": stop.get("stop_id"),
            "stop_name": stop.get("name"),
            "city": stop.get("city"),
            "driver_id": driver.get("driver_id"),
            "driver_name": driver.get("name") or driver.get("driver_name"),
            "carrier_name": driver.get("carrier_name"),
            "package": package,
            "service_type": package,
            "room_number": random.randint(1, int(stop.get("shower_rooms", 8))),
            "private_bathroom": "Private" in package,
            "towel_included": random.choice([True, True, False]) or "Towel" in package,
            "toiletries_included": random.choice([True, True, False]),
            "laundry_included": "Laundry" in package,
            "shower_credits_used": random.randint(0, 2) if random.choice([False, True]) else 0,
            "credits_remaining": random.randint(0, 8),
            "price": price,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Fleet Card", "Mada", "Credit Card", "Cash", "Shower Credit", "Loyalty Points"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending"]),
            "entered_at": self._iso(entered),
            "exited_at": self._iso(entered + timedelta(minutes=random.randint(8, 45))),
            "duration_minutes": random.randint(8, 45),
            "cleanliness_rating": random.choice([3, 4, 4, 5, 5]),
            "water_pressure_rating": random.choice([3, 3, 4, 4, 5]),
            "rooms_available": random.randint(0, int(stop.get("shower_rooms", 8))),
            "wait_minutes": random.choice([0, 0, 0, 5, 10, 20, 30]),
            "room_cleaned": random.choice([True, True, True, False]),
            "cleaned_by": self._person(),
            "towel_kit_purchased": random.choice([True, False]),
            "lost_item_reported": random.choice([False, False, False, True]),
            "lost_item_description": random.choice([None, None, None, "Phone charger", "Cap", "Towel", "Wallet"]),
            "feedback": random.choice(["", "Clean shower", "Hot water", "Needs better towels", "Great service", "Short wait"]),
            "status": status or random.choice(["available", "in_use", "completed", "completed", "completed", "cleaning", "maintenance", "cancelled"]),
        }

    @keyword("Generate Truck Repair Order")
    def generate_truck_repair_order(self, stop=None, driver=None, truck=None, status=None):
        """Generates a truck repair order with symptoms, diagnosis, parts, labor, costs, approval and status.

        Arguments:
        - ``stop`` (default ``None``): Optional stop value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``truck`` (default ``None``): Optional truck value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``repair_id``, ``work_order_number``, ``stop_id``, ``stop_name``, ``city``, ``driver_id``, ``driver_name``, ``carrier_name``, ``truck_id``, ``truck_plate``, ``truck_make``, ``truck_model``, ``truck_year``, ``odometer_km``, ``reported_issue``, ``diagnosis``, ``service_items``, ``parts``, ``parts_total``, ``labor_hours``, ``labor_rate``, ``labor_total``, ``shop_supplies``, ``diagnostic_fee``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``customer_approval_required``, ``customer_approved``, ``approved_at``, ``payment_method``, ``payment_status``, ``bay_number``, ``technician_name``, ``technician_certification``, ``warranty_days``, ``warranty_parts``, ``warranty_labor``, ``estimated_hours``, ``actual_hours``, ``downtime_hours``, ``roadside_service``, ``created_at``, ``completed_at``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Truck Repair Order |
        """
        stop = stop or self.generate_truck_stop()
        driver = driver or self.generate_driver_for_stop(stop)
        truck = truck or self.generate_truck(carrier=driver.get("carrier_name"))
        items = random.sample(self.SERVICE_ITEMS, k=random.randint(1, 3))
        parts = []
        for item in items:
            qty = random.randint(1, 2)
            unit = round(random.uniform(80, 4500), 2)
            parts.append({"part": item, "quantity": qty, "unit_price": unit, "line_total": round(qty * unit, 2)})
        parts_total = round(sum(p["line_total"] for p in parts), 2)
        labor_hours = round(random.uniform(0.5, 8.0), 1)
        labor_rate = round(random.uniform(120, 350), 2)
        labor_total = round(labor_hours * labor_rate, 2)
        shop_supplies = round(random.uniform(0, 250), 2)
        subtotal = round(parts_total + labor_total + shop_supplies, 2)
        vat = round(subtotal * 0.15, 2)
        total = round(subtotal + vat, 2)
        created = self._now() - timedelta(hours=random.randint(2, 72))
        return {
            "repair_id": f"trpo_{secrets.token_hex(5)}",
            "work_order_number": f"RO-{created.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "stop_id": stop.get("stop_id"),
            "stop_name": stop.get("name"),
            "city": stop.get("city"),
            "driver_id": driver.get("driver_id"),
            "driver_name": driver.get("name") or driver.get("driver_name"),
            "carrier_name": driver.get("carrier_name"),
            "truck_id": truck.get("truck_id") or driver.get("truck_id"),
            "truck_plate": truck.get("plate_number") or driver.get("truck_plate"),
            "truck_make": truck.get("make") or truck.get("truck_make"),
            "truck_model": truck.get("model") or truck.get("truck_model"),
            "truck_year": truck.get("year"),
            "odometer_km": random.randint(50000, 1400000),
            "reported_issue": random.choice(["Engine warning light", "Brakes squeaking", "Tire flat", "Battery dead", "Air conditioner not cooling", "Oil leak", "Overheating", "No start", "Transmission slipping", "Lights not working"]),
            "diagnosis": random.choice(["Worn brake pads", "Faulty sensor", "Battery needs replacement", "Clogged air filter", "Low coolant", "Alternator failing", "Starter motor issue", "Leaking seal", "Worn tire"]),
            "service_items": items,
            "parts": parts,
            "parts_total": parts_total,
            "labor_hours": labor_hours,
            "labor_rate": labor_rate,
            "labor_total": labor_total,
            "shop_supplies": shop_supplies,
            "diagnostic_fee": round(random.uniform(0, 200), 2),
            "subtotal": subtotal,
            "discount": round(subtotal * random.choice([0.0, 0.0, 0.05]), 2),
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "customer_approval_required": total > 1000,
            "customer_approved": random.choice([True, True, False]) if total > 1000 else True,
            "approved_at": self._iso(created + timedelta(minutes=random.randint(5, 80))) if random.choice([False, True]) else None,
            "payment_method": random.choice(["Fleet Account", "Mada", "Credit Card", "Cash", "Warranty", "Insurance"]),
            "payment_status": random.choice(["paid", "paid", "pending", "fleet_billing", "warranty_claim"]),
            "bay_number": random.randint(1, max(1, int(stop.get("repair_bays", 4) or 4))),
            "technician_name": self._person(),
            "technician_certification": random.choice(["ASE Master", "Diesel Mechanic", "Electrical Specialist", "Brake Specialist", "Tire Technician", "Apprentice"]),
            "warranty_days": random.choice([30, 60, 90]),
            "warranty_parts": True,
            "warranty_labor": random.choice([True, False]),
            "estimated_hours": labor_hours,
            "actual_hours": round(labor_hours * random.uniform(0.9, 1.4), 1),
            "downtime_hours": round(labor_hours * random.uniform(1.0, 1.8), 1),
            "roadside_service": random.choice([False, False, True]),
            "created_at": self._iso(created),
            "completed_at": self._iso(created + timedelta(hours=random.randint(2, 12))) if random.choice([False, True]) else None,
            "status": status or random.choice(["created", "diagnosing", "waiting_approval", "in_repair", "in_repair", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Driver waiting", "Parts ordered", "Customer approved", "Roadside call", "Repair completed"]),
        }

    @keyword("Generate Truck Inspection")
    def generate_truck_inspection(self, truck=None, driver=None, inspection_type=None, status=None):
        """Generates a truck/DOT inspection with checklist items, defects, score, result and status.

        Arguments:
        - ``truck`` (default ``None``): Optional truck value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``inspection_type`` (default ``None``): Optional inspection type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``report_number``, ``truck_id``, ``truck_plate``, ``truck_make``, ``carrier_name``, ``driver_id``, ``driver_name``, ``inspection_type``, ``inspection_datetime``, ``location``, ``city``, ``inspector_name``, ``inspector_agency``, ``odometer_km``, ``checklist``, ``checklist_completed``, ``defects``, ``defects_count``, ``critical_defects``, ``out_of_service``, ``condition_score``, ``result``, ``next_inspection_date``, ``defect_correction_due``, ``correction_completed``, ``photos_taken``, ``driver_signature``, ``inspector_signature``, ``eld_download_attached``, ``cargo_inspected``, ``hazmat_placards_ok``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Truck Inspection |
        """
        truck = truck or self.generate_truck()
        driver = driver or self.generate_truck_driver()
        inspection_type = inspection_type or random.choice(self.INSPECTION_TYPES)
        if inspection_type not in self.INSPECTION_TYPES:
            inspection_type = "Pre-trip Inspection"
        defects = random.sample(["Brake light out", "Low tire tread", "Cracked windshield", "Oil leak", "Loose mudflap", "Faulty turn signal", "Worn wiper", "Air leak", "Missing reflector", "Worn brake pad", "Expired fire extinguisher", "Loose battery cable"], k=random.randint(0, 3))
        checklist = random.sample(["Brakes", "Tires", "Lights", "Mirrors", "Horn", "Wipers", "Windshield", "Exhaust", "Coupling devices", "Emergency equipment", "Fuel system", "Steering", "Suspension", "Frame", "Cargo securement"], k=random.randint(6, 12))
        passed = len(defects) == 0
        return {
            "inspection_id": f"tinsp_{secrets.token_hex(5)}",
            "report_number": f"INSP-{date.today().strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "truck_id": truck.get("truck_id"),
            "truck_plate": truck.get("plate_number") or truck.get("truck_plate"),
            "truck_make": truck.get("make") or truck.get("truck_make"),
            "carrier_name": truck.get("carrier_name") or truck.get("carrier"),
            "driver_id": driver.get("driver_id"),
            "driver_name": driver.get("name"),
            "inspection_type": inspection_type,
            "inspection_datetime": self._iso(self._now() - timedelta(hours=random.randint(0, 72))),
            "location": random.choice(["Truck Stop Inspection Bay", "Highway Checkpoint", "Weigh Station", "Carrier Yard", "Customer Facility", "Roadside"]),
            "city": random.choice(self.CITIES),
            "inspector_name": self._person(),
            "inspector_agency": random.choice(["DOT", "MOT", "Company Safety", "Third-party Inspection", "Insurance Inspector"]),
            "odometer_km": random.randint(50000, 1400000),
            "checklist": checklist,
            "checklist_completed": len(checklist) >= 6,
            "defects": defects,
            "defects_count": len(defects),
            "critical_defects": random.choice([True, False]) if defects else False,
            "out_of_service": (not passed) and random.choice([False, True]),
            "condition_score": round(random.uniform(60, 100) if defects else random.uniform(92, 100), 1),
            "result": "pass" if passed and random.choice([True, True, False]) else ("fail" if defects else "pass_with_warning"),
            "next_inspection_date": (date.today() + timedelta(days=random.choice([30, 90, 180, 365]))).isoformat(),
            "defect_correction_due": (date.today() + timedelta(days=random.choice([1, 3, 7, 15]))).isoformat() if defects else None,
            "correction_completed": random.choice([False, True]) if defects else None,
            "photos_taken": random.randint(0, 8),
            "driver_signature": random.choice([True, True, False]),
            "inspector_signature": True,
            "eld_download_attached": random.choice([True, False]),
            "cargo_inspected": random.choice([True, False]),
            "hazmat_placards_ok": random.choice([True, True, False]),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "failed", "appealed"]),
            "notes": random.choice(["", "No defects found", "Minor defects noted", "Driver to fix before trip", "Clean inspection", "Follow-up required"]),
        }

    @keyword("Generate Fleet Fuel Invoice")
    def generate_fleet_fuel_invoice(self, carrier=None, transactions_count=None, status=None):
        """Generates a fleet fuel invoice with fuel lines, discounts, VAT, totals, payment and status.

        Arguments:
        - ``carrier`` (default ``None``): Optional carrier value; the default or a generated value is used when omitted.
        - ``transactions_count`` (default ``None``): Optional number of transactions items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``carrier_name``, ``carrier_id``, ``billing_period_start``, ``billing_period_end``, ``lines``, ``transactions_count``, ``total_liters``, ``subtotal``, ``discount_percent``, ``discount``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``issue_date``, ``due_date``, ``payment_method``, ``payment_status``, ``fleet_card_ending``, ``tax_invoice``, ``vat_number``, ``account_manager``, ``loyalty_points``, ``fuel_card_transactions``, ``cash_transactions``, ``late_fee``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fleet Fuel Invoice |
        """
        carrier = carrier or random.choice(self.CARRIER_NAMES)
        lines = []
        count = int(transactions_count) if transactions_count is not None else random.randint(1, 12)
        for _ in range(count):
            txn = self.generate_fuel_transaction()
            lines.append({"description": f"{txn.get('fuel_type')} {txn.get('liters')}L - {txn.get('receipt_number')}", "date": str(txn.get("transaction_datetime", ""))[:10], "quantity": 1, "unit_price": float(txn.get("subtotal", 0)), "line_total": float(txn.get("subtotal", 0))})
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        discount_pct = random.choice([0.0, 0.0, 2.0, 3.0, 5.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = round(total if random.choice([True, True, False]) else 0.0, 2)
        today = date.today()
        return {
            "invoice_id": f"tfinv_{secrets.token_hex(5)}",
            "invoice_number": f"TFI-{today.year}-{random.randint(100000, 999999)}",
            "carrier_name": carrier if isinstance(carrier, str) else carrier.get("name") or "SpeedCargo",
            "carrier_id": f"car_{secrets.token_hex(3)}",
            "billing_period_start": (today - timedelta(days=random.randint(7, 30))).isoformat(),
            "billing_period_end": today.isoformat(),
            "lines": lines,
            "transactions_count": len(lines),
            "total_liters": round(random.uniform(500, 15000), 1),
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(max(0.0, total - paid), 2),
            "currency": "SAR",
            "issue_date": today.isoformat(),
            "due_date": (today + timedelta(days=random.choice([7, 15, 30]))).isoformat(),
            "payment_method": random.choice(["Bank Transfer", "Fleet Account", "Mada", "Credit Card", "Cheque"]),
            "payment_status": "paid" if paid >= total else random.choice(["unpaid", "pending", "partial", "overdue"]),
            "fleet_card_ending": f"{random.randint(1000, 9999)}",
            "tax_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "account_manager": self._person(),
            "loyalty_points": int(total / 100),
            "fuel_card_transactions": len(lines),
            "cash_transactions": 0,
            "late_fee": round(random.uniform(0, 150), 2) if random.choice([False, False, True]) else 0.0,
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "paid", "overdue", "disputed", "void"]),
            "notes": random.choice(["", "Fleet discount applied", "Payment due within 15 days", "Thank you for your business", "Tax invoice included", "Fuel card transactions attached"]),
        }
