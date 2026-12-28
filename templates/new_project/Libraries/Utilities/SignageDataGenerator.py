import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SignageDataGenerator:
    """
    Robot Framework library for signage/fabrication shop test data: clients,
    projects, orders, fabrication, installation, permits, site surveys and
    invoices.

    Examples:
    | ${client}= | Generate Signage Client | city=Riyadh |
    | ${project}= | Generate Signage Project | client=${client} | sign_type=Monument Sign |
    | ${order}= | Generate Sign Order | project=${project} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SIGN_TYPES = ["Monument Sign", "Channel Letters", "Illuminated Box Sign", "Vinyl Banner", "Billboard", "Vehicle Wrap", "Window Graphics", "Wayfinding Sign", "Pylon Sign", "LED Display", "A-Frame Sign", "Door Sign", "Lobby Logo", "Neon Sign", "Safety Signage", "Road Sign"]
    MATERIALS = ["Aluminum Composite Panel", "Stainless Steel", "Acrylic", "PVC Foam Board", "Vinyl", "Mesh Fabric", "Wood", "Glass", "Polycarbonate", "Galvanized Steel", "Brass", "Canvas"]
    ILLUMINATION = ["None", "Front-lit LED", "Back-lit LED", "Halo-lit LED", "Edge-lit", "Neon", "RGB Programmable", "Solar LED"]
    MOUNTING = ["Wall Mount", "Roof Mount", "Freestanding", "Pole Mount", "Window Applied", "Ceiling Hanging", "Vehicle Applied", "Ground Stake", "Fence Mount"]
    CLIENTS_TYPES = ["Retail", "Restaurant", "Corporate Office", "Real Estate", "Government", "Healthcare", "Education", "Hospitality", "Construction", "Event Organizer"]
    PERMIT_AUTHORITIES = ["Municipality", "Roads Authority", "Civil Defense", "Economic City Authority", "Airport Authority", "Ministry of Transport", "Real Estate Developer", "Mall Management"]
    JOB_STATUSES = ["draft", "design", "design_approved", "awaiting_deposit", "in_production", "ready_for_installation", "installing", "completed", "completed", "on_hold", "cancelled"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]
    COMPANIES = ["Al Noor Signs", "Gulf Signage", "BrightMark", "Riyadh Sign Works", "Visual Impact", "Neon Pro", "Modern Displays", "SignCraft KSA"]
    COLORS = ["White", "Black", "Red", "Blue", "Gold", "Silver", "Green", "Orange", "Yellow", "Brand Multi-color"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(SignageDataGenerator.FIRST_NAMES)} {random.choice(SignageDataGenerator.LAST_NAMES)}"

    @keyword("Get Sign Types")
    def get_sign_types(self):
        """Returns supported signage product types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Sign Types |
        """
        return list(self.SIGN_TYPES)

    @keyword("Get Signage Materials")
    def get_signage_materials(self):
        """Returns supported signage fabrication materials.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Signage Materials |
        """
        return list(self.MATERIALS)

    @keyword("Generate Signage Client")
    def generate_signage_client(self, name=None, company_name=None, company_type=None, city=None, status=None):
        """Generates a signage client with contact, company type, projects and payment terms.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``company_name`` (default ``None``): Optional company name override.
        - ``company_type`` (default ``None``): Optional company type override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``client_id``, ``client_number``, ``contact_name``, ``job_title``, ``company_name``, ``company_type``, ``city``, ``district``, ``billing_address``, ``phone``, ``email``, ``website``, ``vat_number``, ``cr_number``, ``branches_count``, ``account_manager``, ``payment_terms``, ``credit_limit``, ``currency``, ``preferred_materials``, ``projects_count``, ``lifetime_value``, ``referral_source``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Signage Client |
        """
        company_type = company_type or random.choice(self.CLIENTS_TYPES)
        if company_type not in self.CLIENTS_TYPES:
            company_type = "Retail"
        city = city or random.choice(self.CITIES)
        contact_name = name or self._person()
        company_name = company_name or f"{random.choice(['Al Noor', 'Riyadh', 'Gulf', 'Desert', 'Blue', 'Prime', 'Golden', 'City'])} {random.choice(['Retail', 'Cafe', 'Trading', 'Holding', 'Group', 'Mall', 'Clinic', 'Hotel'])}"
        return {
            "client_id": f"sgc_{secrets.token_hex(4)}",
            "client_number": f"SC-{random.randint(10000, 99999)}",
            "contact_name": contact_name,
            "job_title": random.choice(["Marketing Manager", "Owner", "Facilities Manager", "Procurement Officer", "Brand Manager", "Project Manager", "General Manager"]),
            "company_name": company_name,
            "company_type": company_type,
            "city": city,
            "district": random.choice(["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah"]),
            "billing_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Corniche Road'])}, {city}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"client_{secrets.token_hex(3)}@example.sa",
            "website": f"https://www.{company_name.lower().replace(' ', '')}.example.sa",
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "cr_number": f"1010{random.randint(1000, 9999)}",
            "branches_count": random.randint(1, 40),
            "account_manager": self._person(),
            "payment_terms": random.choice(["50% deposit / 50% on completion", "30 days net", "60 days net", "100% on order", "Progress billing"]),
            "credit_limit": round(random.uniform(10000, 250000), 2),
            "currency": "SAR",
            "preferred_materials": random.sample(self.MATERIALS, k=random.randint(1, 4)),
            "projects_count": random.randint(0, 60),
            "lifetime_value": round(random.uniform(0, 900000), 2),
            "referral_source": random.choice(["Referral", "Google", "Instagram", "Existing client", "Sales visit", "Tender", "Walk-in"]),
            "status": status or random.choice(["active", "active", "active", "prospect", "on_hold", "inactive", "blacklisted"]),
            "notes": random.choice(["", "Prefers illuminated signs", "Multi-branch rollout planned", "Requires quick turnaround", "Payment terms strict"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 900))),
        }

    @keyword("Generate Signage Project")
    def generate_signage_project(self, client=None, sign_type=None, city=None, status=None):
        """Generates a signage project with site, sign specs, quote, timeline and status.

        Arguments:
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``sign_type`` (default ``None``): Optional sign type override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``project_id``, ``project_number``, ``project_name``, ``client_id``, ``client_name``, ``company_name``, ``company_type``, ``sign_type``, ``sign_purpose``, ``city``, ``site_address``, ``building_type``, ``placement``, ``width_m``, ``height_m``, ``area_sqm``, ``quantity``, ``material``, ``face_material``, ``illumination``, ``mounting``, ``color_scheme``, ``text_content``, ``font_style``, ``design_fee``, ``unit_price``, ``subtotal``, ``vat``, ``total``, ``currency``, ``deposit_required``, ``deposit_percent``, ``payment_status``, ``design_approval_required``, ``design_approved``, ``permit_required``, ``production_days``, ``installation_days``, ``order_date``, ``target_installation_date``, ``site_contact``, ``site_contact_phone``, ``access_restrictions``, ``assigned_designer``, ``project_manager``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Signage Project |
        """
        client = client or self.generate_signage_client(city=city)
        city = city or client.get("city")
        sign_type = sign_type or random.choice(self.SIGN_TYPES)
        if sign_type not in self.SIGN_TYPES:
            sign_type = "Channel Letters"
        width = round(random.uniform(0.4, 18.0), 2)
        height = round(random.uniform(0.3, 8.0), 2)
        quantity = random.randint(1, 25)
        unit_price = round(random.uniform(150, 8500), 2)
        subtotal = round(quantity * unit_price, 2)
        vat = round(subtotal * 0.15, 2)
        created = date.today() - timedelta(days=random.randint(1, 90))
        production_days = random.randint(5, 45)
        install_days = random.randint(1, 7)
        return {
            "project_id": f"sgp_{secrets.token_hex(5)}",
            "project_number": f"SP-{created.year}-{random.randint(1000, 9999)}",
            "project_name": f"{client.get('company_name', 'Client')} - {sign_type}",
            "client_id": client.get("client_id"),
            "client_name": client.get("contact_name"),
            "company_name": client.get("company_name"),
            "company_type": client.get("company_type"),
            "sign_type": sign_type,
            "sign_purpose": random.choice(["Storefront identity", "Building identification", "Directional wayfinding", "Promotional event", "Safety compliance", "Interior branding", "Temporary promotion", "Vehicle branding"]),
            "city": city,
            "site_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Industrial Road', 'Corniche Road'])}, {city}",
            "building_type": random.choice(["Standalone Store", "Mall Unit", "Office Tower", "Villa", "Warehouse", "Hospital", "School", "Fuel Station"]),
            "placement": random.choice(["Facade above entrance", "Roof", "Roadside pylon", "Window", "Interior wall", "Reception desk", "Parking entrance", "Vehicle side"]),
            "width_m": width,
            "height_m": height,
            "area_sqm": round(width * height, 2),
            "quantity": quantity,
            "material": random.choice(self.MATERIALS),
            "face_material": random.choice(["Acrylic", "Polycarbonate", "Vinyl", "Aluminum Composite Panel", "Glass"]),
            "illumination": random.choice(self.ILLUMINATION),
            "mounting": random.choice(self.MOUNTING),
            "color_scheme": random.sample(self.COLORS, k=random.randint(1, 3)),
            "text_content": random.choice(["Brand logo", "Company name", "Arabic + English name", "Opening soon", "Parking ->", "20% OFF", "Cafe & Bakery", "Clinic"]),
            "font_style": random.choice(["Bold Sans", "Arabic Kufi", "Modern Script", "Geometric", "Custom logo font", "Classic Serif"]),
            "design_fee": round(random.uniform(0, 1500), 2),
            "unit_price": unit_price,
            "subtotal": subtotal,
            "vat": vat,
            "total": round(subtotal + vat, 2),
            "currency": "SAR",
            "deposit_required": random.choice([True, True, False]),
            "deposit_percent": random.choice([0, 30, 50]),
            "payment_status": random.choice(["unpaid", "deposit_paid", "deposit_paid", "paid", "paid", "overdue"]),
            "design_approval_required": random.choice([True, True, True, False]),
            "design_approved": random.choice([True, True, False]),
            "permit_required": sign_type in ("Monument Sign", "Billboard", "Pylon Sign", "Illuminated Box Sign", "Roof Sign") or random.choice([False, False, True]),
            "production_days": production_days,
            "installation_days": install_days,
            "order_date": created.isoformat(),
            "target_installation_date": (created + timedelta(days=production_days + install_days + random.randint(3, 14))).isoformat(),
            "site_contact": self._person(),
            "site_contact_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "access_restrictions": random.choice(["", "Mall work after 10 PM", "No parking on street", "Scaffold permit required", "Building management approval needed", "Road closure required"]),
            "assigned_designer": self._person(),
            "project_manager": self._person(),
            "status": status or random.choice(self.JOB_STATUSES),
            "notes": random.choice(["", "Client requested gold finish", "Design revision pending", "LED sample approved", "Install during weekend", "Check municipality setback rule"]),
            "created_at": self._iso(self._now() - timedelta(days=(date.today() - created).days)),
        }

    @keyword("Generate Sign Order")
    def generate_sign_order(self, project=None, quantity=None, price=None, status=None):
        """Generates a sign production order with quantities, pricing, deposit and status.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``project_id``, ``project_number``, ``client_id``, ``company_name``, ``sign_type``, ``quantity``, ``unit_price``, ``subtotal``, ``discount``, ``vat``, ``total``, ``deposit_required``, ``deposit_paid``, ``balance_due``, ``currency``, ``order_date``, ``promised_date``, ``payment_method``, ``payment_status``, ``material_allocation``, ``color_match_required``, ``approved_proof``, ``proof_revision_count``, ``delivery_method``, ``rush_order``, ``currency_exchange_locked``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Sign Order |
        """
        project = project or self.generate_signage_project()
        quantity = int(quantity) if quantity is not None else int(project.get("quantity", random.randint(1, 10)))
        unit_price = float(price) if price is not None else float(project.get("unit_price", round(random.uniform(150, 5000), 2)))
        subtotal = round(quantity * unit_price, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        deposit = round(total * float(project.get("deposit_percent", 30)) / 100.0, 2)
        today = date.today()
        return {
            "order_id": f"sgo_{secrets.token_hex(5)}",
            "order_number": f"SO-{today.year}-{random.randint(10000, 99999)}",
            "project_id": project.get("project_id"),
            "project_number": project.get("project_number"),
            "client_id": project.get("client_id"),
            "company_name": project.get("company_name"),
            "sign_type": project.get("sign_type"),
            "quantity": quantity,
            "unit_price": unit_price,
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": total,
            "deposit_required": deposit,
            "deposit_paid": round(deposit if project.get("payment_status") in ("deposit_paid", "paid") else 0.0, 2),
            "balance_due": round(total - (deposit if project.get("payment_status") in ("deposit_paid", "paid") else 0.0), 2),
            "currency": "SAR",
            "order_date": today.isoformat(),
            "promised_date": (today + timedelta(days=random.randint(5, 30))).isoformat(),
            "payment_method": random.choice(["Mada", "Bank Transfer", "Credit Card", "Cheque", "Cash"]),
            "payment_status": random.choice(["unpaid", "deposit_paid", "deposit_paid", "paid", "paid", "overdue"]),
            "material_allocation": random.sample(self.MATERIALS, k=random.randint(1, 3)),
            "color_match_required": random.choice([True, False]),
            "approved_proof": random.choice([True, True, False]),
            "proof_revision_count": random.randint(0, 3),
            "delivery_method": random.choice(["Installation by company", "Pickup by client", "Courier delivery", "Installation by subcontractor"]),
            "rush_order": random.choice([False, False, False, True]),
            "currency_exchange_locked": True,
            "status": status or random.choice(["draft", "pending_approval", "confirmed", "confirmed", "in_production", "ready", "delivered", "installed", "completed", "on_hold", "cancelled"]),
            "notes": random.choice(["", "Client to approve material sample", "Deposit received", "Rush fee applied", "Delivery to mall loading dock", "Exact color match required"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 300))),
        }

    @keyword("Generate Sign Fabrication Job")
    def generate_sign_fabrication_job(self, order=None, days_from_now=None, status=None):
        """Generates a sign fabrication job with schedule, machines, operator, QA and status.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``job_id``, ``job_number``, ``order_id``, ``order_number``, ``project_id``, ``company_name``, ``sign_type``, ``quantity``, ``fabrication_shop``, ``assigned_to``, ``supervisor``, ``processes``, ``machines_used``, ``material_lot``, ``material_used_sqm``, ``estimated_hours``, ``actual_hours``, ``start_date``, ``due_date``, ``duration_days``, ``quality_checks``, ``qa_passed``, ``rework_required``, ``rework_reason``, ``scrap_percent``, ``photos_count``, ``priority``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sign Fabrication Job |
        """
        order = order or self.generate_sign_order()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14]))
        duration = random.choice([2, 3, 5, 7, 10, 14])
        estimated_hours = round(random.uniform(0.5, 16.0), 1)
        return {
            "job_id": f"sgf_{secrets.token_hex(4)}",
            "job_number": f"FAB-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "project_id": order.get("project_id"),
            "company_name": order.get("company_name"),
            "sign_type": order.get("sign_type"),
            "quantity": order.get("quantity"),
            "fabrication_shop": random.choice(["Riyadh Workshop", "Industrial Area Workshop", "Jeddah Production Unit", "Dammam Fabrication"],),
            "assigned_to": self._person(),
            "supervisor": self._person(),
            "processes": random.sample(["CNC cutting", "Acrylic bending", "Laser cutting", "Welding", "Painting", "Vinyl application", "LED assembly", "Screen printing", "Routing", "Polishing"], k=random.randint(2, 6)),
            "machines_used": random.sample(["CNC Router 1", "CNC Router 2", "Laser Cutter", "Acrylic Bender", "Paint Booth", "Vinyl Plotter", "LED Assembly Bench", "Welding Bay"], k=random.randint(1, 4)),
            "material_lot": f"LOT-{random.randint(10000, 99999)}",
            "material_used_sqm": round(random.uniform(0.5, 80), 2),
            "estimated_hours": estimated_hours,
            "actual_hours": round(estimated_hours * random.uniform(0.85, 1.4), 1) if status in ("completed", "in_progress") else None,
            "start_date": day.isoformat(),
            "due_date": (day + timedelta(days=duration)).isoformat(),
            "duration_days": duration,
            "quality_checks": random.sample(["Color match", "LED illumination test", "Dimension check", "Vinyl alignment", "Surface finish", "Waterproof seal"], k=random.randint(2, 5)),
            "qa_passed": random.choice([True, True, False]),
            "rework_required": random.choice([False, False, False, True]),
            "rework_reason": random.choice([None, None, None, "Color mismatch", "LED flicker", "Scratched face", "Wrong dimension", "Vinyl bubble"]),
            "scrap_percent": round(random.uniform(0, 8), 1),
            "photos_count": random.randint(0, 10),
            "priority": random.choice(["normal", "normal", "normal", "high", "rush"]),
            "status": status or random.choice(["planned", "scheduled", "in_progress", "in_progress", "on_hold", "completed", "completed", "completed", "rework", "cancelled"]),
            "notes": random.choice(["", "Client requested progress photos", "Special paint finish", "Check LED driver brand", "Need to reorder acrylic"]),
        }

    @keyword("Generate Sign Installation Job")
    def generate_sign_installation_job(self, order=None, days_from_now=None, team_size=None, status=None):
        """Generates a sign installation job with schedule, crew, equipment, access method and safety.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``team_size`` (default ``None``): Optional team size value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``installation_id``, ``installation_number``, ``order_id``, ``order_number``, ``project_id``, ``company_name``, ``sign_type``, ``quantity``, ``site_address``, ``city``, ``installation_date``, ``start_time``, ``estimated_duration_hours``, ``crew_size``, ``crew_lead``, ``crew_members``, ``crew_vehicle``, ``equipment``, ``installation_height_m``, ``access_method``, ``working_at_height_permit``, ``permit_reference``, ``power_available``, ``night_work``, ``traffic_management_required``, ``safety_briefing_completed``, ``site_contact``, ``site_contact_phone``, ``installer_notes``, ``completion_photos_count``, ``signoff_obtained``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sign Installation Job |
        """
        order = order or self.generate_sign_order()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-3, 0, 0, 1, 2, 3, 5, 7, 14]))
        team = int(team_size) if team_size is not None else random.randint(2, 6)
        height = round(random.uniform(2, 15), 1)
        return {
            "installation_id": f"sgi_{secrets.token_hex(4)}",
            "installation_number": f"INS-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "project_id": order.get("project_id"),
            "company_name": order.get("company_name"),
            "sign_type": order.get("sign_type"),
            "quantity": order.get("quantity"),
            "site_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Corniche Road'])}, {random.choice(self.CITIES)}",
            "city": random.choice(self.CITIES),
            "installation_date": day.isoformat(),
            "start_time": random.choice(["06:00", "07:00", "08:00", "09:00", "10:00", "13:00", "15:00", "21:00", "23:00"]),
            "estimated_duration_hours": random.choice([1, 2, 3, 4, 6, 8, 10]),
            "crew_size": team,
            "crew_lead": self._person(),
            "crew_members": [self._person() for _ in range(max(0, team - 1))],
            "crew_vehicle": random.choice(["Van 1", "Van 2", "Pickup 1", "Boom Truck", "Scissor Lift Truck", "Trailer 1"]),
            "equipment": random.sample(["Scaffolding", "Scissor lift", "Boom crane", "Ladder", "Drill set", "Sealant gun", "Generator", "Power inverter", "Safety harnesses", "Cones & barriers"], k=random.randint(2, 6)),
            "installation_height_m": height,
            "access_method": random.choice(["Ladder", "Scaffold", "Scissor Lift", "Boom Arm", "Rope Access", "Ground Level"]),
            "working_at_height_permit": height > 3.0,
            "permit_reference": f"WK-{random.randint(10000, 99999)}" if height > 3.0 else None,
            "power_available": random.choice([True, True, False]),
            "night_work": random.choice([False, False, False, True]),
            "traffic_management_required": random.choice([False, False, True]),
            "safety_briefing_completed": random.choice([True, True, False]),
            "site_contact": self._person(),
            "site_contact_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "installer_notes": random.choice(["", "Wall solid - anchor bolts needed", "Electrical feed by client", "Building access after 22:00", "Check sign alignment twice", "Road closure arranged"]),
            "completion_photos_count": random.randint(0, 12),
            "signoff_obtained": random.choice([True, True, False]) if day <= date.today() else False,
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "crew_assigned", "in_progress", "completed", "completed", "completed", "rescheduled", "failed", "cancelled"]),
            "notes": random.choice(["", "Weather dependent", "Client will provide lift", "Coordinate with mall security", "Bring extra anchors", "Reinstall after facade repair"]),
        }

    @keyword("Generate Signage Permit")
    def generate_signage_permit(self, project=None, authority=None, days_from_now=None, status=None):
        """Generates a signage permit application with documents, fees, timeline and status.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``authority`` (default ``None``): Optional permit authority override.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``permit_id``, ``permit_number``, ``project_id``, ``project_number``, ``company_name``, ``sign_type``, ``city``, ``site_address``, ``authority``, ``permit_type``, ``application_date``, ``submission_date``, ``target_date``, ``documents``, ``missing_documents``, ``fees``, ``vat``, ``currency``, ``payment_completed``, ``reviewer_name``, ``reviewer_notes``, ``approved``, ``approval_date``, ``valid_until``, ``conditions``, ``rejection_reason``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Signage Permit |
        """
        project = project or self.generate_signage_project()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-30, -7, 0, 2, 5, 10, 20, 30]))
        authority = authority or random.choice(self.PERMIT_AUTHORITIES)
        if authority not in self.PERMIT_AUTHORITIES:
            authority = "Municipality"
        approved = random.choice([True, True, False])
        fee = round(random.uniform(100, 12000), 2)
        return {
            "permit_id": f"sgpm_{secrets.token_hex(4)}",
            "permit_number": f"PRM-{day.year}-{random.randint(10000, 99999)}",
            "project_id": project.get("project_id"),
            "project_number": project.get("project_number"),
            "company_name": project.get("company_name"),
            "sign_type": project.get("sign_type"),
            "city": project.get("city"),
            "site_address": project.get("site_address"),
            "authority": authority,
            "permit_type": random.choice(["Sign Installation Permit", "Facade Alteration Permit", "Outdoor Advertising Permit", "Pylon Sign License", "Temporary Banner Permit", "Electrical Connection Approval"]),
            "application_date": (day - timedelta(days=random.randint(2, 30))).isoformat(),
            "submission_date": (day - timedelta(days=random.randint(0, 14))).isoformat(),
            "target_date": day.isoformat(),
            "documents": random.sample(["Site plan", "Sign elevation drawing", "Building owner approval", "Trade license", "Civil defense certificate", "Electrical schematic", "Landscape plan", "Structural calculation", "Photo of site"], k=random.randint(3, 7)),
            "missing_documents": random.sample(["Building owner approval", "Site plan", "Structural calculation", "Electrical schematic", "Landscape plan"], k=random.randint(0, 2)) if not approved else [],
            "fees": fee,
            "vat": round(fee * 0.15, 2),
            "currency": "SAR",
            "payment_completed": random.choice([True, True, False]),
            "reviewer_name": self._person(),
            "reviewer_notes": random.choice(["", "Site photos insufficient", "Need owner NOC", "Dimensions exceed facade limit", "Approved subject to inspection", "Wait for engineering review"]),
            "approved": approved,
            "approval_date": (day - timedelta(days=random.randint(0, 4))).isoformat() if approved else None,
            "valid_until": (day + timedelta(days=random.choice([180, 365, 730]))).isoformat() if approved else None,
            "conditions": random.sample(["Install before 6 AM", "Maintain clearance from road", "Use low-glare lighting", "Submit completion photos", "No flashing animation"], k=random.randint(0, 2)) if approved else [],
            "rejection_reason": random.choice(["Incomplete documents", "Exceeds size limit", "Site plan mismatch", "No owner approval", "Fee unpaid"]) if not approved and random.random() < 0.6 else None,
            "status": status or ("approved" if approved else random.choice(["preparing", "submitted", "under_review", "pending_documents", "inspection_required", "rejected", "expired"])),
            "notes": random.choice(["", "Expedite review requested", "Additional documents uploaded", "Site visit scheduled", "Client notified"]),
        }

    @keyword("Generate Signage Site Survey")
    def generate_signage_site_survey(self, project=None, days_from_now=None, status=None):
        """Generates a site survey with measurements, mounting surface, power, access and hazards.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``survey_id``, ``survey_number``, ``project_id``, ``project_number``, ``company_name``, ``city``, ``site_address``, ``survey_date``, ``surveyor``, ``surveyor_phone``, ``weather``, ``measured_width_m``, ``measured_height_m``, ``available_clearance_m``, ``mounting_surface``, ``surface_condition``, ``power_source``, ``power_distance_m``, ``power_voltage``, ``needs_electrical_work``, ``scaffold_required``, ``lift_required``, ``permit_required``, ``landlord_approval_required``, ``access_notes``, ``hazards``, ``photos_count``, ``measurements_sketch_url``, ``recommendations``, ``approved_for_production``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Signage Site Survey |
        """
        project = project or self.generate_signage_project()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-10, -2, 0, 1, 2, 3, 5, 7]))
        return {
            "survey_id": f"sgsv_{secrets.token_hex(4)}",
            "survey_number": f"SRV-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "project_id": project.get("project_id"),
            "project_number": project.get("project_number"),
            "company_name": project.get("company_name"),
            "city": project.get("city"),
            "site_address": project.get("site_address"),
            "survey_date": day.isoformat(),
            "surveyor": self._person(),
            "surveyor_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "weather": random.choice(["clear", "hot", "windy", "rainy", "dusty"]),
            "measured_width_m": round(random.uniform(0.5, 20), 2),
            "measured_height_m": round(random.uniform(0.3, 8), 2),
            "available_clearance_m": round(random.uniform(0, 4), 2),
            "mounting_surface": random.choice(["Concrete", "Brick", "Aluminum Cladding", "Stone", "Glass", "Stucco", "Wood", "Metal"]),
            "surface_condition": random.choice(["good", "good", "fair", "poor", "needs_repair"]),
            "power_source": random.choice(["Existing socket", "Dedicated breaker", "Needs new circuit", "Generator", "Solar", "None"]),
            "power_distance_m": random.randint(0, 60),
            "power_voltage": random.choice(["220V", "110V", "24V", "12V"]),
            "needs_electrical_work": random.choice([False, False, True]),
            "scaffold_required": random.choice([False, False, True]),
            "lift_required": random.choice([False, False, False, True]),
            "permit_required": bool(project.get("permit_required", False)),
            "landlord_approval_required": random.choice([True, True, False]),
            "access_notes": random.choice(["", "Mall delivery dock access only", "Narrow street - small van only", "Parking available on site", "Security check required", "No work during prayer times"]),
            "hazards": random.sample(["Overhead wires", "Underground utilities", "Pigeons nesting", "Fragile glass", "High traffic", "Adjacent tree", "None"], k=random.randint(1, 3)),
            "photos_count": random.randint(2, 20),
            "measurements_sketch_url": f"https://signage.example.sa/surveys/{secrets.token_hex(3)}.pdf",
            "recommendations": random.sample(["Add backing frame", "Relocate sign 20 cm left", "Use longer anchors", "Install junction box", "Add weatherproofing", "Trim nearby branches"], k=random.randint(0, 3)),
            "approved_for_production": random.choice([True, True, False]),
            "status": status or random.choice(["scheduled", "scheduled", "completed", "completed", "completed", "follow_up_required", "cancelled"]),
            "notes": random.choice(["", "Client present during survey", "Dimensions differ from drawings", "Take extra photos of facade", "Confirm color with client"]),
        }

    @keyword("Generate Signage Invoice")
    def generate_signage_invoice(self, project=None, discount_percent=None, status=None):
        """Generates a signage invoice with production lines, deposit, balance, VAT and payment.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``project_id``, ``project_number``, ``client_id``, ``company_name``, ``contact_name``, ``city``, ``lines``, ``subtotal``, ``discount_percent``, ``discount``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``issue_date``, ``due_date``, ``payment_method``, ``payment_status``, ``tax_invoice``, ``zakat_certificate``, ``sales_rep``, ``status``, ``notes``, ``description``, ``quantity``, ``unit_price``, ``line_total``.

        Example:
        | ${result}= | Generate Signage Invoice |
        """
        project = project or self.generate_signage_project()
        subtotal = round(float(project.get("subtotal", random.uniform(1000, 50000))), 2)
        design_fee = float(project.get("design_fee", 0) or 0)
        install_fee = round(random.uniform(200, 5000), 2) if random.choice([True, False]) else 0.0
        subtotal = round(subtotal + design_fee + install_fee, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = round(total if project.get("payment_status") == "paid" else total * random.choice([0.0, 0.3, 0.5]), 2)
        today = date.today()
        return {
            "invoice_id": f"sginv_{secrets.token_hex(5)}",
            "invoice_number": f"SINV-{today.year}-{random.randint(10000, 99999)}",
            "project_id": project.get("project_id"),
            "project_number": project.get("project_number"),
            "client_id": project.get("client_id"),
            "company_name": project.get("company_name"),
            "contact_name": project.get("client_name"),
            "city": project.get("city"),
            "lines": [
                {"description": f"{project.get('sign_type', 'Signage')} fabrication x {project.get('quantity', 1)}", "quantity": int(project.get("quantity", 1)), "unit_price": float(project.get("unit_price", 1500)), "line_total": round(int(project.get("quantity", 1)) * float(project.get("unit_price", 1500)), 2)},
                {"description": "Design and artwork", "quantity": 1, "unit_price": design_fee, "line_total": design_fee},
                {"description": "Installation service", "quantity": 1, "unit_price": install_fee, "line_total": install_fee},
            ],
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(total - paid, 2),
            "currency": "SAR",
            "issue_date": today.isoformat(),
            "due_date": (today + timedelta(days=random.choice([7, 14, 30]))).isoformat(),
            "payment_method": random.choice(["Mada", "Bank Transfer", "Credit Card", "Cheque", "Cash"]),
            "payment_status": "paid" if paid >= total else ("partial" if paid > 0 else random.choice(["unpaid", "pending", "overdue"])),
            "tax_invoice": random.choice([True, True, False]),
            "zakat_certificate": f"ZATCA-{random.randint(10000, 99999)}",
            "sales_rep": self._person(),
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Please pay within 14 days", "Deposit credited", "Warranty 12 months on LED", "Thank you for your business"]),
        }
