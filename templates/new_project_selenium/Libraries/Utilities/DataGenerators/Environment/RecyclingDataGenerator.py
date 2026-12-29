import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class RecyclingDataGenerator:
    """
    Robot Framework library for recycling/waste-recovery test data: recycling
    centers, collection bins, material batches, processing runs, contamination
    checks, commodity sales and pickup requests.

    Examples:
    | ${center}= | Generate Recycling Center | city="Riyadh" |
    | ${bin}= | Generate Collection Bin | material="Plastic" |
    | ${batch}= | Generate Material Batch | material="Aluminum" |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    MATERIALS = ["PET Plastic", "HDPE Plastic", "Mixed Plastic", "Cardboard", "Paper", "Aluminum Cans", "Steel", "Glass", "E-Waste", "Textiles", "Organic Waste", "Wood", "Tires", "Batteries", "Cooking Oil"]
    CENTER_TYPES = ["Material Recovery Facility", "Transfer Station", "Composting Facility", "E-Waste Center", "Plastic Recycling Plant", "Paper Mill", "Metal Yard", "Glass Plant", "Community Drop-off"]
    BIN_TYPES = ["Wheelie Bin", "Front-load Dumpster", "Smart Compactor", "Drop Box", "Underground Bin", "Cage Bin", "Large Skip"]
    BIN_LOCATIONS = ["Residential Area", "Mall", "School", "University", "Hospital", "Office Building", "Street Corner", "Park", "Industrial Area", "Airport", "Stadium", "Hotel"]
    CONTAMINANTS = ["Food residue", "Plastic bags", "Liquid", "Glass shards", "Styrofoam", "Diapers", "Hazardous material", "Wood", "Electronic parts", "None"]
    BATCH_STATUSES = ["collected", "received", "sorting", "sorting", "processing", "processed", "processed", "sold", "stored", "rejected"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "Abha", "Tabuk"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]
    COMPANIES = ["Saudi Recycling Co.", "Green Gulf Recycling", "Riyadh Waste Recovery", "Eco Arabia", "Metal & Paper Recycling", "Circular Gulf", "City Municipality"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(RecyclingDataGenerator.FIRST_NAMES)} {random.choice(RecyclingDataGenerator.LAST_NAMES)}"

    @keyword("Get Recycling Materials")
    def get_recycling_materials(self):
        """Returns supported recyclable material categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Recycling Materials |
        """
        return list(self.MATERIALS)

    @keyword("Get Recycling Center Types")
    def get_recycling_center_types(self):
        """Returns supported recycling facility types.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Recycling Center Types |
        """
        return list(self.CENTER_TYPES)

    @keyword("Generate Recycling Center")
    def generate_recycling_center(self, name=None, center_type=None, city=None, capacity_tons_day=None, status=None):
        """Generates a recycling facility with capacity, accepted materials, equipment and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``center_type`` (default ``None``): Optional recycling center type override.
        - ``city`` (default ``None``): Optional city name override.
        - ``capacity_tons_day`` (default ``None``): Optional facility throughput in tons per day.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``center_id``, ``center_code``, ``name``, ``center_type``, ``operator``, ``city``, ``address``, ``latitude``, ``longitude``, ``area_sqm``, ``capacity_tons_day``, ``current_throughput_tons_day``, ``accepted_materials``, ``unaccepted_materials``, ``processing_lines``, ``sorting_stations``, ``balers``, ``shredders``, ``trommels``, ``magnetic_separators``, ``eddy_current_separators``, ``optical_sorters``, ``forklifts``, ``weight_bridge``, ``baling_storage_capacity_tons``, ``recycling_rate_percent``, ``landfill_diversion_percent``, ``staff_count``, ``shifts``, ``operating_hours``, ``certifications``, ``monthly_revenue``, ``currency``, ``status``.

        Example:
        | ${result}= | Generate Recycling Center |
        """
        city = city or random.choice(self.CITIES)
        center_type = center_type or random.choice(self.CENTER_TYPES)
        if center_type not in self.CENTER_TYPES:
            center_type = random.choice(self.CENTER_TYPES)
        capacity = round(float(capacity_tons_day), 1) if capacity_tons_day is not None else round(random.uniform(10, 2000), 1)
        return {
            "center_id": f"rcy_{secrets.token_hex(4)}",
            "center_code": f"RC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name or f"{city} {random.choice(['Green', 'Circular', 'Eco', 'Smart', 'Central', 'Future'])} {center_type}",
            "center_type": center_type,
            "operator": random.choice(self.COMPANIES),
            "city": city,
            "address": f"{random.choice(['Industrial City', 'Highway Road', 'Port Road', 'Municipal Yard'])}, {city}",
            "latitude": round(random.uniform(18.0, 31.0), 5),
            "longitude": round(random.uniform(35.0, 50.0), 5),
            "area_sqm": random.randint(2000, 250000),
            "capacity_tons_day": capacity,
            "current_throughput_tons_day": round(capacity * random.uniform(0.35, 0.95), 1),
            "accepted_materials": random.sample(self.MATERIALS, k=random.randint(3, 7)),
            "unaccepted_materials": random.sample(["Hazardous waste", "Medical waste", "Construction debris", "Liquid waste", "Food waste"], k=random.randint(1, 3)),
            "processing_lines": random.randint(1, 8),
            "sorting_stations": random.randint(1, 40),
            "balers": random.randint(1, 10),
            "shredders": random.randint(0, 4),
            "trommels": random.randint(0, 3),
            "magnetic_separators": random.randint(0, 4),
            "eddy_current_separators": random.randint(0, 3),
            "optical_sorters": random.randint(0, 6),
            "forklifts": random.randint(1, 20),
            "weight_bridge": random.choice([True, True, False]),
            "baling_storage_capacity_tons": random.randint(50, 5000),
            "recycling_rate_percent": round(random.uniform(45, 96), 1),
            "landfill_diversion_percent": round(random.uniform(40, 95), 1),
            "staff_count": random.randint(10, 500),
            "shifts": random.choice([1, 2, 3]),
            "operating_hours": random.choice(["07:00-17:00", "06:00-18:00", "24/7", "08:00-20:00"]),
            "certifications": random.sample(["ISO 14001", "ISO 9001", "OHSAS 45001", "Municipal License", "Environmental Permit", "R2 E-Waste"], k=random.randint(1, 3)),
            "monthly_revenue": round(random.uniform(50000, 5000000), 2),
            "currency": "SAR",
            "status": status or random.choice(["operational", "operational", "operational", "maintenance", "construction", "permit_pending", "closed"]),
        }

    @keyword("Generate Collection Bin")
    def generate_collection_bin(self, bin_code=None, material=None, location_type=None, city=None, capacity_liters=None, status=None):
        """Generates a recycling collection bin with fill level, material, location and pickup status.

        Arguments:
        - ``bin_code`` (default ``None``): Optional collection bin code override; generated when omitted.
        - ``material`` (default ``None``): Optional recyclable material override.
        - ``location_type`` (default ``None``): Optional bin location type override.
        - ``city`` (default ``None``): Optional city name override.
        - ``capacity_liters`` (default ``None``): Optional bin capacity in litres.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``bin_id``, ``bin_code``, ``material``, ``material_color``, ``bin_type``, ``capacity_liters``, ``current_fill_percent``, ``current_weight_kg``, ``location_type``, ``site_name``, ``city``, ``district``, ``address``, ``latitude``, ``longitude``, ``smart_bin``, ``fill_sensor``, ``fire_sensor``, ``solar_powered``, ``compactor``, ``public_access``, ``accessible``, ``last_emptied_date``, ``last_emptied_weight_kg``, ``days_since_emptied``, ``pickup_frequency_per_week``, ``assigned_route``, ``contamination_percent``, ``full_threshold_percent``, ``needs_pickup``, ``damaged``, ``status``.

        Example:
        | ${result}= | Generate Collection Bin |
        """
        material = material or random.choice(self.MATERIALS)
        if material not in self.MATERIALS:
            material = random.choice(self.MATERIALS)
        location_type = location_type or random.choice(self.BIN_LOCATIONS)
        city = city or random.choice(self.CITIES)
        capacity = int(capacity_liters) if capacity_liters is not None else random.choice([120, 240, 360, 660, 1100, 2400, 5000, 11000])
        fill = round(random.uniform(0, 100), 1)
        return {
            "bin_id": f"bin_{secrets.token_hex(4)}",
            "bin_code": bin_code or f"BIN-{city[:3].upper()}-{random.randint(1000, 9999)}",
            "material": material,
            "material_color": {"PET Plastic": "Blue", "HDPE Plastic": "Blue", "Cardboard": "Brown", "Paper": "Blue", "Aluminum Cans": "Green", "Glass": "Green", "E-Waste": "Red", "Organic Waste": "Brown", "Textiles": "Yellow"}.get(material, "Grey"),
            "bin_type": random.choice(self.BIN_TYPES),
            "capacity_liters": capacity,
            "current_fill_percent": fill,
            "current_weight_kg": round(capacity / 1000.0 * 0.15 * fill / 100.0, 1),
            "location_type": location_type,
            "site_name": f"{location_type} {random.randint(1, 200)}",
            "city": city,
            "district": random.choice(["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel"]),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Corniche Road'])}, {city}",
            "latitude": round(random.uniform(18.0, 31.0), 5),
            "longitude": round(random.uniform(35.0, 50.0), 5),
            "smart_bin": random.choice([True, False]),
            "fill_sensor": random.choice([True, False]),
            "fire_sensor": random.choice([True, False]),
            "solar_powered": random.choice([True, False]),
            "compactor": random.choice([True, False]),
            "public_access": random.choice([True, True, True, False]),
            "accessible": random.choice([True, True, False]),
            "last_emptied_date": (date.today() - timedelta(days=random.randint(0, 14))).isoformat(),
            "last_emptied_weight_kg": round(random.uniform(10, 800), 1),
            "days_since_emptied": random.randint(0, 14),
            "pickup_frequency_per_week": random.choice([1, 2, 3, 4, 5, 7]),
            "assigned_route": f"Route {random.choice(['A', 'B', 'C', 'D', 'E'])}{random.randint(1, 20)}",
            "contamination_percent": round(random.uniform(0, 35), 1),
            "full_threshold_percent": 80,
            "needs_pickup": fill >= 80,
            "damaged": random.choice([False, False, False, True]),
            "status": status or ("decommissioned" if random.random() < 0.05 else random.choice(["active", "active", "active", "full", "needs_pickup", "maintenance", "locked", "overflowing"])),
        }

    @keyword("Generate Pickup Request")
    def generate_pickup_request(self, customer_name=None, material=None, weight_kg=None, city=None, pickup_days_from_now=None, status=None):
        """Generates a recycling pickup request with material, weight, address, schedule and status.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``material`` (default ``None``): Optional recyclable material override.
        - ``weight_kg`` (default ``None``): Optional weight in kilograms.
        - ``city`` (default ``None``): Optional city name override.
        - ``pickup_days_from_now`` (default ``None``): Optional day offset from today for the pickup date.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``request_id``, ``request_number``, ``customer_type``, ``customer_name``, ``company_name``, ``customer_phone``, ``city``, ``address``, ``material``, ``estimated_weight_kg``, ``estimated_bags``, ``requires_bin``, ``bin_count``, ``pickup_date``, ``pickup_window``, ``pickup_type``, ``recurring``, ``frequency``, ``assigned_driver``, ``assigned_vehicle``, ``assigned_center``, ``estimated_payment_to_customer``, ``pickup_fee``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Pickup Request |
        """
        customer_name = customer_name or self._person()
        material = material or random.choice(self.MATERIALS)
        if material not in self.MATERIALS:
            material = random.choice(self.MATERIALS)
        weight = round(float(weight_kg), 2) if weight_kg is not None else round(random.uniform(5, 1200), 1)
        day = date.today() + timedelta(days=int(pickup_days_from_now) if pickup_days_from_now is not None else random.choice([0, 1, 2, 3, 5, 7]))
        city = city or random.choice(self.CITIES)
        return {
            "request_id": f"rpr_{secrets.token_hex(4)}",
            "request_number": f"PR-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "customer_type": random.choice(["Residential", "Commercial", "School", "Office", "Hotel", "Restaurant", "Industrial", "Event"]),
            "customer_name": customer_name,
            "company_name": random.choice(["Al Noor Group", "Riyadh Mall", "Green Hotel", "Local School", "Private Resident", "Factory Co."]),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "city": city,
            "address": f"{random.choice(['Olaya Street', 'King Fahd Road', 'Tahlia Street', 'Corniche Road'])}, {city}",
            "material": material,
            "estimated_weight_kg": weight,
            "estimated_bags": max(1, int(weight / random.uniform(5, 20))),
            "requires_bin": random.choice([True, False]),
            "bin_count": random.choice([0, 1, 2, 4, 8]),
            "pickup_date": day.isoformat(),
            "pickup_window": random.choice(["08:00-12:00", "12:00-16:00", "16:00-20:00"]),
            "pickup_type": random.choice(["Curbside", "On-site collection", "Drop-off to center", "Scheduled recurring"]),
            "recurring": random.choice([True, False]),
            "frequency": random.choice(["Weekly", "Bi-weekly", "Monthly", "On-demand"]),
            "assigned_driver": self._person(),
            "assigned_vehicle": random.choice(["Truck 1", "Truck 2", "Van 1", "Pickup 1"]),
            "assigned_center": random.choice(self.COMPANIES),
            "estimated_payment_to_customer": round(weight * random.uniform(0.2, 4.0), 2) if material in ("Aluminum Cans", "PET Plastic", "HDPE Plastic", "E-Waste", "Cardboard", "Cooking Oil") else 0.0,
            "pickup_fee": round(random.uniform(0, 150), 2),
            "currency": "SAR",
            "status": status or random.choice(["submitted", "confirmed", "scheduled", "scheduled", "en_route", "collected", "collected", "cancelled", "missed"]),
            "notes": random.choice(["", "Call before arrival", "Gate code required", "Material must be clean and dry", "Large quantity", "Second floor pickup"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 200))),
        }

    @keyword("Generate Material Batch")
    def generate_material_batch(self, center=None, material=None, weight_kg=None, status=None):
        """Generates a received recyclable material batch with weight, contamination, value and status.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``material`` (default ``None``): Optional recyclable material override.
        - ``weight_kg`` (default ``None``): Optional weight in kilograms.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``batch_id``, ``batch_number``, ``center_id``, ``center_name``, ``city``, ``material``, ``source``, ``source_company``, ``received_date``, ``received_time``, ``vehicle``, ``gross_weight_kg``, ``tare_weight_kg``, ``net_weight_kg``, ``contamination_percent``, ``contaminants_found``, ``accepted_weight_kg``, ``rejected_weight_kg``, ``moisture_percent``, ``grade``, ``processing_method``, ``price_per_ton``, ``total_value``, ``payment_to_source``, ``currency``, ``storage_area``, ``bales_produced``, ``processing_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Material Batch |
        """
        center = center or self.generate_recycling_center()
        material = material or random.choice(center.get("accepted_materials", self.MATERIALS))
        if material not in self.MATERIALS:
            material = random.choice(self.MATERIALS)
        weight = round(float(weight_kg), 2) if weight_kg is not None else round(random.uniform(100, 25000), 1)
        contamination = round(random.uniform(0, 25), 1)
        accepted_weight = round(weight * (1 - contamination / 100.0), 1)
        prices = {"PET Plastic": 1200, "HDPE Plastic": 1100, "Mixed Plastic": 450, "Cardboard": 650, "Paper": 500, "Aluminum Cans": 5200, "Steel": 1800, "Glass": 250, "E-Waste": 3500, "Textiles": 900, "Organic Waste": 150, "Wood": 300, "Tires": 500, "Batteries": 4500, "Cooking Oil": 1500}
        price_per_ton = round(prices.get(material, 600) * random.uniform(0.85, 1.2), 2)
        received = date.today() - timedelta(days=random.randint(0, 20))
        return {
            "batch_id": f"mbt_{secrets.token_hex(4)}",
            "batch_number": f"MB-{received.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "city": center.get("city"),
            "material": material,
            "source": random.choice(["Residential collection", "Commercial pickup", "Industrial customer", "Drop-off", "Transfer station", "Event cleanup", "Municipal contract"]),
            "source_company": random.choice(self.COMPANIES + ["Private Supplier", "Walk-in"]),
            "received_date": received.isoformat(),
            "received_time": random.choice(["07:30", "09:00", "11:30", "14:00", "16:30"]),
            "vehicle": random.choice(["Truck 1", "Truck 2", "Truck 3", "Pickup 1", "Customer Truck"]),
            "gross_weight_kg": round(weight + random.uniform(500, 3000), 1),
            "tare_weight_kg": round(random.uniform(500, 3000), 1),
            "net_weight_kg": weight,
            "contamination_percent": contamination,
            "contaminants_found": random.sample([c for c in self.CONTAMINANTS if c != "None"], k=min(len([c for c in self.CONTAMINANTS if c != "None"]), random.randint(0, 3))),
            "accepted_weight_kg": accepted_weight,
            "rejected_weight_kg": round(weight - accepted_weight, 1),
            "moisture_percent": round(random.uniform(0, 18), 1),
            "grade": random.choice(["A", "A", "B", "C"]),
            "processing_method": random.choice(["Sorting line", "Manual sorting", "Optical sorting", "Baling", "Shredding", "Crushing", "Magnetic separation", "Composting", "None"]),
            "price_per_ton": price_per_ton,
            "total_value": round(accepted_weight / 1000.0 * price_per_ton, 2),
            "payment_to_source": round(accepted_weight / 1000.0 * price_per_ton * random.uniform(0.25, 0.6), 2) if random.random() < 0.7 else 0.0,
            "currency": "SAR",
            "storage_area": random.choice(["Yard A", "Yard B", "Warehouse 1", "Warehouse 2", "Baling Floor", "Processing Line"]),
            "bales_produced": int(accepted_weight / random.uniform(200, 700)) if "Plastic" in material or "Cardboard" in material else 0,
            "processing_date": (received + timedelta(days=random.choice([0, 1, 2, 3]))).isoformat(),
            "status": status or random.choice(self.BATCH_STATUSES),
            "notes": random.choice(["", "High quality clean load", "Contamination deducted from price", "Awaiting sorting", "Baled for export", "Sample sent to lab"]),
        }

    @keyword("Generate Contamination Inspection")
    def generate_contamination_inspection(self, batch=None, inspector_name=None, status=None):
        """Generates a material contamination inspection with categories, score and decision.

        Arguments:
        - ``batch`` (default ``None``): Optional material batch dictionary used to link fields.
        - ``inspector_name`` (default ``None``): Optional inspector name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_number``, ``batch_id``, ``batch_number``, ``center_name``, ``material``, ``inspector_name``, ``inspection_date``, ``inspection_time``, ``sample_weight_kg``, ``contamination_percent``, ``max_allowed_percent``, ``passed``, ``contamination_categories``, ``moisture_percent``, ``material_damage``, ``sorting_required``, ``decision``, ``penalty_percent``, ``penalty_amount``, ``currency``, ``photos_count``, ``supplier_notified``, ``supplier_feedback``, ``status``.

        Example:
        | ${result}= | Generate Contamination Inspection |
        """
        batch = batch or self.generate_material_batch()
        contamination = round(random.uniform(0, 35), 1)
        categories = {}
        for category in random.sample([c for c in self.CONTAMINANTS if c != "None"], k=min(len([c for c in self.CONTAMINANTS if c != "None"]), random.randint(1, 4))):
            categories[category] = round(random.uniform(0.1, max(0.2, contamination)), 1)
        passed = contamination <= 10
        return {
            "inspection_id": f"rci_{secrets.token_hex(4)}",
            "inspection_number": f"RCI-{random.randint(100000, 999999)}",
            "batch_id": batch.get("batch_id"),
            "batch_number": batch.get("batch_number"),
            "center_name": batch.get("center_name"),
            "material": batch.get("material"),
            "inspector_name": inspector_name or self._person(),
            "inspection_date": date.today().isoformat(),
            "inspection_time": random.choice(["08:00", "10:30", "13:00", "15:30"]),
            "sample_weight_kg": round(random.uniform(5, 100), 1),
            "contamination_percent": contamination,
            "max_allowed_percent": 10.0,
            "passed": passed,
            "contamination_categories": categories,
            "moisture_percent": round(random.uniform(0, 18), 1),
            "material_damage": random.choice([False, False, True]),
            "sorting_required": not passed,
            "decision": "accept" if passed else random.choice(["accept_with_penalty", "manual_sorting", "reject", "partial_reject"]),
            "penalty_percent": round(max(0, (contamination - 10) * random.uniform(1.0, 2.5)), 1) if not passed else 0.0,
            "penalty_amount": round(float(batch.get("total_value", 1000)) * (max(0, (contamination - 10) * 0.02)), 2) if not passed else 0.0,
            "currency": "SAR",
            "photos_count": random.randint(0, 8),
            "supplier_notified": random.choice([True, True, False]) if not passed else False,
            "supplier_feedback": random.choice(["", "", "Improve sorting at source", "No plastic bags in paper", "Keep material dry", "Remove food waste"]) if not passed else None,
            "status": status or random.choice(["completed", "completed", "completed", "reviewed", "disputed", "recheck_required"]),
        }

    @keyword("Generate Processing Run")
    def generate_processing_run(self, center=None, batch=None, output_material=None, status=None):
        """Generates a recycling processing run with input/output weights, yield, energy and cost.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``batch`` (default ``None``): Optional material batch dictionary used to link fields.
        - ``output_material`` (default ``None``): Optional processed output material override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``run_id``, ``run_number``, ``center_id``, ``center_name``, ``batch_id``, ``batch_number``, ``input_material``, ``input_weight_kg``, ``output_material``, ``output_weight_kg``, ``residue_weight_kg``, ``yield_percent``, ``residue_percent``, ``residue_destination``, ``processing_line``, ``run_date``, ``start_time``, ``duration_hours``, ``operator``, ``energy_kwh``, ``water_liters``, ``machine_hours``, ``downtime_minutes``, ``quality_grade``, ``quality_checks_passed``, ``processing_cost``, ``output_value``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Processing Run |
        """
        center = center or self.generate_recycling_center()
        batch = batch or self.generate_material_batch(center)
        input_weight = float(batch.get("accepted_weight_kg", round(random.uniform(500, 15000), 1)))
        yield_percent = round(random.uniform(55, 92), 1)
        output_weight = round(input_weight * yield_percent / 100.0, 1)
        residue = round(input_weight - output_weight, 1)
        output_material = output_material or random.choice(["PET Flakes", "HDPE Pellets", "Baled Cardboard", "Baled Aluminum", "Crushed Glass", "Shredded Steel", "Compost", "Tire Crumb", "Paper Pulp", "E-Waste Fractions"])
        run_date = date.today() - timedelta(days=random.randint(0, 10))
        return {
            "run_id": f"prun_{secrets.token_hex(4)}",
            "run_number": f"RUN-{run_date.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("center_name") or center.get("name"),
            "batch_id": batch.get("batch_id"),
            "batch_number": batch.get("batch_number"),
            "input_material": batch.get("material"),
            "input_weight_kg": round(input_weight, 1),
            "output_material": output_material,
            "output_weight_kg": output_weight,
            "residue_weight_kg": residue,
            "yield_percent": yield_percent,
            "residue_percent": round(residue * 100.0 / max(1.0, input_weight), 1),
            "residue_destination": random.choice(["Landfill", "Waste-to-energy", "Composting", "Further sorting", "Hazardous disposal"]),
            "processing_line": random.choice(["Line 1", "Line 2", "Line 3", "Optical Sorter 1", "Shredder 1", "Balers"]),
            "run_date": run_date.isoformat(),
            "start_time": random.choice(["07:00", "08:00", "09:00", "13:00", "14:00"]),
            "duration_hours": round(random.uniform(1, 12), 1),
            "operator": self._person(),
            "energy_kwh": round(random.uniform(50, 8000), 1),
            "water_liters": round(random.uniform(0, 12000), 1),
            "machine_hours": round(random.uniform(1, 10), 1),
            "downtime_minutes": random.randint(0, 120),
            "quality_grade": random.choice(["A", "A", "B", "C"]),
            "quality_checks_passed": random.choice([True, True, True, False]),
            "processing_cost": round(random.uniform(200, 25000), 2),
            "output_value": round(output_weight / 1000.0 * random.uniform(200, 5000), 2),
            "currency": "SAR",
            "status": status or random.choice(["planned", "in_progress", "running", "completed", "completed", "completed", "paused", "failed"]),
            "notes": random.choice(["", "Smooth run", "Minor jam cleared", "High residue due to contamination", "Output stored in Warehouse 2"]),
        }

    @keyword("Generate Commodity Sale")
    def generate_commodity_sale(self, center=None, product=None, weight_tons=None, buyer=None, status=None):
        """Generates a sale of recycled commodities with price, transport, VAT and revenue.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``weight_tons`` (default ``None``): Optional weight in metric tons.
        - ``buyer`` (default ``None``): Optional commodity buyer override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``sale_id``, ``sale_number``, ``center_id``, ``center_name``, ``product``, ``grade``, ``weight_tons``, ``price_per_ton``, ``subtotal``, ``transport_cost``, ``discount``, ``vat``, ``total``, ``currency``, ``buyer_name``, ``buyer_type``, ``destination_country``, ``incoterm``, ``port_of_loading``, ``delivery_term``, ``sale_date``, ``delivery_date``, ``invoice_number``, ``payment_terms``, ``payment_status``, ``shipping_containers``, ``certificate_of_recycling``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Commodity Sale |
        """
        center = center or self.generate_recycling_center()
        product = product or random.choice(["PET Flakes", "HDPE Pellets", "Baled Cardboard", "Baled Aluminum", "Shredded Steel", "Crushed Glass", "Tire Crumb", "Paper Pulp", "E-Waste Fractions", "Compost"])
        weight = round(float(weight_tons), 2) if weight_tons is not None else round(random.uniform(5, 500), 2)
        price_per_ton = round(random.uniform(250, 6500), 2)
        subtotal = round(weight * price_per_ton, 2)
        vat = round(subtotal * 0.15, 2)
        transport = round(random.uniform(0, 15000), 2)
        today = date.today() - timedelta(days=random.randint(0, 15))
        buyer = buyer or random.choice(["Gulf Recycling Export", "Saudi Packaging Co.", "Metal Foundry Co.", "Paper Mill Arabia", "Plastic Converters", "Export Buyer - Asia", "Local Manufacturer"])
        return {
            "sale_id": f"rcsl_{secrets.token_hex(5)}",
            "sale_number": f"RS-{today.year}-{random.randint(10000, 99999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("center_name") or center.get("name"),
            "product": product,
            "grade": random.choice(["A", "A", "B", "C"]),
            "weight_tons": weight,
            "price_per_ton": price_per_ton,
            "subtotal": subtotal,
            "transport_cost": transport,
            "discount": round(subtotal * random.choice([0.0, 0.0, 0.02, 0.05]), 2),
            "vat": vat,
            "total": round(subtotal - round(subtotal * random.choice([0.0, 0.02]), 2) + transport + vat, 2),
            "currency": "SAR",
            "buyer_name": buyer,
            "buyer_type": random.choice(["Domestic", "Export", "Trading Company", "Manufacturer", "Broker"]),
            "destination_country": random.choice(["Saudi Arabia", "Saudi Arabia", "UAE", "India", "China", "Turkey", "Egypt", "Vietnam", "Pakistan"]),
            "incoterm": random.choice(["EXW", "FOB", "CIF", "DAP", "DDP"]),
            "port_of_loading": random.choice(["Jeddah Islamic Port", "Dammam Port", "Yanbu Port", "Riyadh Dry Port"]),
            "delivery_term": random.choice(["Buyer pickup", "Seller delivery", "Export container", "Bulk vessel", "Rail"]),
            "sale_date": today.isoformat(),
            "delivery_date": (today + timedelta(days=random.choice([1, 3, 7, 14, 30]))).isoformat(),
            "invoice_number": f"RI-{today.year}-{random.randint(100000, 999999)}",
            "payment_terms": random.choice(["Prepaid", "Net 15", "Net 30", "50% advance", "Letter of Credit"]),
            "payment_status": random.choice(["paid", "paid", "partial", "pending", "overdue"]),
            "shipping_containers": int(weight / random.uniform(18, 28)) if weight > 20 and random.random() < 0.6 else 0,
            "certificate_of_recycling": random.choice([True, True, False]),
            "status": status or random.choice(["draft", "confirmed", "dispatched", "delivered", "delivered", "completed", "cancelled"]),
            "notes": random.choice(["", "Buyer requested monthly supply", "High quality bales", "Includes sustainability certificate", "Export documents prepared"]),
        }

    @keyword("Generate Recycling Report")
    def generate_recycling_report(self, center=None, period_days=None, report_date=None):
        """Generates a recycling performance report with intake, output, diversion rate and revenue.

        Arguments:
        - ``center`` (default ``None``): Optional recycling center dictionary used to link fields.
        - ``period_days`` (default ``None``): Optional number of days covered by the report.
        - ``report_date`` (default ``None``): Optional report date override (ISO date).

        Returns:
        Dictionary with keys: ``report_id``, ``report_number``, ``center_id``, ``center_name``, ``city``, ``period_start``, ``period_end``, ``period_days``, ``intake_tons``, ``recycled_tons``, ``residue_tons``, ``compost_tons``, ``diversion_rate_percent``, ``recycling_rate_percent``, ``contamination_rate_percent``, ``material_mix_percent``, ``pickups_completed``, ``pickups_missed``, ``energy_kwh``, ``water_liters``, ``fuel_liters``, ``co2_avoided_tons``, ``revenue``, ``operating_cost``, ``profit``, ``currency``, ``staff_hours``, ``safety_incidents``, ``landfill_cost_saved``, ``customer_participation``, ``status``.

        Example:
        | ${result}= | Generate Recycling Report |
        """
        center = center or self.generate_recycling_center()
        days = int(period_days) if period_days is not None else random.choice([1, 7, 30, 90, 365])
        end = date.fromisoformat(str(report_date)[:10]) if report_date else date.today()
        start = end - timedelta(days=max(1, days))
        intake = round(float(center.get("capacity_tons_day", 100)) * days * random.uniform(0.4, 0.95), 1)
        diversion = round(random.uniform(45, 95), 1)
        recycled = round(intake * diversion / 100.0, 1)
        residue = round(intake - recycled, 1)
        material_mix = {}
        remaining = 100.0
        mats = random.sample(center.get("accepted_materials", self.MATERIALS), k=min(5, len(center.get("accepted_materials", self.MATERIALS))))
        for index, material in enumerate(mats):
            share = round(remaining if index == len(mats) - 1 else random.uniform(5, max(6, remaining / 2)), 1)
            material_mix[material] = share
            remaining = max(0.0, round(remaining - share, 1))
        revenue = round(recycled * random.uniform(150, 2500), 2)
        operating_cost = round(revenue * random.uniform(0.55, 0.85), 2)
        return {
            "report_id": f"rrpt_{secrets.token_hex(4)}",
            "report_number": f"RR-{end.year}-{random.randint(1000, 9999)}",
            "center_id": center.get("center_id"),
            "center_name": center.get("name"),
            "city": center.get("city"),
            "period_start": start.isoformat(),
            "period_end": end.isoformat(),
            "period_days": days,
            "intake_tons": intake,
            "recycled_tons": recycled,
            "residue_tons": residue,
            "compost_tons": round(intake * random.uniform(0.0, 0.15), 1),
            "diversion_rate_percent": diversion,
            "recycling_rate_percent": round(random.uniform(55, 95), 1),
            "contamination_rate_percent": round(random.uniform(2, 18), 1),
            "material_mix_percent": material_mix,
            "pickups_completed": random.randint(10, max(11, days * 50)),
            "pickups_missed": random.randint(0, max(1, days // 5)),
            "energy_kwh": round(random.uniform(100, 500000), 1),
            "water_liters": round(random.uniform(0, 800000), 1),
            "fuel_liters": round(random.uniform(100, 50000), 1),
            "co2_avoided_tons": round(recycled * random.uniform(0.5, 3.0), 1),
            "revenue": revenue,
            "operating_cost": operating_cost,
            "profit": round(revenue - operating_cost, 2),
            "currency": "SAR",
            "staff_hours": round(random.uniform(50, days * 300), 1),
            "safety_incidents": random.randint(0, 2),
            "landfill_cost_saved": round(recycled * random.uniform(80, 350), 2),
            "customer_participation": random.randint(50, 50000),
            "status": random.choice(["draft", "preliminary", "final", "final", "submitted", "approved"]),
        }
