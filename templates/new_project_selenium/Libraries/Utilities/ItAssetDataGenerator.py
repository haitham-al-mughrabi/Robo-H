import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ItAssetDataGenerator:
    """
    Robot Framework library for IT asset-management test data: assets,
    assignments, maintenance records, software licenses and depreciation.

    Examples:
    | ${asset}= | Generate IT Asset | asset_type=Laptop |
    | ${assignment}= | Generate Asset Assignment | asset=${asset} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    ASSET_TYPES = ["Laptop", "Desktop", "Monitor", "Server", "Network Switch", "Printer", "Mobile Phone", "Tablet", "Docking Station"]
    STATUSES = ["in_stock", "assigned", "assigned", "assigned", "in_repair", "retired", "lost"]
    MANUFACTURERS = ["Dell", "HP", "Lenovo", "Apple", "Cisco", "Samsung", "Microsoft", "Asus"]
    DEPARTMENTS = ["IT", "Finance", "HR", "Operations", "Sales", "Marketing", "Engineering"]
    LOCATIONS = ["Riyadh HQ", "Jeddah Office", "Dammam Office", "Remote", "Data Center"]
    ASSIGNMENT_TYPES = ["permanent", "temporary", "loaner", "contractor"]
    OS_OPTIONS = ["Windows 11", "Windows 10", "macOS 15", "Ubuntu 24.04", "Android 15", "iOS 18", "None"]
    CRITICALITIES = ["low", "medium", "high", "critical"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get IT Asset Types")
    def get_it_asset_types(self):
        """Returns supported IT asset types."""
        return list(self.ASSET_TYPES)

    @keyword("Get Asset Statuses")
    def get_asset_statuses(self):
        """Returns supported IT asset statuses."""
        return list(self.STATUSES)

    @keyword("Generate IT Asset")
    def generate_it_asset(self, asset_type=None, manufacturer=None, status=None, purchase_cost=None):
        """Generates an IT asset inventory record."""
        asset_type = asset_type or random.choice(self.ASSET_TYPES)
        if asset_type not in self.ASSET_TYPES:
            raise ValueError(f"Unsupported asset_type '{asset_type}'")
        manufacturer = manufacturer or random.choice(self.MANUFACTURERS)
        cost = round(float(purchase_cost), 2) if purchase_cost is not None else round(random.uniform(300, 25000), 2)
        purchased = date.today() - timedelta(days=random.randint(30, 1800))
        useful_life_years = random.choice([3, 4, 5, 6])
        age_years = (date.today() - purchased).days / 365.0
        book_value = round(max(0.0, cost * (1 - age_years / useful_life_years)), 2)
        return {
            "asset_id": f"ast_{secrets.token_hex(5)}",
            "asset_tag": f"IT-{random.randint(100000, 999999)}",
            "serial_number": f"SN{secrets.token_hex(5).upper()}",
            "name": f"{manufacturer} {asset_type}",
            "asset_type": asset_type,
            "manufacturer": manufacturer,
            "model": f"{manufacturer[:3].upper()}-{random.randint(100, 9999)}",
            "status": status or random.choice(self.STATUSES),
            "purchase_date": purchased.isoformat(),
            "purchase_cost": cost,
            "currency": "SAR",
            "useful_life_years": useful_life_years,
            "book_value": book_value,
            "warranty_expiry": (purchased + timedelta(days=365 * random.randint(1, 5))).isoformat(),
            "location": random.choice(self.LOCATIONS),
            "criticality": random.choice(self.CRITICALITIES),
            "operating_system": random.choice(self.OS_OPTIONS) if asset_type in ("Laptop", "Desktop", "Server", "Mobile Phone", "Tablet") else "None",
        }

    @keyword("Generate Asset Assignment")
    def generate_asset_assignment(self, asset=None, user_id=None, assignment_type=None):
        """Generates an asset assignment record."""
        asset = asset or self.generate_it_asset()
        assigned = self._now() - timedelta(days=random.randint(1, 400))
        return {
            "assignment_id": f"asg_{secrets.token_hex(5)}",
            "asset_id": asset.get("asset_id"),
            "asset_tag": asset.get("asset_tag"),
            "assigned_to": user_id or f"emp_{secrets.token_hex(3)}",
            "department": random.choice(self.DEPARTMENTS),
            "assignment_type": assignment_type or random.choice(self.ASSIGNMENT_TYPES),
            "assigned_at": self._iso(assigned),
            "expected_return_date": (assigned + timedelta(days=random.choice([30, 90, 180, 365]))).date().isoformat() if random.random() < 0.4 else None,
            "returned_at": None,
            "status": random.choice(["active", "active", "active", "returned", "overdue"]),
            "condition_on_issue": random.choice(["new", "good", "fair"]),
            "accessories": random.sample(["Charger", "Bag", "Dock", "Mouse", "Keyboard", "Headset"], k=random.randint(1, 3)),
        }

    @keyword("Generate Asset Maintenance Record")
    def generate_asset_maintenance_record(self, asset=None, issue_type=None):
        """Generates a repair/maintenance record for an IT asset."""
        asset = asset or self.generate_it_asset()
        return {
            "maintenance_id": f"mnt_{secrets.token_hex(5)}",
            "asset_id": asset.get("asset_id"),
            "asset_tag": asset.get("asset_tag"),
            "issue_type": issue_type or random.choice(["Screen", "Battery", "Keyboard", "Hard Drive", "Network", "Software", "Power", "Other"]),
            "description": random.choice(["Device does not power on", "Battery drains quickly", "Screen flickers", "Network adapter failing", "OS reinstall required"]),
            "reported_at": self._iso(self._now() - timedelta(days=random.randint(1, 60))),
            "status": random.choice(["open", "in_progress", "waiting_parts", "resolved", "unrepairable"]),
            "vendor": random.choice(["Dell Support", "HP Service", "Local IT Workshop", "Apple Service"]),
            "cost": round(random.uniform(0, 3500), 2),
            "currency": "SAR",
            "resolved_at": self._iso(self._now()) if random.random() < 0.55 else None,
        }

    @keyword("Generate Software License")
    def generate_software_license(self, software_name=None, license_type=None):
        """Generates a software license allocation record."""
        seats = random.randint(1, 200)
        used = random.randint(0, seats)
        expiry = date.today() + timedelta(days=random.randint(-30, 600))
        return {
            "license_id": f"lic_{secrets.token_hex(5)}",
            "software_name": software_name or random.choice(["Microsoft 365", "Adobe Creative Cloud", "Jira", "Slack", "Zoom", "GitHub Enterprise", "Atlassian Confluence", "Figma"]),
            "vendor": random.choice(["Microsoft", "Adobe", "Atlassian", "Slack Technologies", "GitHub", "Zoom", "Figma"]),
            "license_type": license_type or random.choice(["subscription", "perpetual", "trial", "open_source"]),
            "license_key": f"{secrets.token_hex(4).upper()}-{secrets.token_hex(4).upper()}-{secrets.token_hex(4).upper()}",
            "seats_total": seats,
            "seats_used": used,
            "utilization_percent": round(used / seats * 100, 1) if seats else 0.0,
            "purchase_date": (date.today() - timedelta(days=random.randint(30, 400))).isoformat(),
            "expiry_date": expiry.isoformat(),
            "annual_cost": round(random.uniform(100, 150000), 2),
            "currency": "SAR",
            "status": "expired" if expiry < date.today() else random.choice(["active", "active", "expiring_soon", "suspended"]),
        }

    @keyword("Generate Asset Audit")
    def generate_asset_audit(self, asset=None):
        """Generates an asset audit/verification record."""
        asset = asset or self.generate_it_asset()
        return {
            "audit_id": f"aud_{secrets.token_hex(5)}",
            "asset_id": asset.get("asset_id"),
            "asset_tag": asset.get("asset_tag"),
            "auditor": f"emp_{secrets.token_hex(3)}",
            "audited_at": self._iso(self._now()),
            "location_found": asset.get("location"),
            "expected_location": asset.get("location"),
            "condition": random.choice(["good", "good", "fair", "damaged", "missing"]),
            "verified": random.choice([True, True, True, False]),
            "discrepancy": random.choice(["none", "none", "none", "location_mismatch", "unassigned", "missing_serial"]),
            "notes": random.choice(["", "Asset verified physically", "Label unreadable", "Moved without ticket"]),
        }
