import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class FleetDataGenerator:
    """
    Robot Framework library for fleet-management test data: vehicles, drivers,
    trip logs, maintenance work orders and fuel transactions.

    Examples:
    | ${vehicle}= | Generate Fleet Vehicle |
    | ${trip}= | Generate Trip Log | vehicle=${vehicle} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    VEHICLE_TYPES = ["Sedan", "SUV", "Van", "Truck", "Bus", "Motorcycle"]
    FUEL_TYPES = ["Petrol", "Diesel", "Electric", "Hybrid"]
    STATUSES = ["active", "active", "active", "maintenance", "inactive"]
    MAINTENANCE_TYPES = ["Oil Change", "Tire Rotation", "Brake Service", "Annual Inspection", "Battery Replacement", "AC Service"]
    MAKES = ["Toyota", "Hyundai", "Nissan", "Ford", "Chevrolet", "Mercedes", "BMW", "Isuzu"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina", "Abha", "Tabuk"]
    DRIVER_NAMES = ["Ahmed", "Khalid", "Omar", "Faisal", "Saud", "Nasser", "Yasser", "Saleh"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    def _plate(self):
        return f"{random.randint(1000, 9999)} {random.choice(['ABC', 'XYZ', 'KSA', 'RHD', 'JED'])}"

    @keyword("Get Fleet Vehicle Types")
    def get_fleet_vehicle_types(self):
        """Returns supported fleet vehicle types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Fleet Vehicle Types |
        """
        return list(self.VEHICLE_TYPES)

    @keyword("Generate Fleet Vehicle")
    def generate_fleet_vehicle(self, plate_number=None, vehicle_type=None, status=None):
        """Generates a fleet vehicle record.

        Arguments:
        - ``plate_number`` (default ``None``): Optional plate number value; the default or a generated value is used when omitted.
        - ``vehicle_type`` (default ``None``): Optional vehicle type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``vehicle_id``, ``plate_number``, ``make``, ``model``, ``year``, ``vehicle_type``, ``fuel_type``, ``status``, ``odometer_km``, ``assigned_driver_id``, ``branch_city``, ``insurance_expiry``.

        Example:
        | ${result}= | Generate Fleet Vehicle |
        """
        vehicle_type = vehicle_type or random.choice(self.VEHICLE_TYPES)
        if vehicle_type not in self.VEHICLE_TYPES:
            raise ValueError(f"Unsupported vehicle_type '{vehicle_type}'")
        make = random.choice(self.MAKES)
        return {
            "vehicle_id": f"veh_{secrets.token_hex(5)}",
            "plate_number": plate_number or self._plate(),
            "make": make,
            "model": f"{make} {random.choice(['Corolla', 'Camry', 'Hilux', 'Accent', 'Patrol', 'Transit', 'Actros'])}",
            "year": random.randint(2015, 2026),
            "vehicle_type": vehicle_type,
            "fuel_type": random.choice(self.FUEL_TYPES),
            "status": status or random.choice(self.STATUSES),
            "odometer_km": random.randint(1000, 350000),
            "assigned_driver_id": f"drv_{secrets.token_hex(4)}" if random.random() < 0.8 else None,
            "branch_city": random.choice(self.CITIES),
            "insurance_expiry": (date.today() + timedelta(days=random.randint(-10, 365))).isoformat(),
        }

    @keyword("Generate Driver")
    def generate_driver(self, name=None):
        """Generates a fleet driver profile.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.

        Returns:
        Dictionary with keys: ``driver_id``, ``name``, ``phone``, ``license_number``, ``license_expiry``, ``license_type``, ``status``, ``rating``, ``total_trips``.

        Example:
        | ${result}= | Generate Driver |
        """
        return {
            "driver_id": f"drv_{secrets.token_hex(4)}",
            "name": name or f"{random.choice(self.DRIVER_NAMES)} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi', 'Al-Dosari'])}",
            "phone": f"+9665{''.join(random.choices('0123456789', k=8))}",
            "license_number": f"DL-{random.randint(10000000, 99999999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(-20, 700))).isoformat(),
            "license_type": random.choice(["Light", "Heavy", "Bus", "Motorcycle"]),
            "status": random.choice(["active", "active", "active", "on_leave", "suspended"]),
            "rating": round(random.uniform(3.0, 5.0), 1),
            "total_trips": random.randint(0, 900),
        }

    @keyword("Generate Trip Log")
    def generate_trip_log(self, vehicle=None, driver=None, distance_km=None):
        """Generates a trip log with duration and fuel consumption.

        Arguments:
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``distance_km`` (default ``None``): Optional distance km value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``trip_id``, ``vehicle_id``, ``driver_id``, ``started_at``, ``ended_at``, ``duration_minutes``, ``distance_km``, ``start_location``, ``end_location``, ``fuel_consumed_liters``, ``energy_consumed_kwh``, ``purpose``, ``status``.

        Example:
        | ${result}= | Generate Trip Log |
        """
        vehicle = vehicle or self.generate_fleet_vehicle()
        driver = driver or self.generate_driver()
        distance = round(float(distance_km), 1) if distance_km is not None else round(random.uniform(5, 450), 1)
        average_kmh = random.uniform(25, 90)
        duration_minutes = max(5, int(distance / average_kmh * 60))
        started = self._now() - timedelta(minutes=random.randint(duration_minutes, duration_minutes + 240))
        ended = started + timedelta(minutes=duration_minutes)
        fuel_type = vehicle.get("fuel_type", "Petrol")
        if fuel_type == "Electric":
            liters = 0.0
            energy_kwh = round(distance * random.uniform(0.14, 0.22), 2)
        else:
            energy_kwh = 0.0
            liters = round(distance / random.uniform(8, 16), 2)
        return {
            "trip_id": f"trp_{secrets.token_hex(5)}",
            "vehicle_id": vehicle.get("vehicle_id"),
            "driver_id": driver.get("driver_id"),
            "started_at": self._iso(started),
            "ended_at": self._iso(ended),
            "duration_minutes": duration_minutes,
            "distance_km": distance,
            "start_location": random.choice(self.CITIES),
            "end_location": random.choice(self.CITIES),
            "fuel_consumed_liters": liters,
            "energy_consumed_kwh": energy_kwh,
            "purpose": random.choice(["Delivery", "Pickup", "Staff Transport", "Maintenance", "Client Visit"]),
            "status": random.choice(["completed", "completed", "in_progress", "cancelled"]),
        }

    @keyword("Generate Maintenance Work Order")
    def generate_maintenance_work_order(self, vehicle=None, maintenance_type=None):
        """Generates a fleet maintenance work order.

        Arguments:
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``maintenance_type`` (default ``None``): Optional maintenance type override.

        Returns:
        Dictionary with keys: ``work_order_id``, ``vehicle_id``, ``maintenance_type``, ``scheduled_date``, ``completed_date``, ``status``, ``odometer_km``, ``vendor``, ``cost``, ``currency``.

        Example:
        | ${result}= | Generate Maintenance Work Order |
        """
        vehicle = vehicle or self.generate_fleet_vehicle()
        maintenance_type = maintenance_type or random.choice(self.MAINTENANCE_TYPES)
        scheduled = date.today() + timedelta(days=random.randint(-5, 20))
        status = random.choice(["scheduled", "in_progress", "completed", "completed", "overdue"])
        completed = (scheduled + timedelta(days=random.randint(0, 3))).isoformat() if status == "completed" else None
        return {
            "work_order_id": f"mwo_{secrets.token_hex(5)}",
            "vehicle_id": vehicle.get("vehicle_id"),
            "maintenance_type": maintenance_type,
            "scheduled_date": scheduled.isoformat(),
            "completed_date": completed,
            "status": status,
            "odometer_km": int(vehicle.get("odometer_km", 50000)) + random.randint(0, 5000),
            "vendor": random.choice(["Al Noor Auto Service", "Gulf Motors Workshop", "QuickFix Center"]),
            "cost": round(random.uniform(100, 4500), 2),
            "currency": "SAR",
        }

    @keyword("Generate Fuel Transaction")
    def generate_fuel_transaction(self, vehicle=None, driver=None, liters=None):
        """Generates a fuel/charging transaction with reconciled total.

        Arguments:
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``liters`` (default ``None``): Optional liters value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``transaction_id``, ``vehicle_id``, ``driver_id``, ``fuel_type``, ``liters``, ``price_per_liter``, ``total``, ``currency``, ``odometer_km``, ``station``, ``city``, ``timestamp``.

        Example:
        | ${result}= | Generate Fuel Transaction |
        """
        vehicle = vehicle or self.generate_fleet_vehicle()
        driver = driver or self.generate_driver()
        fuel_type = vehicle.get("fuel_type", "Petrol")
        liters = round(float(liters), 2) if liters is not None else round(random.uniform(10, 180), 2)
        price_per_liter = round(random.uniform(2.18, 2.95) if fuel_type != "Electric" else random.uniform(0.4, 0.9), 2)
        return {
            "transaction_id": f"ftx_{secrets.token_hex(5)}",
            "vehicle_id": vehicle.get("vehicle_id"),
            "driver_id": driver.get("driver_id"),
            "fuel_type": "Electric" if fuel_type == "Electric" else fuel_type,
            "liters": liters,
            "price_per_liter": price_per_liter,
            "total": round(liters * price_per_liter, 2),
            "currency": "SAR",
            "odometer_km": int(vehicle.get("odometer_km", 50000)) + random.randint(0, 300),
            "station": random.choice(["SASCO", "Petromin", "ADNOC", "Naft Services"]),
            "city": random.choice(self.CITIES),
            "timestamp": self._iso(self._now()),
        }
