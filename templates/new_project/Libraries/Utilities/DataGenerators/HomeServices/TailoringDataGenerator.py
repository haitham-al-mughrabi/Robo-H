import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class TailoringDataGenerator:
    """
    Robot Framework library for tailoring/alterations test data: shops, tailors,
    customers, garment orders, measurements, fitting appointments, alteration
    jobs and invoices.

    Examples:
    | ${shop}= | Generate Tailoring Shop | city=Riyadh |
    | ${customer}= | Generate Tailoring Customer | city=Riyadh |
    | ${order}= | Generate Garment Order | customer=${customer} | garment_type=Thobe |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    GARMENT_TYPES = ["Thobe", "Suit Jacket", "Trousers", "Dress Shirt", "Abaya", "Evening Dress", "Wedding Dress", "Skirt", "Coat", "Blazer", "Kandura", "Bisht", "Uniform", "Cushion Cover", "Curtain"]
    FABRIC_TYPES = ["Cotton", "Linen", "Wool", "Silk", "Satin", "Crepe", "Chiffon", "Wool Blend", "Polyester", "Velvet", "Denim", "Tweed", "Cashmere"]
    PATTERNS = ["Plain", "Striped", "Checkered", "Plaid", "Floral", "Embroidered", "Jacquard", "Herringbone", "Pinstripe", "Damask"]
    GARMENT_STYLES = ["Classic", "Slim Fit", "Regular Fit", "Tailored Fit", "Modern", "Traditional", "Mandarin Collar", "French Cuff", "Open Collar", "Embellished"]
    ORDER_STATUSES = ["quoted", "confirmed", "measurement_taken", "cutting", "sewing", "fitting_pending", "alteration", "ready_for_fitting", "ready_for_pickup", "completed", "completed", "cancelled"]
    FITTING_STATUSES = ["scheduled", "scheduled", "confirmed", "completed", "completed", "no_show", "cancelled", "rescheduled"]
    SEWING_METHODS = ["Hand stitched", "Machine stitched", "Hand-finished", "Tailor tacked", "Overlocked"]
    SPECIAL_FINISHES = ["Hand-stitched lapels", "Silk lining", "French seams", "Hand hemming", "Hand buttonholes", "Monogram embroidery", "Decorative piping"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    SHOP_NAMES = ["Al Noor Tailoring", "Riyadh Tailor House", "Bespoke Atelier", "The Tailor's Workshop", "Gulf Tailoring", "Stitch & Style", "Royal Tailoring", "Needle & Thread"]
    COLORS = ["White", "Black", "Navy", "Grey", "Beige", "Brown", "Burgundy", "Green", "Blue", "Cream"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(TailoringDataGenerator.FIRST_NAMES)} {random.choice(TailoringDataGenerator.LAST_NAMES)}"

    @keyword("Get Tailoring Garment Types")
    def get_tailoring_garment_types(self):
        """Returns supported tailoring garment types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Tailoring Garment Types |
        """
        return list(self.GARMENT_TYPES)

    @keyword("Get Tailoring Fabric Types")
    def get_tailoring_fabric_types(self):
        """Returns supported tailoring fabric types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Tailoring Fabric Types |
        """
        return list(self.FABRIC_TYPES)

    @keyword("Generate Tailoring Shop")
    def generate_tailoring_shop(self, name=None, city=None, status=None):
        """Generates a tailoring shop with tailors, machines, specialties, services, hours and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``shop_id``, ``shop_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``opened_year``, ``shop_area_sqm``, ``fitting_rooms``, ``tailors_count``, ``sewing_machines``, ``overlock_machines``, ``embroidery_machine``, ``steam_presses``, ``fabric_cutting_table``, ``fabric_store``, ``fabric_swatches``, ``specialties``, ``fabric_types``, ``services``, ``bespoke``, ``alterations``, ``wedding_specialist``, ``uniform_contracts``, ``rush_available``, ``rush_fee_percent``, ``home_visit``, ``opening_hours``, ``working_days``, ``average_order_value``, ``bespoke_thobe_price``, ``average_turnaround_days``, ``rush_turnaround_days``, ``currency``, ``appointments``, ``walk_ins_welcome``, ``delivery``, ``loyalty_program``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Tailoring Shop |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.SHOP_NAMES)} {city}"
        return {
            "shop_id": f"tshop_{secrets.token_hex(4)}",
            "shop_code": f"TS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"shop_{secrets.token_hex(3)}@tailoring.example.sa",
            "opened_year": random.randint(2005, 2023),
            "shop_area_sqm": round(random.uniform(30, 300), 1),
            "fitting_rooms": random.randint(1, 6),
            "tailors_count": random.randint(2, 15),
            "sewing_machines": random.randint(2, 20),
            "overlock_machines": random.randint(1, 6),
            "embroidery_machine": random.choice([True, True, False]),
            "steam_presses": random.randint(1, 5),
            "fabric_cutting_table": random.choice([True, True, False]),
            "fabric_store": random.choice([True, True, False]),
            "fabric_swatches": random.randint(50, 1500),
            "specialties": random.sample(self.GARMENT_TYPES, k=random.randint(3, 7)),
            "fabric_types": random.sample(self.FABRIC_TYPES, k=random.randint(4, 9)),
            "services": random.sample(["Bespoke Tailoring", "Alterations", "Wedding Dresses", "Uniform Tailoring", "Embroidery", "Fabric Supply", "Fittings", "Rush Orders", "Home Visit", "Curtain Making"], k=random.randint(4, 8)),
            "bespoke": random.choice([True, True, False]),
            "alterations": random.choice([True, True, True]),
            "wedding_specialist": random.choice([False, False, True]),
            "uniform_contracts": random.choice([False, False, True]),
            "rush_available": random.choice([True, True, False]),
            "rush_fee_percent": random.choice([20, 25, 30, 50]),
            "home_visit": random.choice([False, False, True]),
            "opening_hours": random.choice(["09:00-13:00, 16:00-22:00", "09:00-21:00", "10:00-22:00", "08:00-20:00"]),
            "working_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(5, 7)),
            "average_order_value": round(random.uniform(120, 1500), 2),
            "bespoke_thobe_price": round(random.uniform(350, 1800), 2),
            "average_turnaround_days": random.randint(3, 21),
            "rush_turnaround_days": random.randint(1, 5),
            "currency": "SAR",
            "appointments": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([True, True, False]),
            "delivery": random.choice([True, False]),
            "loyalty_program": random.choice([False, True]),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(10, 1400),
            "status": status or random.choice(["open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Known for wedding dresses", "Fast alterations", "Luxury fabrics in stock", "Family business since 2005", "New embroidery machine"]),
        }

    @keyword("Generate Tailor")
    def generate_tailor(self, shop=None, name=None, specialty=None, status=None):
        """Generates a tailor with specialties, experience, languages, rates, workload and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tailor_id``, ``tailor_code``, ``name``, ``gender``, ``shop_id``, ``shop_name``, ``city``, ``phone``, ``email``, ``specialty``, ``specialties``, ``fabric_expertise``, ``experience_years``, ``languages``, ``apprenticeship_years``, ``certifications``, ``hourly_rate``, ``alteration_rate``, ``commission_percent``, ``work_days``, ``shift``, ``orders_active``, ``orders_completed``, ``average_turnaround_days``, ``customer_rating``, ``reviews_count``, ``hand_stitch_skill``, ``pattern_making``, ``embroidery_skill``, ``wedding_experience``, ``availability``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Tailor |
        """
        shop = shop or self.generate_tailoring_shop()
        name = name or self._person()
        specialty = specialty or random.choice(self.GARMENT_TYPES)
        if specialty not in self.GARMENT_TYPES:
            specialty = "Thobe"
        return {
            "tailor_id": f"ttlr_{secrets.token_hex(4)}",
            "tailor_code": f"TLR-{random.randint(1000, 9999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "city": shop.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"tailor_{secrets.token_hex(3)}@tailoring.example.sa",
            "specialty": specialty,
            "specialties": list(dict.fromkeys([specialty] + random.sample(self.GARMENT_TYPES, k=random.randint(2, 4)))),
            "fabric_expertise": random.sample(self.FABRIC_TYPES, k=random.randint(2, 5)),
            "experience_years": random.randint(2, 35),
            "languages": random.sample(["Arabic", "English", "Urdu", "Hindi", "Turkish", "Filipino"], k=random.randint(1, 2)),
            "apprenticeship_years": random.randint(1, 10),
            "certifications": random.sample(["Master Tailor", "Pattern Making Certificate", "Haute Couture Diploma", "Uniform Tailoring Certificate", "First Aid"], k=random.randint(0, 3)),
            "hourly_rate": round(random.uniform(40, 200), 2),
            "alteration_rate": round(random.uniform(50, 400), 2),
            "commission_percent": random.choice([35, 40, 45, 50]),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(4, 6)),
            "shift": random.choice(["Morning", "Afternoon", "Evening", "Full Day"]),
            "orders_active": random.randint(0, 30),
            "orders_completed": random.randint(50, 8000),
            "average_turnaround_days": random.randint(2, 14),
            "customer_rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 600),
            "hand_stitch_skill": random.choice(["excellent", "excellent", "advanced", "intermediate"]),
            "pattern_making": random.choice([True, True, False]),
            "embroidery_skill": random.choice([True, False]),
            "wedding_experience": random.choice([False, False, True]),
            "availability": random.choice(["available", "available", "busy", "on_leave", "retired"]),
            "status": status or random.choice(["active", "active", "active", "apprentice", "on_leave", "inactive"]),
            "notes": random.choice(["", "Expert in thobes", "Fast tailor", "Great with bridal gowns", "Handles alterations", "Trains apprentices"]),
        }

    @keyword("Generate Tailoring Customer")
    def generate_tailoring_customer(self, name=None, city=None, status=None):
        """Generates a tailoring customer with contact, measurements profile, preferences and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_number``, ``name``, ``gender``, ``phone``, ``email``, ``city``, ``district``, ``address``, ``preferred_language``, ``preferred_contact``, ``preferred_fit``, ``preferred_fabrics``, ``preferred_colors``, ``body_type``, ``height_cm``, ``has_saved_measurements``, ``sensitive_skin``, ``allergies``, ``preferred_tailor``, ``orders_count``, ``lifetime_spend``, ``referral_source``, ``wedding_client``, ``corporate_account``, ``loyalty_points``, ``notes``, ``created_at``, ``status``.

        Example:
        | ${result}= | Generate Tailoring Customer |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        return {
            "customer_id": f"tcus_{secrets.token_hex(4)}",
            "customer_number": f"TC-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "female"]),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"customer_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "preferred_language": random.choice(["Arabic", "English", "Urdu"]),
            "preferred_contact": random.choice(["WhatsApp", "Phone", "SMS"]),
            "preferred_fit": random.choice(self.GARMENT_STYLES),
            "preferred_fabrics": random.sample(self.FABRIC_TYPES, k=random.randint(1, 3)),
            "preferred_colors": random.sample(self.COLORS, k=random.randint(1, 3)),
            "body_type": random.choice(["slim", "average", "athletic", "broad", "tall", "petite"]),
            "height_cm": random.randint(145, 198),
            "has_saved_measurements": random.choice([True, True, False]),
            "sensitive_skin": random.choice([False, False, False, True]),
            "allergies": random.choice(["None", "None", "Nickel", "Wool", "Latex"]),
            "preferred_tailor": self._person(),
            "orders_count": random.randint(0, 40),
            "lifetime_spend": round(random.uniform(0, 45000), 2),
            "referral_source": random.choice(["Walk-in", "Friend", "Instagram", "Google", "Wedding planner", "Corporate"]),
            "wedding_client": random.choice([False, False, False, True]),
            "corporate_account": random.choice([False, False, False, True]),
            "loyalty_points": random.randint(0, 1500),
            "notes": random.choice(["", "Prefers slim fit", "Always rushes orders", "Very particular about cuffs", "Bride - wedding in summer", "Needs modest designs"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 700))),
            "status": status or random.choice(["active", "active", "active", "new", "vip", "inactive"]),
        }

    @keyword("Generate Tailoring Measurement")
    def generate_tailoring_measurement(self, customer=None, garment_type=None, tailor=None):
        """Generates a reusable measurement set for a customer garment.

        Arguments:
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``garment_type`` (default ``None``): Optional garment type override; a realistic value is chosen when omitted.
        - ``tailor`` (default ``None``): Optional tailor value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``measurement_id``, ``measurement_number``, ``customer_id``, ``customer_name``, ``customer_gender``, ``garment_type``, ``tailor_id``, ``tailor_name``, ``measured_date``, ``measured_by``, ``fit_preference``, ``height_cm``, ``weight_kg``, ``neck_cm``, ``chest_cm``, ``waist_cm``, ``hip_cm``, ``shoulder_cm``, ``sleeve_length_cm``, ``inseam_cm``, ``outseam_cm``, ``thigh_cm``, ``knee_cm``, ``ankle_cm``, ``back_length_cm``, ``front_length_cm``, ``collar_style``, ``cuff_style``, ``trouser_break``, ``shirt_length_cm``, ``dress_length_cm``, ``posture_notes``, ``alterations_needed``, ``approved``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Tailoring Measurement |
        """
        customer = customer or self.generate_tailoring_customer()
        garment_type = garment_type or random.choice(self.GARMENT_TYPES)
        if garment_type not in self.GARMENT_TYPES:
            garment_type = "Thobe"
        tailor = tailor or self.generate_tailor()
        measured = date.today() - timedelta(days=random.randint(0, 180))
        return {
            "measurement_id": f"tms_{secrets.token_hex(4)}",
            "measurement_number": f"MS-{random.randint(100000, 999999)}",
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_gender": customer.get("gender"),
            "garment_type": garment_type,
            "tailor_id": tailor.get("tailor_id"),
            "tailor_name": tailor.get("name"),
            "measured_date": measured.isoformat(),
            "measured_by": self._person(),
            "fit_preference": random.choice(self.GARMENT_STYLES),
            "height_cm": random.randint(145, 198),
            "weight_kg": random.randint(45, 130),
            "neck_cm": round(random.uniform(32, 48), 1),
            "chest_cm": round(random.uniform(78, 130), 1),
            "waist_cm": round(random.uniform(65, 125), 1),
            "hip_cm": round(random.uniform(82, 135), 1),
            "shoulder_cm": round(random.uniform(38, 55), 1),
            "sleeve_length_cm": round(random.uniform(54, 70), 1),
            "inseam_cm": round(random.uniform(65, 90), 1),
            "outseam_cm": round(random.uniform(90, 120), 1),
            "thigh_cm": round(random.uniform(45, 75), 1),
            "knee_cm": round(random.uniform(35, 55), 1),
            "ankle_cm": round(random.uniform(20, 32), 1),
            "back_length_cm": round(random.uniform(38, 54), 1),
            "front_length_cm": round(random.uniform(38, 54), 1),
            "collar_style": random.choice(["Classic", "Mandarin", "Button-down", "Spread", "Cutaway", "V-neck"]),
            "cuff_style": random.choice(["Single button", "Double button", "French cuff", "No cuff"]),
            "trouser_break": random.choice(["No break", "Slight break", "Medium break", "Full break"]),
            "shirt_length_cm": round(random.uniform(65, 85), 1),
            "dress_length_cm": round(random.uniform(90, 160), 1) if garment_type in ("Evening Dress", "Wedding Dress", "Dress", "Abaya") else None,
            "posture_notes": random.choice(["", "", "Slight forward shoulders", "Left shoulder lower", "Slight sway back", "Broad chest"]),
            "alterations_needed": random.choice(["None", "Shorten sleeves", "Take in waist", "Let out chest", "Shorten hem", "Adjust shoulder"]),
            "approved": random.choice([True, True, False]),
            "notes": random.choice(["", "Customer likes comfortable fit", "No tight collar", "Keep sleeves slightly longer", "Re-measure next order"]),
            "status": random.choice(["draft", "completed", "completed", "approved", "expired"]),
        }

    @keyword("Generate Garment Order")
    def generate_garment_order(self, customer=None, garment_type=None, days_from_now=None, status=None):
        """Generates a tailored garment order with fabric, style, measurements, pricing, due date and status.

        Arguments:
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``garment_type`` (default ``None``): Optional garment type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``customer_id``, ``customer_name``, ``customer_phone``, ``garment_type``, ``quantity``, ``fabric``, ``fabric_pattern``, ``fabric_color``, ``fabric_origin``, ``fabric_meters``, ``fabric_price_per_meter``, ``fabric_cost``, ``customer_supplied_fabric``, ``style``, ``neckline``, ``sleeves``, ``lining``, ``buttons``, ``pockets``, ``embroidery``, ``measurement_id``, ``measurement_used``, ``tailoring_cost``, ``express_fee``, ``subtotal``, ``discount``, ``vat``, ``total``, ``deposit_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``order_date``, ``promised_date``, ``turnaround_days``, ``rush_order``, ``fit_preference``, ``assigned_tailor``, ``fittings_required``, ``fittings_completed``, ``fabric_cut``, ``sewing_started``, ``delivery_method``, ``customer_notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Garment Order |
        """
        customer = customer or self.generate_tailoring_customer()
        garment_type = garment_type or random.choice(self.GARMENT_TYPES)
        if garment_type not in self.GARMENT_TYPES:
            garment_type = "Thobe"
        measurement = self.generate_tailoring_measurement(customer=customer, garment_type=garment_type)
        order_day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-14, 0, 0, 1, 2, 3, 5, 7, 14]))
        fabric = random.choice(self.FABRIC_TYPES)
        fabric_meters = round(random.uniform(1.5, 6.0), 1)
        fabric_price_per_meter = round(random.uniform(25, 450), 2)
        fabric_cost = round(fabric_meters * fabric_price_per_meter, 2)
        tailoring_cost = round(random.uniform(150, 3500), 2)
        express_fee = round(tailoring_cost * 0.25, 2) if random.choice([False, False, True]) else 0.0
        subtotal = round(fabric_cost + tailoring_cost + express_fee, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        deposit = round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2)
        turnaround = random.randint(3, 21)
        return {
            "order_id": f"tord_{secrets.token_hex(5)}",
            "order_number": f"TO-{order_day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "garment_type": garment_type,
            "quantity": random.randint(1, 12),
            "fabric": fabric,
            "fabric_pattern": random.choice(self.PATTERNS),
            "fabric_color": random.choice(self.COLORS),
            "fabric_origin": random.choice(["Saudi Arabia", "Italy", "Turkey", "UK", "India", "Korea", "Japan", "Local Market"]),
            "fabric_meters": fabric_meters,
            "fabric_price_per_meter": fabric_price_per_meter,
            "fabric_cost": fabric_cost,
            "customer_supplied_fabric": random.choice([False, False, False, True]),
            "style": random.choice(self.GARMENT_STYLES),
            "neckline": random.choice(["Classic", "Mandarin", "V-neck", "Round", "Sweetheart", "Square", "High neck"]),
            "sleeves": random.choice(["Long", "Short", "Three-quarter", "Sleeveless", "Cap sleeves"]),
            "lining": random.choice(["Full lining", "Half lining", "Unlined", "Detachable lining"]),
            "buttons": random.choice(["Standard", "Pearl", "Metal", "Hidden", "Covered", "Tuxedo studs"]),
            "pockets": random.choice(["Two side pockets", "Chest pocket", "Inner pocket", "Hidden pockets", "No pockets"]),
            "embroidery": random.choice([None, None, "Monogram on cuff", "Arabic calligraphy", "Floral embroidery", "Gold thread trim"]),
            "measurement_id": measurement.get("measurement_id"),
            "measurement_used": True,
            "tailoring_cost": tailoring_cost,
            "express_fee": express_fee,
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": total,
            "deposit_paid": deposit,
            "balance_due": round(total - deposit, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Bank Transfer"]),
            "payment_status": "paid" if deposit >= total else ("deposit_paid" if deposit > 0 else random.choice(["unpaid", "pending"])),
            "order_date": order_day.isoformat(),
            "promised_date": (order_day + timedelta(days=turnaround)).isoformat(),
            "turnaround_days": turnaround,
            "rush_order": express_fee > 0,
            "fit_preference": measurement.get("fit_preference"),
            "assigned_tailor": self._person(),
            "fittings_required": random.randint(1, 3),
            "fittings_completed": random.randint(0, 3),
            "fabric_cut": random.choice([True, False]),
            "sewing_started": random.choice([True, False]),
            "delivery_method": random.choice(["Shop pickup", "Home delivery", "Courier", "Customer pickup by family"]),
            "customer_notes": random.choice(["", "Keep sleeves longer", "No tight collar", "Slim fit", "Gift for wedding", "Needs before travel date"]),
            "status": status or random.choice(self.ORDER_STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 20))),
        }

    @keyword("Generate Fitting Appointment")
    def generate_fitting_appointment(self, order=None, customer=None, days_from_now=None, status=None):
        """Generates a fitting appointment with date, room, tailor, notes, outcome and status.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``fitting_id``, ``fitting_number``, ``order_id``, ``order_number``, ``customer_id``, ``customer_name``, ``customer_phone``, ``garment_type``, ``fabric``, ``fitting_type``, ``fitting_date``, ``start_time``, ``duration_minutes``, ``tailor_name``, ``fitting_room``, ``chaperone_present``, ``garment_tried_on``, ``fit_result``, ``adjustments_required``, ``adjustment_count``, ``adjustment_hours_needed``, ``satisfaction_level``, ``next_fitting_required``, ``next_fitting_date``, ``customer_signature``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Fitting Appointment |
        """
        order = order or self.generate_garment_order()
        customer = customer or self.generate_tailoring_customer(name=order.get("customer_name"))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-7, 0, 0, 1, 2, 3, 5, 7]))
        hour = random.choice([9, 10, 11, 12, 16, 17, 18, 19, 20])
        return {
            "fitting_id": f"tfit_{secrets.token_hex(4)}",
            "fitting_number": f"FIT-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "customer_id": customer.get("customer_id") or order.get("customer_id"),
            "customer_name": customer.get("name") or order.get("customer_name"),
            "customer_phone": customer.get("phone") or order.get("customer_phone"),
            "garment_type": order.get("garment_type"),
            "fabric": order.get("fabric"),
            "fitting_type": random.choice(["First Fitting", "Second Fitting", "Final Fitting", "Alteration Fitting", "Wedding Fitting"]),
            "fitting_date": day.isoformat(),
            "start_time": f"{hour:02d}:{random.choice(['00', '15', '30'])}",
            "duration_minutes": random.choice([15, 20, 30, 45, 60]),
            "tailor_name": order.get("assigned_tailor", self._person()),
            "fitting_room": random.choice(["Fitting Room 1", "Fitting Room 2", "VIP Room", "Main Hall"]),
            "chaperone_present": random.choice([True, False]) if customer.get("gender") == "female" else None,
            "garment_tried_on": random.choice([True, True, False]),
            "fit_result": random.choice(["perfect", "minor adjustments", "major adjustments", "remake_required", "customer_unsure"]),
            "adjustments_required": random.sample(["Shorten sleeves", "Take in waist", "Let out chest", "Shorten hem", "Adjust shoulders", "Move buttons", "Fix collar", "Let out hips", "Shorten trousers", "None"], k=random.randint(1, 3)),
            "adjustment_count": random.randint(0, 4),
            "adjustment_hours_needed": round(random.uniform(0.5, 6.0), 1),
            "satisfaction_level": random.choice(["very_satisfied", "satisfied", "neutral", "unsatisfied"]),
            "next_fitting_required": random.choice([True, True, False]),
            "next_fitting_date": (day + timedelta(days=random.choice([2, 3, 5, 7]))).isoformat() if random.choice([True, False]) else None,
            "customer_signature": random.choice([True, False]),
            "notes": random.choice(["", "Collar a bit loose", "Customer happy with fit", "Shorten sleeves by 1 cm", "Delivery date confirmed", "Waist to be taken in 2 cm"]),
            "status": status or random.choice(self.FITTING_STATUSES),
        }

    @keyword("Generate Alteration Job")
    def generate_alteration_job(self, order=None, customer=None, days_from_now=None, status=None):
        """Generates an alteration job with items, adjustments, pricing, due date and status.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``alteration_id``, ``alteration_number``, ``order_id``, ``order_number``, ``customer_id``, ``customer_name``, ``customer_phone``, ``items``, ``items_count``, ``total_adjustments``, ``received_date``, ``promised_date``, ``rush_job``, ``rush_fee``, ``subtotal``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``tailor_assigned``, ``fittings_required``, ``fittings_completed``, ``original_condition``, ``cleaning_included``, ``pressing_included``, ``customer_approved``, ``completion_quality``, ``payment_reminder_sent``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Alteration Job |
        """
        order = order or self.generate_garment_order()
        customer = customer or self.generate_tailoring_customer(name=order.get("customer_name"))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-3, 0, 0, 1, 2, 3, 5, 7]))
        items = []
        total = 0.0
        for garment in random.sample(self.GARMENT_TYPES[:12], k=min(len(self.GARMENT_TYPES[:12]), random.randint(1, 3))):
            adjustments = random.sample(["Shorten sleeves", "Shorten hem", "Take in waist", "Let out waist", "Adjust shoulders", "Replace zipper", "Fix lining", "Replace buttons", "Taper legs", "Resize collar"], k=random.randint(1, 3))
            price = round(random.uniform(40, 320), 2)
            total += price
            items.append({"garment": garment, "adjustments": adjustments, "price": price, "due_date": (day + timedelta(days=random.randint(1, 7))).isoformat()})
        total = round(total, 2)
        vat = round(total * 0.15, 2)
        return {
            "alteration_id": f"talt_{secrets.token_hex(5)}",
            "alteration_number": f"ALT-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "customer_id": customer.get("customer_id") or order.get("customer_id"),
            "customer_name": customer.get("name") or order.get("customer_name"),
            "customer_phone": customer.get("phone") or order.get("customer_phone"),
            "items": items,
            "items_count": len(items),
            "total_adjustments": sum(len(i["adjustments"]) for i in items),
            "received_date": day.isoformat(),
            "promised_date": (day + timedelta(days=random.choice([1, 2, 3, 5, 7, 10]))).isoformat(),
            "rush_job": random.choice([False, False, False, True]),
            "rush_fee": round(random.uniform(0, 150), 2) if random.choice([False, False, True]) else 0.0,
            "subtotal": total,
            "vat": vat,
            "total": round(total + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card"]),
            "payment_status": random.choice(["paid", "paid", "pending", "unpaid"]),
            "tailor_assigned": order.get("assigned_tailor", self._person()),
            "fittings_required": random.choice([0, 1, 1, 2]),
            "fittings_completed": random.randint(0, 2),
            "original_condition": random.choice(["good", "good", "new_with_tags", "worn", "damaged"]),
            "cleaning_included": random.choice([False, False, True]),
            "pressing_included": random.choice([True, True, False]),
            "customer_approved": random.choice([True, True, False]),
            "completion_quality": random.choice(["excellent", "good", "satisfactory", "needs_rework"]) if day <= date.today() else None,
            "payment_reminder_sent": random.choice([False, True]),
            "notes": random.choice(["", "Customer needs before event", "Original stitching weak", "Replace zipper hidden", "Rush job - deliver tomorrow", "Customer will collect"]),
            "status": status or random.choice(["received", "received", "queued", "in_progress", "awaiting_fitting", "completed", "completed", "ready_for_pickup", "collected", "cancelled"]),
        }

    @keyword("Generate Tailoring Invoice")
    def generate_tailoring_invoice(self, order=None, alteration=None, discount_percent=None, status=None):
        """Generates a tailoring invoice with order/alteration lines, deposit, discount, VAT and payment.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``alteration`` (default ``None``): Optional alteration value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``order_id``, ``order_number``, ``alteration_id``, ``alteration_number``, ``customer_id``, ``customer_name``, ``customer_phone``, ``lines``, ``subtotal``, ``discount_percent``, ``discount``, ``vat``, ``total``, ``deposit_applied``, ``amount_paid``, ``balance_due``, ``currency``, ``issue_date``, ``due_date``, ``payment_method``, ``payment_status``, ``tax_invoice``, ``vat_number``, ``shop_branch``, ``salesperson``, ``warranty_days``, ``status``, ``notes``, ``description``, ``description_ar``, ``quantity``, ``unit_price``, ``line_total``.

        Example:
        | ${result}= | Generate Tailoring Invoice |
        """
        order = order or self.generate_garment_order()
        customer_name = order.get("customer_name") or (alteration or {}).get("customer_name") or self._person()
        if alteration:
            base = float(alteration.get("subtotal", 0) or random.uniform(80, 800))
            lines = [{"description": f"Alteration - {i['garment']}", "quantity": 1, "unit_price": float(i["price"]), "line_total": float(i["price"])} for i in alteration.get("items", [])]
            if not lines:
                lines = [{"description": "Alteration services", "quantity": 1, "unit_price": base, "line_total": base}]
        else:
            base = float(order.get("subtotal", 0) or random.uniform(200, 3500))
            lines = [
                {"description": f"{order.get('garment_type', 'Garment')} tailoring - {order.get('quantity', 1)} piece(s)", "quantity": 1, "unit_price": float(order.get("tailoring_cost", base)), "line_total": float(order.get("tailoring_cost", base))},
                {"description": f"Fabric - {order.get('fabric', 'Fabric')} ({order.get('fabric_meters', 0)} m)", "quantity": 1, "unit_price": float(order.get("fabric_cost", 0)), "line_total": float(order.get("fabric_cost", 0))},
            ]
            if float(order.get("express_fee", 0) or 0) > 0:
                lines.append({"description": "Express service fee", "quantity": 1, "unit_price": float(order.get("express_fee", 0)), "line_total": float(order.get("express_fee", 0))})
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        deposit = float(order.get("deposit_paid", 0) or 0)
        paid = round(total if random.choice([True, True, False]) else min(total, deposit), 2)
        today = date.today()
        return {
            "invoice_id": f"tinv_{secrets.token_hex(5)}",
            "invoice_number": f"TINV-{today.year}-{random.randint(10000, 99999)}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "alteration_id": (alteration or {}).get("alteration_id"),
            "alteration_number": (alteration or {}).get("alteration_number"),
            "customer_id": order.get("customer_id") or (alteration or {}).get("customer_id"),
            "customer_name": customer_name,
            "customer_phone": order.get("customer_phone"),
            "lines": [{"description": l["description"], "description_ar": "خدمات خياطة", "quantity": 1, "unit_price": l["unit_price"], "line_total": l["line_total"]} for l in lines],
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
            "due_date": today.isoformat(),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Bank Transfer"]),
            "payment_status": "paid" if paid >= total else ("partial" if paid > 0 else random.choice(["unpaid", "pending", "overdue"])),
            "tax_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "shop_branch": random.choice(["Riyadh Main", "Jeddah Branch", "Dammam Branch"]),
            "salesperson": self._person(),
            "warranty_days": random.choice([0, 7, 14, 30]),
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Thank you for your business", "Balance due on pickup", "Alterations credit applied", "Rush fee included", "Fabric supplied by customer"]),
        }
