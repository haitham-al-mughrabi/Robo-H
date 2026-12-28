import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class MovingCompanyDataGenerator:
    """
    Robot Framework library for moving/relocation test data: moving quotes,
    jobs, crews, trucks, packing inventories, storage and damage claims.

    Examples:
    | ${quote}= | Generate Moving Quote | move_type="House Move" |
    | ${job}= | Generate Moving Job | quote=${quote} |
    | ${inventory}= | Generate Packing Inventory | job=${job} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    MOVE_TYPES = ["Studio Move", "1-Bedroom House Move", "2-Bedroom House Move", "3-Bedroom House Move", "Villa Move", "Office Move", "Storage Move", "Single Item Delivery", "Piano Move", "International Move"]
    SERVICE_LEVELS = ["Basic Transport", "Standard Packing", "Full Packing & Unpacking", "Premium White-Glove", "Fragile-Only Packing", "Storage + Delivery"]
    TRUCK_TYPES = ["Small Van", "1-Ton Pickup", "3-Ton Truck", "7-Ton Truck", "10-Ton Truck", "Container 20ft", "Container 40ft"]
    ROOM_TYPES = ["Living Room", "Master Bedroom", "Bedroom 2", "Kitchen", "Dining Room", "Office", "Bathroom", "Storage Room", "Balcony", "Garage"]
    ITEM_CATEGORIES = ["Furniture", "Appliances", "Electronics", "Boxes", "Fragile", "Clothing", "Kitchenware", "Documents", "Decorative", "Sports Equipment"]
    BOX_TYPES = ["Small Box", "Medium Box", "Large Box", "Wardrobe Box", "TV Box", "Mirror Box", "Book Box", "Fragile Box", "Bike Box", "Mattress Bag"]
    JOB_STATUSES = ["scheduled", "scheduled", "confirmed", "crew_assigned", "loading", "in_transit", "unloading", "completed", "completed", "cancelled", "rescheduled"]
    CLAIM_TYPES = ["Scratched furniture", "Broken item", "Dented appliance", "Water damage", "Lost box", "Torn sofa", "Cracked screen", "Delayed delivery", "Wrong item delivered"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]
    COMPANIES = ["Saudi Movers", "Al Noor Moving", "Gulf Relocation", "Speedy Move KSA", "Desert Movers", "Royal Movers", "City Moving Co."]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(MovingCompanyDataGenerator.FIRST_NAMES)} {random.choice(MovingCompanyDataGenerator.LAST_NAMES)}"

    @keyword("Get Moving Types")
    def get_moving_types(self):
        """Returns supported move types.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Moving Types |
        """
        return list(self.MOVE_TYPES)

    @keyword("Get Moving Service Levels")
    def get_moving_service_levels(self):
        """Returns supported moving service levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Moving Service Levels |
        """
        return list(self.SERVICE_LEVELS)

    @keyword("Generate Moving Quote")
    def generate_moving_quote(self, customer_name=None, move_type=None, origin_city=None, destination_city=None, move_days_from_now=None, status=None):
        """Generates a moving quote with route, rooms, volume, packing, price and validity.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``move_type`` (default ``None``): Optional move type override.
        - ``origin_city`` (default ``None``): Optional origin city override.
        - ``destination_city`` (default ``None``): Optional destination city override.
        - ``move_days_from_now`` (default ``None``): Optional day offset from today for the move date.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``quote_id``, ``quote_number``, ``customer_name``, ``customer_phone``, ``customer_email``, ``move_type``, ``service_level``, ``origin_city``, ``origin_address``, ``origin_floor``, ``origin_elevator``, ``destination_city``, ``destination_address``, ``destination_floor``, ``destination_elevator``, ``move_date``, ``preferred_start_time``, ``rooms_count``, ``rooms``, ``volume_cbm``, ``weight_estimate_kg``, ``distance_km``, ``packing_option``, ``packing_materials``, ``truck_type``, ``crew_size``, ``base_transport``, ``packing_cost``, ``labor_cost``, ``subtotal``, ``discount``, ``vat``, ``total``, ``deposit_percent``, ``currency``, ``includes_insurance``, ``insurance_coverage``, ``extra_services``, ``issue_date``, ``valid_until``, ``validity_days``, ``status``, ``sales_rep``, ``notes``.

        Example:
        | ${result}= | Generate Moving Quote |
        """
        customer_name = customer_name or self._person()
        move_type = move_type or random.choice(self.MOVE_TYPES)
        if move_type not in self.MOVE_TYPES:
            move_type = "2-Bedroom House Move"
        origin_city = origin_city or random.choice(self.CITIES)
        destination_city = destination_city or random.choice(self.CITIES)
        move_day = date.today() + timedelta(days=int(move_days_from_now) if move_days_from_now is not None else random.choice([1, 2, 3, 7, 14, 21, 30]))
        rooms = {"Studio Move": 1, "1-Bedroom House Move": 2, "2-Bedroom House Move": 3, "3-Bedroom House Move": 4, "Villa Move": 7, "Office Move": random.randint(2, 12), "Storage Move": random.randint(1, 4), "Single Item Delivery": 0, "Piano Move": 0, "International Move": random.randint(2, 6)}.get(move_type, 3)
        volume = round(random.uniform(15, 120) if move_type != "Single Item Delivery" else random.uniform(1, 8), 1)
        distance = 0 if origin_city == destination_city else round(random.uniform(15, 900), 1)
        packing_option = random.choice(["None", "Fragile only", "Full packing", "Partial packing"])
        base_price = round(volume * random.uniform(35, 95) + distance * random.uniform(2, 6) + rooms * random.uniform(150, 400), 2)
        packing_cost = round(random.uniform(0, 2500), 2) if packing_option != "None" else 0.0
        labor_cost = round(rooms * random.uniform(150, 450), 2)
        subtotal = round(base_price + packing_cost + labor_cost, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        validity = random.choice([3, 5, 7, 14])
        return {
            "quote_id": f"mvq_{secrets.token_hex(4)}",
            "quote_number": f"MQ-{date.today().year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name,
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "customer_email": f"move_{secrets.token_hex(3)}@example.sa",
            "move_type": move_type,
            "service_level": random.choice(self.SERVICE_LEVELS),
            "origin_city": origin_city,
            "origin_address": f"{random.choice(['Olaya Street', 'King Fahd Road', 'Tahlia Street'])}, {origin_city}",
            "origin_floor": random.randint(0, 12),
            "origin_elevator": random.choice([True, True, False]),
            "destination_city": destination_city,
            "destination_address": f"{random.choice(['King Fahd Road', 'Corniche Road', 'Al Malqa Street'])}, {destination_city}",
            "destination_floor": random.randint(0, 12),
            "destination_elevator": random.choice([True, True, False]),
            "move_date": move_day.isoformat(),
            "preferred_start_time": random.choice(["07:00", "08:00", "09:00", "10:00", "13:00", "15:00"]),
            "rooms_count": rooms,
            "rooms": random.sample(self.ROOM_TYPES, k=min(max(1, rooms), len(self.ROOM_TYPES))),
            "volume_cbm": volume,
            "weight_estimate_kg": round(volume * random.uniform(100, 250), 1),
            "distance_km": distance,
            "packing_option": packing_option,
            "packing_materials": random.sample(["Small boxes", "Medium boxes", "Wardrobe boxes", "Bubble wrap", "Stretch wrap", "Mattress bags", "Packing tape"], k=random.randint(1, 5)) if packing_option != "None" else [],
            "truck_type": random.choice(self.TRUCK_TYPES),
            "crew_size": random.randint(2, 6),
            "base_transport": base_price,
            "packing_cost": packing_cost,
            "labor_cost": labor_cost,
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": round(subtotal - discount + vat, 2),
            "deposit_percent": random.choice([0, 20, 25, 30]),
            "currency": "SAR",
            "includes_insurance": random.choice([True, True, False]),
            "insurance_coverage": round(random.uniform(1000, 100000), 2),
            "extra_services": random.sample(["Furniture dismantling", "Furniture reassembly", "TV mounting", "Storage 1 month", "Cleaning service", "Old home collection"], k=random.randint(0, 3)),
            "issue_date": date.today().isoformat(),
            "valid_until": (date.today() + timedelta(days=validity)).isoformat(),
            "validity_days": validity,
            "status": status or random.choice(["draft", "sent", "sent", "accepted", "accepted", "rejected", "expired"]),
            "sales_rep": self._person(),
            "notes": random.choice(["", "Customer to decide date", "Price valid for off-peak date", "Includes basic packing", "Third floor walk-up - stair fee applies"]),
        }

    @keyword("Generate Moving Job")
    def generate_moving_job(self, quote=None, customer_name=None, move_type=None, origin_city=None, destination_city=None, days_from_now=None, status=None):
        """Generates a moving job with schedule, crew, truck, steps, payment and status.

        Arguments:
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``move_type`` (default ``None``): Optional move type override.
        - ``origin_city`` (default ``None``): Optional origin city override.
        - ``destination_city`` (default ``None``): Optional destination city override.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``job_id``, ``job_number``, ``quote_id``, ``quote_number``, ``customer_name``, ``customer_phone``, ``move_type``, ``service_level``, ``move_date``, ``start_time``, ``estimated_duration_hours``, ``origin_city``, ``origin_address``, ``origin_floor``, ``origin_elevator``, ``destination_city``, ``destination_address``, ``destination_floor``, ``destination_elevator``, ``truck_type``, ``truck_plate``, ``crew_size``, ``crew_lead``, ``crew_members``, ``volume_cbm``, ``weight_estimate_kg``, ``boxes_count``, ``special_items``, ``total``, ``deposit_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``loading_complete``, ``in_transit``, ``unloading_complete``, ``customer_signoff``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Moving Job |
        """
        quote = quote or self.generate_moving_quote(customer_name=customer_name, move_type=move_type, origin_city=origin_city, destination_city=destination_city)
        move_day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 1, 2, 3, 5, 7]))
        start_hour = random.choice([7, 8, 9, 10, 13, 15])
        duration = random.choice([3, 4, 5, 6, 8, 10, 12])
        city = quote.get("origin_city", random.choice(self.CITIES))
        return {
            "job_id": f"mvj_{secrets.token_hex(5)}",
            "job_number": f"MJ-{move_day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "quote_id": quote.get("quote_id"),
            "quote_number": quote.get("quote_number"),
            "customer_name": customer_name or quote.get("customer_name"),
            "customer_phone": quote.get("customer_phone", f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}"),
            "move_type": quote.get("move_type", random.choice(self.MOVE_TYPES)),
            "service_level": quote.get("service_level", random.choice(self.SERVICE_LEVELS)),
            "move_date": move_day.isoformat(),
            "start_time": f"{start_hour:02d}:00",
            "estimated_duration_hours": duration,
            "origin_city": city,
            "origin_address": quote.get("origin_address") or f"{random.choice(['Olaya Street', 'King Fahd Road'])}, {city}",
            "origin_floor": quote.get("origin_floor", random.randint(0, 10)),
            "origin_elevator": quote.get("origin_elevator", True),
            "destination_city": quote.get("destination_city", random.choice(self.CITIES)),
            "destination_address": quote.get("destination_address") or f"{random.choice(['King Fahd Road', 'Corniche Road'])}, {quote.get('destination_city', random.choice(self.CITIES))}",
            "destination_floor": quote.get("destination_floor", random.randint(0, 10)),
            "destination_elevator": quote.get("destination_elevator", True),
            "truck_type": quote.get("truck_type", random.choice(self.TRUCK_TYPES)),
            "truck_plate": f"{random.randint(1000, 9999)} {random.choice(['أ', 'ب', 'ج', 'د'])}",
            "crew_size": quote.get("crew_size", random.randint(2, 5)),
            "crew_lead": self._person(),
            "crew_members": [self._person() for _ in range(random.randint(1, 4))],
            "volume_cbm": quote.get("volume_cbm", round(random.uniform(10, 60), 1)),
            "weight_estimate_kg": quote.get("weight_estimate_kg", round(random.uniform(1000, 12000), 1)),
            "boxes_count": random.randint(5, 80),
            "special_items": random.sample(["Piano", "Safe", "Fridge", "Washing machine", "Large TV", "Aquarium", "Artwork", "Antique wardrobe", "Exercise machine", "Mirror"], k=random.randint(0, 3)),
            "total": float(quote.get("total", round(random.uniform(800, 8000), 2))),
            "deposit_paid": round(float(quote.get("total", 2000)) * 0.3, 2),
            "balance_due": round(float(quote.get("total", 2000)) * 0.7, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Bank Transfer", "Credit Card"]),
            "payment_status": random.choice(["deposit_paid", "deposit_paid", "paid", "pending"]),
            "loading_complete": random.choice([True, False]),
            "in_transit": random.choice([True, False]),
            "unloading_complete": random.choice([True, False]),
            "customer_signoff": random.choice([True, False]),
            "status": status or random.choice(self.JOB_STATUSES),
            "notes": random.choice(["", "Elevator reserved at destination", "Fragile boxes labeled", "Road access limited", "Customer will direct crew"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 200))),
        }

    @keyword("Generate Moving Crew")
    def generate_moving_crew(self, crew_lead=None, size=None, city=None, availability=None):
        """Generates a moving crew with roles, certifications, equipment and rating.

        Arguments:
        - ``crew_lead`` (default ``None``): Optional crew lead name override.
        - ``size`` (default ``None``): Optional size override or crew size depending on the keyword.
        - ``city`` (default ``None``): Optional city name override.
        - ``availability`` (default ``None``): Optional availability status override.

        Returns:
        Dictionary with keys: ``crew_id``, ``crew_name``, ``crew_lead``, ``members_count``, ``members``, ``city``, ``branch``, ``vehicle``, ``equipment``, ``languages``, ``rating``, ``jobs_completed``, ``on_time_percent``, ``daily_capacity``, ``availability``, ``phone``, ``status``.

        Example:
        | ${result}= | Generate Moving Crew |
        """
        lead = crew_lead or self._person()
        count = int(size) if size is not None else random.randint(2, 6)
        members = [{"name": lead, "role": "Crew Lead", "experience_years": random.randint(2, 15), "drivers_license": True, "training": random.sample(["Furniture wrapping", "Heavy lifting", "Piano handling", "Fragile packing", "First aid"], k=random.randint(1, 3))}]
        for _ in range(max(0, count - 1)):
            members.append({"name": self._person(), "role": random.choice(["Mover", "Driver", "Packer", "Senior Mover", "Helper"]), "experience_years": random.randint(0, 10), "drivers_license": random.choice([True, False]), "training": random.sample(["Furniture wrapping", "Heavy lifting", "Fragile packing", "First aid"], k=random.randint(0, 2))})
        return {
            "crew_id": f"mvc_{secrets.token_hex(4)}",
            "crew_name": f"Crew {random.choice(['A', 'B', 'C', 'D', 'E'])}{random.randint(1, 20)}",
            "crew_lead": lead,
            "members_count": len(members),
            "members": members,
            "city": city or random.choice(self.CITIES),
            "branch": random.choice(["Riyadh Main", "Jeddah Branch", "Dammam Branch", "Khobar Branch", "Makkah Branch"]),
            "vehicle": random.choice(self.TRUCK_TYPES),
            "equipment": random.sample(["Trolleys", "Moving straps", "Blankets", "Furniture dollies", "Piano skates", "Tool kit", "Carpet protectors", "Shrink wrap"], k=random.randint(3, 6)),
            "languages": random.sample(["Arabic", "English", "Urdu", "Hindi"], k=random.randint(1, 2)),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "jobs_completed": random.randint(10, 2000),
            "on_time_percent": round(random.uniform(85, 100), 1),
            "daily_capacity": random.randint(1, 4),
            "availability": availability or random.choice(["available", "available", "busy", "on_job", "off_duty", "on_leave"]),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "status": random.choice(["active", "active", "active", "training", "inactive"]),
        }

    @keyword("Generate Packing Inventory")
    def generate_packing_inventory(self, job=None, items_count=None, status=None):
        """Generates a packing inventory with item list, condition, boxes, value and fragile flags.

        Arguments:
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``inventory_id``, ``inventory_number``, ``job_id``, ``job_number``, ``customer_name``, ``created_date``, ``created_by``, ``items``, ``items_count``, ``fragile_items``, ``boxes_count``, ``furniture_pieces``, ``declared_value``, ``currency``, ``valuation_method``, ``photos_count``, ``signature_obtained``, ``status``.

        Example:
        | ${result}= | Generate Packing Inventory |
        """
        job = job or self.generate_moving_job()
        count = int(items_count) if items_count is not None else random.randint(5, 25)
        items = []
        total_value = 0.0
        items_pool = [
            ("Sofa 3-seater", "Furniture", 2500), ("Dining Table", "Furniture", 1800), ("Refrigerator", "Appliances", 3200),
            ("Washing Machine", "Appliances", 2200), ("55 inch TV", "Electronics", 2800), ("Bed Frame", "Furniture", 1500),
            ("Mattress", "Furniture", 1200), ("Wardrobe", "Furniture", 2000), ("Desk", "Furniture", 900),
            ("Books Box", "Boxes", 150), ("Kitchen Box", "Kitchenware", 400), ("Clothes Box", "Clothing", 300),
            ("Mirror", "Fragile", 600), ("Glass Table", "Fragile", 1400), ("Artwork Frame", "Decorative", 1000),
        ]
        for index in range(count):
            name, category, base_value = random.choice(items_pool)
            qty = random.randint(1, 3)
            value = round(base_value * qty * random.uniform(0.8, 1.2), 2)
            total_value += value
            items.append({
                "item_number": index + 1,
                "item_name": name,
                "category": category,
                "quantity": qty,
                "condition_before": random.choice(["Excellent", "Good", "Fair", "Scratched", "Old"]),
                "condition_after": random.choice([None, "Excellent", "Good", "Scratched", "Dented"]),
                "fragile": category in ("Fragile", "Electronics") or random.choice([False, True]),
                "box_type": random.choice(self.BOX_TYPES) if category in ("Boxes", "Clothing", "Kitchenware") else random.choice([None, "Furniture blanket", "Shrink wrap", "Custom crate"]),
                "room": random.choice(self.ROOM_TYPES),
                "barcode": f"MV-{random.randint(10000000, 99999999)}",
                "declared_value": value,
                "high_value": value > 2000,
                "requires_dismantling": category == "Furniture" and random.choice([False, True]),
                "notes": random.choice(["", "Fragile", "Handle with care", "High value", "Dismantle legs", "Keep upright"]),
            })
        return {
            "inventory_id": f"mvinv_{secrets.token_hex(4)}",
            "inventory_number": f"INV-{random.randint(100000, 999999)}",
            "job_id": job.get("job_id"),
            "job_number": job.get("job_number"),
            "customer_name": job.get("customer_name"),
            "created_date": date.today().isoformat(),
            "created_by": self._person(),
            "items": items,
            "items_count": len(items),
            "fragile_items": sum(1 for item in items if item["fragile"]),
            "boxes_count": sum(item["quantity"] for item in items if item["category"] in ("Boxes", "Clothing", "Kitchenware")),
            "furniture_pieces": sum(item["quantity"] for item in items if item["category"] == "Furniture"),
            "declared_value": round(total_value, 2),
            "currency": "SAR",
            "valuation_method": random.choice(["Customer declared", "Company estimate", "Previous purchase", "Replacement value"]),
            "photos_count": random.randint(0, 30),
            "signature_obtained": random.choice([True, True, False]),
            "status": status or random.choice(["draft", "completed", "completed", "reviewed", "approved", "disputed"]),
        }

    @keyword("Generate Moving Storage Unit")
    def generate_storage_unit(self, unit_size=None, city=None, member=None, status=None):
        """Generates a storage unit with size, climate control, access, price and occupancy.

        Arguments:
        - ``unit_size`` (default ``None``): Optional storage unit size override (for example ``10x10 ft``).
        - ``city`` (default ``None``): Optional city name override.
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``unit_id``, ``unit_code``, ``facility``, ``city``, ``size``, ``area_sqm``, ``climate_controlled``, ``temperature_c``, ``humidity_percent``, ``floor_level``, ``drive_up_access``, ``elevator``, ``loading_dock``, ``alarm``, ``cctv``, ``access_type``, ``access_hours``, ``monthly_price``, ``annual_discount_percent``, ``deposit``, ``occupancy``, ``current_member_id``, ``current_rental_end``, ``currency``, ``status``.

        Example:
        | ${result}= | Generate Moving Storage Unit |
        """
        size = random.choice(["5x5 ft", "5x10 ft", "10x10 ft", "10x15 ft", "10x20 ft", "20x20 ft", "25x30 ft"]) if not unit_size else str(unit_size)
        occupied = random.choice([True, True, False])
        price = {"5x5 ft": 250, "5x10 ft": 400, "10x10 ft": 750, "10x15 ft": 1100, "10x20 ft": 1400, "20x20 ft": 2600, "25x30 ft": 4200}.get(size, 800)
        return {
            "unit_id": f"stg_{secrets.token_hex(4)}",
            "unit_code": f"SU-{random.choice(['A', 'B', 'C', 'D', 'E'])}{random.randint(1, 99):02d}",
            "facility": random.choice(["Al Noor Secure Storage", "Riyadh Self Storage", "Gulf Storage Co.", "City Storage Units", "Desert Vault"]),
            "city": city or random.choice(self.CITIES),
            "size": size,
            "area_sqm": round(float(size.split("x")[0]) * 0.3 * float(size.split("x")[1].split()[0]) * 0.3, 1),
            "climate_controlled": random.choice([True, True, False]),
            "temperature_c": round(random.uniform(18, 26), 1),
            "humidity_percent": random.randint(35, 60),
            "floor_level": random.choice(["Ground Floor", "1st Floor", "2nd Floor", "Basement", "Drive-up"]),
            "drive_up_access": random.choice([True, False]),
            "elevator": random.choice([True, True, False]),
            "loading_dock": random.choice([True, False]),
            "alarm": True,
            "cctv": True,
            "access_type": random.choice(["Keypad code", "Keycard", "App unlock", "Padlock + gate code"]),
            "access_hours": random.choice(["24/7", "06:00-23:00", "07:00-22:00"]),
            "monthly_price": float(price),
            "annual_discount_percent": random.choice([0, 5, 10, 15, 20]),
            "deposit": round(float(price) * random.choice([0, 0.5, 1.0]), 2),
            "occupancy": "occupied" if occupied else "vacant",
            "current_member_id": f"mvm_{secrets.token_hex(3)}" if occupied else None,
            "current_rental_end": (date.today() + timedelta(days=random.randint(1, 180))).isoformat() if occupied else None,
            "currency": "SAR",
            "status": status or ("occupied" if occupied else random.choice(["vacant", "vacant", "vacant", "reserved", "maintenance", "blocked"])),
        }

    @keyword("Generate Moving Damage Claim")
    def generate_moving_damage_claim(self, job=None, customer_name=None, claim_type=None, amount=None, status=None):
        """Generates a moving damage claim with item, evidence, compensation, adjuster and status.

        Arguments:
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``claim_type`` (default ``None``): Optional damage claim type override.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``claim_id``, ``claim_number``, ``job_id``, ``job_number``, ``customer_name``, ``customer_phone``, ``claim_type``, ``description``, ``item_description``, ``occurred_date``, ``reported_date``, ``claimed_amount``, ``approved_amount``, ``deductible``, ``payable_amount``, ``currency``, ``photos_count``, ``receipts_provided``, ``inventory_item_reference``, ``insurance_claim``, ``adjuster_name``, ``assessment_date``, ``root_cause``, ``liability_accepted``, ``resolution``, ``payment_method``, ``payment_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Moving Damage Claim |
        """
        job = job or self.generate_moving_job()
        claim_type = claim_type or random.choice(self.CLAIM_TYPES)
        if claim_type not in self.CLAIM_TYPES:
            claim_type = random.choice(self.CLAIM_TYPES)
        claimed = round(float(amount), 2) if amount is not None else round(random.uniform(100, 15000), 2)
        occurred = date.today() - timedelta(days=random.randint(1, 30))
        approved = random.choice([claimed, claimed * 0.5, claimed * 0.75, 0.0])
        return {
            "claim_id": f"mvclm_{secrets.token_hex(4)}",
            "claim_number": f"MC-{occurred.year}-{random.randint(10000, 99999)}",
            "job_id": job.get("job_id"),
            "job_number": job.get("job_number"),
            "customer_name": customer_name or job.get("customer_name"),
            "customer_phone": job.get("customer_phone", f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}"),
            "claim_type": claim_type,
            "description": f"{claim_type} reported after move on {job.get('move_date', date.today().isoformat())}.",
            "item_description": random.choice(["6-seater sofa", "Dining table", "Bedroom wardrobe", "TV 65 inch", "Washing machine", "Glass coffee table", "Antique mirror", "Box of kitchenware"]),
            "occurred_date": occurred.isoformat(),
            "reported_date": (occurred + timedelta(days=random.randint(0, 7))).isoformat(),
            "claimed_amount": claimed,
            "approved_amount": round(approved, 2),
            "deductible": round(random.uniform(0, 500), 2),
            "payable_amount": round(max(0.0, approved - random.uniform(0, 500)), 2),
            "currency": "SAR",
            "photos_count": random.randint(0, 12),
            "receipts_provided": random.choice([True, True, False]),
            "inventory_item_reference": f"MV-{random.randint(10000000, 99999999)}",
            "insurance_claim": random.choice([True, False]),
            "adjuster_name": self._person(),
            "assessment_date": (occurred + timedelta(days=random.randint(1, 10))).isoformat(),
            "root_cause": random.choice(["Improper packing", "Loading error", "Transit movement", "Unloading accident", "Fragile item mishandled", "Pre-existing damage", "Customer packing"]),
            "liability_accepted": approved > 0 and random.choice([True, False]),
            "resolution": random.choice(["Cash compensation", "Repair arranged", "Replacement", "Partial refund", "Claim rejected"]) if approved > 0 or random.random() < 0.5 else "Pending review",
            "payment_method": random.choice(["Bank Transfer", "Cheque", "Mada", "Cash"]) if approved > 0 else None,
            "payment_date": (occurred + timedelta(days=random.randint(7, 30))).isoformat() if approved > 0 and random.random() < 0.5 else None,
            "status": status or random.choice(["submitted", "under_review", "assessment", "approved", "partially_approved", "paid", "rejected", "closed"]),
            "notes": random.choice(["", "Customer provided photos", "Inventory condition confirms pre-existing scratch", "Repair quote pending", "Settlement agreed"]),
        }
