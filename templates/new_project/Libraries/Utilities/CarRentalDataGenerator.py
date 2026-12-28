import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CarRentalDataGenerator:
    """
    Robot Framework library for car-rental test data: locations, rental vehicles,
    reservations, rental agreements, inspections, damage reports and invoices.

    Examples:
    | ${location}= | Generate Car Rental Location | city=Riyadh |
    | ${vehicle}= | Generate Rental Vehicle | category=SUV |
    | ${reservation}= | Generate Car Rental Reservation | vehicle=${vehicle} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CAR_CATEGORIES = ["Economy", "Compact", "Midsize", "Full-size", "SUV", "Luxury", "Premium", "Van", "Pickup", "Electric", "Hybrid", "Sports Car", "Convertible", "Minibus"]
    MAKES = ["Toyota", "Hyundai", "Nissan", "Kia", "Honda", "Chevrolet", "Ford", "BMW", "Mercedes-Benz", "Audi", "Lexus", "GMC", "Mazda"]
    MODELS = ["Corolla", "Camry", "Yaris", "Elantra", "Sunny", "Sportage", "Accord", "Malibu", "Explorer", "X5", "E-Class", "A4", "Land Cruiser", "Tahoe"]
    TRANSMISSIONS = ["Automatic", "Automatic", "Automatic", "Manual"]
    FUEL_TYPES = ["Petrol", "Petrol", "Diesel", "Hybrid", "Electric"]
    INSURANCE_TYPES = ["Basic CDW", "Full Coverage", "Super CDW", "Third Party Only", "Premium Zero Deductible", "Roadside Plus"]
    LOCATION_TYPES = ["Airport Terminal", "City Center", "Hotel", "Mall", "Train Station", "Industrial Area", "Residential Branch", "Port"]
    RESERVATION_STATUSES = ["pending", "confirmed", "confirmed", "checked_out", "returned", "completed", "completed", "cancelled", "no_show", "expired"]
    PAYMENT_METHODS = ["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash", "Corporate Account"]
    INSPECTION_TYPES = ["Pickup Inspection", "Return Inspection", "Pre-Rental Check", "Post-Rental Check", "Damage Assessment"]
    DAMAGE_TYPES = ["Scratch", "Dent", "Cracked windshield", "Flat tire", "Broken mirror", "Interior damage", "Wheel damage", "Missing accessory", "Burn mark", "Flood damage"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Airport District"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    BRANDS = ["Al Noor Car Rental", "Riyadh Drive", "Gulf Wheels", "Budget Cars KSA", "Premium Rentals", "City Car Hire", "Airport Rent-A-Car", "Desert Drive"]
    COLORS = ["White", "Silver", "Grey", "Black", "Blue", "Red", "Beige"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(CarRentalDataGenerator.FIRST_NAMES)} {random.choice(CarRentalDataGenerator.LAST_NAMES)}"

    @keyword("Get Rental Car Categories")
    def get_rental_car_categories(self):
        """Returns supported rental car categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Rental Car Categories |
        """
        return list(self.CAR_CATEGORIES)

    @keyword("Get Car Rental Insurance Types")
    def get_car_rental_insurance_types(self):
        """Returns supported car-rental insurance coverage types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Car Rental Insurance Types |
        """
        return list(self.INSURANCE_TYPES)

    @keyword("Generate Car Rental Location")
    def generate_car_rental_location(self, name=None, city=None, location_type=None, status=None):
        """Generates a car-rental branch with location, hours, fleet, counters and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``location_type`` (default ``None``): Optional bin location type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``location_id``, ``location_code``, ``name``, ``branch_name``, ``city``, ``district``, ``address``, ``location_type``, ``phone``, ``email``, ``opening_hours``, ``airport_terminal``, ``counter_number``, ``parking_spaces``, ``fleet_size``, ``available_vehicles``, ``staff_count``, ``supports_one_way``, ``one_way_fee``, ``airport_surcharge``, ``valet_return``, ``car_wash_on_site``, ``ev_chargers``, ``accessible_counter``, ``currency``, ``latitude``, ``longitude``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Car Rental Location |
        """
        city = city or random.choice(self.CITIES)
        location_type = location_type or random.choice(self.LOCATION_TYPES)
        if location_type not in self.LOCATION_TYPES:
            location_type = "City Center"
        code = f"{city[:3].upper()}-{location_type[:2].upper()}-{random.randint(10, 99)}"
        return {
            "location_id": f"crloc_{secrets.token_hex(4)}",
            "location_code": code,
            "name": name or f"{random.choice(self.BRANDS)} {location_type} {city}",
            "branch_name": f"{location_type} Branch",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Airport Road', 'Tahlia Street'])}, {city}",
            "location_type": location_type,
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{code.lower()}@carrental.example.sa",
            "opening_hours": random.choice(["24/7", "07:00-23:00", "08:00-22:00", "06:00-00:00"]),
            "airport_terminal": random.choice(["Terminal 1", "Terminal 2", "Terminal 3", "Terminal 5", None]) if location_type == "Airport Terminal" else None,
            "counter_number": random.randint(1, 40) if location_type in ("Airport Terminal", "Mall") else None,
            "parking_spaces": random.randint(10, 300),
            "fleet_size": random.randint(15, 450),
            "available_vehicles": random.randint(0, 120),
            "staff_count": random.randint(3, 40),
            "supports_one_way": random.choice([True, True, False]),
            "one_way_fee": round(random.uniform(100, 700), 2),
            "airport_surcharge": round(random.uniform(0, 120), 2) if location_type == "Airport Terminal" else 0.0,
            "valet_return": random.choice([True, False]),
            "car_wash_on_site": random.choice([True, False]),
            "ev_chargers": random.randint(0, 10),
            "accessible_counter": random.choice([True, True, False]),
            "currency": "SAR",
            "latitude": round(random.uniform(18.0, 31.0), 5),
            "longitude": round(random.uniform(35.0, 50.0), 5),
            "rating": round(random.uniform(3.5, 5.0), 1),
            "reviews_count": random.randint(5, 2000),
            "status": status or random.choice(["active", "active", "active", "active", "busy", "temporarily_closed", "inactive"]),
            "notes": random.choice(["", "Airport desk open 24h", "Free shuttle to terminal", "New branch", "High weekend demand"]),
        }

    @keyword("Generate Rental Vehicle")
    def generate_rental_vehicle(self, location=None, category=None, make=None, model=None, status=None):
        """Generates a rental vehicle with plate, specs, mileage, pricing, insurance and status.

        Arguments:
        - ``location`` (default ``None``): Optional location value; the default or a generated value is used when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``make`` (default ``None``): Optional vehicle make override.
        - ``model`` (default ``None``): Optional model override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``vehicle_id``, ``vehicle_code``, ``category``, ``make``, ``model``, ``year``, ``trim``, ``color``, ``plate_number``, ``vin``, ``engine_size``, ``transmission``, ``fuel_type``, ``seats``, ``doors``, ``luggage_capacity``, ``air_conditioning``, ``bluetooth``, ``gps``, ``camera``, ``sunroof``, ``child_seat_available``, ``mileage_km``, ``fuel_level``, ``daily_rate``, ``weekly_rate``, ``monthly_rate``, ``extra_km_rate``, ``included_km_per_day``, ``deposit_amount``, ``currency``, ``location_id``, ``location_name``, ``city``, ``insurance_types``, ``registration_expiry``, ``insurance_expiry``, ``last_service_date``, ``next_service_km``, ``fuel_efficiency_l_per_100km``, ``weekly_rentals``, ``rating``, ``accessories``, ``location_locked``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rental Vehicle |
        """
        location = location or self.generate_car_rental_location()
        category = category or random.choice(self.CAR_CATEGORIES)
        if category not in self.CAR_CATEGORIES:
            category = "Economy"
        make = make or random.choice(self.MAKES)
        model = model or random.choice(self.MODELS)
        year = random.randint(2020, 2026)
        daily = round(random.uniform(90, 900), 2)
        return {
            "vehicle_id": f"crv_{secrets.token_hex(4)}",
            "vehicle_code": f"VEH-{random.randint(10000, 99999)}",
            "category": category,
            "make": make,
            "model": model,
            "year": year,
            "trim": random.choice(["Standard", "Comfort", "Sport", "Luxury", "Limited", "SE", "LE", "Platinum"]),
            "color": random.choice(self.COLORS),
            "plate_number": f"{random.randint(1000, 9999)} {random.choice(['أ', 'ب', 'ج', 'د', 'ر', 'س'])}",
            "vin": f"{secrets.token_hex(8).upper()}{random.randint(100000, 999999)}",
            "engine_size": random.choice(["1.0L", "1.4L", "1.5L", "1.6L", "2.0L", "2.5L", "3.0L", "3.5L"]),
            "transmission": random.choice(self.TRANSMISSIONS),
            "fuel_type": random.choice(self.FUEL_TYPES),
            "seats": random.choice([4, 5, 5, 7, 8, 12, 15]) if category in ("Van", "Minibus") else random.choice([4, 5, 5]),
            "doors": random.choice([2, 4, 4, 4, 5]),
            "luggage_capacity": random.randint(1, 6),
            "air_conditioning": True,
            "bluetooth": random.choice([True, True, True, False]),
            "gps": random.choice([True, False]),
            "camera": random.choice([True, True, False]),
            "sunroof": random.choice([False, False, False, True]),
            "child_seat_available": random.choice([True, False]),
            "mileage_km": random.randint(1000, 180000),
            "fuel_level": random.randint(20, 100),
            "daily_rate": daily,
            "weekly_rate": round(daily * 6, 2),
            "monthly_rate": round(daily * 22, 2),
            "extra_km_rate": round(random.uniform(0.5, 2.5), 2),
            "included_km_per_day": random.choice([150, 200, 250, 300, 999]),
            "deposit_amount": round(random.uniform(500, 3000), 2),
            "currency": "SAR",
            "location_id": location.get("location_id"),
            "location_name": location.get("name"),
            "city": location.get("city"),
            "insurance_types": random.sample(self.INSURANCE_TYPES, k=random.randint(2, 4)),
            "registration_expiry": (date.today() + timedelta(days=random.randint(-10, 400))).isoformat(),
            "insurance_expiry": (date.today() + timedelta(days=random.randint(-10, 400))).isoformat(),
            "last_service_date": (date.today() - timedelta(days=random.randint(1, 120))).isoformat(),
            "next_service_km": random.randint(5000, 200000),
            "fuel_efficiency_l_per_100km": round(random.uniform(4.5, 14.5), 1),
            "weekly_rentals": random.randint(0, 12),
            "rating": round(random.uniform(3.5, 5.0), 1),
            "accessories": random.sample(["USB charger", "Phone holder", "Emergency kit", "Spare tire", "Toll tag", "Umbrella", "Dashcam"], k=random.randint(2, 4)),
            "location_locked": random.choice([False, False, False, True]),
            "status": status or random.choice(["available", "available", "available", "rented", "reserved", "maintenance", "cleaning", "accident_repair", "retired"]),
            "notes": random.choice(["", "New model", "Popular SUV", "Minor rear bumper scrape", "Service due soon", "Airport-only fleet car"]),
        }

    @keyword("Generate Car Rental Reservation")
    def generate_car_rental_reservation(self, vehicle=None, customer_name=None, days=None, status=None):
        """Generates a rental reservation with pickup/dropoff, driver, insurance, extras and totals.

        Arguments:
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``reservation_id``, ``reservation_number``, ``customer_name``, ``customer_phone``, ``customer_email``, ``customer_national_id``, ``driver_license_number``, ``driver_license_expiry``, ``driver_age``, ``second_driver_name``, ``vehicle_id``, ``vehicle_code``, ``vehicle_description``, ``category``, ``pickup_location_id``, ``pickup_location_name``, ``pickup_city``, ``dropoff_location_id``, ``dropoff_city``, ``pickup_at``, ``dropoff_at``, ``rental_days``, ``one_way``, ``flight_number``, ``insurance_type``, ``insurance_cost``, ``extras``, ``extras_total``, ``daily_rate``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``deposit_required``, ``deposit_paid``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``loyalty_member``, ``corporate_account``, ``child_seat_required``, ``special_requests``, ``cancellation_policy_hours``, ``free_cancellation``, ``created_at``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Car Rental Reservation |
        """
        vehicle = vehicle or self.generate_rental_vehicle()
        customer_name = customer_name or self._person()
        days = int(days) if days is not None else random.randint(1, 14)
        pickup_day = date.today() + timedelta(days=random.choice([-2, 0, 0, 1, 2, 3, 5, 7, 14]))
        pickup_dt = datetime(pickup_day.year, pickup_day.month, pickup_day.day, random.choice([8, 9, 10, 11, 12, 14, 16, 18, 20]), random.choice([0, 30]), tzinfo=timezone.utc)
        return_dt = pickup_dt + timedelta(days=days, hours=random.choice([0, 0, 1, 2, 3]))
        daily = float(vehicle.get("daily_rate", 200))
        subtotal = round(daily * days, 2)
        extras = []
        extra_total = 0.0
        for extra, cost in random.sample([("Child seat", 25), ("GPS unit", 20), ("Additional driver", 40), ("Full insurance", 90), ("Toll tag", 15), ("Wi-Fi hotspot", 35), ("Delivery & pickup", 80)], k=random.randint(0, 3)):
            extra_total += cost * days
            extras.append({"extra": extra, "price_per_day": float(cost), "quantity": 1, "total": round(cost * days, 2)})
        insurance = random.choice(self.INSURANCE_TYPES)
        insurance_cost = round(daily * days * random.uniform(0.08, 0.28), 2)
        subtotal = round(subtotal + extra_total + insurance_cost, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1, 0.15]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        deposit = round(float(vehicle.get("deposit_amount", 1000)), 2)
        return {
            "reservation_id": f"crr_{secrets.token_hex(5)}",
            "reservation_number": f"RES-{pickup_day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "customer_name": customer_name,
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "customer_email": f"customer_{secrets.token_hex(3)}@example.sa",
            "customer_national_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "driver_license_number": f"DL-{random.randint(1000000, 9999999)}",
            "driver_license_expiry": (date.today() + timedelta(days=random.randint(30, 1500))).isoformat(),
            "driver_age": random.randint(21, 70),
            "second_driver_name": self._person() if random.choice([False, False, True]) else None,
            "vehicle_id": vehicle.get("vehicle_id"),
            "vehicle_code": vehicle.get("vehicle_code"),
            "vehicle_description": f"{vehicle.get('year')} {vehicle.get('make')} {vehicle.get('model')}",
            "category": vehicle.get("category"),
            "pickup_location_id": vehicle.get("location_id"),
            "pickup_location_name": vehicle.get("location_name"),
            "pickup_city": vehicle.get("city"),
            "dropoff_location_id": vehicle.get("location_id") if random.choice([True, True, False]) else f"crloc_{secrets.token_hex(3)}",
            "dropoff_city": vehicle.get("city"),
            "pickup_at": self._iso(pickup_dt),
            "dropoff_at": self._iso(return_dt),
            "rental_days": days,
            "one_way": random.choice([False, False, False, True]),
            "flight_number": f"{random.choice(['SV', 'XY', 'F3', 'EK', 'QR'])}{random.randint(100, 999)}" if random.random() < 0.4 else None,
            "insurance_type": insurance,
            "insurance_cost": insurance_cost,
            "extras": extras,
            "extras_total": round(extra_total, 2),
            "daily_rate": daily,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "WEEKEND10", "EARLY15", "CORP20"]),
            "vat": vat,
            "total": total,
            "deposit_required": deposit,
            "deposit_paid": deposit if random.choice([True, False]) else 0.0,
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["pending", "paid", "paid", "deposit_paid", "refunded"]),
            "booking_channel": random.choice(["Website", "Mobile App", "Call Center", "Walk-in", "Corporate Portal", "Travel Agency", "Airline Partner"]),
            "loyalty_member": random.choice([False, False, True]),
            "corporate_account": random.choice([None, None, "Al Noor Group", "Saudi Tech Co.", "Gulf Logistics"]),
            "child_seat_required": any(e["extra"] == "Child seat" for e in extras),
            "special_requests": random.sample(["Airport meet & greet", "Early pickup", "Late return", "Automatic preferred", "No smoking", "Pet-friendly vehicle"], k=random.randint(0, 2)),
            "cancellation_policy_hours": random.choice([24, 48, 72]),
            "free_cancellation": random.choice([True, True, False]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 300))),
            "status": status or random.choice(self.RESERVATION_STATUSES),
            "notes": random.choice(["", "Arriving on late flight", "First time customer", "Corporate booking", "Requested same category vehicle", "VIP customer"]),
        }

    @keyword("Generate Car Rental Agreement")
    def generate_car_rental_agreement(self, reservation=None, vehicle=None, start_days_ago=None, status=None):
        """Generates a rental agreement/contract with odometer, fuel, terms, totals and status.

        Arguments:
        - ``reservation`` (default ``None``): Optional reservation value; the default or a generated value is used when omitted.
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``start_days_ago`` (default ``None``): Optional number of days before today when the record started.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``agreement_id``, ``agreement_number``, ``reservation_id``, ``reservation_number``, ``customer_name``, ``customer_phone``, ``driver_license_number``, ``vehicle_id``, ``vehicle_code``, ``vehicle_description``, ``category``, ``plate_number``, ``pickup_location_name``, ``dropoff_location_id``, ``pickup_city``, ``start_date``, ``start_time``, ``end_date``, ``end_time``, ``rental_days``, ``odometer_start_km``, ``odometer_end_km``, ``km_driven``, ``included_km_per_day``, ``extra_km``, ``extra_km_charge``, ``fuel_type``, ``fuel_level_out_percent``, ``fuel_level_in_percent``, ``fuel_charge``, ``insurance_type``, ``deposit_held``, ``daily_rate``, ``base_rental_total``, ``extra_charges``, ``total_due``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``mileage_limit_waived``, ``cross_border_allowed``, ``young_driver_fee``, ``additional_driver_fee``, ``signed_by_customer``, ``signed_by_agent``, ``terms_accepted``, ``checkout_agent``, ``return_agent``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Car Rental Agreement |
        """
        reservation = reservation or self.generate_car_rental_reservation()
        if vehicle is None:
            location = self.generate_car_rental_location(city=reservation.get("pickup_city"))
            vehicle = self.generate_rental_vehicle(location=location)
        days = int(reservation.get("rental_days", 3))
        start = date.today() - timedelta(days=int(start_days_ago) if start_days_ago is not None else random.randint(0, 10))
        end = start + timedelta(days=days)
        out_odo = random.randint(1000, 180000)
        km_driven = random.randint(days * 20, days * 260)
        extra_km = max(0, km_driven - int(vehicle.get("included_km_per_day", 200)) * days)
        extra_km_charge = round(extra_km * float(vehicle.get("extra_km_rate", 1.0)), 2)
        total = round(float(reservation.get("total", 1500)) + extra_km_charge, 2)
        return {
            "agreement_id": f"cra_{secrets.token_hex(5)}",
            "agreement_number": f"AGR-{start.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "reservation_id": reservation.get("reservation_id"),
            "reservation_number": reservation.get("reservation_number"),
            "customer_name": reservation.get("customer_name"),
            "customer_phone": reservation.get("customer_phone"),
            "driver_license_number": reservation.get("driver_license_number"),
            "vehicle_id": vehicle.get("vehicle_id"),
            "vehicle_code": vehicle.get("vehicle_code"),
            "vehicle_description": f"{vehicle.get('year')} {vehicle.get('make')} {vehicle.get('model')}",
            "category": vehicle.get("category"),
            "plate_number": vehicle.get("plate_number"),
            "pickup_location_name": reservation.get("pickup_location_name"),
            "dropoff_location_id": reservation.get("dropoff_location_id"),
            "pickup_city": reservation.get("pickup_city"),
            "start_date": start.isoformat(),
            "start_time": random.choice(["08:00", "09:00", "10:00", "12:00", "16:00", "20:00"]),
            "end_date": end.isoformat(),
            "end_time": random.choice(["08:00", "10:00", "12:00", "16:00", "18:00", "20:00"]),
            "rental_days": days,
            "odometer_start_km": out_odo,
            "odometer_end_km": out_odo + km_driven if status in ("returned", "completed") else None,
            "km_driven": km_driven if status in ("returned", "completed") else None,
            "included_km_per_day": vehicle.get("included_km_per_day"),
            "extra_km": extra_km if status in ("returned", "completed") else 0,
            "extra_km_charge": extra_km_charge if status in ("returned", "completed") else 0.0,
            "fuel_type": vehicle.get("fuel_type"),
            "fuel_level_out_percent": random.randint(70, 100),
            "fuel_level_in_percent": random.randint(20, 100) if status in ("returned", "completed") else None,
            "fuel_charge": 0.0,
            "insurance_type": reservation.get("insurance_type"),
            "deposit_held": float(reservation.get("deposit_required", 1000)),
            "daily_rate": reservation.get("daily_rate"),
            "base_rental_total": reservation.get("total"),
            "extra_charges": extra_km_charge if status in ("returned", "completed") else 0.0,
            "total_due": total,
            "amount_paid": total if status in ("completed", "closed") else 0.0,
            "balance_due": round(max(0.0, total - (total if status in ("completed", "closed") else 0.0)), 2),
            "currency": "SAR",
            "payment_method": reservation.get("payment_method"),
            "payment_status": random.choice(["paid", "paid", "pending", "deposit_paid"]),
            "mileage_limit_waived": random.choice([False, False, True]),
            "cross_border_allowed": random.choice([False, False, True]),
            "young_driver_fee": 0.0,
            "additional_driver_fee": 0.0,
            "signed_by_customer": random.choice([True, True, False]),
            "signed_by_agent": random.choice([True, True, False]),
            "terms_accepted": random.choice([True, True, True, False]),
            "checkout_agent": self._person(),
            "return_agent": self._person() if status in ("returned", "completed", "closed") else None,
            "notes": random.choice(["", "Customer requested early pickup", "Vehicle returned clean", "Late return fee waived", "Customer is corporate account"]),
            "status": status or random.choice(["reserved", "checked_out", "active", "active", "returned", "completed", "completed", "closed", "overdue", "cancelled"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 15))),
        }

    @keyword("Generate Car Rental Inspection")
    def generate_car_rental_inspection(self, agreement=None, vehicle=None, inspection_type=None, status=None):
        """Generates a pickup/return vehicle inspection with checklist, damages, fuel, odometer and photos.

        Arguments:
        - ``agreement`` (default ``None``): Optional agreement value; the default or a generated value is used when omitted.
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``inspection_type`` (default ``None``): Optional inspection type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_number``, ``agreement_id``, ``agreement_number``, ``vehicle_id``, ``vehicle_code``, ``vehicle_description``, ``plate_number``, ``customer_name``, ``inspection_type``, ``inspection_date``, ``inspection_time``, ``inspector_name``, ``location_name``, ``odometer_km``, ``fuel_level_percent``, ``exterior_condition``, ``interior_condition``, ``checklist``, ``checklist_passed``, ``damages_found``, ``damages_count``, ``estimated_damage_cost``, ``cleaned``, ``fuel_full``, ``spare_tire_present``, ``tools_present``, ``documents_in_vehicle``, ``customer_present``, ``customer_signature``, ``photos_count``, ``photos_urls``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Car Rental Inspection |
        """
        agreement = agreement or self.generate_car_rental_agreement()
        vehicle = vehicle or self.generate_rental_vehicle()
        inspection_type = inspection_type or random.choice(self.INSPECTION_TYPES)
        if inspection_type not in self.INSPECTION_TYPES:
            inspection_type = "Pickup Inspection"
        damaged = random.choice([False, False, False, True])
        damages = []
        if damaged:
            for _ in range(random.randint(1, 3)):
                damages.append({
                    "type": random.choice(self.DAMAGE_TYPES),
                    "location": random.choice(["Front bumper", "Rear bumper", "Left door", "Right door", "Windshield", "Hood", "Roof", "Trunk", "Wheel", "Interior seat"]),
                    "severity": random.choice(["minor", "minor", "moderate", "major"]),
                    "repair_cost": round(random.uniform(100, 4500), 2),
                })
        checklist = random.sample(["Exterior body", "Tires", "Windshield", "Lights", "Interior", "AC", "Radio", "Spare tire", "Tools", "Registration", "Insurance", "Fuel cap", "Seat belts", "Mirrors", "Wipers", "Horn"], k=random.randint(10, 16))
        return {
            "inspection_id": f"cri_{secrets.token_hex(4)}",
            "inspection_number": f"INSP-{random.randint(100000, 999999)}",
            "agreement_id": agreement.get("agreement_id"),
            "agreement_number": agreement.get("agreement_number"),
            "vehicle_id": vehicle.get("vehicle_id"),
            "vehicle_code": vehicle.get("vehicle_code"),
            "vehicle_description": agreement.get("vehicle_description"),
            "plate_number": agreement.get("plate_number"),
            "customer_name": agreement.get("customer_name"),
            "inspection_type": inspection_type,
            "inspection_date": date.today().isoformat(),
            "inspection_time": random.choice(["08:00", "09:00", "10:00", "11:00", "14:00", "17:00", "20:00"]),
            "inspector_name": self._person(),
            "location_name": agreement.get("pickup_location_name"),
            "odometer_km": random.randint(1000, 190000),
            "fuel_level_percent": random.randint(20, 100),
            "exterior_condition": random.choice(["excellent", "good", "good", "fair", "poor"]),
            "interior_condition": random.choice(["excellent", "good", "good", "fair", "poor"]),
            "checklist": checklist,
            "checklist_passed": len(checklist),
            "damages_found": damages,
            "damages_count": len(damages),
            "estimated_damage_cost": round(sum(d["repair_cost"] for d in damages), 2),
            "cleaned": random.choice([True, True, False]),
            "fuel_full": random.randint(0, 100) >= 95,
            "spare_tire_present": random.choice([True, True, True, False]),
            "tools_present": random.choice([True, True, False]),
            "documents_in_vehicle": random.sample(["Registration", "Insurance", "Rental agreement", "Emergency contact card"], k=random.randint(2, 4)),
            "customer_present": random.choice([True, True, False]),
            "customer_signature": random.choice([True, True, False]),
            "photos_count": random.randint(4, 32),
            "photos_urls": [f"https://cdn.carrental.example.sa/inspections/{secrets.token_hex(3)}.jpg" for _ in range(random.randint(1, 3))],
            "currency": "SAR",
            "status": status or random.choice(["draft", "completed", "completed", "completed", "reviewed", "disputed"]),
            "notes": random.choice(["", "Small scratch noted on rear bumper", "Vehicle clean and ready", "Fuel full at pickup", "Customer declined damage waiver", "Check spare tire pressure"]),
        }

    @keyword("Generate Car Rental Damage Report")
    def generate_car_rental_damage_report(self, agreement=None, vehicle=None, damage_type=None, amount=None, status=None):
        """Generates a car-rental damage report with incident details, evidence, liability, charges and status.

        Arguments:
        - ``agreement`` (default ``None``): Optional agreement value; the default or a generated value is used when omitted.
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``damage_type`` (default ``None``): Optional damage type override; a realistic value is chosen when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``damage_report_id``, ``report_number``, ``agreement_id``, ``agreement_number``, ``vehicle_id``, ``vehicle_code``, ``vehicle_description``, ``plate_number``, ``customer_name``, ``customer_phone``, ``reported_date``, ``incident_date``, ``incident_location``, ``damage_type``, ``damage_location``, ``description``, ``severity``, ``estimated_repair_cost``, ``deductible``, ``insurance_covered``, ``customer_liability``, ``insurance_claim_number``, ``police_report_number``, ``photos_count``, ``photos_urls``, ``repair_shop``, ``repair_days_estimated``, ``vehicle_out_of_service``, ``customer_disputed``, ``dispute_reason``, ``currency``, ``payment_method``, ``payment_status``, ``removed_from_fleet``, ``assessed_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Car Rental Damage Report |
        """
        agreement = agreement or self.generate_car_rental_agreement()
        vehicle = vehicle or self.generate_rental_vehicle()
        damage_type = damage_type or random.choice(self.DAMAGE_TYPES)
        if damage_type not in self.DAMAGE_TYPES:
            damage_type = "Scratch"
        cost = round(float(amount), 2) if amount is not None else round(random.uniform(150, 12000), 2)
        deductible = round(random.uniform(0, 2500), 2)
        insurance_covered = random.choice([True, False])
        customer_liability = round(max(0.0, cost - deductible) if not insurance_covered else min(cost, deductible), 2)
        reported = date.today() - timedelta(days=random.randint(0, 10))
        return {
            "damage_report_id": f"crd_{secrets.token_hex(5)}",
            "report_number": f"DMG-{reported.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "agreement_id": agreement.get("agreement_id"),
            "agreement_number": agreement.get("agreement_number"),
            "vehicle_id": vehicle.get("vehicle_id"),
            "vehicle_code": vehicle.get("vehicle_code"),
            "vehicle_description": agreement.get("vehicle_description"),
            "plate_number": agreement.get("plate_number"),
            "customer_name": agreement.get("customer_name"),
            "customer_phone": agreement.get("customer_phone"),
            "reported_date": reported.isoformat(),
            "incident_date": (reported - timedelta(days=random.randint(0, 5))).isoformat(),
            "incident_location": random.choice(["Parking lot", "Highway", "City street", "Airport parking", "Hotel valet", "Unknown", "Customer reported after return"]),
            "damage_type": damage_type,
            "damage_location": random.choice(["Front bumper", "Rear bumper", "Left door", "Right door", "Windshield", "Hood", "Roof", "Trunk", "Wheel", "Interior seat"]),
            "description": f"{damage_type} found on vehicle during inspection.",
            "severity": random.choice(["minor", "minor", "moderate", "major"]),
            "estimated_repair_cost": cost,
            "deductible": deductible,
            "insurance_covered": insurance_covered,
            "customer_liability": customer_liability,
            "insurance_claim_number": f"INS-{random.randint(100000, 999999)}" if insurance_covered else None,
            "police_report_number": f"POL-{random.randint(100000, 999999)}" if random.choice([False, False, True]) else None,
            "photos_count": random.randint(1, 16),
            "photos_urls": [f"https://cdn.carrental.example.sa/damage/{secrets.token_hex(3)}.jpg" for _ in range(random.randint(1, 3))],
            "repair_shop": random.choice(["Al Noor Body Shop", "Gulf Auto Repair", "Dealer Service Center", "City Garage", "Approved Workshop"]),
            "repair_days_estimated": random.randint(1, 14),
            "vehicle_out_of_service": random.choice([True, False]),
            "customer_disputed": random.choice([False, False, False, True]),
            "dispute_reason": random.choice([None, None, None, "Damage existed before rental", "Damage occurred after return", "Cost too high"]),
            "currency": "SAR",
            "payment_method": random.choice(["Cash", "Mada", "Credit Card", "Insurance", "Bank Transfer"]) if customer_liability > 0 else None,
            "payment_status": random.choice(["pending", "pending", "paid", "charged to deposit", "insurance_pending"]) if customer_liability > 0 else "not_applicable",
            "removed_from_fleet": random.choice([False, False, True]),
            "assessed_by": self._person(),
            "status": status or random.choice(["reported", "reported", "under_review", "assessment", "awaiting_parts", "repairing", "awaiting_payment", "closed", "closed", "disputed", "cancelled"]),
            "notes": random.choice(["", "Customer notified same day", "Charge applied to deposit", "Insurance claim filed", "Minor scratch - buffed out", "Replacement part ordered"]),
        }

    @keyword("Generate Car Rental Invoice")
    def generate_car_rental_invoice(self, agreement=None, discount_percent=None, status=None):
        """Generates a car-rental invoice with rental lines, extras, deposit, balance, VAT and payment.

        Arguments:
        - ``agreement`` (default ``None``): Optional agreement value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``agreement_id``, ``agreement_number``, ``reservation_number``, ``customer_name``, ``customer_phone``, ``vehicle_description``, ``plate_number``, ``rental_days``, ``lines``, ``subtotal``, ``discount_percent``, ``discount``, ``vat``, ``total``, ``deposit_applied``, ``amount_paid``, ``balance_due``, ``currency``, ``issue_date``, ``due_date``, ``payment_method``, ``payment_status``, ``tax_invoice``, ``vat_number``, ``branch_name``, ``sales_agent``, ``corporate_po_number``, ``status``, ``notes``, ``description``, ``description_ar``, ``quantity``, ``unit_price``, ``line_total``.

        Example:
        | ${result}= | Generate Car Rental Invoice |
        """
        agreement = agreement or self.generate_car_rental_agreement()
        base = round(float(agreement.get("base_rental_total", 1200)), 2)
        extras = round(float(agreement.get("extra_charges", 0) or 0), 2)
        extra_lines = []
        for desc, amount in random.sample([("Additional driver", 150), ("Child seat", 75), ("GPS rental", 60), ("Fuel service fee", 90), ("Late return fee", 120), ("Delivery & pickup", 180), ("Toll fees", 35)], k=random.randint(0, 3)):
            extra_lines.append({"description": desc, "amount": float(amount)})
        extra_lines_total = round(sum(x["amount"] for x in extra_lines), 2)
        subtotal = round(base + extras + extra_lines_total, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        deposit = float(agreement.get("deposit_held", 0))
        paid = round(total if agreement.get("status") in ("completed", "closed") else max(0.0, deposit), 2)
        today = date.today()
        return {
            "invoice_id": f"crinv_{secrets.token_hex(5)}",
            "invoice_number": f"CRI-{today.year}-{random.randint(10000, 99999)}",
            "agreement_id": agreement.get("agreement_id"),
            "agreement_number": agreement.get("agreement_number"),
            "reservation_number": agreement.get("reservation_number"),
            "customer_name": agreement.get("customer_name"),
            "customer_phone": agreement.get("customer_phone"),
            "vehicle_description": agreement.get("vehicle_description"),
            "plate_number": agreement.get("plate_number"),
            "rental_days": agreement.get("rental_days"),
            "lines": [
                {"description": f"Vehicle rental - {agreement.get('rental_days', 1)} day(s)", "description_ar": "إيجار سيارة", "quantity": 1, "unit_price": base, "line_total": base},
                {"description": "Extra mileage", "quantity": 1, "unit_price": extras, "line_total": extras},
            ] + extra_lines,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "vat": vat,
            "total": total,
            "deposit_applied": deposit,
            "amount_paid": paid,
            "balance_due": round(max(0.0, total - paid), 2),
            "currency": "SAR",
            "issue_date": today.isoformat(),
            "due_date": (today + timedelta(days=random.choice([0, 7, 14, 30]))).isoformat(),
            "payment_method": agreement.get("payment_method", random.choice(self.PAYMENT_METHODS)),
            "payment_status": "paid" if paid >= total else ("partial" if paid > 0 else random.choice(["unpaid", "pending", "overdue"])),
            "tax_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "branch_name": agreement.get("pickup_location_name"),
            "sales_agent": self._person(),
            "corporate_po_number": f"PO-{random.randint(10000, 99999)}" if agreement.get("corporate_account") else None,
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Deposit refund processed", "Corporate billing", "Thank you for renting with us", "Fuel charge included", "Pay within 7 days"]),
        }
