import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class LandscapingDataGenerator:
    """
    Robot Framework library for landscaping test data: landscape projects,
    plant catalog items, planting plans, irrigation zones, maintenance visits,
    quotes and hardscape material orders.

    Examples:
    | ${project}= | Generate Landscape Project | project_type="Villa Garden" |
    | ${plan}= | Generate Planting Plan | project=${project} |
    | ${visit}= | Generate Landscape Maintenance Visit | project=${project} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PROJECT_TYPES = ["Villa Garden", "Compound Landscaping", "Public Park", "Office Courtyard", "Hotel Garden", "Rooftop Garden", "Street Median", "Farm Landscape", "Mosque Courtyard"]
    PLANT_TYPES = ["Tree", "Palm", "Shrub", "Groundcover", "Succulent", "Climber", "Flowering Perennial", "Ornamental Grass", "Hedge"]
    PLANT_NAMES = [
        ("Date Palm", "Phoenix dactylifera", "Palm"), ("Sidr", "Ziziphus spina-christi", "Tree"),
        ("Ghaf", "Prosopis cineraria", "Tree"), ("Bougainvillea", "Bougainvillea spectabilis", "Climber"),
        ("Oleander", "Nerium oleander", "Shrub"), ("Lantana", "Lantana camara", "Shrub"),
        ("Aloe Vera", "Aloe barbadensis", "Succulent"), ("Agave", "Agave americana", "Succulent"),
        ("Frangipani", "Plumeria alba", "Tree"), ("Jasmine", "Jasminum sambac", "Climber"),
        ("Duranta", "Duranta erecta", "Hedge"), ("Vinca", "Catharanthus roseus", "Flowering Perennial"),
        ("Zoysia Grass", "Zoysia japonica", "Groundcover"), ("Pennisetum", "Pennisetum setaceum", "Ornamental Grass"),
    ]
    IRRIGATION_TYPES = ["Drip", "Sprinkler", "Bubbler", "Subsurface Drip", "Hose Bib", "Smart Controller"]
    MATERIALS = ["Interlock Pavers", "Gravel", "Topsoil", "Mulch", "Edging", "Garden Lighting", "Boulders", "Decorative Stones", "Timber Decking", "Artificial Grass"]
    MAINTENANCE_TYPES = ["Mowing", "Pruning", "Fertilizing", "Irrigation Check", "Pest Control", "Weeding", "Trimming", "Seasonal Planting", "Cleanup", "Replacement"]
    STYLES = ["Modern", "Islamic Garden", "Desert Xeriscape", "Mediterranean", "Tropical", "Traditional", "Minimalist", "Natural"]
    STATUSES = ["lead", "design", "quoted", "approved", "in_progress", "in_progress", "completed", "on_hold", "cancelled"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "Abha"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(LandscapingDataGenerator.FIRST_NAMES)} {random.choice(LandscapingDataGenerator.LAST_NAMES)}"

    @keyword("Get Landscape Plant Types")
    def get_landscape_plant_types(self):
        """Returns supported plant categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Landscape Plant Types |
        """
        return list(self.PLANT_TYPES)

    @keyword("Get Landscape Project Types")
    def get_landscape_project_types(self):
        """Returns supported landscape project types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Landscape Project Types |
        """
        return list(self.PROJECT_TYPES)

    @keyword("Generate Landscape Project")
    def generate_landscape_project(self, project_name=None, project_type=None, client_name=None, area_sqm=None, budget=None, city=None, status=None):
        """Generates a landscape project with area, budget, timeline and progress.

        Arguments:
        - ``project_name`` (default ``None``): Optional project name override.
        - ``project_type`` (default ``None``): Optional project type override; a realistic value is chosen when omitted.
        - ``client_name`` (default ``None``): Optional client name override; a realistic value is chosen when omitted.
        - ``area_sqm`` (default ``None``): Optional area in square metres.
        - ``budget`` (default ``None``): Optional budget value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``project_id``, ``project_code``, ``project_name``, ``project_type``, ``client_name``, ``client_phone``, ``city``, ``site_address``, ``area_sqm``, ``style``, ``designer``, ``start_date``, ``end_date``, ``duration_days``, ``progress_percent``, ``budget``, ``amount_spent``, ``remaining_budget``, ``currency``, ``irrigation_type``, ``lawn_area_sqm``, ``hardscape_area_sqm``, ``plant_count_planned``, ``water_source``, ``sustainability_features``, ``permit_required``, ``warranty_months``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Landscape Project |
        """
        project_type = project_type or random.choice(self.PROJECT_TYPES)
        if project_type not in self.PROJECT_TYPES:
            raise ValueError(f"Unsupported project_type '{project_type}'")
        area = round(float(area_sqm), 2) if area_sqm is not None else round(random.uniform(50, 50000), 2)
        total_budget = round(float(budget), 2) if budget is not None else round(area * random.uniform(80, 650), 2)
        spent = round(total_budget * random.uniform(0.1, 0.9), 2)
        city = city or random.choice(self.CITIES)
        start = date.today() - timedelta(days=random.randint(0, 90))
        duration = random.randint(14, 180)
        return {
            "project_id": f"lsp_{secrets.token_hex(5)}",
            "project_code": f"LS-{start.year}-{random.randint(1000, 9999)}",
            "project_name": project_name or f"{city} {project_type} - {self._person()}",
            "project_type": project_type,
            "client_name": client_name or self._person(),
            "client_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "city": city,
            "site_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Corniche Road'])}, {city}",
            "area_sqm": area,
            "style": random.choice(self.STYLES),
            "designer": self._person(),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=duration)).isoformat(),
            "duration_days": duration,
            "progress_percent": random.choice([0, 0, 10, 25, 50, 75, 90, 100]),
            "budget": total_budget,
            "amount_spent": spent,
            "remaining_budget": round(total_budget - spent, 2),
            "currency": "SAR",
            "irrigation_type": random.choice(self.IRRIGATION_TYPES),
            "lawn_area_sqm": round(area * random.uniform(0.2, 0.5), 1),
            "hardscape_area_sqm": round(area * random.uniform(0.1, 0.35), 1),
            "plant_count_planned": int(area * random.uniform(0.5, 4.0)),
            "water_source": random.choice(["Municipal", "Treated wastewater", "Well", "Tanker", "Mixed"]),
            "sustainability_features": random.sample(["Rainwater harvesting", "Graywater reuse", "Solar lighting", "Native plants", "Smart irrigation", "Composting"], k=random.randint(0, 3)),
            "permit_required": project_type in ("Public Park", "Street Median") or random.choice([True, False]),
            "warranty_months": random.choice([6, 12, 24, 36]),
            "status": status or random.choice(self.STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 120))),
        }

    @keyword("Generate Plant Catalog Item")
    def generate_plant_catalog_item(self, plant_name=None, plant_type=None, price=None, stock_quantity=None):
        """Generates a plant catalog item with size, water/sun needs, price and stock.

        Arguments:
        - ``plant_name`` (default ``None``): Optional plant name override; a realistic value is chosen when omitted.
        - ``plant_type`` (default ``None``): Optional plant type override; a realistic value is chosen when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``stock_quantity`` (default ``None``): Optional stock quantity value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plant_id``, ``sku``, ``common_name``, ``scientific_name``, ``plant_type``, ``local_name``, ``mature_height_m``, ``mature_spread_m``, ``pot_size``, ``sun_requirement``, ``water_requirement``, ``drought_tolerant``, ``salt_tolerant``, ``climate_zone``, ``growth_rate``, ``flowering``, ``flower_color``, ``fragrant``, ``attracts_pollinators``, ``price``, ``currency``, ``stock_quantity``, ``reorder_level``, ``supplier``, ``status``.

        Example:
        | ${result}= | Generate Plant Catalog Item |
        """
        if plant_name:
            found = next((p for p in self.PLANT_NAMES if plant_name.lower() in p[0].lower()), None)
            common, scientific, ptype = found or (plant_name, plant_name, plant_type or random.choice(self.PLANT_TYPES))
        elif plant_type:
            pool = [p for p in self.PLANT_NAMES if p[2].lower() == str(plant_type).lower()] or self.PLANT_NAMES
            common, scientific, ptype = random.choice(pool)
        else:
            common, scientific, ptype = random.choice(self.PLANT_NAMES)
        price_value = round(float(price), 2) if price is not None else round(random.uniform(15, 2500), 2)
        stock = int(stock_quantity) if stock_quantity is not None else random.randint(0, 800)
        return {
            "plant_id": f"plt_{secrets.token_hex(4)}",
            "sku": f"PL-{random.randint(10000, 99999)}",
            "common_name": common,
            "scientific_name": scientific,
            "plant_type": ptype,
            "local_name": random.choice(["نخلة", "سدر", "غاف", "جهنم", "دفلة", "صبار", "ياسمين", "فرانجيباني"]),
            "mature_height_m": round(random.uniform(0.3, 18), 1),
            "mature_spread_m": round(random.uniform(0.3, 9), 1),
            "pot_size": random.choice(["1L", "3L", "5L", "10L", "15L", "25L", "50L", "100L"]),
            "sun_requirement": random.choice(["Full Sun", "Partial Shade", "Shade", "Full Sun to Partial Shade"]),
            "water_requirement": random.choice(["Low", "Low", "Moderate", "High"]),
            "drought_tolerant": random.choice([True, True, False]),
            "salt_tolerant": random.choice([True, False]),
            "climate_zone": random.choice(["Arid", "Coastal", "Highland", "Tropical", "Mediterranean", "Wide"]),
            "growth_rate": random.choice(["Slow", "Moderate", "Fast"]),
            "flowering": random.choice([True, False]),
            "flower_color": random.choice(["White", "Pink", "Yellow", "Purple", "Red", "Orange", "None"]),
            "fragrant": random.choice([True, False]),
            "attracts_pollinators": random.choice([True, True, False]),
            "price": price_value,
            "currency": "SAR",
            "stock_quantity": stock,
            "reorder_level": random.choice([10, 20, 50]),
            "supplier": random.choice(["Riyadh Plant Nursery", "Green Oasis Nursery", "Saudi Landscaping Supply", "Desert Flora", "Imported Nursery"]),
            "status": "out_of_stock" if stock == 0 else random.choice(["active", "active", "active", "limited", "discontinued"]),
        }

    @keyword("Generate Planting Plan")
    def generate_planting_plan(self, project=None, zones=None, plant_count=None, approval_status=None):
        """Generates a planting plan with zones, plant selections, quantities and cost.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``zones`` (default ``None``): Optional zones value; the default or a generated value is used when omitted.
        - ``plant_count`` (default ``None``): Optional number of plant items; randomized when omitted.
        - ``approval_status`` (default ``None``): Optional approval status override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_number``, ``project_id``, ``project_name``, ``zones_count``, ``zones``, ``total_plants``, ``plant_cost``, ``hardscape_cost``, ``irrigation_cost``, ``labor_cost``, ``currency``, ``water_usage_liters_day``, ``native_plant_percent``, ``designer``, ``version``, ``approval_status``, ``created_at``.

        Example:
        | ${result}= | Generate Planting Plan |
        """
        project = project or self.generate_landscape_project()
        zone_count = int(zones) if zones is not None else random.randint(1, 6)
        zone_names = random.sample(["Front Yard", "Back Yard", "Entrance", "Side Border", "Pool Area", "Driveway Edge", "Patio", "Walkway", "Boundary Hedge", "Shaded Corner"], k=min(zone_count, 10))
        plan_zones = []
        total_plants = 0
        total_cost = 0.0
        for index, zone_name in enumerate(zone_names, start=1):
            plants = []
            for item in random.sample(self.PLANT_NAMES, k=random.randint(1, 3)):
                catalog = self.generate_plant_catalog_item(plant_name=item[0])
                qty = random.randint(2, 40)
                line = round(catalog["price"] * qty, 2)
                total_plants += qty
                total_cost += line
                plants.append({"plant_id": catalog["plant_id"], "common_name": catalog["common_name"], "scientific_name": catalog["scientific_name"], "quantity": qty, "pot_size": catalog["pot_size"], "unit_price": catalog["price"], "line_total": line})
            plan_zones.append({"zone_number": index, "zone_name": zone_name, "area_sqm": round(random.uniform(10, 500), 1), "irrigation_type": random.choice(self.IRRIGATION_TYPES), "plants": plants})
        total_cost = round(total_cost, 2)
        if plant_count is not None:
            total_plants = int(plant_count)
        return {
            "plan_id": f"lpp_{secrets.token_hex(4)}",
            "plan_number": f"PP-{random.randint(100000, 999999)}",
            "project_id": project.get("project_id"),
            "project_name": project.get("project_name"),
            "zones_count": len(plan_zones),
            "zones": plan_zones,
            "total_plants": total_plants,
            "plant_cost": total_cost,
            "hardscape_cost": round(random.uniform(0, float(project.get("budget", 50000)) * 0.3), 2),
            "irrigation_cost": round(random.uniform(2000, 80000), 2),
            "labor_cost": round(random.uniform(1000, 40000), 2),
            "currency": "SAR",
            "water_usage_liters_day": round(total_plants * random.uniform(0.5, 8.0), 1),
            "native_plant_percent": round(random.uniform(20, 95), 1),
            "designer": self._person(),
            "version": f"{random.randint(1, 3)}.{random.randint(0, 5)}",
            "approval_status": approval_status or random.choice(["draft", "submitted", "approved", "approved", "revision_requested"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 60))),
        }

    @keyword("Generate Irrigation Zone")
    def generate_irrigation_zone(self, project=None, zone_name=None, zone_type=None, head_count=None):
        """Generates an irrigation zone with heads, flow, schedule, water usage and status.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``zone_name`` (default ``None``): Optional zone name override; a realistic value is chosen when omitted.
        - ``zone_type`` (default ``None``): Optional zone type override; a realistic value is chosen when omitted.
        - ``head_count`` (default ``None``): Optional number of head items; randomized when omitted.

        Returns:
        Dictionary with keys: ``zone_id``, ``zone_number``, ``zone_name``, ``project_id``, ``project_name``, ``irrigation_type``, ``heads_count``, ``nozzle_type``, ``valve_number``, ``controller``, ``flow_lpm``, ``operating_pressure_bar``, ``run_minutes``, ``start_time``, ``days``, ``water_usage_liters_week``, ``soil_moisture_sensor``, ``rain_sensor_connected``, ``leak_detected``, ``status``, ``installed_date``, ``notes``.

        Example:
        | ${result}= | Generate Irrigation Zone |
        """
        project = project or self.generate_landscape_project()
        zone_type = zone_type or random.choice(self.IRRIGATION_TYPES)
        if zone_type not in self.IRRIGATION_TYPES:
            zone_type = "Drip"
        heads = int(head_count) if head_count is not None else random.randint(4, 120)
        flow = round(heads * random.uniform(0.5, 12.0), 2)
        minutes = random.choice([5, 10, 15, 20, 30, 45, 60])
        days = random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(2, 5))
        return {
            "zone_id": f"irz_{secrets.token_hex(4)}",
            "zone_number": random.randint(1, 12),
            "zone_name": zone_name or f"Zone {random.choice(['A', 'B', 'C', 'D'])}{random.randint(1, 6)}",
            "project_id": project.get("project_id"),
            "project_name": project.get("project_name"),
            "irrigation_type": zone_type,
            "heads_count": heads,
            "nozzle_type": random.choice(["Drip emitter 2 lph", "Drip emitter 4 lph", "Pop-up sprinkler", "Rotary nozzle", "Bubbler", "Micro-spray"]),
            "valve_number": f"V-{random.randint(1, 24)}",
            "controller": random.choice(["Hunter Pro-C", "Rain Bird ESP", "Toro Evolution", "Galcon", "Smart Wi-Fi Controller"]),
            "flow_lpm": flow,
            "operating_pressure_bar": round(random.uniform(1.5, 4.5), 1),
            "run_minutes": minutes,
            "start_time": random.choice(["04:00", "05:00", "05:30", "18:00", "19:00", "20:00"]),
            "days": days,
            "water_usage_liters_week": round(flow * minutes * len(days), 1),
            "soil_moisture_sensor": random.choice([True, False]),
            "rain_sensor_connected": random.choice([True, True, False]),
            "leak_detected": random.choice([False, False, False, True]),
            "status": random.choice(["active", "active", "active", "inactive", "maintenance", "fault"]),
            "installed_date": (date.today() - timedelta(days=random.randint(1, 700))).isoformat(),
            "notes": random.choice(["", "Adjust run time in summer", "Check clogged emitters", "Valve replaced", "Add new plants next phase"]),
        }

    @keyword("Generate Landscape Maintenance Visit")
    def generate_landscape_maintenance_visit(self, project=None, visit_type=None, days_ahead=None, crew_size=None):
        """Generates a maintenance visit with date, crew, tasks, cost and status.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``visit_type`` (default ``None``): Optional visit type override; a realistic value is chosen when omitted.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``crew_size`` (default ``None``): Optional number of crew members.

        Returns:
        Dictionary with keys: ``visit_id``, ``visit_number``, ``project_id``, ``project_name``, ``project_type``, ``city``, ``visit_type``, ``visit_date``, ``start_time``, ``duration_hours``, ``crew_size``, ``crew_lead``, ``tasks``, ``materials_used``, ``labor_cost``, ``materials_cost``, ``total_cost``, ``currency``, ``irrigation_checked``, ``issue_found``, ``photos_count``, ``follow_up_required``, ``customer_signature``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Landscape Maintenance Visit |
        """
        project = project or self.generate_landscape_project()
        visit_type = visit_type or random.choice(self.MAINTENANCE_TYPES)
        if visit_type not in self.MAINTENANCE_TYPES:
            visit_type = random.choice(self.MAINTENANCE_TYPES)
        day = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([0, 1, 2, 7, 14, 30]))
        hours = round(random.uniform(1.5, 10.0), 1)
        crew = int(crew_size) if crew_size is not None else random.randint(1, 12)
        rate = round(random.uniform(25, 80), 2)
        labor_cost = round(hours * crew * rate / 2.0, 2)
        materials_cost = round(random.uniform(0, 1200), 2)
        total_cost = round(labor_cost + materials_cost, 2)
        return {
            "visit_id": f"lmv_{secrets.token_hex(4)}",
            "visit_number": f"MV-{day.year}-{random.randint(1000, 9999)}",
            "project_id": project.get("project_id"),
            "project_name": project.get("project_name"),
            "project_type": project.get("project_type"),
            "city": project.get("city", random.choice(self.CITIES)),
            "visit_type": visit_type,
            "visit_date": day.isoformat(),
            "start_time": random.choice(["06:00", "07:00", "08:00", "15:00", "16:00"]),
            "duration_hours": hours,
            "crew_size": crew,
            "crew_lead": self._person(),
            "tasks": random.sample(self.MAINTENANCE_TYPES, k=random.randint(1, 4)),
            "materials_used": random.sample(["Fertilizer", "Mulch", "Pesticide", "Pruning sealant", "Soil conditioner", "Replacement plants", "Drip fittings"], k=random.randint(0, 3)),
            "labor_cost": labor_cost,
            "materials_cost": materials_cost,
            "total_cost": total_cost,
            "currency": "SAR",
            "irrigation_checked": random.choice([True, False]),
            "issue_found": random.choice(["None", "None", "None", "Broken sprinkler head", "Yellowing leaves", "Pest damage", "Clogged drip line", "Weeds in lawn"]),
            "photos_count": random.randint(0, 12),
            "follow_up_required": random.choice([False, False, True]),
            "customer_signature": random.choice([True, False]),
            "status": random.choice(["scheduled", "scheduled", "confirmed", "in_progress", "completed", "completed", "missed", "cancelled"]),
            "notes": random.choice(["", "Client requested extra pruning", "Skip fertilizing this month", "Access code at gate", "Focus on front yard"]),
        }

    @keyword("Generate Landscape Quote")
    def generate_landscape_quote(self, project=None, client_name=None, discount_percent=None, validity_days=None):
        """Generates a landscape quotation with cost breakdown, VAT and validity.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``client_name`` (default ``None``): Optional client name override; a realistic value is chosen when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``validity_days`` (default ``None``): Optional day offset/value for validity days; derived from today when omitted.

        Returns:
        Dictionary with keys: ``quote_id``, ``quote_number``, ``project_id``, ``project_name``, ``client_name``, ``lines``, ``subtotal``, ``discount_percent``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_schedule``, ``warranty_months``, ``issue_date``, ``valid_until``, ``validity_days``, ``status``, ``prepared_by``, ``created_at``.

        Example:
        | ${result}= | Generate Landscape Quote |
        """
        project = project or self.generate_landscape_project()
        area = float(project.get("area_sqm", 500))
        lines = [
            {"description": "Landscape design fee", "quantity": 1, "unit_price": round(random.uniform(1500, 15000), 2)},
            {"description": "Plants and trees", "quantity": 1, "unit_price": round(area * random.uniform(15, 90), 2)},
            {"description": "Irrigation system", "quantity": 1, "unit_price": round(area * random.uniform(20, 110), 2)},
            {"description": "Hardscape and paving", "quantity": 1, "unit_price": round(area * random.uniform(30, 180), 2)},
            {"description": "Soil preparation and labor", "quantity": 1, "unit_price": round(area * random.uniform(12, 65), 2)},
        ]
        for line in lines:
            line["line_total"] = round(line["quantity"] * line["unit_price"], 2)
        subtotal = round(sum(line["line_total"] for line in lines), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 0, 5, 10, 15])
        discount = round(subtotal * discount_pct / 100.0, 2)
        after = round(subtotal - discount, 2)
        vat = round(after * 0.15, 2)
        validity = int(validity_days) if validity_days is not None else random.choice([7, 14, 30, 45])
        now = self._now()
        return {
            "quote_id": f"lqu_{secrets.token_hex(4)}",
            "quote_number": f"LQ-{now.year}-{random.randint(10000, 99999)}",
            "project_id": project.get("project_id"),
            "project_name": project.get("project_name"),
            "client_name": client_name or project.get("client_name"),
            "lines": lines,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "vat": vat,
            "total": round(after + vat, 2),
            "currency": "SAR",
            "payment_schedule": random.choice(["50% advance, 50% on completion", "40% advance, 40% mid-project, 20% completion", "100% on acceptance", "3 monthly installments"]),
            "warranty_months": int(project.get("warranty_months", 12)),
            "issue_date": now.date().isoformat(),
            "valid_until": (now.date() + timedelta(days=validity)).isoformat(),
            "validity_days": validity,
            "status": random.choice(["draft", "sent", "sent", "accepted", "accepted", "rejected", "expired"]),
            "prepared_by": self._person(),
            "created_at": self._iso(now),
        }

    @keyword("Generate Hardscape Material Order")
    def generate_hardscape_material_order(self, project=None, material=None, supplier=None, quantity=None, status=None):
        """Generates a hardscape/landscape material purchase order with delivery and totals.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``material`` (default ``None``): Optional recyclable material override.
        - ``supplier`` (default ``None``): Optional supplier value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``project_id``, ``project_name``, ``material``, ``supplier``, ``quantity``, ``unit``, ``unit_price``, ``subtotal``, ``delivery_fee``, ``vat``, ``total``, ``currency``, ``delivery_address``, ``order_date``, ``expected_delivery_date``, ``payment_terms``, ``payment_status``, ``delivery_method``, ``sample_approved``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hardscape Material Order |
        """
        project = project or self.generate_landscape_project()
        material = material or random.choice(self.MATERIALS)
        if material not in self.MATERIALS:
            material = random.choice(self.MATERIALS)
        units = {"Interlock Pavers": "sqm", "Gravel": "ton", "Topsoil": "m3", "Mulch": "m3", "Edging": "meter", "Garden Lighting": "piece", "Boulders": "piece", "Decorative Stones": "ton", "Timber Decking": "sqm", "Artificial Grass": "sqm"}
        unit = units.get(material, "unit")
        qty = float(quantity) if quantity is not None else round(random.uniform(5, 2000), 2)
        unit_price = round(random.uniform(8, 450), 2)
        subtotal = round(qty * unit_price, 2)
        delivery = round(random.choice([0.0, 0.0, 150.0, 300.0, 500.0]), 2)
        vat = round((subtotal + delivery) * 0.15, 2)
        today = date.today()
        return {
            "order_id": f"hmo_{secrets.token_hex(5)}",
            "order_number": f"HM-{today.year}-{random.randint(10000, 99999)}",
            "project_id": project.get("project_id"),
            "project_name": project.get("project_name"),
            "material": material,
            "supplier": supplier or random.choice(["Saudi Hardscape Supplies", "Riyadh Stone & Paving", "Green Land Materials", "Gulf Timber", "Lighting Solutions KSA"]),
            "quantity": qty,
            "unit": unit,
            "unit_price": unit_price,
            "subtotal": subtotal,
            "delivery_fee": delivery,
            "vat": vat,
            "total": round(subtotal + delivery + vat, 2),
            "currency": "SAR",
            "delivery_address": project.get("site_address"),
            "order_date": today.isoformat(),
            "expected_delivery_date": (today + timedelta(days=random.choice([1, 2, 3, 5, 7, 14]))).isoformat(),
            "payment_terms": random.choice(["Cash on delivery", "Net 15", "Net 30", "50% deposit", "Paid upfront"]),
            "payment_status": random.choice(["paid", "paid", "partial", "pending"]),
            "delivery_method": random.choice(["Supplier truck", "Flatbed", "Pickup", "Courier"]),
            "sample_approved": random.choice([True, True, False]),
            "status": status or random.choice(["draft", "ordered", "confirmed", "shipped", "delivered", "delivered", "cancelled", "returned"]),
            "notes": random.choice(["", "Drop at site gate", "Call foreman on arrival", "Check color match with sample", "Forklift required"]),
        }
