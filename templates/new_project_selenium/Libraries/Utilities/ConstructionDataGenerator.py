import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ConstructionDataGenerator:
    """
    Robot Framework library for construction/project test data: projects,
    work orders, site inspections, material deliveries, safety incidents and
    progress reports.

    Examples:
    | ${project}= | Generate Project |
    | ${work_order}= | Generate Work Order | project=${project} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PROJECT_TYPES = ["Residential", "Commercial", "Infrastructure", "Industrial", "Renovation"]
    STATUSES = ["planning", "active", "active", "on_hold", "completed", "cancelled"]
    TRADES = ["Civil", "Electrical", "Mechanical", "Plumbing", "HVAC", "Finishing", "Steel", "Concrete"]
    INSPECTION_RESULTS = ["pass", "pass", "pass", "conditional", "fail"]
    SAFETY_TYPES = ["Fall", "Struck By", "Electrical", "Equipment", "Fire", "Chemical", "Slip"]
    SEVERITIES = ["near_miss", "minor", "moderate", "major", "critical"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina", "NEOM", "Abha"]
    MATERIALS = [("Cement", "bag"), ("Steel Rebar", "ton"), ("Concrete", "m3"), ("Bricks", "piece"), ("Sand", "m3"), ("Cable", "meter")]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Project Types")
    def get_project_types(self):
        """Returns supported construction project types."""
        return list(self.PROJECT_TYPES)

    @keyword("Get Trades")
    def get_trades(self):
        """Returns supported construction trades."""
        return list(self.TRADES)

    @keyword("Generate Project")
    def generate_project(self, name=None, project_type=None, city=None, budget=None):
        """Generates a construction project with budget and progress."""
        project_type = project_type or random.choice(self.PROJECT_TYPES)
        if project_type not in self.PROJECT_TYPES:
            raise ValueError(f"Unsupported project_type '{project_type}'")
        city = city or random.choice(self.CITIES)
        budget = round(float(budget), 2) if budget is not None else round(random.uniform(500000, 50000000), 2)
        spent = round(budget * random.uniform(0.05, 0.85), 2)
        start = date.today() - timedelta(days=random.randint(10, 500))
        return {
            "project_id": f"prj_{secrets.token_hex(5)}",
            "name": name or f"{city} {project_type} Development {random.randint(1, 99)}",
            "project_type": project_type,
            "city": city,
            "site_address": f"{random.choice(['King Fahd Rd', 'Prince Sultan St', 'Al Olaya', 'Industrial Area'])} {random.randint(1, 999)}",
            "client": random.choice(["Riyadh Holdings", "Saudi Development Co.", "Gulf Properties", "Ministry of Housing"]),
            "contractor": random.choice(["BuildTech Contracting", "Al Binaa Construction", "Desert Builders", "Modern Structures"]),
            "budget": budget,
            "spent": spent,
            "currency": "SAR",
            "start_date": start.isoformat(),
            "planned_end_date": (start + timedelta(days=random.randint(120, 900))).isoformat(),
            "completion_percent": round(random.uniform(0, 100), 1),
            "status": random.choice(self.STATUSES),
        }

    @keyword("Generate Work Order")
    def generate_work_order(self, project=None, trade=None, status=None):
        """Generates a construction work order."""
        project = project or self.generate_project()
        trade = trade or random.choice(self.TRADES)
        if trade not in self.TRADES:
            raise ValueError(f"Unsupported trade '{trade}'")
        planned_start = date.today() + timedelta(days=random.randint(0, 20))
        estimated = round(random.uniform(5000, 500000), 2)
        return {
            "work_order_id": f"wo_{secrets.token_hex(5)}",
            "project_id": project.get("project_id"),
            "trade": trade,
            "description": f"{trade} works package {random.randint(1, 50)}",
            "assigned_to": random.choice(["Alpha Contracting", "Beta Electromechanical", "Gamma Finishing", "Delta Civil"]),
            "priority": random.choice(["low", "medium", "high", "critical"]),
            "status": status or random.choice(["open", "in_progress", "in_progress", "completed", "on_hold"]),
            "planned_start": planned_start.isoformat(),
            "planned_end": (planned_start + timedelta(days=random.randint(3, 60))).isoformat(),
            "estimated_cost": estimated,
            "actual_cost": round(estimated * random.uniform(0.8, 1.25), 2) if random.random() < 0.6 else None,
            "currency": project.get("currency", "SAR"),
        }

    @keyword("Generate Site Inspection")
    def generate_site_inspection(self, project=None, completed_items=None):
        """Generates a site inspection with checklist results and score."""
        project = project or self.generate_project()
        checklist_titles = ["Safety signage", "PPE compliance", "Scaffolding condition", "Electrical wiring", "Housekeeping", "Fire extinguishers"]
        total = len(checklist_titles)
        passed = int(completed_items) if completed_items is not None else random.randint(2, total)
        items = []
        for index, title in enumerate(checklist_titles):
            items.append(
                {
                    "item": title,
                    "status": "pass" if index < passed else ("fail" if random.random() < 0.5 else "n/a"),
                    "notes": "" if index < passed else "Action required",
                }
            )
        score = round(passed / total * 100, 1)
        result = "pass" if score >= 85 else ("conditional" if score >= 60 else "fail")
        return {
            "inspection_id": f"ins_{secrets.token_hex(4)}",
            "project_id": project.get("project_id"),
            "inspector": f"{random.choice(['Ahmed', 'Khalid', 'Omar', 'Faisal'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "inspection_date": date.today().isoformat(),
            "items": items,
            "score": score,
            "result": result,
            "defects_found": sum(1 for item in items if item["status"] == "fail"),
        }

    @keyword("Generate Material Delivery")
    def generate_material_delivery(self, project=None, material_name=None, quantity=None):
        """Generates a material delivery record with computed total cost."""
        project = project or self.generate_project()
        if material_name:
            material = (material_name, random.choice(["bag", "ton", "m3", "piece", "meter"]))
        else:
            material = random.choice(self.MATERIALS)
        quantity = float(quantity) if quantity is not None else float(random.randint(10, 1000))
        unit_cost = round(random.uniform(5, 950), 2)
        return {
            "delivery_id": f"dlv_{secrets.token_hex(4)}",
            "project_id": project.get("project_id"),
            "supplier": random.choice(["Saudi Building Materials", "Gulf Steel Co.", "Ready Mix Arabia", "Desert Cement"]),
            "material": material[0],
            "quantity": quantity,
            "unit": material[1],
            "unit_cost": unit_cost,
            "total": round(quantity * unit_cost, 2),
            "currency": project.get("currency", "SAR"),
            "delivery_date": date.today().isoformat(),
            "received_by": f"emp_{secrets.token_hex(3)}",
            "status": random.choice(["scheduled", "delivered", "delivered", "received", "rejected"]),
        }

    @keyword("Generate Safety Incident")
    def generate_safety_incident(self, project=None, severity=None):
        """Generates a construction safety incident report."""
        project = project or self.generate_project()
        occurred = self._now() - timedelta(days=random.randint(0, 20))
        return {
            "incident_id": f"inci_{secrets.token_hex(4)}",
            "project_id": project.get("project_id"),
            "type": random.choice(self.SAFETY_TYPES),
            "severity": severity or random.choice(self.SEVERITIES),
            "location": random.choice(["Scaffold level 3", "Site entrance", "Excavation zone", "Crane area", "Wet area", "Storage yard"]),
            "reported_by": f"emp_{secrets.token_hex(3)}",
            "occurred_at": self._iso(occurred),
            "lost_time_days": random.randint(0, 14) if severity in ("major", "critical") else 0,
            "root_cause": random.choice(["Unsafe act", "Unsafe condition", "Equipment failure", "Inadequate training", "Weather"]),
            "status": random.choice(["open", "investigating", "closed", "closed"]),
        }

    @keyword("Generate Progress Report")
    def generate_progress_report(self, project=None):
        """Generates a periodic progress report with variance calculation."""
        project = project or self.generate_project()
        end = date.today()
        start = end - timedelta(days=random.choice([7, 14, 30]))
        planned = round(random.uniform(0, 100), 1)
        actual = round(max(0.0, min(100.0, planned + random.uniform(-12, 8))), 1)
        return {
            "report_id": f"rpt_{secrets.token_hex(4)}",
            "project_id": project.get("project_id"),
            "period_start": start.isoformat(),
            "period_end": end.isoformat(),
            "planned_percent": planned,
            "actual_percent": actual,
            "variance_percent": round(actual - planned, 1),
            "weather_delay_days": random.randint(0, 4),
            "manpower_count": random.randint(10, 400),
            "notes": random.choice(["On track", "Minor delay due to materials", "Accelerating works", "Awaiting inspection approval"]),
            "submitted_at": self._iso(self._now()),
        }
