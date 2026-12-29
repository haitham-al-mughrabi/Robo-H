import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class InteriorDesignDataGenerator:
    """
    Robot Framework library for interior-design test data: projects, rooms,
    mood boards, material selections, furniture procurement, fee invoices and
    site visits.

    Examples:
    | ${project}= | Generate Interior Design Project | project_type="Residential" |
    | ${room}= | Generate Room Design | project=${project} | room_type="Living Room" |
    | ${order}= | Generate Furniture Procurement Order | project=${project} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PROJECT_TYPES = ["Residential Apartment", "Villa", "Office", "Retail Store", "Hotel", "Restaurant", "Cafe", "Clinic", "School", "Mosque"]
    STYLES = ["Modern", "Contemporary", "Minimalist", "Scandinavian", "Industrial", "Traditional", "Arabic Majlis", "Classic", "Bohemian", "Luxury", "Japandi", "Art Deco"]
    ROOM_TYPES = ["Living Room", "Majlis", "Master Bedroom", "Bedroom", "Kitchen", "Dining Room", "Bathroom", "Office", "Kids Room", "Entryway", "Balcony", "Laundry Room"]
    FLOORING = ["Porcelain Tile", "Marble", "Engineered Wood", "Luxury Vinyl", "Carpet", "Epoxy", "Terrazzo", "Natural Stone"]
    WALL_FINISHES = ["Paint", "Wallpaper", "Wood Paneling", "Microcement", "Stone Cladding", "Textured Paint", "Tiles", "Wall Panels"]
    MATERIAL_CATEGORIES = ["Flooring", "Wall Paint", "Tile", "Fabric", "Wallpaper", "Lighting", "Stone", "Wood", "Metal", "Glass", "Leather"]
    MATERIALS = ["Porcelain Tile", "Oak Wood", "Walnut Veneer", "Brushed Brass", "Matte Black Metal", "Linen Fabric", "Velvet", "Tempered Glass", "Travertine Stone", "Terrazzo Tile", "Microcement", "Wallpaper"]
    COLORS = ["Warm White", "Greige", "Sage Green", "Navy Blue", "Terracotta", "Charcoal", "Beige", "Dusty Rose", "Ochre", "Emerald", "Taupe", "Cream"]
    STATUSES = ["lead", "concept", "design", "approved", "procurement", "installation", "completed", "on_hold", "cancelled"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(InteriorDesignDataGenerator.FIRST_NAMES)} {random.choice(InteriorDesignDataGenerator.LAST_NAMES)}"

    @keyword("Get Interior Design Styles")
    def get_interior_design_styles(self):
        """Returns supported interior design styles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Interior Design Styles |
        """
        return list(self.STYLES)

    @keyword("Get Interior Room Types")
    def get_interior_room_types(self):
        """Returns supported room types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Interior Room Types |
        """
        return list(self.ROOM_TYPES)

    @keyword("Generate Interior Design Project")
    def generate_interior_design_project(self, project_name=None, project_type=None, client_name=None, area_sqm=None, style=None, budget=None, city=None, status=None):
        """Generates an interior design project with area, style, budget, timeline and progress.

        Arguments:
        - ``project_name`` (default ``None``): Optional project name override.
        - ``project_type`` (default ``None``): Optional project type override; a realistic value is chosen when omitted.
        - ``client_name`` (default ``None``): Optional client name override; a realistic value is chosen when omitted.
        - ``area_sqm`` (default ``None``): Optional area in square metres.
        - ``style`` (default ``None``): Optional style override for the artist or design.
        - ``budget`` (default ``None``): Optional budget value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``project_id``, ``project_code``, ``project_name``, ``project_type``, ``style``, ``client_name``, ``client_phone``, ``city``, ``site_address``, ``area_sqm``, ``rooms_count``, ``designer``, ``contractor``, ``start_date``, ``end_date``, ``duration_days``, ``progress_percent``, ``budget``, ``amount_spent``, ``remaining_budget``, ``currency``, ``design_fee_percent``, ``color_palette``, ``mood``, ``smart_home_features``, ``sustainability``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Interior Design Project |
        """
        project_type = project_type or random.choice(self.PROJECT_TYPES)
        if project_type not in self.PROJECT_TYPES:
            raise ValueError(f"Unsupported project_type '{project_type}'")
        style = style or random.choice(self.STYLES)
        area = round(float(area_sqm), 2) if area_sqm is not None else round(random.uniform(45, 3000), 2)
        total_budget = round(float(budget), 2) if budget is not None else round(area * random.uniform(300, 2500), 2)
        spent = round(total_budget * random.uniform(0.05, 0.85), 2)
        city = city or random.choice(self.CITIES)
        start = date.today() - timedelta(days=random.randint(0, 90))
        duration = random.randint(21, 240)
        return {
            "project_id": f"idp_{secrets.token_hex(5)}",
            "project_code": f"ID-{start.year}-{random.randint(1000, 9999)}",
            "project_name": project_name or f"{city} {project_type} Interior - {self._person()}",
            "project_type": project_type,
            "style": style,
            "client_name": client_name or self._person(),
            "client_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "city": city,
            "site_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Corniche Road'])}, {city}",
            "area_sqm": area,
            "rooms_count": max(1, int(area / random.uniform(25, 90))),
            "designer": self._person(),
            "contractor": random.choice(["Al Noor Contracting", "Riyadh Fit-out Co.", "Gulf Interiors", "In-house team", "To be selected"]),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=duration)).isoformat(),
            "duration_days": duration,
            "progress_percent": random.choice([0, 0, 10, 25, 50, 75, 90, 100]),
            "budget": total_budget,
            "amount_spent": spent,
            "remaining_budget": round(total_budget - spent, 2),
            "currency": "SAR",
            "design_fee_percent": random.choice([5, 7.5, 10, 12, 15]),
            "color_palette": random.sample(self.COLORS, k=3),
            "mood": random.choice(["Warm & Cozy", "Bright & Airy", "Luxury & Dramatic", "Calm & Minimal", "Bold & Eclectic"]),
            "smart_home_features": random.sample(["Smart lighting", "Motorized curtains", "Smart AC", "Voice control", "Security system", "Smart locks"], k=random.randint(0, 3)),
            "sustainability": random.sample(["Local materials", "Upcycled furniture", "Low-VOC paints", "Energy-efficient lighting", "Natural ventilation"], k=random.randint(0, 2)),
            "status": status or random.choice(self.STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 120))),
        }

    @keyword("Generate Room Design")
    def generate_room_design(self, project=None, room_name=None, room_type=None, area_sqm=None, style=None, budget=None, status=None):
        """Generates a room design with dimensions, finishes, lighting, furniture and budget.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``room_name`` (default ``None``): Optional room name override; a realistic value is chosen when omitted.
        - ``room_type`` (default ``None``): Optional room type override; a realistic value is chosen when omitted.
        - ``area_sqm`` (default ``None``): Optional area in square metres.
        - ``style`` (default ``None``): Optional style override for the artist or design.
        - ``budget`` (default ``None``): Optional budget value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``room_id``, ``project_id``, ``project_name``, ``room_name``, ``room_type``, ``style``, ``area_sqm``, ``dimensions_m``, ``flooring``, ``flooring_color``, ``wall_finish``, ``wall_color``, ``ceiling_type``, ``lighting``, ``furniture_items``, ``furniture_count``, ``color_palette``, ``budget``, ``currency``, ``window_treatment``, ``storage_required``, ``tv_wall``, ``ac_grille``, ``accessibility``, ``status``, ``designer``, ``notes``, ``width``, ``length``, ``height``.

        Example:
        | ${result}= | Generate Room Design |
        """
        project = project or self.generate_interior_design_project()
        room_type = room_type or random.choice(self.ROOM_TYPES)
        if room_type not in self.ROOM_TYPES:
            room_type = random.choice(self.ROOM_TYPES)
        style = style or project.get("style", random.choice(self.STYLES))
        area = round(float(area_sqm), 2) if area_sqm is not None else round(random.uniform(9, 120), 2)
        width = round(area ** 0.5 * random.uniform(0.75, 1.35), 2)
        length = round(area / width, 2)
        room_budget = round(float(budget), 2) if budget is not None else round(random.uniform(8000, 250000), 2)
        furniture = random.sample(["Sofa", "Majlis seating", "Coffee table", "TV unit", "Dining table", "Chairs", "Bed", "Wardrobe", "Nightstand", "Desk", "Bookshelf", "Rug", "Curtains", "Mirror", "Lighting fixture"], k=random.randint(3, 8))
        return {
            "room_id": f"rm_{secrets.token_hex(4)}",
            "project_id": project.get("project_id"),
            "project_name": project.get("project_name"),
            "room_name": room_name or f"{room_type} {random.randint(1, 4)}",
            "room_type": room_type,
            "style": style,
            "area_sqm": area,
            "dimensions_m": {"width": width, "length": length, "height": round(random.uniform(2.6, 4.2), 2)},
            "flooring": random.choice(self.FLOORING),
            "flooring_color": random.choice(self.COLORS),
            "wall_finish": random.choice(self.WALL_FINISHES),
            "wall_color": random.choice(self.COLORS),
            "ceiling_type": random.choice(["Flat", "Gypsum with cove lighting", "Wood slats", "Exposed concrete", "False ceiling"]),
            "lighting": random.sample(["Recessed spotlights", "Chandelier", "Pendant lights", "LED strip", "Table lamp", "Floor lamp", "Wall sconce", "Smart dimming"], k=random.randint(2, 5)),
            "furniture_items": furniture,
            "furniture_count": len(furniture),
            "color_palette": random.sample(self.COLORS, k=3),
            "budget": room_budget,
            "currency": "SAR",
            "window_treatment": random.choice(["Curtains", "Blinds", "Sheer + blackout", "Motorized shades", "None"]),
            "storage_required": random.choice([True, True, False]),
            "tv_wall": room_type in ("Living Room", "Majlis", "Bedroom") and random.choice([True, False]),
            "ac_grille": random.choice(["Linear grille", "Ceiling diffuser", "Hidden", "Visible"]),
            "accessibility": random.sample(["Wide doorways", "Non-slip flooring", "Grab bars", "Lever handles", "None"], k=1),
            "status": status or random.choice(["concept", "concept", "design", "approved", "procurement", "installation", "completed"]),
            "designer": project.get("designer", self._person()),
            "notes": random.choice(["", "Client wants warm lighting", "Keep existing sofa", "Maximize storage", "Use washable fabrics"]),
        }

    @keyword("Generate Mood Board")
    def generate_mood_board(self, project=None, room=None, name=None, items_count=None, status=None):
        """Generates a mood board with palette, materials, furniture references and approval.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``room`` (default ``None``): Optional room/space name override.
        - ``name`` (default ``None``): Optional display name override.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``mood_board_id``, ``board_number``, ``name``, ``project_id``, ``project_name``, ``room_id``, ``room_name``, ``style``, ``color_palette``, ``accent_color``, ``materials``, ``furniture_references``, ``lighting_style``, ``inspiration_images``, ``items_count``, ``version``, ``client_feedback``, ``approval_status``, ``approved_by``, ``created_at``, ``category``, ``finish``, ``color``.

        Example:
        | ${result}= | Generate Mood Board |
        """
        project = project or self.generate_interior_design_project()
        room = room or self.generate_room_design(project)
        count = int(items_count) if items_count is not None else random.randint(4, 12)
        materials = random.sample(self.MATERIALS, k=min(count, len(self.MATERIALS)))
        return {
            "mood_board_id": f"mb_{secrets.token_hex(4)}",
            "board_number": f"MDB-{random.randint(1000, 9999)}",
            "name": name or f"{room.get('room_name', 'Room')} - {project.get('style', 'Modern')} Concept",
            "project_id": project.get("project_id"),
            "project_name": project.get("project_name"),
            "room_id": room.get("room_id"),
            "room_name": room.get("room_name"),
            "style": project.get("style", random.choice(self.STYLES)),
            "color_palette": random.sample(self.COLORS, k=random.randint(3, 5)),
            "accent_color": random.choice(self.COLORS),
            "materials": [{"name": material, "category": random.choice(self.MATERIAL_CATEGORIES), "finish": random.choice(["Matte", "Glossy", "Brushed", "Textured", "Natural", "Polished"]), "color": random.choice(self.COLORS)} for material in materials],
            "furniture_references": random.sample(["Low-profile sofa", "Round dining table", "Arched floor lamp", "Walnut TV unit", "Boucle armchair", "Marble coffee table", "Slatted wardrobe", "Rattan pendant", "Abstract rug"], k=min(4, max(1, count // 2))),
            "lighting_style": random.choice(["Warm ambient", "Statement chandelier", "Layered lighting", "Minimal recessed", "Natural light focus"]),
            "inspiration_images": [f"https://cdn.interior.example.com/mood/{secrets.token_hex(4)}.jpg" for _ in range(random.randint(3, 12))],
            "items_count": count,
            "version": f"{random.randint(1, 3)}.{random.randint(0, 5)}",
            "client_feedback": random.choice(["", "", "Love the palette", "Prefer warmer tones", "Change sofa style", "Approved as is"]),
            "approval_status": status or random.choice(["draft", "sent", "approved", "approved", "revision_requested"]),
            "approved_by": self._person() if random.random() < 0.5 else None,
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 45))),
        }

    @keyword("Generate Interior Material Selection")
    def generate_interior_material_selection(self, project=None, room=None, category=None, material_name=None, quantity=None):
        """Generates a material/finish selection with code, price, coverage and approval.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``room`` (default ``None``): Optional room/space name override.
        - ``category`` (default ``None``): Category value override.
        - ``material_name`` (default ``None``): Optional material name override; a realistic value is chosen when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.

        Returns:
        Dictionary with keys: ``selection_id``, ``selection_code``, ``project_id``, ``project_name``, ``room_id``, ``room_name``, ``category``, ``material_name``, ``brand``, ``product_code``, ``color``, ``finish``, ``size_spec``, ``quantity``, ``unit``, ``wastage_percent``, ``quantity_with_wastage``, ``unit_price``, ``total_cost``, ``currency``, ``supplier``, ``lead_time_days``, ``sample_requested``, ``sample_received``, ``approved``, ``approved_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Interior Material Selection |
        """
        project = project or self.generate_interior_design_project()
        room = room or self.generate_room_design(project)
        category = category or random.choice(self.MATERIAL_CATEGORIES)
        if category not in self.MATERIAL_CATEGORIES:
            category = random.choice(self.MATERIAL_CATEGORIES)
        material_name = material_name or random.choice(self.MATERIALS)
        units = {"Flooring": "sqm", "Wall Paint": "liter", "Tile": "sqm", "Fabric": "meter", "Wallpaper": "roll", "Lighting": "piece", "Stone": "sqm", "Wood": "sqm", "Metal": "meter", "Glass": "sqm", "Leather": "sqm"}
        unit = units.get(category, "unit")
        qty = float(quantity) if quantity is not None else round(random.uniform(5, 300), 2)
        unit_price = round(random.uniform(15, 900), 2)
        wastage_percent = random.choice([5, 8, 10, 12, 15])
        total = round(qty * unit_price, 2)
        return {
            "selection_id": f"ims_{secrets.token_hex(4)}",
            "selection_code": f"MS-{random.randint(10000, 99999)}",
            "project_id": project.get("project_id"),
            "project_name": project.get("project_name"),
            "room_id": room.get("room_id"),
            "room_name": room.get("room_name"),
            "category": category,
            "material_name": material_name,
            "brand": random.choice(["Local", "Porcelanosa", "Casamood", "Jotun", "Sikkens", "Dulux", "Kohler", "Grohe", "Artemide", "Kvadrat"]),
            "product_code": f"SKU-{random.randint(10000, 99999)}",
            "color": random.choice(self.COLORS),
            "finish": random.choice(["Matte", "Glossy", "Satin", "Brushed", "Textured", "Polished", "Natural"]),
            "size_spec": random.choice(["60x60 cm", "60x120 cm", "120x240 cm", "20x20 cm", "2.4m x 1.2m", "Custom"]),
            "quantity": qty,
            "unit": unit,
            "wastage_percent": wastage_percent,
            "quantity_with_wastage": round(qty * (1 + wastage_percent / 100.0), 2),
            "unit_price": unit_price,
            "total_cost": total,
            "currency": "SAR",
            "supplier": random.choice(["Riyadh Building Materials", "Saudi Ceramics", "Gulf Interiors Supply", "Al Noor Paints", "Lighting World", "Imported"]),
            "lead_time_days": random.choice([3, 7, 14, 21, 30, 45, 60]),
            "sample_requested": random.choice([True, True, False]),
            "sample_received": random.choice([True, True, False]),
            "approved": random.choice([True, True, False]),
            "approved_by": self._person() if random.random() < 0.5 else None,
            "status": random.choice(["shortlisted", "sample_requested", "approved", "approved", "ordered", "delivered", "rejected"]),
            "notes": random.choice(["", "Check batch shade", "Water resistant required", "Premium finish", "Client selected from sample"]),
        }

    @keyword("Generate Furniture Procurement Order")
    def generate_furniture_procurement_order(self, project=None, room=None, supplier=None, items_count=None, status=None):
        """Generates a furniture procurement order with item lines, delivery, VAT and total.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``room`` (default ``None``): Optional room/space name override.
        - ``supplier`` (default ``None``): Optional supplier value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``po_number``, ``project_id``, ``project_name``, ``room_id``, ``room_name``, ``supplier``, ``supplier_contact``, ``items``, ``items_count``, ``total_quantity``, ``subtotal``, ``delivery_fee``, ``installation_fee``, ``vat``, ``total``, ``currency``, ``payment_terms``, ``payment_status``, ``order_date``, ``expected_delivery_date``, ``installation_included``, ``delivery_address``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Furniture Procurement Order |
        """
        project = project or self.generate_interior_design_project()
        room = room or self.generate_room_design(project)
        supplier = supplier or random.choice(["Al Noor Furniture", "Riyadh Home Store", "Home Centre", "IKEA KSA", "Saudi Modern Furniture", "Imported - Italy", "Custom Joinery Workshop"])
        furniture_pool = [
            ("Sofa", 3500), ("Majlis Set", 8500), ("Coffee Table", 1200), ("TV Unit", 2800), ("Dining Table", 4500),
            ("Dining Chairs", 650), ("King Bed", 5200), ("Wardrobe", 6000), ("Nightstand", 750), ("Desk", 1600),
            ("Bookshelf", 1800), ("Rug", 1400), ("Curtains", 950), ("Chandelier", 2200), ("Mirror", 700),
        ]
        count = int(items_count) if items_count is not None else random.randint(1, 6)
        lines = []
        subtotal = 0.0
        for name, base in random.sample(furniture_pool, k=min(count, len(furniture_pool))):
            qty = random.randint(1, 4)
            price = round(base * random.uniform(0.8, 1.6), 2)
            line = round(price * qty, 2)
            subtotal += line
            lines.append({"item_name": name, "quantity": qty, "unit_price": price, "line_total": line, "color": random.choice(self.COLORS), "custom_made": random.choice([False, False, True])})
        subtotal = round(subtotal, 2)
        delivery = random.choice([0.0, 0.0, 250.0, 500.0, 900.0])
        vat = round((subtotal + delivery) * 0.15, 2)
        installation = random.choice([0.0, 0.0, 300.0, 750.0])
        now = self._now()
        return {
            "order_id": f"fpo_{secrets.token_hex(5)}",
            "po_number": f"IPO-{now.year}-{random.randint(10000, 99999)}",
            "project_id": project.get("project_id"),
            "project_name": project.get("project_name"),
            "room_id": room.get("room_id"),
            "room_name": room.get("room_name"),
            "supplier": supplier,
            "supplier_contact": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "items": lines,
            "items_count": len(lines),
            "total_quantity": sum(line["quantity"] for line in lines),
            "subtotal": subtotal,
            "delivery_fee": delivery,
            "installation_fee": installation,
            "vat": vat,
            "total": round(subtotal + delivery + installation + vat, 2),
            "currency": "SAR",
            "payment_terms": random.choice(["50% deposit, 50% on delivery", "Full payment on order", "Net 15", "Net 30"]),
            "payment_status": random.choice(["paid", "paid", "partial", "pending"]),
            "order_date": now.date().isoformat(),
            "expected_delivery_date": (now.date() + timedelta(days=random.choice([7, 14, 21, 30, 45, 60]))).isoformat(),
            "installation_included": installation > 0,
            "delivery_address": project.get("site_address"),
            "status": status or random.choice(["draft", "approved", "ordered", "ordered", "confirmed", "produced", "shipped", "delivered", "installed", "cancelled"]),
            "notes": random.choice(["", "Custom fabric required", "Call before delivery", "Install after painting", "Check dimensions on site"]),
        }

    @keyword("Generate Interior Design Fee Invoice")
    def generate_interior_design_fee_invoice(self, project=None, milestone=None, discount_percent=None, status=None):
        """Generates an interior design fee invoice with milestone, VAT, due date and status.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``milestone`` (default ``None``): Optional milestone value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``project_id``, ``project_name``, ``client_name``, ``milestone``, ``milestone_percent``, ``total_design_fee``, ``subtotal``, ``discount_percent``, ``discount``, ``vat``, ``total``, ``currency``, ``issue_date``, ``due_date``, ``days_until_due``, ``payment_method``, ``payment_status``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Interior Design Fee Invoice |
        """
        project = project or self.generate_interior_design_project()
        milestone = milestone or random.choice(["Concept Design", "Detailed Drawings", "Material Selection", "Tender & Procurement", "Site Supervision", "Handover", "Full Design Fee"])
        project_budget = float(project.get("budget", 150000))
        design_percent = float(project.get("design_fee_percent", 10))
        total_design_fee = round(project_budget * design_percent / 100.0, 2)
        percentage = {"Concept Design": 30, "Detailed Drawings": 25, "Material Selection": 15, "Tender & Procurement": 10, "Site Supervision": 15, "Handover": 5, "Full Design Fee": 100}.get(milestone, 25)
        subtotal = round(total_design_fee * percentage / 100.0, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else 0.0
        discount = round(subtotal * discount_pct / 100.0, 2)
        after = round(subtotal - discount, 2)
        vat = round(after * 0.15, 2)
        today = date.today()
        due = today + timedelta(days=random.choice([7, 14, 30]))
        return {
            "invoice_id": f"idinv_{secrets.token_hex(5)}",
            "invoice_number": f"IDF-{today.year}-{random.randint(100000, 999999)}",
            "project_id": project.get("project_id"),
            "project_name": project.get("project_name"),
            "client_name": project.get("client_name"),
            "milestone": milestone,
            "milestone_percent": percentage,
            "total_design_fee": total_design_fee,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "vat": vat,
            "total": round(after + vat, 2),
            "currency": "SAR",
            "issue_date": today.isoformat(),
            "due_date": due.isoformat(),
            "days_until_due": (due - today).days,
            "payment_method": random.choice(["Bank Transfer", "Mada", "Cheque", "Apple Pay"]),
            "payment_status": random.choice(["paid", "paid", "pending", "partial", "overdue"]),
            "status": status or random.choice(["draft", "issued", "issued", "sent", "paid", "void"]),
            "notes": random.choice(["", "Payable within 14 days", "Milestone approved by client", "Includes site supervision", "Does not include VAT"]),
        }

    @keyword("Generate Interior Site Visit")
    def generate_interior_site_visit(self, project=None, room=None, visit_type=None, days_offset=None, supervisor_name=None):
        """Generates a site visit report with date, attendees, findings and follow-up.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``room`` (default ``None``): Optional room/space name override.
        - ``visit_type`` (default ``None``): Optional visit type override; a realistic value is chosen when omitted.
        - ``days_offset`` (default ``None``): Optional days offset value; the default or a generated value is used when omitted.
        - ``supervisor_name`` (default ``None``): Optional supervisor name override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``visit_id``, ``visit_number``, ``project_id``, ``project_name``, ``room_id``, ``room_name``, ``visit_type``, ``visit_date``, ``visit_time``, ``duration_minutes``, ``supervisor_name``, ``attendees``, ``site_ready``, ``progress_percent``, ``findings``, ``measurements_taken``, ``photos_count``, ``issues``, ``action_items``, ``next_visit_date``, ``status``, ``currency``, ``visit_fee``, ``notes``.

        Example:
        | ${result}= | Generate Interior Site Visit |
        """
        project = project or self.generate_interior_design_project()
        room = room or self.generate_room_design(project)
        visit_type = visit_type or random.choice(["Initial Measurement", "Site Inspection", "Progress Check", "Installation Supervision", "Snagging", "Handover"])
        day = date.today() + timedelta(days=int(days_offset) if days_offset is not None else random.choice([-14, -7, 0, 1, 3, 7, 14]))
        hour = random.randint(8, 16)
        return {
            "visit_id": f"isv_{secrets.token_hex(4)}",
            "visit_number": f"SV-{day.year}-{random.randint(1000, 9999)}",
            "project_id": project.get("project_id"),
            "project_name": project.get("project_name"),
            "room_id": room.get("room_id"),
            "room_name": room.get("room_name"),
            "visit_type": visit_type,
            "visit_date": day.isoformat(),
            "visit_time": f"{hour:02d}:{random.choice(['00', '30'])}",
            "duration_minutes": random.choice([30, 45, 60, 90, 120, 180]),
            "supervisor_name": supervisor_name or project.get("designer", self._person()),
            "attendees": random.sample(["Client", "Designer", "Contractor", "Site Engineer", "Electrician", "Plumber", "Carpenter", "Supplier"], k=random.randint(1, 4)),
            "site_ready": random.choice([True, True, False]),
            "progress_percent": random.choice([0, 10, 25, 50, 70, 85, 100]),
            "findings": random.sample(["Walls ready for paint", "Electrical points need adjustment", "Tile layout approved", "Ceiling level checked", "AC duct conflict", "Door frame ready", "Lighting positions marked"], k=random.randint(1, 4)),
            "measurements_taken": random.choice([True, True, False]),
            "photos_count": random.randint(0, 25),
            "issues": random.sample(["None", "None", "Delay in materials", "Damaged tiles", "Wrong paint color", "Missing electrical box", "Window size mismatch"], k=random.randint(1, 2)),
            "action_items": random.sample(["Send revised drawing", "Order replacement tiles", "Confirm delivery date", "Call electrician", "Client approval needed"], k=random.randint(1, 3)),
            "next_visit_date": (day + timedelta(days=random.choice([2, 3, 5, 7, 14]))).isoformat(),
            "status": random.choice(["scheduled", "scheduled", "completed", "completed", "rescheduled", "cancelled"]),
            "currency": "SAR",
            "visit_fee": round(random.uniform(0, 1500), 2),
            "notes": random.choice(["", "Client attended and approved", "Contractor to fix before next visit", "Bring material samples", "Check final finishes"]),
        }
