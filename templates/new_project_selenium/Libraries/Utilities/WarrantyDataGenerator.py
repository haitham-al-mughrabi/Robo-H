import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class WarrantyDataGenerator:
    """
    Robot Framework library for warranty/service-contract test data: warranty
    registrations, claims, repair orders, parts and service centers.

    Examples:
    | ${warranty}= | Generate Warranty Registration |
    | ${claim}= | Generate Warranty Claim | warranty=${warranty} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PRODUCT_CATEGORIES = ["Mobile", "Laptop", "TV", "Appliance", "Camera", "Vehicle", "Furniture", "HVAC"]
    WARRANTY_TYPES = ["Manufacturer", "Extended", "Service Plan", "Accidental Damage", "Replacement"]
    CLAIM_STATUSES = ["submitted", "under_review", "approved", "rejected", "repaired", "replaced", "closed"]
    CLAIM_REASONS = ["Hardware Failure", "Screen Damage", "Battery Issue", "Water Damage", "Power Failure", "Software Fault", "Missing Parts", "Normal Wear"]
    SERVICE_TYPES = ["In-Warranty", "Paid Repair", "Recall", "Preventive Maintenance", "Diagnostics"]
    REPAIR_STATUSES = ["received", "diagnosing", "awaiting_parts", "in_repair", "ready_for_pickup", "completed", "unrepairable"]
    CENTERS = ["Riyadh Service Center", "Jeddah Service Center", "Dammam Service Center", "Authorized Partner A", "Authorized Partner B"]
    BRANDS = ["Samsung", "Apple", "LG", "Sony", "Dell", "HP", "Bosch", "Toyota"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Product Categories")
    def get_product_categories(self):
        """Returns supported warrantable product categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Product Categories |
        """
        return list(self.PRODUCT_CATEGORIES)

    @keyword("Get Claim Reasons")
    def get_claim_reasons(self):
        """Returns supported warranty claim reasons.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Claim Reasons |
        """
        return list(self.CLAIM_REASONS)

    @keyword("Generate Warranty Registration")
    def generate_warranty_registration(
        self,
        product_name=None,
        category=None,
        warranty_type=None,
        duration_months=None,
    ):
        """Generates a product warranty registration with validity dates.

        Arguments:
        - ``product_name`` (default ``None``): Optional product name override; a realistic value is chosen when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``warranty_type`` (default ``None``): Optional warranty type override; a realistic value is chosen when omitted.
        - ``duration_months`` (default ``None``): Optional duration/value for duration months; generated when omitted.

        Returns:
        Dictionary with keys: ``warranty_id``, ``registration_number``, ``product_name``, ``category``, ``brand``, ``model``, ``serial_number``, ``purchase_date``, ``invoice_number``, ``warranty_type``, ``duration_months``, ``start_date``, ``expiry_date``, ``status``, ``customer_name``, ``customer_phone``, ``dealer``, ``currency``.

        Example:
        | ${result}= | Generate Warranty Registration |
        """
        category = category or random.choice(self.PRODUCT_CATEGORIES)
        if category not in self.PRODUCT_CATEGORIES:
            raise ValueError(f"Unsupported category '{category}'")
        purchased = date.today() - timedelta(days=random.randint(1, 700))
        months = int(duration_months) if duration_months is not None else random.choice([6, 12, 12, 24, 36, 60])
        expires = purchased + timedelta(days=30 * months)
        return {
            "warranty_id": f"war_{secrets.token_hex(5)}",
            "registration_number": f"WR-{random.randint(10000000, 99999999)}",
            "product_name": product_name or f"{random.choice(self.BRANDS)} {category} {random.randint(100, 999)}",
            "category": category,
            "brand": random.choice(self.BRANDS),
            "model": f"M{random.randint(1000, 9999)}",
            "serial_number": f"SN{secrets.token_hex(5).upper()}",
            "purchase_date": purchased.isoformat(),
            "invoice_number": f"INV-{random.randint(100000, 999999)}",
            "warranty_type": warranty_type or random.choice(self.WARRANTY_TYPES),
            "duration_months": months,
            "start_date": purchased.isoformat(),
            "expiry_date": expires.isoformat(),
            "status": "expired" if expires < date.today() else random.choice(["active", "active", "active", "void"]),
            "customer_name": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar'])} {random.choice(['Al-Harbi', 'Al-Qahtani'])}",
            "customer_phone": f"+9665{''.join(random.choices('0123456789', k=8))}",
            "dealer": random.choice(["Extra Stores", "Jarir Bookstore", "Almabni", "Samsung Store", "Apple Authorized Reseller"]),
            "currency": "SAR",
        }

    @keyword("Generate Warranty Claim")
    def generate_warranty_claim(self, warranty=None, reason=None, status=None):
        """Generates a warranty claim linked to a warranty registration.

        Arguments:
        - ``warranty`` (default ``None``): Optional warranty value; the default or a generated value is used when omitted.
        - ``reason`` (default ``None``): Optional reason value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``claim_id``, ``claim_number``, ``warranty_id``, ``serial_number``, ``customer_name``, ``reason``, ``description``, ``status``, ``in_warranty``, ``submitted_at``, ``approved_amount``, ``currency``, ``assigned_center``, ``photos_attached``.

        Example:
        | ${result}= | Generate Warranty Claim |
        """
        warranty = warranty or self.generate_warranty_registration()
        submitted = date.today() - timedelta(days=random.randint(0, 20))
        return {
            "claim_id": f"wcl_{secrets.token_hex(5)}",
            "claim_number": f"WC-{random.randint(10000000, 99999999)}",
            "warranty_id": warranty.get("warranty_id"),
            "serial_number": warranty.get("serial_number"),
            "customer_name": warranty.get("customer_name"),
            "reason": reason or random.choice(self.CLAIM_REASONS),
            "description": "Customer reported fault under warranty coverage.",
            "status": status or random.choice(self.CLAIM_STATUSES),
            "in_warranty": warranty.get("status") == "active",
            "submitted_at": submitted.isoformat(),
            "approved_amount": round(random.uniform(0, 4000), 2) if status in (None, "approved") else 0.0,
            "currency": warranty.get("currency", "SAR"),
            "assigned_center": random.choice(self.CENTERS),
            "photos_attached": random.randint(0, 4),
        }

    @keyword("Generate Repair Order")
    def generate_repair_order(self, claim=None, service_type=None, status=None):
        """Generates a repair/service order for a warranty claim.

        Arguments:
        - ``claim`` (default ``None``): Optional claim value; the default or a generated value is used when omitted.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``repair_order_id``, ``order_number``, ``claim_id``, ``service_type``, ``service_center``, ``status``, ``received_at``, ``promised_at``, ``completed_at``, ``technician``, ``diagnosis``, ``warranty_covered``, ``estimated_cost``, ``currency``.

        Example:
        | ${result}= | Generate Repair Order |
        """
        claim = claim or self.generate_warranty_claim()
        received = self._now() - timedelta(days=random.randint(0, 10))
        return {
            "repair_order_id": f"rpr_{secrets.token_hex(5)}",
            "order_number": f"RO-{random.randint(100000, 999999)}",
            "claim_id": claim.get("claim_id"),
            "service_type": service_type or random.choice(self.SERVICE_TYPES),
            "service_center": claim.get("assigned_center", random.choice(self.CENTERS)),
            "status": status or random.choice(self.REPAIR_STATUSES),
            "received_at": self._iso(received),
            "promised_at": self._iso(received + timedelta(days=random.randint(1, 7))),
            "completed_at": self._iso(received + timedelta(days=random.randint(1, 10))) if random.random() < 0.5 else None,
            "technician": f"tech_{secrets.token_hex(3)}",
            "diagnosis": random.choice(["Faulty board", "Battery failure", "Screen assembly", "Software corruption", "Damaged connector"]),
            "warranty_covered": claim.get("in_warranty", random.choice([True, False])),
            "estimated_cost": round(random.uniform(0, 2500), 2),
            "currency": claim.get("currency", "SAR"),
        }

    @keyword("Generate Repair Part")
    def generate_repair_part(self, repair_order=None, part_name=None):
        """Generates a required/replaced part for a repair order.

        Arguments:
        - ``repair_order`` (default ``None``): Optional repair order value; the default or a generated value is used when omitted.
        - ``part_name`` (default ``None``): Optional part name override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``part_id``, ``repair_order_id``, ``part_number``, ``part_name``, ``quantity``, ``unit_price``, ``total``, ``in_stock``, ``eta_days``, ``currency``.

        Example:
        | ${result}= | Generate Repair Part |
        """
        repair_order = repair_order or self.generate_repair_order()
        quantity = random.randint(1, 3)
        unit_price = round(random.uniform(20, 1800), 2)
        return {
            "part_id": f"prt_{secrets.token_hex(4)}",
            "repair_order_id": repair_order.get("repair_order_id"),
            "part_number": f"PN-{random.randint(100000, 999999)}",
            "part_name": part_name or random.choice(["Display Assembly", "Battery", "Mainboard", "Charging Port", "Power Supply", "Door Seal", "Compressor"]),
            "quantity": quantity,
            "unit_price": unit_price,
            "total": round(quantity * unit_price, 2),
            "in_stock": random.choice([True, True, False]),
            "eta_days": random.choice([0, 1, 3, 7, 14]),
            "currency": repair_order.get("currency", "SAR"),
        }

    @keyword("Generate Service Center")
    def generate_service_center(self, city=None, center_type=None):
        """Generates a service-center location record.

        Arguments:
        - ``city`` (default ``None``): Optional city name override.
        - ``center_type`` (default ``None``): Optional recycling center type override.

        Returns:
        Dictionary with keys: ``center_id``, ``name``, ``city``, ``address``, ``approved_brands``, ``capacity_per_day``, ``open_tickets``, ``rating``, ``phone``, ``status``.

        Example:
        | ${result}= | Generate Service Center |
        """
        city = city or random.choice(["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina"])
        return {
            "center_id": f"ctr_{secrets.token_hex(4)}",
            "name": f"{city} {center_type or random.choice(['Authorized', 'Flagship', 'Partner'])} Service Center",
            "city": city,
            "address": f"{random.choice(['King Fahd Rd', 'Al Olaya St', 'Tahlia St'])} {random.randint(1, 999)}",
            "approved_brands": random.sample(self.BRANDS, k=random.randint(2, 5)),
            "capacity_per_day": random.randint(10, 120),
            "open_tickets": random.randint(0, 80),
            "rating": round(random.uniform(3.2, 5.0), 1),
            "phone": f"+966{random.randint(11, 59)}{random.randint(1000000, 9999999)}",
            "status": random.choice(["active", "active", "active", "temporarily_closed"]),
        }
