import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class MusicalInstrumentDataGenerator:
    """
    Robot Framework library for musical-instrument shop/rental test data:
    instruments, rentals, repair orders, lessons, accessories, consignments
    and appraisals.

    Examples:
    | ${instrument}= | Generate Musical Instrument | instrument_name="Oud" |
    | ${rental}= | Generate Instrument Rental | instrument=${instrument} |
    | ${repair}= | Generate Instrument Repair Order | instrument=${instrument} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    FAMILIES = ["String", "Woodwind", "Brass", "Percussion", "Keyboard", "Electronic", "Traditional"]
    INSTRUMENTS = [
        ("Acoustic Guitar", "String"), ("Electric Guitar", "String"), ("Bass Guitar", "String"), ("Violin", "String"),
        ("Cello", "String"), ("Oud", "Traditional"), ("Qanun", "Traditional"), ("Ukulele", "String"),
        ("Piano", "Keyboard"), ("Digital Keyboard", "Keyboard"), ("Flute", "Woodwind"), ("Ney", "Traditional"),
        ("Clarinet", "Woodwind"), ("Saxophone", "Woodwind"), ("Trumpet", "Brass"), ("Trombone", "Brass"),
        ("Darbuka", "Percussion"), ("Tabla", "Percussion"), ("Drum Kit", "Percussion"), ("Synthesizer", "Electronic"),
    ]
    BRANDS = ["Yamaha", "Fender", "Gibson", "Roland", "Korg", "Casio", "Ibanez", "Kawai", "Pearl", "Zildjian", "Local Luthier", "Luxury Traditional"]
    MATERIALS = ["Solid Spruce", "Maple", "Mahogany", "Rosewood", "Walnut", "Ash", "Alder", "Birch", "Brass", "Nickel Silver", "ABS", "Ebony"]
    CONDITIONS = ["new", "new", "new", "excellent", "very_good", "good", "vintage", "for_parts"]
    REPAIR_ISSUES = ["Broken string", "Loose bridge", "Needs setup", "Fret buzz", "Tuning peg broken", "Cracked body", "Pad replacement", "Valve stuck", "Drum head torn", "Key not working", "Electronics fault", "Neck bow"]
    REPAIR_SERVICES = ["String Replacement", "Setup & Intonation", "Bridge Repair", "Fret Dress", "Pad Replacement", "Valve Cleaning", "Drum Head Replacement", "Electronics Repair", "Key Replacement", "Neck Adjustment", "Cleaning & Polish", "Full Overhaul"]
    LESSON_LEVELS = ["Beginner", "Beginner", "Intermediate", "Advanced", "Kids", "Adult", "Exam Prep"]
    ACCESSORY_ITEMS = [
        ("Guitar Strings", 45), ("Violin Strings", 160), ("Reeds (Box of 10)", 95), ("Guitar Strap", 70),
        ("Music Stand", 110), ("Tuner", 65), ("Picks (Pack)", 20), ("Rosin", 35), ("Instrument Cable", 55),
        ("Case", 350), ("Polishing Cloth", 25), ("Drumsticks", 40), ("Metronome", 120), ("Capo", 50),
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
        return f"{random.choice(MusicalInstrumentDataGenerator.FIRST_NAMES)} {random.choice(MusicalInstrumentDataGenerator.LAST_NAMES)}"

    @keyword("Get Instrument Families")
    def get_instrument_families(self):
        """Returns supported instrument families.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Instrument Families |
        """
        return list(self.FAMILIES)

    @keyword("Get Instrument Types")
    def get_instrument_types(self):
        """Returns supported instrument types with family.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``instrument``, ``family``.

        Example:
        | ${values}= | Get Instrument Types |
        """
        return [{"instrument": name, "family": family} for name, family in self.INSTRUMENTS]

    @keyword("Generate Musical Instrument")
    def generate_musical_instrument(self, instrument_name=None, family=None, brand=None, condition=None, price=None, stock_quantity=None):
        """Generates a musical instrument with family, specs, condition, price and stock.

        Arguments:
        - ``instrument_name`` (default ``None``): Optional instrument name override; a realistic value is chosen when omitted.
        - ``family`` (default ``None``): Optional family value; the default or a generated value is used when omitted.
        - ``brand`` (default ``None``): Optional brand override.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``stock_quantity`` (default ``None``): Optional stock quantity value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``instrument_id``, ``sku``, ``name``, ``brand``, ``model``, ``serial_number``, ``family``, ``subtype``, ``material``, ``color``, ``finish``, ``condition``, ``year``, ``price``, ``cost``, ``currency``, ``stock_quantity``, ``reorder_level``, ``rental_available``, ``daily_rental_rate``, ``includes_case``, ``includes_stand``, ``warranty_months``, ``setup_done``, ``battery_required``, ``weight_kg``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Musical Instrument |
        """
        if instrument_name:
            found = next((i for i in self.INSTRUMENTS if instrument_name.lower() in i[0].lower()), None)
            name, instrument_family = found or (instrument_name, family or random.choice(self.FAMILIES))
        elif family:
            pool = [i for i in self.INSTRUMENTS if i[1].lower() == str(family).lower()] or self.INSTRUMENTS
            name, instrument_family = random.choice(pool)
        else:
            name, instrument_family = random.choice(self.INSTRUMENTS)
        brand = brand or random.choice(self.BRANDS)
        condition = condition or random.choice(self.CONDITIONS)
        if condition not in self.CONDITIONS:
            condition = "new"
        base_price = random.uniform(350, 25000) if "Traditional" in instrument_family or "Piano" in name else random.uniform(180, 8000)
        instrument_price = round(float(price), 2) if price is not None else round(base_price, 2)
        stock = int(stock_quantity) if stock_quantity is not None else random.randint(0, 30)
        return {
            "instrument_id": f"inst_{secrets.token_hex(4)}",
            "sku": f"INS-{instrument_family[:3].upper()}-{random.randint(1000, 9999)}",
            "name": name,
            "brand": brand,
            "model": f"{brand[:3].upper()}-{random.randint(100, 999)}",
            "serial_number": f"SN{secrets.token_hex(4).upper()}",
            "family": instrument_family,
            "subtype": random.choice(["Student", "Intermediate", "Professional", "Custom Shop", "Vintage", "Signature"]),
            "material": random.choice(self.MATERIALS),
            "color": random.choice(["Natural", "Sunburst", "Black", "White", "Red", "Blue", "Gold", "Walnut", "Tobacco Sunburst", "Pearl"]),
            "finish": random.choice(["Gloss", "Satin", "Matte", "Open Pore", "Hand-Rubbed", "Natural"]),
            "condition": condition,
            "year": random.randint(1995, 2026),
            "price": instrument_price,
            "cost": round(instrument_price * random.uniform(0.45, 0.68), 2),
            "currency": "SAR",
            "stock_quantity": stock,
            "reorder_level": random.choice([1, 2, 3]),
            "rental_available": random.choice([True, True, False]),
            "daily_rental_rate": round(max(15.0, instrument_price * random.uniform(0.015, 0.035)), 2),
            "includes_case": random.choice([True, True, False]),
            "includes_stand": random.choice([False, False, True]),
            "warranty_months": random.choice([6, 12, 24, 36]),
            "setup_done": random.choice([True, True, False]),
            "battery_required": instrument_family in ("Electronic", "Keyboard") and random.choice([True, False]),
            "weight_kg": round(random.uniform(0.5, 65.0), 1),
            "status": "out_of_stock" if stock == 0 else random.choice(["active", "active", "active", "reserved", "sold", "discontinued"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 600))),
        }

    @keyword("Generate Instrument Rental")
    def generate_instrument_rental(self, customer_name=None, instrument=None, days=None, start_days_from_now=None, status=None):
        """Generates an instrument rental with duration, fees, deposit, insurance and status.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``instrument`` (default ``None``): Optional instrument value; the default or a generated value is used when omitted.
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``start_days_from_now`` (default ``None``): Optional day offset/value for start days from now; derived from today when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_number``, ``instrument_id``, ``instrument_name``, ``brand``, ``family``, ``condition_on_pickup``, ``customer_name``, ``customer_phone``, ``customer_id_number``, ``start_date``, ``end_date``, ``days``, ``daily_rate``, ``rental_fee``, ``insurance_fee``, ``deposit``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``pickup_branch``, ``includes_case``, ``includes_accessories``, ``student_rental``, ``rent_to_own``, ``condition_on_return``, ``damage_reported``, ``damage_charges``, ``deposit_refunded``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Instrument Rental |
        """
        instrument = instrument or self.generate_musical_instrument()
        customer_name = customer_name or self._person()
        start = date.today() + timedelta(days=int(start_days_from_now) if start_days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7]))
        days_count = int(days) if days is not None else random.choice([7, 14, 30, 30, 60, 90])
        daily_rate = float(instrument.get("daily_rental_rate", 45))
        monthly_discount = 0.75 if days_count >= 30 else 1.0
        base = round(daily_rate * days_count * monthly_discount, 2)
        insurance = round(base * random.choice([0.0, 0.05, 0.1]), 2)
        deposit = round(float(instrument.get("price", 1000)) * 0.25, 2)
        vat = round((base + insurance) * 0.15, 2)
        return {
            "rental_id": f"irnt_{secrets.token_hex(5)}",
            "rental_number": f"IR-{start.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "instrument_id": instrument.get("instrument_id"),
            "instrument_name": instrument.get("name"),
            "brand": instrument.get("brand"),
            "family": instrument.get("family"),
            "condition_on_pickup": instrument.get("condition", "good"),
            "customer_name": customer_name,
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "customer_id_number": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=days_count)).isoformat(),
            "days": days_count,
            "daily_rate": daily_rate,
            "rental_fee": base,
            "insurance_fee": insurance,
            "deposit": deposit,
            "vat": vat,
            "total": round(base + insurance + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Cash", "Credit Card", "Bank Transfer"]),
            "payment_status": random.choice(["paid", "paid", "pending", "partial"]),
            "pickup_branch": random.choice(["Riyadh Main Store", "Jeddah Music Center", "Dammam Branch", "Home Delivery"]),
            "includes_case": instrument.get("includes_case", False),
            "includes_accessories": random.sample(["Tuner", "Strap", "Music stand", "Strings pack", "Rosin", "Drumsticks"], k=random.randint(0, 3)),
            "student_rental": random.choice([True, False]),
            "rent_to_own": random.choice([True, False]),
            "condition_on_return": random.choice([None, "good", "excellent", "damaged", "needs_setup"]) if random.random() < 0.5 else None,
            "damage_reported": random.choice([False, False, False, True]),
            "damage_charges": round(random.uniform(0, 600), 2) if random.random() < 0.2 else 0.0,
            "deposit_refunded": random.choice([True, True, False]),
            "status": status or random.choice(["reserved", "picked_up", "with_customer", "returned", "returned", "late", "cancelled", "damaged"]),
            "notes": random.choice(["", "Student beginner", "Call before pickup", "Include method book", "Return with original strings"]),
        }

    @keyword("Generate Instrument Repair Order")
    def generate_instrument_repair_order(self, customer_name=None, instrument=None, issue=None, service=None, days_from_now=None, status=None):
        """Generates an instrument repair order with diagnosis, labor, parts, VAT and ready date.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``instrument`` (default ``None``): Optional instrument value; the default or a generated value is used when omitted.
        - ``issue`` (default ``None``): Optional issue description override.
        - ``service`` (default ``None``): Optional service value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``repair_id``, ``repair_number``, ``customer_name``, ``customer_phone``, ``instrument_id``, ``instrument_name``, ``brand``, ``family``, ``serial_number``, ``reported_issue``, ``service_type``, ``diagnosis``, ``received_date``, ``estimated_ready_date``, ``days_required``, ``completed_date``, ``lines``, ``parts_cost``, ``labor_cost``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``deposit_paid``, ``technician``, ``parts_ordered``, ``loaner_instrument``, ``warranty_days``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Instrument Repair Order |
        """
        instrument = instrument or self.generate_musical_instrument()
        customer_name = customer_name or self._person()
        issue = issue or random.choice(self.REPAIR_ISSUES)
        if issue not in self.REPAIR_ISSUES:
            service = service or random.choice(self.REPAIR_SERVICES)
        else:
            service = service or random.choice(self.REPAIR_SERVICES)
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-5, 0, 1, 2, 3, 5]))
        labor = round(random.uniform(60, 900), 2)
        lines = [{"description": service, "type": "labor", "cost": labor}]
        if random.random() < 0.7:
            part_name, part_cost = random.choice([("Strings set", 80), ("Bridge", 180), ("Tuning pegs", 90), ("Drum head", 120), ("Reeds", 65), ("Pad set", 140), ("Input jack", 75), ("Fret wire", 100), ("Battery", 45)])
            lines.append({"description": part_name, "type": "part", "cost": round(part_cost * random.uniform(0.9, 1.2), 2)})
        subtotal = round(sum(line["cost"] for line in lines), 2)
        ready = day + timedelta(days=random.randint(1, 14))
        vat = round(subtotal * 0.15, 2)
        return {
            "repair_id": f"irp_{secrets.token_hex(4)}",
            "repair_number": f"REP-{day.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name,
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "instrument_id": instrument.get("instrument_id"),
            "instrument_name": instrument.get("name"),
            "brand": instrument.get("brand"),
            "family": instrument.get("family"),
            "serial_number": instrument.get("serial_number"),
            "reported_issue": issue,
            "service_type": service,
            "diagnosis": f"{service}: {issue.lower()} addressed during bench inspection",
            "received_date": day.isoformat(),
            "estimated_ready_date": ready.isoformat(),
            "days_required": (ready - day).days,
            "completed_date": (ready - timedelta(days=random.randint(0, 1))).isoformat() if status in ("completed", "ready", "quality_check") else None,
            "lines": lines,
            "parts_cost": round(sum(l["cost"] for l in lines if l["type"] == "part"), 2),
            "labor_cost": round(sum(l["cost"] for l in lines if l["type"] == "labor"), 2),
            "subtotal": subtotal,
            "discount": round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2),
            "vat": vat,
            "total": round(subtotal + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Bank Transfer"]),
            "payment_status": random.choice(["paid", "paid", "partial", "pending"]),
            "deposit_paid": round(subtotal * 0.25, 2),
            "technician": self._person(),
            "parts_ordered": random.choice([False, False, True]),
            "loaner_instrument": random.choice([False, False, False, True]),
            "warranty_days": random.choice([0, 14, 30, 60, 90]),
            "status": status or random.choice(["received", "diagnosed", "quote_sent", "approved", "waiting_parts", "in_progress", "quality_check", "ready", "completed", "cancelled"]),
            "notes": random.choice(["", "Customer approved repair", "Handle vintage instrument carefully", "Call before starting work", "Check tuning after setup"]),
        }

    @keyword("Generate Music Lesson")
    def generate_music_lesson(self, instrument_name=None, student_name=None, teacher_name=None, level=None, days_ahead=None, duration_minutes=None, status=None):
        """Generates a music lesson booking with instrument, teacher, level, date/time and rate.

        Arguments:
        - ``instrument_name`` (default ``None``): Optional instrument name override; a realistic value is chosen when omitted.
        - ``student_name`` (default ``None``): Optional student name override; a realistic value is chosen when omitted.
        - ``teacher_name`` (default ``None``): Optional teacher name override; a realistic value is chosen when omitted.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``lesson_id``, ``lesson_number``, ``instrument``, ``student_name``, ``student_age``, ``teacher_name``, ``teacher_certification``, ``level``, ``lesson_type``, ``lesson_date``, ``start_time``, ``duration_minutes``, ``location``, ``rate``, ``currency``, ``package_sessions``, ``payment_status``, ``own_instrument``, ``rental_needed``, ``method_book``, ``homework``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Music Lesson |
        """
        instrument_name = instrument_name or random.choice([i[0] for i in self.INSTRUMENTS])
        level = level or random.choice(self.LESSON_LEVELS)
        if level not in self.LESSON_LEVELS:
            level = "Beginner"
        day = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([0, 1, 2, 3, 5, 7, 14]))
        time = random.choice(["09:00", "10:30", "15:00", "16:30", "17:30", "18:30", "19:30"])
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([30, 45, 60])
        rate = round(random.uniform(80, 320) * (duration / 60.0), 2)
        return {
            "lesson_id": f"ilss_{secrets.token_hex(4)}",
            "lesson_number": f"LSN-{random.randint(100000, 999999)}",
            "instrument": instrument_name,
            "student_name": student_name or self._person(),
            "student_age": random.randint(5, 65),
            "teacher_name": teacher_name or self._person(),
            "teacher_certification": random.choice(["Music Bachelor", "Conservatory Diploma", "Grade 8 Certified", "Performance Degree", "Teaching Artist"]),
            "level": level,
            "lesson_type": random.choice(["Private", "Group", "Online", "Trial Lesson", "Exam Prep", "Masterclass"]),
            "lesson_date": day.isoformat(),
            "start_time": time,
            "duration_minutes": duration,
            "location": random.choice(["Riyadh Music Studio 1", "Riyadh Music Studio 2", "Jeddah Studio", "Online Zoom", "Student Home"]),
            "rate": rate,
            "currency": "SAR",
            "package_sessions": random.choice([1, 4, 8, 12]),
            "payment_status": random.choice(["paid", "paid", "pending", "package_paid"]),
            "own_instrument": random.choice([True, True, False]),
            "rental_needed": random.choice([False, False, True]),
            "method_book": random.choice(["Alfred", "Hal Leonard", "ABRSM", "Traditional Arabic Method", "Custom Curriculum"]),
            "homework": random.choice(["Practice 20 minutes daily", "Learn scale patterns", "Memorize one piece", "Work on rhythm exercise", "Review previous lesson"]),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "completed", "completed", "no_show", "cancelled", "rescheduled"]),
            "notes": random.choice(["", "First lesson", "Parent attending", "Exam in 2 months", "Needs instrument setup check"]),
        }

    @keyword("Generate Instrument Accessory Order")
    def generate_instrument_accessory_order(self, customer_name=None, items_count=None, status=None):
        """Generates an instrument accessory order with items, VAT, payment and delivery.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``customer_name``, ``customer_phone``, ``items``, ``items_count``, ``total_quantity``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``fulfillment``, ``delivery_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Instrument Accessory Order |
        """
        customer_name = customer_name or self._person()
        count = int(items_count) if items_count is not None else random.randint(1, 4)
        lines = []
        subtotal = 0.0
        for name, base_price in random.sample(self.ACCESSORY_ITEMS, k=min(count, len(self.ACCESSORY_ITEMS))):
            qty = random.randint(1, 3)
            price = round(base_price * random.uniform(0.9, 1.2), 2)
            line = round(qty * price, 2)
            subtotal += line
            lines.append({"item_name": name, "quantity": qty, "unit_price": price, "line_total": line})
        subtotal = round(subtotal, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        today = date.today()
        return {
            "order_id": f"iao_{secrets.token_hex(5)}",
            "order_number": f"ACC-{today.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name,
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "items": lines,
            "items_count": len(lines),
            "total_quantity": sum(l["quantity"] for l in lines),
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Bank Transfer"]),
            "payment_status": random.choice(["paid", "paid", "pending"]),
            "fulfillment": random.choice(["Store pickup", "Home delivery", "Ship to student"]),
            "delivery_date": (today + timedelta(days=random.choice([0, 1, 2, 3, 5]))).isoformat(),
            "status": status or random.choice(["new", "confirmed", "packed", "shipped", "delivered", "delivered", "cancelled", "returned"]),
            "notes": random.choice(["", "Include free picks", "Gift wrap", "Student discount applied", "Deliver to music school"]),
        }

    @keyword("Generate Instrument Consignment")
    def generate_instrument_consignment(self, instrument=None, seller_name=None, commission_percent=None, status=None):
        """Generates a consignment listing with asking price, commission, payout and expiry.

        Arguments:
        - ``instrument`` (default ``None``): Optional instrument value; the default or a generated value is used when omitted.
        - ``seller_name`` (default ``None``): Optional seller name override; a realistic value is chosen when omitted.
        - ``commission_percent`` (default ``None``): Optional commission percent value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``consignment_id``, ``agreement_number``, ``seller_name``, ``seller_phone``, ``instrument_id``, ``instrument_name``, ``brand``, ``serial_number``, ``condition``, ``asking_price``, ``minimum_price``, ``commission_percent``, ``commission_amount``, ``seller_payout``, ``currency``, ``listed_date``, ``expiry_date``, ``days_remaining``, ``storage_fee``, ``inspection_done``, ``listed_online``, ``views_count``, ``inquiries_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Instrument Consignment |
        """
        instrument = instrument or self.generate_musical_instrument()
        seller_name = seller_name or self._person()
        commission = float(commission_percent) if commission_percent is not None else random.choice([15, 20, 25, 30])
        asking_price = round(float(instrument.get("price", 2500)) * random.uniform(0.7, 1.1), 2)
        commission_amount = round(asking_price * commission / 100.0, 2)
        listed = date.today() - timedelta(days=random.randint(0, 60))
        expiry = listed + timedelta(days=random.choice([60, 90, 120, 180]))
        return {
            "consignment_id": f"ics_{secrets.token_hex(4)}",
            "agreement_number": f"CON-{random.randint(100000, 999999)}",
            "seller_name": seller_name,
            "seller_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "instrument_id": instrument.get("instrument_id"),
            "instrument_name": instrument.get("name"),
            "brand": instrument.get("brand"),
            "serial_number": instrument.get("serial_number"),
            "condition": instrument.get("condition"),
            "asking_price": asking_price,
            "minimum_price": round(asking_price * 0.8, 2),
            "commission_percent": commission,
            "commission_amount": commission_amount,
            "seller_payout": round(asking_price - commission_amount, 2),
            "currency": "SAR",
            "listed_date": listed.isoformat(),
            "expiry_date": expiry.isoformat(),
            "days_remaining": (expiry - date.today()).days,
            "storage_fee": random.choice([0, 0, 50, 100]),
            "inspection_done": random.choice([True, True, False]),
            "listed_online": random.choice([True, False]),
            "views_count": random.randint(0, 800),
            "inquiries_count": random.randint(0, 40),
            "status": status or random.choice(["received", "listed", "listed", "reserved", "sold", "returned_to_seller", "expired", "withdrawn"]),
            "notes": random.choice(["", "Seller wants quick sale", "Vintage piece - firm price", "Include original case", "Price negotiable"]),
        }

    @keyword("Generate Instrument Appraisal")
    def generate_instrument_appraisal(self, instrument=None, appraiser_name=None, purpose=None):
        """Generates an instrument appraisal with market/replacement values and authenticity.

        Arguments:
        - ``instrument`` (default ``None``): Optional instrument value; the default or a generated value is used when omitted.
        - ``appraiser_name`` (default ``None``): Optional appraiser name override; a realistic value is chosen when omitted.
        - ``purpose`` (default ``None``): Optional purpose value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``appraisal_id``, ``appraisal_number``, ``purpose``, ``instrument_id``, ``instrument_name``, ``brand``, ``model``, ``serial_number``, ``year``, ``condition_grade``, ``market_value``, ``replacement_value``, ``liquidation_value``, ``currency``, ``authenticity_verified``, ``original_parts``, ``repairs_noted``, ``playability``, ``appraiser_name``, ``appraiser_certification``, ``appraisal_date``, ``valid_until``, ``photos_count``, ``remarks``, ``status``.

        Example:
        | ${result}= | Generate Instrument Appraisal |
        """
        instrument = instrument or self.generate_musical_instrument()
        appraiser_name = appraiser_name or self._person()
        purpose = purpose or random.choice(["Insurance", "Resale", "Estate", "Purchase", "Authentication", "Consignment"])
        market = round(float(instrument.get("price", 2500)) * random.uniform(0.9, 1.3), 2)
        replacement = round(market * random.uniform(1.1, 1.45), 2)
        today = date.today()
        return {
            "appraisal_id": f"iap_{secrets.token_hex(4)}",
            "appraisal_number": f"IA-{random.randint(100000, 999999)}",
            "purpose": purpose,
            "instrument_id": instrument.get("instrument_id"),
            "instrument_name": instrument.get("name"),
            "brand": instrument.get("brand"),
            "model": instrument.get("model"),
            "serial_number": instrument.get("serial_number"),
            "year": instrument.get("year"),
            "condition_grade": random.choice(["Excellent", "Very Good", "Good", "Fair", "Poor"]),
            "market_value": market,
            "replacement_value": replacement,
            "liquidation_value": round(market * 0.6, 2),
            "currency": "SAR",
            "authenticity_verified": random.choice([True, True, False]),
            "original_parts": random.choice([True, True, False]),
            "repairs_noted": random.sample(["None", "Refinished", "Bridge replaced", "New strings", "Neck reset", "Electronics serviced", "Tuning pegs replaced"], k=random.randint(1, 2)),
            "playability": random.choice(["Excellent", "Good", "Needs setup", "Project instrument"]),
            "appraiser_name": appraiser_name,
            "appraiser_certification": random.choice(["Certified Instrument Appraiser", "Luthier Guild Member", "Music Dealer Association", "Vintage Specialist"]),
            "appraisal_date": today.isoformat(),
            "valid_until": (today + timedelta(days=365)).isoformat(),
            "photos_count": random.randint(0, 15),
            "remarks": random.choice(["", "All original parts", "Custom shop model", "Minor cosmetic wear", "Collector interest high"]),
            "status": random.choice(["completed", "completed", "draft", "pending_review"]),
        }
