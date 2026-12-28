import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class OpticalDataGenerator:
    """
    Robot Framework library for optical/eyewear test data: frames, lens
    products, prescriptions, eye-exam appointments, optical orders, contact
    lens orders and insurance claims.

    Examples:
    | ${frame}= | Generate Eyewear Frame | style="Rectangle" |
    | ${rx}= | Generate Eye Prescription | customer_name="Ahmed Ali" |
    | ${order}= | Generate Optical Order | frame=${frame} | prescription=${rx} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    FRAME_STYLES = ["Rectangle", "Round", "Cat Eye", "Aviator", "Square", "Oval", "Browline", "Wayfarer", "Rimless", "Half Rim", "Sport Wrap"]
    FRAME_MATERIALS = ["Acetate", "Metal", "Titanium", "Stainless Steel", "TR90", "Ultem", "Wood", "Carbon Fiber", "Combination"]
    FRAME_SHAPES = ["Full Rim", "Half Rim", "Rimless", "Folding", "Clip-On"]
    FRAME_COLORS = ["Black", "Tortoise", "Gold", "Silver", "Blue", "Brown", "Clear", "Rose Gold", "Green", "Gunmetal", "Maroon"]
    GENDERS = ["Men", "Women", "Unisex", "Kids"]
    LENS_TYPES = ["Single Vision", "Bifocal", "Progressive", "Reading", "Blue Light", "Photochromic", "Polarized", "Office", "Sports"]
    LENS_MATERIALS = ["CR-39", "Polycarbonate", "Trivex", "High Index 1.60", "High Index 1.67", "High Index 1.74", "Glass"]
    LENS_COATINGS = ["Anti-Reflective", "UV400", "Scratch Resistant", "Hydrophobic", "Anti-Fog", "Blue Light Filter", "Photochromic", "Mirror", "Tinted"]
    EXAM_TYPES = ["Comprehensive Eye Exam", "Contact Lens Fitting", "Follow-Up", "Child Eye Exam", "Diabetic Eye Check", "Dry Eye Assessment", "Retinal Imaging"]
    INSURERS = ["Bupa Arabia", "Tawuniya", "MedGulf", "Al Rajhi Takaful", "Walaa", "Gulf Union", "Self-Pay"]
    ORDER_STATUSES = ["draft", "quoted", "confirmed", "sent_to_lab", "lens_fitting", "glazing", "ready", "delivered", "cancelled"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    BRANDS = ["Ray-Ban", "Oakley", "Gucci", "Prada", "Persol", "Tom Ford", "Silhouette", "Lindberg", "Police", "Carrera", "Local Brand"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Mariam"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Dosari"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(OpticalDataGenerator.FIRST_NAMES)} {random.choice(OpticalDataGenerator.LAST_NAMES)}"

    @keyword("Get Frame Styles")
    def get_frame_styles(self):
        """Returns supported eyewear frame styles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Frame Styles |
        """
        return list(self.FRAME_STYLES)

    @keyword("Get Lens Types")
    def get_lens_types(self):
        """Returns supported optical lens types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Lens Types |
        """
        return list(self.LENS_TYPES)

    @keyword("Generate Eyewear Frame")
    def generate_eyewear_frame(self, model=None, style=None, material=None, color=None, brand=None, price=None):
        """Generates an eyewear frame with dimensions, style, brand, price and stock.

        Arguments:
        - ``model`` (default ``None``): Optional model override.
        - ``style`` (default ``None``): Optional style override for the artist or design.
        - ``material`` (default ``None``): Optional recyclable material override.
        - ``color`` (default ``None``): Optional color value; the default or a generated value is used when omitted.
        - ``brand`` (default ``None``): Optional brand override.
        - ``price`` (default ``None``): Optional price override (SAR).

        Returns:
        Dictionary with keys: ``frame_id``, ``sku``, ``brand``, ``model``, ``name``, ``style``, ``frame_shape``, ``material``, ``color``, ``gender``, ``lens_width_mm``, ``bridge_width_mm``, ``temple_length_mm``, ``frame_width_mm``, ``weight_g``, ``hinge_type``, ``nose_pad_type``, ``rx_ready``, ``prescription_type_supported``, ``price``, ``cost``, ``currency``, ``stock_quantity``, ``reorder_level``, ``supplier``, ``warranty_months``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Eyewear Frame |
        """
        style = style or random.choice(self.FRAME_STYLES)
        if style not in self.FRAME_STYLES:
            raise ValueError(f"Unsupported style '{style}'")
        material = material or random.choice(self.FRAME_MATERIALS)
        brand = brand or random.choice(self.BRANDS)
        color = color or random.choice(self.FRAME_COLORS)
        frame_price = round(float(price), 2) if price is not None else round(random.uniform(180, 2500), 2)
        stock = random.randint(0, 40)
        return {
            "frame_id": f"frm_{secrets.token_hex(4)}",
            "sku": f"FR-{brand[:3].upper()}-{random.randint(10000, 99999)}",
            "brand": brand,
            "model": model or f"{random.choice(['RX', 'OP', 'AIR', 'CLASSIC', 'LUX', 'FLEX', 'URBAN'])}-{random.randint(1000, 9999)}",
            "name": f"{brand} {style} {material} Frame",
            "style": style,
            "frame_shape": random.choice(self.FRAME_SHAPES),
            "material": material,
            "color": color,
            "gender": random.choice(self.GENDERS),
            "lens_width_mm": random.choice([46, 48, 50, 52, 54, 56, 58]),
            "bridge_width_mm": random.choice([16, 17, 18, 19, 20, 21, 22]),
            "temple_length_mm": random.choice([135, 140, 145, 150]),
            "frame_width_mm": random.randint(125, 155),
            "weight_g": random.randint(8, 35),
            "hinge_type": random.choice(["Spring", "Standard", "Flex", "Rimless mount"]),
            "nose_pad_type": random.choice(["Adjustable", "Fixed", "Integrated"]),
            "rx_ready": random.choice([True, True, True, False]),
            "prescription_type_supported": random.sample(["Single Vision", "Progressive", "Bifocal", "Reading"], k=random.randint(1, 3)),
            "price": frame_price,
            "cost": round(frame_price * random.uniform(0.3, 0.55), 2),
            "currency": "SAR",
            "stock_quantity": stock,
            "reorder_level": random.choice([2, 3, 5]),
            "supplier": random.choice(["Optical Distribution KSA", "Gulf Eyewear", "Brand Agent", "Imported - Italy", "Imported - China"]),
            "warranty_months": random.choice([6, 12, 24]),
            "status": "out_of_stock" if stock == 0 else random.choice(["active", "active", "active", "new", "discontinued"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 400))),
        }

    @keyword("Generate Lens Product")
    def generate_lens_product(self, lens_type=None, material=None, index_value=None, price=None):
        """Generates an optical lens product with type, index, coatings and pricing.

        Arguments:
        - ``lens_type`` (default ``None``): Optional lens type override; a realistic value is chosen when omitted.
        - ``material`` (default ``None``): Optional recyclable material override.
        - ``index_value`` (default ``None``): Optional index value override; generated when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).

        Returns:
        Dictionary with keys: ``lens_id``, ``sku``, ``name``, ``lens_type``, ``material``, ``refractive_index``, ``diameter_mm``, ``sphere_range``, ``cylinder_range``, ``add_power_options``, ``corridor_length_mm``, ``coatings_included``, ``uv_protection``, ``impact_resistant``, ``price_per_pair``, ``price_per_lens``, ``cost``, ``currency``, ``stock_pairs``, ``tint_options``, ``supplier``, ``status``.

        Example:
        | ${result}= | Generate Lens Product |
        """
        lens_type = lens_type or random.choice(self.LENS_TYPES)
        if lens_type not in self.LENS_TYPES:
            raise ValueError(f"Unsupported lens_type '{lens_type}'")
        material = material or random.choice(self.LENS_MATERIALS)
        default_index = {"CR-39": 1.49, "Polycarbonate": 1.59, "Trivex": 1.53, "High Index 1.60": 1.60, "High Index 1.67": 1.67, "High Index 1.74": 1.74, "Glass": 1.52}.get(material, round(random.uniform(1.5, 1.74), 2))
        index_value = float(index_value) if index_value is not None else default_index
        lens_price = round(float(price), 2) if price is not None else round(random.uniform(80, 1800), 2)
        stock = random.randint(0, 200)
        return {
            "lens_id": f"lens_{secrets.token_hex(4)}",
            "sku": f"LN-{random.randint(10000, 99999)}",
            "name": f"{lens_type} {material} {index_value} Lens",
            "lens_type": lens_type,
            "material": material,
            "refractive_index": index_value,
            "diameter_mm": random.choice([65, 70, 75, 80]),
            "sphere_range": f"-{random.choice([6, 8, 10, 12, 15])}.00 to +{random.choice([4, 6, 8])}.00",
            "cylinder_range": f"0.00 to -{random.choice([2, 4, 6])}.00",
            "add_power_options": [1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 3.0] if lens_type in ("Progressive", "Bifocal", "Reading") else [],
            "corridor_length_mm": random.choice([11, 13, 15, 17]) if lens_type == "Progressive" else None,
            "coatings_included": random.sample(self.LENS_COATINGS, k=random.randint(2, 4)),
            "uv_protection": random.choice([True, True, True, False]),
            "impact_resistant": material in ("Polycarbonate", "Trivex") or random.choice([False, True]),
            "price_per_pair": lens_price,
            "price_per_lens": round(lens_price / 2.0, 2),
            "cost": round(lens_price * random.uniform(0.25, 0.5), 2),
            "currency": "SAR",
            "stock_pairs": stock,
            "tint_options": random.sample(["Clear", "Grey", "Brown", "Green", "Blue", "Photochromic", "Mirror"], k=random.randint(1, 4)),
            "supplier": random.choice(["Essilor", "Zeiss", "Hoya", "Rodenstock", "Local Optical Lab", "Imported"]),
            "status": "out_of_stock" if stock == 0 else random.choice(["active", "active", "active", "discontinued"]),
        }

    @keyword("Generate Eye Prescription")
    def generate_eye_prescription(self, customer_name=None, optometrist_name=None, exam_date=None, insurance=None):
        """Generates an eye prescription with sphere/cylinder/axis for both eyes and PD.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``optometrist_name`` (default ``None``): Optional optometrist name override; a realistic value is chosen when omitted.
        - ``exam_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``insurance`` (default ``None``): Optional insurance value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``prescription_id``, ``prescription_number``, ``customer_name``, ``customer_phone``, ``date_of_birth``, ``exam_date``, ``expiry_date``, ``days_until_expiry``, ``optometrist_name``, ``clinic``, ``right_eye``, ``left_eye``, ``pupillary_distance_mm``, ``near_pd_mm``, ``dominant_eye``, ``lens_recommendation``, ``coatings_recommended``, ``frame_recommendation``, ``medical_notes``, ``insurance``, ``verified``, ``status``.

        Example:
        | ${result}= | Generate Eye Prescription |
        """
        def eye():
            return {
                "sphere": round(random.uniform(-8.0, 6.0), 2),
                "cylinder": round(random.uniform(-3.5, 0.0), 2),
                "axis": random.choice([0, 5, 10, 15, 30, 45, 60, 75, 90, 105, 120, 135, 150, 165, 175, 180]),
                "add": random.choice([0.0, 0.0, 0.0, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5]),
                "prism": random.choice([0.0, 0.0, 0.0, 0.5, 1.0]),
                "base": random.choice(["None", "In", "Out", "Up", "Down"]),
                "visual_acuity": random.choice(["20/20", "20/25", "20/30", "20/40", "20/50", "6/6", "6/9"]),
            }
        examined = date.fromisoformat(str(exam_date)[:10]) if exam_date else date.today() - timedelta(days=random.randint(0, 60))
        expiry = examined + timedelta(days=random.choice([365, 730]))
        return {
            "prescription_id": f"rx_{secrets.token_hex(4)}",
            "prescription_number": f"RX-{examined.year}-{random.randint(100000, 999999)}",
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "date_of_birth": (date.today() - timedelta(days=random.randint(365 * 8, 365 * 75))).isoformat(),
            "exam_date": examined.isoformat(),
            "expiry_date": expiry.isoformat(),
            "days_until_expiry": (expiry - date.today()).days,
            "optometrist_name": optometrist_name or f"Dr. {self._person()}",
            "clinic": random.choice(["Riyadh Optical Center", "Jeddah Eye Clinic", "Dammam Vision Care", "Clear Sight Optical"]),
            "right_eye": eye(),
            "left_eye": eye(),
            "pupillary_distance_mm": round(random.uniform(54, 72), 1),
            "near_pd_mm": round(random.uniform(52, 70), 1),
            "dominant_eye": random.choice(["Right", "Left"]),
            "lens_recommendation": random.choice(self.LENS_TYPES),
            "coatings_recommended": random.sample(self.LENS_COATINGS, k=random.randint(2, 4)),
            "frame_recommendation": random.choice(["Full Rim", "Half Rim", "Rimless", "Lightweight Titanium"]),
            "medical_notes": random.choice(["", "Mild dry eye", "Astigmatism", "Myopia progression", "Monitor every 6 months", "No contacts recommended"]),
            "insurance": insurance or random.choice(self.INSURERS),
            "verified": random.choice([True, True, False]),
            "status": random.choice(["active", "active", "active", "expired", "superseded"]),
        }

    @keyword("Generate Optical Order")
    def generate_optical_order(self, customer_name=None, frame=None, prescription=None, lens_type=None, coatings=None, status=None):
        """Generates an optical order with frame, lenses, coatings, VAT and lab status.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``frame`` (default ``None``): Optional frame value; the default or a generated value is used when omitted.
        - ``prescription`` (default ``None``): Optional prescription value; the default or a generated value is used when omitted.
        - ``lens_type`` (default ``None``): Optional lens type override; a realistic value is chosen when omitted.
        - ``coatings`` (default ``None``): Optional coatings value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``customer_name``, ``customer_phone``, ``frame_id``, ``frame_sku``, ``frame_name``, ``prescription_id``, ``prescription``, ``lens_type``, ``lens_material``, ``lens_index``, ``coatings``, ``tint``, ``frame_price``, ``lens_price``, ``coating_cost``, ``subtotal``, ``discount``, ``vat``, ``total``, ``deposit_paid``, ``currency``, ``payment_method``, ``insurance_claim``, ``lab_name``, ``lab_status``, ``order_date``, ``estimated_ready_date``, ``days_until_ready``, ``delivery_method``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Optical Order |
        """
        frame = frame or self.generate_eyewear_frame()
        prescription = prescription or self.generate_eye_prescription(customer_name=customer_name)
        lens_type = lens_type or prescription.get("lens_recommendation") or random.choice(self.LENS_TYPES)
        if lens_type not in self.LENS_TYPES:
            lens_type = "Single Vision"
        coatings = coatings or random.sample(self.LENS_COATINGS, k=random.randint(1, 3))
        lens_price = round(random.uniform(150, 1400), 2)
        frame_price = float(frame.get("price", 500))
        coating_cost = round(len(coatings) * random.uniform(30, 180), 2)
        subtotal = round(frame_price + lens_price + coating_cost, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1, 0.15]), 2)
        after = round(subtotal - discount, 2)
        vat = round(after * 0.15, 2)
        total = round(after + vat, 2)
        now = self._now()
        due = now.date() + timedelta(days=random.choice([1, 2, 3, 5, 7]))
        return {
            "order_id": f"opt_{secrets.token_hex(5)}",
            "order_number": f"OPT-{now.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name or prescription.get("customer_name"),
            "customer_phone": prescription.get("customer_phone", f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}"),
            "frame_id": frame.get("frame_id"),
            "frame_sku": frame.get("sku"),
            "frame_name": frame.get("name"),
            "prescription_id": prescription.get("prescription_id"),
            "prescription": prescription,
            "lens_type": lens_type,
            "lens_material": random.choice(self.LENS_MATERIALS),
            "lens_index": random.choice([1.49, 1.56, 1.59, 1.6, 1.67, 1.74]),
            "coatings": coatings,
            "tint": random.choice(["Clear", "Clear", "Grey", "Brown", "Photochromic"]),
            "frame_price": frame_price,
            "lens_price": lens_price,
            "coating_cost": coating_cost,
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": total,
            "deposit_paid": round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Insurance"]),
            "insurance_claim": random.choice([None, None, f"CLM-{random.randint(100000, 999999)}"]),
            "lab_name": random.choice(["In-house Lab", "Riyadh Optical Lab", "Jeddah Lens Center", "Express Glazing Lab"]),
            "lab_status": random.choice(["pending", "lens_order", "in_production", "quality_check", "completed", "remake"]),
            "order_date": now.date().isoformat(),
            "estimated_ready_date": due.isoformat(),
            "days_until_ready": (due - now.date()).days,
            "delivery_method": random.choice(["Store pickup", "Home delivery", "Courier"]),
            "status": status or random.choice(self.ORDER_STATUSES),
            "notes": random.choice(["", "Customer will pick up", "Rush order", "Check PD before glazing", "Use thin lenses", "Call when ready"]),
            "created_at": self._iso(now),
        }

    @keyword("Generate Eye Exam Appointment")
    def generate_eye_exam_appointment(self, customer_name=None, optometrist_name=None, days_ahead=None, exam_type=None, status=None, time=None):
        """Generates an eye-exam appointment with date, time, duration, fee and insurance.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``optometrist_name`` (default ``None``): Optional optometrist name override; a realistic value is chosen when omitted.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``exam_type`` (default ``None``): Optional exam type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``time`` (default ``None``): Optional time value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``booking_reference``, ``customer_name``, ``customer_phone``, ``optometrist_name``, ``exam_type``, ``appointment_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``branch``, ``fee``, ``deposit_paid``, ``currency``, ``insurance``, ``insurance_approved``, ``new_patient``, ``reason``, ``status``, ``reminder_sent``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Eye Exam Appointment |
        """
        exam_type = exam_type or random.choice(self.EXAM_TYPES)
        if exam_type not in self.EXAM_TYPES:
            exam_type = random.choice(self.EXAM_TYPES)
        day = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([0, 1, 2, 3, 5, 7, 14]))
        slot = time or random.choice(["09:00", "10:00", "10:30", "11:00", "13:00", "15:00", "16:30", "18:00"])
        hour, minute = [int(part) for part in slot.split(":")[:2]]
        duration = random.choice([15, 20, 30, 45])
        fee = round(random.uniform(100, 500), 2)
        start_dt = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        return {
            "appointment_id": f"eap_{secrets.token_hex(4)}",
            "booking_reference": f"EYE-{random.randint(100000, 999999)}",
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "optometrist_name": optometrist_name or f"Dr. {self._person()}",
            "exam_type": exam_type,
            "appointment_date": day.isoformat(),
            "start_time": f"{hour:02d}:{minute:02d}",
            "start_at": self._iso(start_dt),
            "end_at": self._iso(start_dt + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "branch": random.choice(["Riyadh - Olaya", "Riyadh - Malqa", "Jeddah - Tahlia", "Dammam - Corniche", "Khobar - Mall"]),
            "fee": fee,
            "deposit_paid": round(fee * 0.25, 2) if random.random() < 0.3 else 0.0,
            "currency": "SAR",
            "insurance": random.choice(self.INSURERS),
            "insurance_approved": random.choice([True, True, False]) if random.random() < 0.8 else False,
            "new_patient": random.choice([True, False]),
            "reason": random.choice(["Blurry vision", "Routine check-up", "Headaches", "Broken glasses", "Contact lens evaluation", "Dry eyes", "Annual exam"]),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "checked_in", "completed", "no_show", "cancelled"]),
            "reminder_sent": random.choice([True, False]),
            "notes": random.choice(["", "Bring current glasses", "Bring insurance card", "Try contact lenses", "Child appointment"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 200))),
        }

    @keyword("Generate Contact Lens Order")
    def generate_contact_lens_order(self, customer_name=None, brand=None, lens_type=None, quantity_boxes=None, status=None):
        """Generates a contact lens order with parameters, boxes, price and delivery.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``brand`` (default ``None``): Optional brand override.
        - ``lens_type`` (default ``None``): Optional lens type override; a realistic value is chosen when omitted.
        - ``quantity_boxes`` (default ``None``): Optional quantity boxes value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``customer_name``, ``customer_phone``, ``brand``, ``lens_type``, ``base_curve_mm``, ``diameter_mm``, ``right_power``, ``left_power``, ``cylinder``, ``axis``, ``boxes``, ``units_per_box``, ``total_lenses``, ``unit_price_per_box``, ``subtotal``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``delivery_method``, ``delivery_date``, ``trial_required``, ``fitting_confirmed``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Contact Lens Order |
        """
        brand = brand or random.choice(["Acuvue Oasys", "Air Optix", "Biofinity", "Dailies Total1", "SofLens", "Bausch + Lomb", "FreshLook", "Local Brand"])
        lens_type = lens_type or random.choice(["Daily", "Monthly", "Bi-Weekly", "Toric", "Multifocal", "Colored"])
        boxes = int(quantity_boxes) if quantity_boxes is not None else random.randint(1, 6)
        units_per_box = {"Daily": 30, "Monthly": 6, "Bi-Weekly": 12, "Toric": 6, "Multifocal": 6, "Colored": 2}.get(lens_type, 6)
        unit_price = round(random.uniform(40, 260), 2)
        subtotal = round(unit_price * boxes, 2)
        vat = round(subtotal * 0.15, 2)
        today = date.today()
        return {
            "order_id": f"cl_{secrets.token_hex(5)}",
            "order_number": f"CL-{today.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "brand": brand,
            "lens_type": lens_type,
            "base_curve_mm": random.choice([8.3, 8.4, 8.5, 8.6, 8.7, 8.8]),
            "diameter_mm": random.choice([13.8, 14.0, 14.1, 14.2, 14.5]),
            "right_power": round(random.uniform(-8.0, 4.0), 2),
            "left_power": round(random.uniform(-8.0, 4.0), 2),
            "cylinder": round(random.uniform(-2.5, 0.0), 2) if lens_type == "Toric" else 0.0,
            "axis": random.choice([10, 20, 45, 90, 120, 150, 180]) if lens_type == "Toric" else None,
            "boxes": boxes,
            "units_per_box": units_per_box,
            "total_lenses": boxes * units_per_box,
            "unit_price_per_box": unit_price,
            "subtotal": subtotal,
            "vat": vat,
            "total": round(subtotal + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Cash", "Credit Card"]),
            "payment_status": random.choice(["paid", "paid", "pending"]),
            "delivery_method": random.choice(["Store pickup", "Home delivery"]),
            "delivery_date": (today + timedelta(days=random.choice([1, 2, 3, 5]))).isoformat(),
            "trial_required": random.choice([True, False]),
            "fitting_confirmed": random.choice([True, True, False]),
            "status": status or random.choice(["new", "confirmed", "ordered", "shipped", "delivered", "delivered", "cancelled", "returned"]),
            "notes": random.choice(["", "First time wearing contacts", "Customer prefers daily lenses", "Check fit before ordering", "Reorder from previous"]),
        }

    @keyword("Generate Optical Insurance Claim")
    def generate_optical_insurance_claim(self, order=None, insurer=None, coverage_percent=None):
        """Generates an optical insurance claim with coverage, approval and patient share.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``insurer`` (default ``None``): Optional insurer value; the default or a generated value is used when omitted.
        - ``coverage_percent`` (default ``None``): Optional coverage percent value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``claim_id``, ``claim_number``, ``order_id``, ``order_number``, ``customer_name``, ``insurer``, ``policy_number``, ``member_id``, ``claim_total``, ``coverage_percent``, ``approved_amount``, ``patient_share``, ``currency``, ``submitted_date``, ``approved_date``, ``paid_date``, ``status``, ``rejection_reason``, ``notes``.

        Example:
        | ${result}= | Generate Optical Insurance Claim |
        """
        order = order or self.generate_optical_order()
        insurer = insurer or random.choice([i for i in self.INSURERS if i != "Self-Pay"])
        total = float(order.get("total", 800))
        cover = float(coverage_percent) if coverage_percent is not None else random.choice([50, 60, 70, 75, 80, 90, 100])
        approved_total = round(total * cover / 100.0, 2)
        patient_share = round(total - approved_total, 2)
        submitted = date.today() - timedelta(days=random.randint(1, 14))
        approved_date = submitted + timedelta(days=random.randint(1, 10))
        status = random.choice(["submitted", "under_review", "approved", "approved", "partially_approved", "rejected", "paid"])
        if status in ("rejected", "submitted", "under_review"):
            approved_total = 0.0 if status == "rejected" else approved_total
            patient_share = total if status == "rejected" else patient_share
        return {
            "claim_id": f"ocl_{secrets.token_hex(4)}",
            "claim_number": f"CLM-{submitted.year}-{random.randint(100000, 999999)}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "customer_name": order.get("customer_name"),
            "insurer": insurer,
            "policy_number": f"POL-{random.randint(10000000, 99999999)}",
            "member_id": f"MEM-{random.randint(100000, 999999)}",
            "claim_total": total,
            "coverage_percent": cover,
            "approved_amount": approved_total,
            "patient_share": patient_share,
            "currency": "SAR",
            "submitted_date": submitted.isoformat(),
            "approved_date": approved_date.isoformat() if status in ("approved", "partially_approved", "paid") else None,
            "paid_date": (approved_date + timedelta(days=random.randint(5, 30))).isoformat() if status == "paid" else None,
            "status": status,
            "rejection_reason": random.choice(["Not covered", "Missing prescription", "Duplicate claim", "Policy expired", "Pre-authorization required"]) if status == "rejected" else None,
            "notes": random.choice(["", "Pre-approved", "Attach prescription copy", "Pending member verification", "Reimbursement to patient"]),
        }
