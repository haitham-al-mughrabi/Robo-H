import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class HorologyDataGenerator:
    """
    Robot Framework library for watchmaking/horology test data: watch models,
    movements, service orders, spare parts, warranty certificates, appraisals
    and boutique sales.

    Examples:
    | ${watch}= | Generate Luxury Watch | brand="Rolex" |
    | ${service}= | Generate Watch Service Order | watch=${watch} |
    | ${sale}= | Generate Watch Boutique Sale | watch=${watch} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    BRANDS = ["Rolex", "Patek Philippe", "Audemars Piguet", "Omega", "Cartier", "TAG Heuer", "IWC", "Jaeger-LeCoultre", "Breitling", "Seiko", "Tissot", "Longines", "Orient", "Casio", "Luxury Independent"]
    WATCH_TYPES = ["Dress", "Diver", "Chronograph", "Dive Chronograph", "GMT", "Pilot", "Field", "Dress Skeleton", "Smart Hybrid", "Pocket Watch"]
    MOVEMENT_TYPES = ["Automatic", "Manual Wind", "Quartz", "Spring Drive", "Tourbillon", "Chronograph Automatic", "Solar Quartz", "Kinetic"]
    CASE_MATERIALS = ["Stainless Steel", "Yellow Gold", "Rose Gold", "White Gold", "Platinum", "Titanium", "Carbon Composite", "Bronze", "Two-Tone"]
    CRYSTAL_TYPES = ["Sapphire", "Sapphire with AR coating", "Domed Sapphire", "Mineral", "Acrylic"]
    DIAL_COLORS = ["Black", "White", "Silver", "Blue", "Green", "Champagne", "Mother of Pearl", "Salmon", "Brown", "Grey", "Skeleton"]
    STRAP_MATERIALS = ["Steel Bracelet", "Leather", "Rubber", "NATO", "Ceramic Bracelet", "Gold Bracelet", "Alligator Leather", "Textile"]
    SERVICE_TYPES = ["Full Service", "Movement Overhaul", "Battery Replacement", "Crystal Replacement", "Strap Replacement", "Water Resistance Test", "Polishing", "Magnetization Check", "Chronograph Calibration", "Sizing"]
    SERVICE_STATUSES = ["received", "diagnosed", "quote_sent", "approved", "waiting_parts", "in_service", "testing", "ready", "completed", "cancelled"]
    PARTS = [
        ("Mainspring", 180), ("Crown", 220), ("Gasket Set", 95), ("Sapphire Crystal", 450),
        ("Dial", 850), ("Hands Set", 280), ("Battery Renata", 35), ("Balance Staff", 320),
        ("Bezel Insert", 390), ("Spring Bars", 40), ("Rotor Bearing", 160), ("Strap Pin", 25),
    ]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(HorologyDataGenerator.FIRST_NAMES)} {random.choice(HorologyDataGenerator.LAST_NAMES)}"

    @keyword("Get Watch Brands")
    def get_watch_brands(self):
        """Returns supported watch brands.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Watch Brands |
        """
        return list(self.BRANDS)

    @keyword("Get Watch Service Types")
    def get_watch_service_types(self):
        """Returns supported watch service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Watch Service Types |
        """
        return list(self.SERVICE_TYPES)

    @keyword("Generate Luxury Watch")
    def generate_luxury_watch(self, brand=None, model=None, watch_type=None, reference=None, price=None, stock_quantity=None):
        """Generates a watch model with reference, movement, case, dial, condition and price.

        Arguments:
        - ``brand`` (default ``None``): Optional brand override.
        - ``model`` (default ``None``): Optional model override.
        - ``watch_type`` (default ``None``): Optional watch type override; a realistic value is chosen when omitted.
        - ``reference`` (default ``None``): Optional reference value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``stock_quantity`` (default ``None``): Optional stock quantity value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``watch_id``, ``sku``, ``brand``, ``model``, ``reference_number``, ``watch_type``, ``collection``, ``movement_type``, ``caliber``, ``power_reserve_hours``, ``jewels``, ``frequency_vph``, ``case_material``, ``case_diameter_mm``, ``case_thickness_mm``, ``water_resistance_m``, ``crystal``, ``dial_color``, ``bezel``, ``strap_material``, ``clasp_type``, ``weight_g``, ``year_produced``, ``condition``, ``has_box``, ``has_papers``, ``has_warranty_card``, ``price``, ``cost``, ``currency``, ``stock_quantity``, ``limited_edition``, ``edition_size``, ``warranty_years``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Luxury Watch |
        """
        brand = brand or random.choice(self.BRANDS)
        if brand not in self.BRANDS:
            brand = random.choice(self.BRANDS)
        watch_type = watch_type or random.choice(self.WATCH_TYPES)
        if watch_type not in self.WATCH_TYPES:
            watch_type = "Dress"
        model_name = model or f"{random.choice(['Submariner', 'Datejust', 'Nautilus', 'Royal Oak', 'Speedmaster', 'Seamaster', 'Carrera', 'Portuguese', 'Navitimer', 'Presage', 'Le Locle'])} {random.choice(['Date', 'Chronograph', 'GMT', 'Automatic', 'Steel', 'Gold', 'Heritage'])}"
        watch_price = round(float(price), 2) if price is not None else round(random.uniform(1200, 180000), 2)
        stock = int(stock_quantity) if stock_quantity is not None else random.randint(0, 10)
        year = random.randint(1995, 2026)
        return {
            "watch_id": f"wtc_{secrets.token_hex(4)}",
            "sku": f"WT-{brand[:3].upper()}-{random.randint(10000, 99999)}",
            "brand": brand,
            "model": model_name,
            "reference_number": reference or f"{random.randint(1000, 99999)}{random.choice(['LN', 'LV', 'BLRO', 'ST', 'G', 'A', ''])}",
            "watch_type": watch_type,
            "collection": random.choice(["Classic", "Professional", "Heritage", "Sport", "Limited Edition", "Novelty", "Vintage"]),
            "movement_type": random.choice(self.MOVEMENT_TYPES),
            "caliber": f"Cal. {random.randint(1000, 9999)}",
            "power_reserve_hours": random.choice([38, 42, 48, 55, 70, 72, 120, 0]),
            "jewels": random.randint(17, 45),
            "frequency_vph": random.choice([18000, 21600, 28800, 36000]),
            "case_material": random.choice(self.CASE_MATERIALS),
            "case_diameter_mm": random.choice([36, 38, 39, 40, 41, 42, 43, 44, 45]),
            "case_thickness_mm": round(random.uniform(8.0, 17.0), 1),
            "water_resistance_m": random.choice([30, 50, 100, 150, 200, 300, 600, 1000]),
            "crystal": random.choice(self.CRYSTAL_TYPES),
            "dial_color": random.choice(self.DIAL_COLORS),
            "bezel": random.choice(["Smooth", "Fluted", "Tachymeter", "Ceramic", "Diamond-set", "Rotating Diver", "Fixed Steel"]),
            "strap_material": random.choice(self.STRAP_MATERIALS),
            "clasp_type": random.choice(["Deployant", "Folding", "Pin Buckle", "Butterfly", "Push-button"]),
            "weight_g": round(random.uniform(55, 230), 1),
            "year_produced": year,
            "condition": random.choice(["New", "New", "Excellent", "Very Good", "Good", "Vintage", "For Parts"]),
            "has_box": random.choice([True, True, False]),
            "has_papers": random.choice([True, True, False]),
            "has_warranty_card": random.choice([True, True, False]),
            "price": watch_price,
            "cost": round(watch_price * random.uniform(0.5, 0.75), 2),
            "currency": "SAR",
            "stock_quantity": stock,
            "limited_edition": random.choice([False, False, False, True]),
            "edition_size": random.choice([None, 500, 1000, 2500]),
            "warranty_years": random.choice([2, 3, 5, 8]),
            "status": "out_of_stock" if stock == 0 else random.choice(["in_stock", "in_stock", "in_stock", "reserved", "sold", "discontinued"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 500))),
        }

    @keyword("Generate Watch Movement")
    def generate_watch_movement(self, movement_type=None, caliber=None, brand=None, status=None):
        """Generates a watch movement record with accuracy, amplitude, beat error and service data.

        Arguments:
        - ``movement_type`` (default ``None``): Optional movement type override; a realistic value is chosen when omitted.
        - ``caliber`` (default ``None``): Optional caliber value; the default or a generated value is used when omitted.
        - ``brand`` (default ``None``): Optional brand override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``movement_id``, ``movement_code``, ``brand``, ``caliber``, ``movement_type``, ``automatic``, ``manual_wind``, ``jewels``, ``beat_rate_vph``, ``power_reserve_hours``, ``accuracy_sec_per_day``, ``amplitude_degrees``, ``beat_error_ms``, ``hand_count``, ``date_complication``, ``chronograph``, ``gmt``, ``moonphase``, ``status``, ``last_service_date``, ``next_service_due``, ``service_interval_years``, ``magnetized``, ``water_damaged``, ``notes``.

        Example:
        | ${result}= | Generate Watch Movement |
        """
        movement_type = movement_type or random.choice(self.MOVEMENT_TYPES)
        if movement_type not in self.MOVEMENT_TYPES:
            movement_type = "Automatic"
        calibre = caliber or f"Cal. {random.choice(['ETA 2824', 'ETA 2892', 'Sellita SW200', 'Miyota 9015', 'Unitas 6497', 'Rolex 3235', 'Seiko NH35', 'In-house'])} {random.randint(1, 9)}"
        automatic = movement_type != "Quartz" and "Quartz" not in movement_type
        return {
            "movement_id": f"mov_{secrets.token_hex(4)}",
            "movement_code": f"MV-{random.randint(10000, 99999)}",
            "brand": brand or random.choice(self.BRANDS),
            "caliber": calibre,
            "movement_type": movement_type,
            "automatic": automatic,
            "manual_wind": movement_type in ("Manual Wind", "Tourbillon"),
            "jewels": random.randint(17, 55),
            "beat_rate_vph": random.choice([18000, 21600, 28800, 36000]),
            "power_reserve_hours": random.choice([38, 42, 48, 55, 70, 72, 120]) if automatic else random.choice([42, 56, 65, 96]),
            "accuracy_sec_per_day": round(random.uniform(-12.0, 12.0), 1),
            "amplitude_degrees": random.randint(200, 310) if automatic else None,
            "beat_error_ms": round(random.uniform(0.0, 0.8), 2) if automatic else None,
            "hand_count": random.choice([3, 4, 6, 7]),
            "date_complication": random.choice([True, False]),
            "chronograph": "Chronograph" in movement_type or random.choice([False, False, True]),
            "gmt": random.choice([False, False, False, True]),
            "moonphase": random.choice([False, False, False, True]),
            "status": status or random.choice(["new", "good", "needs_service", "in_service", "faulty", "retired"]),
            "last_service_date": (date.today() - timedelta(days=random.randint(0, 1800))).isoformat(),
            "next_service_due": (date.today() + timedelta(days=random.randint(-30, 730))).isoformat(),
            "service_interval_years": random.choice([3, 5, 7, 10]),
            "magnetized": random.choice([False, False, False, True]),
            "water_damaged": random.choice([False, False, False, True]),
            "notes": random.choice(["", "Running well on timegrapher", "Low amplitude", "Needs gasket replacement", "Recently serviced"]),
        }

    @keyword("Generate Watch Service Order")
    def generate_watch_service_order(self, customer_name=None, watch=None, service_type=None, days_from_now=None, status=None):
        """Generates a watch service order with diagnosis, parts, labor, quote and ready date.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``watch`` (default ``None``): Optional watch value; the default or a generated value is used when omitted.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``service_order_id``, ``order_number``, ``customer_name``, ``customer_phone``, ``watch_id``, ``brand``, ``model``, ``reference_number``, ``serial_number``, ``service_type``, ``reported_issue``, ``diagnosis``, ``received_date``, ``quote_date``, ``quote_approved``, ``estimated_ready_date``, ``days_required``, ``completed_date``, ``lines``, ``parts_cost``, ``labor_cost``, ``subtotal``, ``discount``, ``vat``, ``total``, ``deposit_paid``, ``currency``, ``payment_method``, ``payment_status``, ``watchmaker``, ``under_warranty``, ``water_resistance_test_passed``, ``timegrapher_result``, ``status``, ``notes``, ``created_at``, ``rate_sec_day``, ``amplitude``, ``beat_error_ms``.

        Example:
        | ${result}= | Generate Watch Service Order |
        """
        watch = watch or self.generate_luxury_watch()
        service_type = service_type or random.choice(self.SERVICE_TYPES)
        if service_type not in self.SERVICE_TYPES:
            service_type = "Full Service"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-5, 0, 1, 2, 5, 7]))
        base_map = {"Full Service": (450, 1800), "Movement Overhaul": (600, 2500), "Battery Replacement": (35, 120), "Crystal Replacement": (250, 900), "Strap Replacement": (80, 1500), "Water Resistance Test": (60, 180), "Polishing": (150, 600), "Magnetization Check": (50, 150), "Chronograph Calibration": (180, 700), "Sizing": (0, 80)}
        low, high = base_map.get(service_type, (100, 800))
        labor = round(random.uniform(low, high), 2)
        lines = [{"description": service_type, "type": "labor", "cost": labor}]
        if random.random() < 0.6:
            part_name, part_price = random.choice(self.PARTS)
            actual_price = round(part_price * random.uniform(0.85, 1.2), 2)
            lines.append({"description": part_name, "type": "part", "cost": actual_price})
        subtotal = round(sum(line["cost"] for line in lines), 2)
        vat = round(subtotal * 0.15, 2)
        ready = day + timedelta(days=random.randint(1, 21))
        return {
            "service_order_id": f"ws_{secrets.token_hex(5)}",
            "order_number": f"SRV-{day.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "watch_id": watch.get("watch_id"),
            "brand": watch.get("brand"),
            "model": watch.get("model"),
            "reference_number": watch.get("reference_number"),
            "serial_number": f"SN-{random.randint(1000000, 9999999)}",
            "service_type": service_type,
            "reported_issue": random.choice(["Watch stopped", "Running slow", "Runs fast", "Battery dead", "Scratched crystal", "Water inside", "Broken strap", "Needs sizing", "Rotor noisy", "Routine service"]),
            "diagnosis": f"{service_type}: {'movement requires disassembly and lubrication' if 'Movement' in service_type or 'Full' in service_type else 'part replacement or adjustment'}",
            "received_date": day.isoformat(),
            "quote_date": (day + timedelta(days=random.randint(0, 2))).isoformat(),
            "quote_approved": random.choice([True, True, True, False]),
            "estimated_ready_date": ready.isoformat(),
            "days_required": (ready - day).days,
            "completed_date": (ready - timedelta(days=random.randint(0, 2))).isoformat() if status in ("completed", "ready") else None,
            "lines": lines,
            "parts_cost": round(sum(l["cost"] for l in lines if l["type"] == "part"), 2),
            "labor_cost": round(sum(l["cost"] for l in lines if l["type"] == "labor"), 2),
            "subtotal": subtotal,
            "discount": round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2),
            "vat": vat,
            "total": round(subtotal + vat, 2),
            "deposit_paid": round(subtotal * random.choice([0.0, 0.25, 0.5]), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Bank Transfer", "Credit Card"]),
            "payment_status": random.choice(["paid", "paid", "partial", "pending"]),
            "watchmaker": self._person(),
            "under_warranty": random.choice([False, False, True]),
            "water_resistance_test_passed": random.choice([True, True, False]) if "Water" in service_type else None,
            "timegrapher_result": {"rate_sec_day": round(random.uniform(-5, 5), 1), "amplitude": random.randint(230, 300), "beat_error_ms": round(random.uniform(0, 0.4), 2)},
            "status": status or random.choice(self.SERVICE_STATUSES),
            "notes": random.choice(["", "Customer approved quote", "Parts on order", "Call when ready", "Watch has sentimental value", "Return in original box"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 120))),
        }

    @keyword("Generate Watch Spare Part")
    def generate_watch_spare_part(self, part_name=None, brand=None, caliber=None, quantity=None, status=None):
        """Generates a watch spare part inventory record with SKU, compatibility, stock and price.

        Arguments:
        - ``part_name`` (default ``None``): Optional part name override; a realistic value is chosen when omitted.
        - ``brand`` (default ``None``): Optional brand override.
        - ``caliber`` (default ``None``): Optional caliber value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``part_id``, ``part_number``, ``part_name``, ``brand``, ``caliber_compatibility``, ``compatible_models``, ``category``, ``quantity``, ``reorder_level``, ``reorder_needed``, ``unit_cost``, ``price``, ``currency``, ``location``, ``supplier``, ``condition``, ``authenticity_verified``, ``received_date``, ``status``.

        Example:
        | ${result}= | Generate Watch Spare Part |
        """
        part_name = part_name or random.choice(self.PARTS)[0]
        found = next((p for p in self.PARTS if part_name.lower() in p[0].lower()), None)
        base_price = found[1] if found else random.uniform(25, 600)
        qty = int(quantity) if quantity is not None else random.randint(0, 40)
        price = round(base_price * random.uniform(0.9, 1.4), 2)
        return {
            "part_id": f"wpt_{secrets.token_hex(4)}",
            "part_number": f"P-{random.randint(100000, 999999)}",
            "part_name": found[0] if found else part_name,
            "brand": brand or random.choice(self.BRANDS),
            "caliber_compatibility": caliber or random.choice(["ETA 2824-2", "ETA 2892-A2", "Sellita SW200", "Miyota 9015", "Rolex 3235", "Seiko NH35", "Universal"]),
            "compatible_models": random.sample(["Submariner", "Datejust", "Seamaster", "Speedmaster", "Carrera", "Nautilus", "Royal Oak", "Presage"], k=random.randint(1, 4)),
            "category": random.choice(["Movement", "Case", "Dial", "Hands", "Crystal", "Strap", "Battery", "Gasket", "Bezel", "Crown"]),
            "quantity": qty,
            "reorder_level": random.choice([1, 2, 3, 5, 10]),
            "reorder_needed": qty <= 2,
            "unit_cost": round(price * 0.55, 2),
            "price": price,
            "currency": "SAR",
            "location": random.choice(["Drawer A1", "Drawer B2", "Cabinet C", "Safe Box", "Parts Bin 4", "Watchmaker Bench"]),
            "supplier": random.choice(["Swiss Parts Direct", "Genuine Brand Distributor", "Aftermarket Supply", "Local Watchmaker Supplies", "Imported - Switzerland"]),
            "condition": random.choice(["new", "new", "new", "NOS", "used", "refurbished"]),
            "authenticity_verified": random.choice([True, True, False]),
            "received_date": (date.today() - timedelta(days=random.randint(1, 300))).isoformat(),
            "status": status or ("out_of_stock" if qty == 0 else random.choice(["in_stock", "in_stock", "in_stock", "reserved", "low_stock", "discontinued"])),
        }

    @keyword("Generate Watch Warranty Certificate")
    def generate_watch_warranty_certificate(self, customer_name=None, watch=None, purchase_date=None, warranty_years=None, status=None):
        """Generates a warranty certificate with serial, purchase date, validity and coverage.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``watch`` (default ``None``): Optional watch value; the default or a generated value is used when omitted.
        - ``purchase_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``warranty_years`` (default ``None``): Optional duration/value for warranty years; generated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``certificate_id``, ``certificate_number``, ``customer_name``, ``customer_phone``, ``watch_id``, ``brand``, ``model``, ``reference_number``, ``serial_number``, ``purchase_date``, ``purchase_price``, ``currency``, ``warranty_years``, ``expiry_date``, ``days_until_expiry``, ``in_warranty``, ``coverage``, ``exclusions``, ``authorized_dealer``, ``international_card``, ``registered_online``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Watch Warranty Certificate |
        """
        watch = watch or self.generate_luxury_watch()
        purchase = date.fromisoformat(str(purchase_date)[:10]) if purchase_date else date.today() - timedelta(days=random.randint(0, 1200))
        years = int(warranty_years) if warranty_years is not None else int(watch.get("warranty_years", 2)) or 2
        expiry = purchase + timedelta(days=years * 365)
        days_left = (expiry - date.today()).days
        return {
            "certificate_id": f"wcr_{secrets.token_hex(4)}",
            "certificate_number": f"WRT-{random.randint(100000, 999999)}",
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "watch_id": watch.get("watch_id"),
            "brand": watch.get("brand"),
            "model": watch.get("model"),
            "reference_number": watch.get("reference_number"),
            "serial_number": f"SN-{random.randint(1000000, 9999999)}",
            "purchase_date": purchase.isoformat(),
            "purchase_price": float(watch.get("price", 5000)),
            "currency": "SAR",
            "warranty_years": years,
            "expiry_date": expiry.isoformat(),
            "days_until_expiry": days_left,
            "in_warranty": days_left >= 0,
            "coverage": random.sample(["Movement defects", "Manufacturing defects", "Water resistance failure", "Battery (6 months)", "Free first service", "Worldwide coverage"], k=random.randint(2, 4)),
            "exclusions": random.sample(["Normal wear", "Bracelet scratches", "Accidental damage", "Water damage from misuse", "Unauthorized repairs", "Lost watch"], k=random.randint(2, 4)),
            "authorized_dealer": random.choice(["Riyadh Luxury Boutique", "Jeddah Watch Gallery", "Dammam Time Center", "Official Brand Store", "Authorized Dealer"]),
            "international_card": random.choice([True, True, False]),
            "registered_online": random.choice([True, False]),
            "status": status or ("active" if days_left >= 0 else random.choice(["expired", "void", "claimed"])),
            "notes": random.choice(["", "Keep card with papers", "Service stamps required", "Coverage transferable"]),
        }

    @keyword("Generate Watch Appraisal")
    def generate_watch_appraisal(self, watch=None, purpose=None, appraiser_name=None):
        """Generates a watch appraisal with market, replacement and liquidation values.

        Arguments:
        - ``watch`` (default ``None``): Optional watch value; the default or a generated value is used when omitted.
        - ``purpose`` (default ``None``): Optional purpose value; the default or a generated value is used when omitted.
        - ``appraiser_name`` (default ``None``): Optional appraiser name override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``appraisal_id``, ``appraisal_number``, ``purpose``, ``watch_id``, ``brand``, ``model``, ``reference_number``, ``serial_number``, ``year_produced``, ``condition_grade``, ``costs_at_appraisal``, ``market_value``, ``replacement_value``, ``liquidation_value``, ``currency``, ``originality_verified``, ``box_present``, ``papers_present``, ``appraiser_name``, ``appraiser_certification``, ``appraisal_date``, ``valid_until``, ``remarks``, ``status``, ``case``, ``movement``, ``dial``, ``strap``.

        Example:
        | ${result}= | Generate Watch Appraisal |
        """
        watch = watch or self.generate_luxury_watch()
        purpose = purpose or random.choice(["Insurance", "Resale", "Estate", "Purchase", "Authentication"])
        market = round(float(watch.get("price", 10000)) * random.uniform(0.9, 1.25), 2)
        replacement = round(market * random.uniform(1.1, 1.4), 2)
        return {
            "appraisal_id": f"wap_{secrets.token_hex(4)}",
            "appraisal_number": f"WA-{random.randint(100000, 999999)}",
            "purpose": purpose,
            "watch_id": watch.get("watch_id"),
            "brand": watch.get("brand"),
            "model": watch.get("model"),
            "reference_number": watch.get("reference_number"),
            "serial_number": f"SN-{random.randint(1000000, 9999999)}",
            "year_produced": watch.get("year_produced"),
            "condition_grade": random.choice(["Excellent", "Very Good", "Good", "Fair", "Poor"]),
            "costs_at_appraisal": {"case": watch.get("case_material"), "movement": watch.get("movement_type"), "dial": watch.get("dial_color"), "strap": watch.get("strap_material")},
            "market_value": market,
            "replacement_value": replacement,
            "liquidation_value": round(market * 0.6, 2),
            "currency": "SAR",
            "originality_verified": random.choice([True, True, False]),
            "box_present": bool(watch.get("has_box", False)),
            "papers_present": bool(watch.get("has_papers", False)),
            "appraiser_name": appraiser_name or self._person(),
            "appraiser_certification": random.choice(["AHCI Member", "GIA Watch Graduate", "SWG Certified", "Master Watchmaker", "Luxury Appraiser"]),
            "appraisal_date": date.today().isoformat(),
            "valid_until": (date.today() + timedelta(days=365)).isoformat(),
            "remarks": random.choice(["", "All parts appear original", "Aftermarket strap noted", "Movement runs within spec", "Minor polished case", "Rare dial variant"]),
            "status": random.choice(["completed", "completed", "draft", "pending_authentication"]),
        }

    @keyword("Generate Watch Boutique Sale")
    def generate_watch_boutique_sale(self, customer_name=None, watch=None, city=None, payment_method=None, status=None):
        """Generates a watch boutique sale with item, discount, VAT, payment and delivery.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``watch`` (default ``None``): Optional watch value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``payment_method`` (default ``None``): Optional payment method value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``sale_id``, ``receipt_number``, ``customer_name``, ``customer_phone``, ``city``, ``boutique``, ``watch_id``, ``brand``, ``model``, ``reference_number``, ``serial_number``, ``items``, ``items_count``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``trade_in``, ``trade_in_value``, ``warranty_certificate_id``, ``delivery_method``, ``delivery_fee``, ``sale_date``, ``sales_consultant``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Watch Boutique Sale |
        """
        watch = watch or self.generate_luxury_watch()
        city = city or random.choice(self.CITIES)
        price = float(watch.get("price", 15000))
        lines = [{"description": f"{watch.get('brand')} {watch.get('model')} (Ref. {watch.get('reference_number')})", "quantity": 1, "unit_price": price, "line_total": price}]
        if random.random() < 0.5:
            extra_name, extra_cost = random.choice([("Extra strap", 450), ("Watch winder", 900), ("Travel case", 320), ("Battery replacement plan", 180), ("Insurance activation", 250)])
            lines.append({"description": extra_name, "quantity": 1, "unit_price": float(extra_cost), "line_total": float(extra_cost)})
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.0, 0.05, 0.1]), 2)
        after = round(subtotal - discount, 2)
        vat = round(after * 0.15, 2)
        total = round(after + vat, 2)
        today = date.today()
        return {
            "sale_id": f"wsl_{secrets.token_hex(5)}",
            "receipt_number": f"WS-{today.year}-{random.randint(100000, 999999)}",
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "city": city,
            "boutique": random.choice(["Riyadh Luxury Boutique", "Jeddah Watch Gallery", "Dammam Time Center", "Riyadh Airport Boutique", "Khobar Mall Store"]),
            "watch_id": watch.get("watch_id"),
            "brand": watch.get("brand"),
            "model": watch.get("model"),
            "reference_number": watch.get("reference_number"),
            "serial_number": f"SN-{random.randint(1000000, 9999999)}",
            "items": lines,
            "items_count": len(lines),
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": payment_method or random.choice(["Mada", "Apple Pay", "Bank Transfer", "Credit Card", "Cash", "Installments"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "partial", "refunded"]),
            "trade_in": random.choice([False, False, False, True]),
            "trade_in_value": round(random.uniform(500, 8000), 2) if random.random() < 0.25 else 0.0,
            "warranty_certificate_id": f"wcr_{secrets.token_hex(3)}",
            "delivery_method": random.choice(["Boutique pickup", "Insured courier", "Home delivery"]),
            "delivery_fee": round(random.choice([0.0, 0.0, 100.0]), 2),
            "sale_date": today.isoformat(),
            "sales_consultant": self._person(),
            "status": status or random.choice(["completed", "completed", "completed", "reserved", "ordered", "cancelled", "returned"]),
            "notes": random.choice(["", "Gift purchase", "Customer requested engraving", "VAT invoice issued", "Includes box and papers"]),
        }
