import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PrintingDataGenerator:
    """
    Robot Framework library for printing/press test data: print jobs, quotes,
    paper stock, press schedules, finishing tasks, color proofs and deliveries.

    Examples:
    | ${job}= | Generate Print Job | product="Brochure" | quantity=2000 |
    | ${quote}= | Generate Print Quote | product="Business Cards" |
    | ${delivery}= | Generate Print Delivery | job=${job} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PRODUCTS = [
        ("Business Cards", "بطاقات عمل"), ("Flyers", "منشورات"), ("Brochures", "كتيبات"),
        ("Posters", "ملصقات"), ("Banners", "لافتات"), ("Packaging Boxes", "علب تغليف"),
        ("Letterheads", "ورق رسمي"), ("Booklets", "كتيبات صغيرة"), ("Stickers", "ملصقات لاصقة"), ("Magazines", "مجلات"),
    ]
    PAPERS = [("Glossy Art Paper", "ورق آرت لامع"), ("Matte Art Paper", "ورق آرت مطفي"), ("Kraft Paper", "ورق كرافت"), ("Offset Paper", "ورق أوفست"), ("Cardstock", "ورق مقوى"), ("Newsprint", "ورق جرائد"), ("Recycled Paper", "ورق معاد تدويره")]
    FINISHING = ["Lamination", "UV Coating", "Spot UV", "Foil Stamping", "Embossing", "Die Cutting", "Folding", "Binding", "Perforation", "Creasing"]
    COLOR_MODES = ["CMYK", "RGB", "Pantone", "Grayscale", "CMYK + Spot Color"]
    PRESSES = ["Offset Press 1", "Offset Press 2", "Digital Press A", "Digital Press B", "Large Format 1", "Large Format 2"]
    JOB_STATUSES = ["draft", "quoted", "approved", "prepress", "printing", "finishing", "ready", "delivered", "cancelled"]
    PRIORITIES = ["low", "normal", "normal", "high", "urgent"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Print Products")
    def get_print_products(self):
        """Returns supported print product types in English and Arabic.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``name_en``, ``name_ar``.

        Example:
        | ${values}= | Get Print Products |
        """
        return [{"name_en": en, "name_ar": ar} for en, ar in self.PRODUCTS]

    @keyword("Get Paper Types")
    def get_paper_types(self):
        """Returns supported paper types in English and Arabic.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``name_en``, ``name_ar``.

        Example:
        | ${values}= | Get Paper Types |
        """
        return [{"name_en": en, "name_ar": ar} for en, ar in self.PAPERS]

    @keyword("Generate Print Job")
    def generate_print_job(self, customer_name=None, product=None, quantity=None, paper_type=None, status=None, priority=None):
        """Generates a print job with specs, pricing, VAT and production schedule.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``paper_type`` (default ``None``): Optional paper type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``job_id``, ``job_number``, ``customer_name``, ``product``, ``product_ar``, ``quantity``, ``paper_type``, ``paper_type_ar``, ``paper_gsm``, ``sheet_size_cm``, ``color_mode``, ``colors``, ``sides``, ``finishing``, ``print_press``, ``plate_count``, ``unit_cost``, ``subtotal``, ``finishing_cost``, ``rush``, ``rush_fee``, ``vat``, ``total``, ``currency``, ``discount``, ``priority``, ``status``, ``order_date``, ``proof_due_date``, ``production_start_date``, ``due_date``, ``production_days``, ``sales_rep``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Print Job |
        """
        if product:
            found = next((p for p in self.PRODUCTS if product in p), None)
            prod_en, prod_ar = found if found else (product, product)
        else:
            prod_en, prod_ar = random.choice(self.PRODUCTS)
        if paper_type:
            found = next((p for p in self.PAPERS if paper_type in p), None)
            paper_en, paper_ar = found if found else (paper_type, paper_type)
        else:
            paper_en, paper_ar = random.choice(self.PAPERS)
        qty = int(quantity) if quantity is not None else random.choice([500, 1000, 2000, 5000, 10000, 25000])
        gsm = random.choice([80, 100, 115, 128, 150, 200, 250, 300, 350])
        width = random.choice([9, 10, 12, 18, 24, 36, 48])
        height = random.choice([12, 16, 18, 24, 36, 48, 60])
        colors = random.choice(["4/4", "4/0", "1/1", "2/2", "4/1", "0/0"])
        sides = "double" if colors.split("/")[1] != "0" else "single"
        unit_cost = round(random.uniform(0.05, 12.0) * (gsm / 150.0), 4)
        subtotal = round(unit_cost * qty, 2)
        finishing = random.sample(self.FINISHING, k=random.randint(0, 3))
        finishing_cost = round(len(finishing) * random.uniform(50, 600), 2)
        rush = random.choice([False, False, True])
        rush_fee = round((subtotal + finishing_cost) * 0.25, 2) if rush else 0.0
        vat = round((subtotal + finishing_cost + rush_fee) * 0.15, 2)
        now = self._now()
        production_days = random.choice([1, 2, 3, 5, 7, 10])
        return {
            "job_id": f"prt_{secrets.token_hex(5)}",
            "job_number": f"PJ-{now.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name or random.choice(["Al Noor Trading", "Riyadh Events", "Gulf Marketing Co.", "Saudi Tech Expo"]),
            "product": prod_en,
            "product_ar": prod_ar,
            "quantity": qty,
            "paper_type": paper_en,
            "paper_type_ar": paper_ar,
            "paper_gsm": gsm,
            "sheet_size_cm": f"{width} x {height}",
            "color_mode": random.choice(self.COLOR_MODES),
            "colors": colors,
            "sides": sides,
            "finishing": finishing,
            "print_press": random.choice(self.PRESSES),
            "plate_count": random.randint(0, 8) if "Offset" in random.choice(self.PRESSES) else 0,
            "unit_cost": unit_cost,
            "subtotal": subtotal,
            "finishing_cost": finishing_cost,
            "rush": rush,
            "rush_fee": rush_fee,
            "vat": vat,
            "total": round(subtotal + finishing_cost + rush_fee + vat, 2),
            "currency": "SAR",
            "discount": round(random.choice([0.0, 0.0, 0.0, 0.05]) * (subtotal + finishing_cost), 2),
            "priority": priority or random.choice(self.PRIORITIES),
            "status": status or random.choice(self.JOB_STATUSES),
            "order_date": now.date().isoformat(),
            "proof_due_date": (now.date() + timedelta(days=random.choice([1, 2]))).isoformat(),
            "production_start_date": (now.date() + timedelta(days=random.choice([1, 2, 3]))).isoformat(),
            "due_date": (now.date() + timedelta(days=production_days)).isoformat(),
            "production_days": production_days,
            "sales_rep": f"rep_{secrets.token_hex(3)}",
            "notes": random.choice(["", "Match Pantone 286C", "Customer to approve proof", "Deliver to warehouse", "Handle with care"]),
            "created_at": self._iso(now),
        }

    @keyword("Generate Print Quote")
    def generate_print_quote(self, customer_name=None, product=None, quantity=None, validity_days=None, items_count=None):
        """Generates a print quotation with line items, discount, VAT and validity.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``validity_days`` (default ``None``): Optional day offset/value for validity days; derived from today when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.

        Returns:
        Dictionary with keys: ``quote_id``, ``quote_number``, ``customer_name``, ``items``, ``items_count``, ``subtotal``, ``discount``, ``after_discount``, ``vat``, ``total``, ``currency``, ``lead_time_days``, ``delivery_included``, ``payment_terms``, ``issue_date``, ``valid_until``, ``validity_days``, ``status``, ``prepared_by``, ``created_at``.

        Example:
        | ${result}= | Generate Print Quote |
        """
        count = int(items_count) if items_count is not None else random.randint(1, 4)
        items = []
        subtotal = 0.0
        for _ in range(count):
            job = self.generate_print_job(customer_name=customer_name, product=product, quantity=quantity if count == 1 else None)
            items.append({
                "product": job["product"],
                "description": f"{job['product']} - {job['paper_gsm']}gsm {job['paper_type']} - {job['colors']} - {job['quantity']} pcs",
                "quantity": job["quantity"],
                "unit_price": job["unit_cost"],
                "line_total": job["subtotal"],
                "finishing": job["finishing"],
                "finishing_cost": job["finishing_cost"],
            })
            subtotal += job["subtotal"] + job["finishing_cost"]
        subtotal = round(subtotal, 2)
        discount = round(subtotal * random.choice([0.0, 0.05, 0.1]), 2)
        after_discount = round(subtotal - discount, 2)
        vat = round(after_discount * 0.15, 2)
        total = round(after_discount + vat, 2)
        validity = int(validity_days) if validity_days is not None else random.choice([7, 14, 15, 30])
        now = self._now()
        return {
            "quote_id": f"pq_{secrets.token_hex(4)}",
            "quote_number": f"PQ-{now.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name or random.choice(["Al Noor Trading", "Riyadh Events", "Gulf Marketing Co.", "Saudi Tech Expo"]),
            "items": items,
            "items_count": len(items),
            "subtotal": subtotal,
            "discount": discount,
            "after_discount": after_discount,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "lead_time_days": random.choice([2, 3, 5, 7, 10, 14]),
            "delivery_included": random.choice([True, False]),
            "payment_terms": random.choice(["50% advance, 50% on delivery", "Full payment before production", "Net 15", "Net 30"]),
            "issue_date": now.date().isoformat(),
            "valid_until": (now.date() + timedelta(days=validity)).isoformat(),
            "validity_days": validity,
            "status": random.choice(["draft", "sent", "sent", "accepted", "rejected", "expired"]),
            "prepared_by": f"rep_{secrets.token_hex(3)}",
            "created_at": self._iso(now),
        }

    @keyword("Generate Paper Stock Record")
    def generate_paper_stock_record(self, paper_type=None, gsm=None, warehouse=None):
        """Generates a paper stock inventory record with sheets, cost and reorder status.

        Arguments:
        - ``paper_type`` (default ``None``): Optional paper type override; a realistic value is chosen when omitted.
        - ``gsm`` (default ``None``): Optional gsm value; the default or a generated value is used when omitted.
        - ``warehouse`` (default ``None``): Optional warehouse value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``stock_id``, ``paper_type``, ``paper_type_ar``, ``gsm``, ``sheet_size_cm``, ``sheets_available``, ``sheets_reserved``, ``sheets_damaged``, ``reorder_level``, ``reorder_needed``, ``cost_per_sheet``, ``total_value``, ``currency``, ``supplier``, ``warehouse``, ``location``, ``last_received_at``, ``status``, ``updated_at``.

        Example:
        | ${result}= | Generate Paper Stock Record |
        """
        if paper_type:
            found = next((p for p in self.PAPERS if paper_type in p), None)
            paper_en, paper_ar = found if found else (paper_type, paper_type)
        else:
            paper_en, paper_ar = random.choice(self.PAPERS)
        weight = int(gsm) if gsm is not None else random.choice([70, 80, 100, 120, 150, 200, 250, 300, 350])
        sheets = random.randint(0, 50000)
        reorder = random.choice([1000, 2000, 5000, 10000])
        sheet_cost = round(weight * random.uniform(0.003, 0.02), 4)
        return {
            "stock_id": f"ps_{secrets.token_hex(4)}",
            "paper_type": paper_en,
            "paper_type_ar": paper_ar,
            "gsm": weight,
            "sheet_size_cm": random.choice(["70 x 100", "64 x 90", "50 x 70", "100 x 140", "33 x 48"]),
            "sheets_available": sheets,
            "sheets_reserved": min(sheets, random.randint(0, max(1, sheets // 5))) if sheets else 0,
            "sheets_damaged": random.randint(0, 50) if sheets else 0,
            "reorder_level": reorder,
            "reorder_needed": sheets <= reorder,
            "cost_per_sheet": sheet_cost,
            "total_value": round(sheets * sheet_cost, 2),
            "currency": "SAR",
            "supplier": random.choice(["Paper World Co.", "Gulf Paper Supplies", "Saudi Print Materials", "Global Paper Trading"]),
            "warehouse": warehouse or random.choice(["Main Warehouse - Riyadh", "Jeddah Store", "Dammam Store"]),
            "location": f"Rack {random.choice(['A', 'B', 'C', 'D'])}-{random.randint(1, 20)}",
            "last_received_at": (date.today() - timedelta(days=random.randint(1, 60))).isoformat(),
            "status": "out_of_stock" if sheets == 0 else ("low_stock" if sheets <= reorder else "in_stock"),
            "updated_at": self._iso(self._now()),
        }

    @keyword("Generate Press Schedule")
    def generate_press_schedule(self, job=None, press=None, operator=None, status=None):
        """Generates a press schedule slot with setup/run times and ink details.

        Arguments:
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``press`` (default ``None``): Optional press value; the default or a generated value is used when omitted.
        - ``operator`` (default ``None``): Optional operator value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``schedule_id``, ``schedule_number``, ``job_id``, ``job_number``, ``product``, ``quantity``, ``press``, ``operator``, ``shift``, ``scheduled_start``, ``setup_minutes``, ``run_minutes``, ``scheduled_end``, ``speed_sheets_per_hour``, ``waste_sheets``, ``ink_colors``, ``paper_required_sheets``, ``status``, ``priority``, ``created_at``.

        Example:
        | ${result}= | Generate Press Schedule |
        """
        job = job or self.generate_print_job()
        press = press or random.choice(self.PRESSES)
        now = self._now()
        start = now + timedelta(hours=random.randint(1, 72))
        setup = random.randint(10, 90)
        run_minutes = random.randint(30, 600)
        return {
            "schedule_id": f"psc_{secrets.token_hex(4)}",
            "schedule_number": f"PS-{random.randint(100000, 999999)}",
            "job_id": job.get("job_id"),
            "job_number": job.get("job_number"),
            "product": job.get("product"),
            "quantity": job.get("quantity"),
            "press": press,
            "operator": operator or f"op_{secrets.token_hex(3)}",
            "shift": random.choice(["Morning", "Evening", "Night"]),
            "scheduled_start": self._iso(start),
            "setup_minutes": setup,
            "run_minutes": run_minutes,
            "scheduled_end": self._iso(start + timedelta(minutes=setup + run_minutes)),
            "speed_sheets_per_hour": random.randint(1000, 15000),
            "waste_sheets": random.randint(20, 300),
            "ink_colors": random.sample(["Cyan", "Magenta", "Yellow", "Black", "Spot Gold", "Spot Silver", "Pantone 286C", "Pantone 485C"], k=random.randint(1, 5)),
            "paper_required_sheets": int(job.get("quantity", 1000)) + random.randint(20, 300),
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "completed", "delayed", "cancelled"]),
            "priority": job.get("priority", "normal"),
            "created_at": self._iso(now),
        }

    @keyword("Generate Finishing Task")
    def generate_finishing_task(self, job=None, finishing_type=None, operator=None, status=None):
        """Generates a post-press finishing task with quantity, waste and due time.

        Arguments:
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``finishing_type`` (default ``None``): Optional finishing type override; a realistic value is chosen when omitted.
        - ``operator`` (default ``None``): Optional operator value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``task_id``, ``task_number``, ``job_id``, ``job_number``, ``product``, ``finishing_type``, ``quantity_in``, ``quantity_completed``, ``quantity_waste``, ``machine``, ``operator``, ``due_at``, ``estimated_minutes``, ``status``, ``quality_check_passed``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Finishing Task |
        """
        job = job or self.generate_print_job()
        finishing_options = list(self.FINISHING)
        finishing_type = finishing_type or random.choice(finishing_options)
        if finishing_type not in finishing_options:
            finishing_type = random.choice(finishing_options)
        qty = int(job.get("quantity", 1000))
        due = self._now() + timedelta(hours=random.randint(2, 72))
        return {
            "task_id": f"fin_{secrets.token_hex(4)}",
            "task_number": f"FT-{random.randint(100000, 999999)}",
            "job_id": job.get("job_id"),
            "job_number": job.get("job_number"),
            "product": job.get("product"),
            "finishing_type": finishing_type,
            "quantity_in": qty,
            "quantity_completed": random.randint(0, qty),
            "quantity_waste": random.randint(0, max(1, qty // 100)),
            "machine": random.choice(["Laminator 1", "UV Coater", "Foil Press 1", "Die Cutter 1", "Folder 1", "Perfect Binder 1"]),
            "operator": operator or f"op_{secrets.token_hex(3)}",
            "due_at": self._iso(due),
            "estimated_minutes": random.randint(15, 300),
            "status": status or random.choice(["queued", "queued", "in_progress", "completed", "on_hold", "rework"]),
            "quality_check_passed": random.choice([True, True, None]),
            "notes": random.choice(["", "Check registration before cutting", "Extra care on foil area", "Customer approved finish"]),
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Color Proof")
    def generate_color_proof(self, job=None, color_mode=None, approved=None):
        """Generates a color proof record with delta-E readings and approval status.

        Arguments:
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``color_mode`` (default ``None``): Optional color mode value; the default or a generated value is used when omitted.
        - ``approved`` (default ``None``): Boolean approval flag.

        Returns:
        Dictionary with keys: ``proof_id``, ``proof_number``, ``job_id``, ``job_number``, ``product``, ``color_mode``, ``proof_type``, ``ink_set``, ``delta_e``, ``max_delta_e_threshold``, ``color_passed``, ``reviewed_by``, ``reviewed_at``, ``approved``, ``revision_number``, ``status``, ``comments``.

        Example:
        | ${result}= | Generate Color Proof |
        """
        job = job or self.generate_print_job()
        color_mode = color_mode or job.get("color_mode") or random.choice(self.COLOR_MODES)
        delta_e = round(random.uniform(0.5, 6.0), 2)
        is_approved = bool(approved) if approved is not None else delta_e <= 3.5
        return {
            "proof_id": f"prf_{secrets.token_hex(4)}",
            "proof_number": f"CP-{random.randint(100000, 999999)}",
            "job_id": job.get("job_id"),
            "job_number": job.get("job_number"),
            "product": job.get("product"),
            "color_mode": color_mode,
            "proof_type": random.choice(["Digital Proof", "Hard Proof", "Press Proof", "Soft Proof"]),
            "ink_set": random.sample(["Cyan", "Magenta", "Yellow", "Black", "Orange", "Green", "Violet"], k=4) if "CMYK" in color_mode else [color_mode],
            "delta_e": delta_e,
            "max_delta_e_threshold": 3.5,
            "color_passed": delta_e <= 3.5,
            "reviewed_by": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "reviewed_at": self._iso(self._now() - timedelta(hours=random.randint(1, 48))),
            "approved": is_approved,
            "revision_number": random.randint(1, 4),
            "status": "approved" if is_approved else random.choice(["pending_customer", "rejected", "revising"]),
            "comments": random.choice(["", "Colors look good", "Adjust magenta slightly", "Match brand Pantone", "Customer requested revision"]),
        }

    @keyword("Generate Print Delivery")
    def generate_print_delivery(self, job=None, courier=None, city=None, status=None):
        """Generates a print delivery record with packaging, courier and dispatch date.

        Arguments:
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``courier`` (default ``None``): Optional courier value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``delivery_id``, ``delivery_number``, ``job_id``, ``job_number``, ``customer_name``, ``product``, ``copies``, ``boxes_count``, ``packaging``, ``courier``, ``tracking_number``, ``city``, ``delivery_address``, ``dispatch_at``, ``expected_delivery_at``, ``delivered_at``, ``status``, ``proof_of_delivery``, ``receiver_name``, ``delivery_cost``, ``currency``, ``notes``.

        Example:
        | ${result}= | Generate Print Delivery |
        """
        job = job or self.generate_print_job()
        city = city or random.choice(self.CITIES)
        dispatch = self._now() + timedelta(hours=random.randint(1, 48))
        return {
            "delivery_id": f"pdl_{secrets.token_hex(4)}",
            "delivery_number": f"DLV-{random.randint(100000, 999999)}",
            "job_id": job.get("job_id"),
            "job_number": job.get("job_number"),
            "customer_name": job.get("customer_name"),
            "product": job.get("product"),
            "copies": job.get("quantity"),
            "boxes_count": max(1, int(job.get("quantity", 1000)) // random.randint(250, 1000)),
            "packaging": random.choice(["Shrink wrapped", "Carton boxes", "Palletized", "Envelopes", "Bundled with straps"]),
            "courier": courier or random.choice(["SMSA Express", "Aramex", "DHL", "Own Fleet", "Naqel"]),
            "tracking_number": f"TRK{random.randint(1000000000, 9999999999)}",
            "city": city,
            "delivery_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Corniche Road', 'Industrial Area'])} - {city}",
            "dispatch_at": self._iso(dispatch),
            "expected_delivery_at": self._iso(dispatch + timedelta(hours=random.randint(4, 48))),
            "delivered_at": self._iso(dispatch + timedelta(hours=random.randint(2, 24))) if random.random() < 0.3 else None,
            "status": status or random.choice(["pending", "packed", "dispatched", "in_transit", "delivered", "delivered", "failed"]),
            "proof_of_delivery": random.choice([True, True, False]),
            "receiver_name": f"{random.choice(['Ahmed', 'Khalid', 'Omar', 'Faisal'])} {random.choice(['Al-Harbi', 'Al-Qahtani'])}",
            "delivery_cost": round(random.uniform(0, 500), 2),
            "currency": "SAR",
            "notes": random.choice(["", "Call before delivery", "Deliver to loading dock", "Fragile - do not stack"]),
        }
