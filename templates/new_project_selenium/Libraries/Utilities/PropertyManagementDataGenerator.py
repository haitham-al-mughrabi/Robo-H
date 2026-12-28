import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PropertyManagementDataGenerator:
    """
    Robot Framework library for property-management test data: properties,
    units, tenants, leases, rent invoices, payments and maintenance requests.

    Examples:
    | ${unit}= | Generate Rental Unit |
    | ${lease}= | Generate Lease Agreement | unit=${unit} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PROPERTY_TYPES = ["Apartment", "Villa", "Townhouse", "Commercial Office", "Retail Shop", "Warehouse", "Land"]
    UNIT_TYPES = ["Studio", "1BR", "2BR", "3BR", "4BR", "Penthouse", "Shop", "Office", "Warehouse"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Corniche"]
    LEASE_STATUSES = ["draft", "active", "active", "active", "expiring_soon", "expired", "terminated"]
    PAYMENT_STATUSES = ["paid", "paid", "paid", "pending", "overdue", "partial"]
    PAYMENT_METHODS = ["bank_transfer", "card", "mada", "cheque", "cash", "wallet"]
    REQUEST_CATEGORIES = ["Plumbing", "Electrical", "HVAC", "Appliance", "Door/Lock", "Painting", "Pest Control", "General"]
    REQUEST_PRIORITIES = ["low", "medium", "medium", "high", "urgent"]
    REQUEST_STATUSES = ["open", "assigned", "in_progress", "completed", "closed", "cancelled"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Property Types")
    def get_property_types(self):
        """Returns supported rental property types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Property Types |
        """
        return list(self.PROPERTY_TYPES)

    @keyword("Get Request Categories")
    def get_request_categories(self):
        """Returns supported maintenance request categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Request Categories |
        """
        return list(self.REQUEST_CATEGORIES)

    @keyword("Generate Rental Property")
    def generate_rental_property(self, name=None, property_type=None, city=None, district=None):
        """Generates a rental building/property.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``city`` (default ``None``): Optional city name override.
        - ``district`` (default ``None``): Optional district value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``property_id``, ``name``, ``property_type``, ``city``, ``district``, ``address``, ``year_built``, ``total_units``, ``parking_spaces``, ``amenities``, ``manager``, ``status``.

        Example:
        | ${result}= | Generate Rental Property |
        """
        property_type = property_type or random.choice(self.PROPERTY_TYPES)
        if property_type not in self.PROPERTY_TYPES:
            raise ValueError(f"Unsupported property_type '{property_type}'")
        city = city or random.choice(self.CITIES)
        district = district or random.choice(self.DISTRICTS)
        return {
            "property_id": f"prp_{secrets.token_hex(5)}",
            "name": name or f"{district} {property_type} {random.randint(1, 99)}",
            "property_type": property_type,
            "city": city,
            "district": district,
            "address": f"{random.choice(['King Fahd Rd', 'Al Olaya St', 'Tahlia St', 'Northern Ring Rd'])} {random.randint(1, 999)}",
            "year_built": random.randint(1990, 2026),
            "total_units": random.randint(1, 200),
            "parking_spaces": random.randint(0, 200),
            "amenities": random.sample(["Gym", "Pool", "Elevator", "Security", "Parking", "Playground", "Central AC"], k=random.randint(1, 4)),
            "manager": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "status": random.choice(["active", "active", "active", "under_maintenance", "inactive"]),
        }

    @keyword("Generate Rental Unit")
    def generate_rental_unit(self, property=None, unit_type=None, bedrooms=None):
        """Generates a rentable unit inside a property.

        Arguments:
        - ``property`` (default ``None``): Optional property value; the default or a generated value is used when omitted.
        - ``unit_type`` (default ``None``): Optional storage unit type override.
        - ``bedrooms`` (default ``None``): Optional bedrooms value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``unit_id``, ``property_id``, ``unit_number``, ``floor``, ``unit_type``, ``bedrooms``, ``bathrooms``, ``area_sqm``, ``furnished``, ``annual_rent``, ``currency``, ``status``.

        Example:
        | ${result}= | Generate Rental Unit |
        """
        property = property or self.generate_rental_property()
        unit_type = unit_type or random.choice(self.UNIT_TYPES)
        if unit_type not in self.UNIT_TYPES:
            raise ValueError(f"Unsupported unit_type '{unit_type}'")
        area = round(random.uniform(35, 450), 1)
        rent = round(area * random.uniform(35, 160), 2)
        return {
            "unit_id": f"unt_{secrets.token_hex(5)}",
            "property_id": property.get("property_id"),
            "unit_number": f"{random.randint(1, 30):02d}{random.choice(['A', 'B', 'C', ''])}" or "01A",
            "floor": random.randint(0, 25),
            "unit_type": unit_type,
            "bedrooms": int(bedrooms) if bedrooms is not None else max(0, random.randint(0, 4)),
            "bathrooms": random.randint(1, 4),
            "area_sqm": area,
            "furnished": random.choice([True, False]),
            "annual_rent": rent,
            "currency": "SAR",
            "status": random.choice(["vacant", "occupied", "occupied", "occupied", "reserved", "maintenance"]),
        }

    @keyword("Generate Tenant")
    def generate_tenant(self, name=None, tenant_type=None):
        """Generates a tenant profile.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``tenant_type`` (default ``None``): Optional tenant type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``tenant_id``, ``name``, ``tenant_type``, ``email``, ``phone``, ``national_id``, ``employer``, ``credit_score``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Tenant |
        """
        return {
            "tenant_id": f"tnt_{secrets.token_hex(5)}",
            "name": name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi', 'Al-Dosari'])}",
            "tenant_type": tenant_type or random.choice(["individual", "individual", "company"]),
            "email": f"tenant_{secrets.token_hex(3)}@example.com",
            "phone": f"+9665{''.join(random.choices('0123456789', k=8))}",
            "national_id": f"1{''.join(random.choices('0123456789', k=9))}",
            "employer": random.choice(["Saudi Aramco", "SABIC", "STC", "Al Rajhi Bank", "Ministry of Education", "Self-Employed"]),
            "credit_score": random.randint(500, 850),
            "status": random.choice(["active", "active", "active", "blacklisted"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(30, 1500))),
        }

    @keyword("Generate Lease Agreement")
    def generate_lease_agreement(self, unit=None, tenant=None, status=None):
        """Generates a lease agreement with rent, deposit and dates.

        Arguments:
        - ``unit`` (default ``None``): Optional storage unit dictionary used to link fields.
        - ``tenant`` (default ``None``): Optional storage tenant dictionary used to link fields.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``lease_id``, ``lease_number``, ``unit_id``, ``property_id``, ``tenant_id``, ``status``, ``start_date``, ``end_date``, ``duration_months``, ``annual_rent``, ``monthly_rent``, ``security_deposit``, ``currency``, ``payment_day``, ``notice_period_days``, ``created_at``.

        Example:
        | ${result}= | Generate Lease Agreement |
        """
        unit = unit or self.generate_rental_unit()
        tenant = tenant or self.generate_tenant()
        start = date.today() - timedelta(days=random.randint(0, 120))
        months = random.choice([6, 12, 12, 24, 36])
        end = start + timedelta(days=30 * months)
        annual_rent = float(unit.get("annual_rent", 60000.0))
        monthly_rent = round(annual_rent / 12.0, 2)
        deposit = round(monthly_rent * random.choice([1, 2, 3]), 2)
        return {
            "lease_id": f"lse_{secrets.token_hex(5)}",
            "lease_number": f"LSE-{random.randint(100000, 999999)}",
            "unit_id": unit.get("unit_id"),
            "property_id": unit.get("property_id"),
            "tenant_id": tenant.get("tenant_id"),
            "status": status or random.choice(self.LEASE_STATUSES),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "duration_months": months,
            "annual_rent": annual_rent,
            "monthly_rent": monthly_rent,
            "security_deposit": deposit,
            "currency": unit.get("currency", "SAR"),
            "payment_day": random.choice([1, 1, 5, 10, 15]),
            "notice_period_days": random.choice([30, 60, 90]),
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Rent Invoice")
    def generate_rent_invoice(self, lease=None, status=None):
        """Generates a monthly rent invoice with VAT and late fee.

        Arguments:
        - ``lease`` (default ``None``): Optional lease value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rent_invoice_id``, ``invoice_number``, ``lease_id``, ``tenant_id``, ``unit_id``, ``period_month``, ``rent_amount``, ``vat_amount``, ``late_fee``, ``total_due``, ``currency``, ``issued_date``, ``due_date``, ``status``.

        Example:
        | ${result}= | Generate Rent Invoice |
        """
        lease = lease or self.generate_lease_agreement()
        issued = date.today()
        due = issued + timedelta(days=7)
        rent = float(lease.get("monthly_rent", 5000.0))
        vat = round(rent * 0.15, 2)
        late_fee = round(rent * 0.02, 2) if status == "overdue" else 0.0
        return {
            "rent_invoice_id": f"rinv_{secrets.token_hex(5)}",
            "invoice_number": f"RI-{date.today().year}-{random.randint(100000, 999999)}",
            "lease_id": lease.get("lease_id"),
            "tenant_id": lease.get("tenant_id"),
            "unit_id": lease.get("unit_id"),
            "period_month": f"{issued.year}-{issued.month:02d}",
            "rent_amount": rent,
            "vat_amount": vat,
            "late_fee": late_fee,
            "total_due": round(rent + vat + late_fee, 2),
            "currency": lease.get("currency", "SAR"),
            "issued_date": issued.isoformat(),
            "due_date": due.isoformat(),
            "status": status or random.choice(self.PAYMENT_STATUSES),
        }

    @keyword("Generate Rent Payment")
    def generate_rent_payment(self, invoice=None, amount=None, method=None):
        """Generates a rent payment record against an invoice.

        Arguments:
        - ``invoice`` (default ``None``): Optional invoice value; the default or a generated value is used when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``method`` (default ``None``): Optional method value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``payment_id``, ``invoice_id``, ``lease_id``, ``tenant_id``, ``amount``, ``currency``, ``method``, ``reference``, ``paid_at``, ``status``.

        Example:
        | ${result}= | Generate Rent Payment |
        """
        invoice = invoice or self.generate_rent_invoice()
        return {
            "payment_id": f"rpay_{secrets.token_hex(5)}",
            "invoice_id": invoice.get("rent_invoice_id"),
            "lease_id": invoice.get("lease_id"),
            "tenant_id": invoice.get("tenant_id"),
            "amount": round(float(amount), 2) if amount is not None else round(float(invoice.get("total_due", 5000.0)), 2),
            "currency": invoice.get("currency", "SAR"),
            "method": method or random.choice(self.PAYMENT_METHODS),
            "reference": f"PAY-{secrets.token_hex(5).upper()}",
            "paid_at": self._iso(self._now()),
            "status": random.choice(["completed", "completed", "completed", "pending", "failed", "refunded"]),
        }

    @keyword("Generate Maintenance Request")
    def generate_maintenance_request(self, unit=None, tenant=None, category=None, priority=None):
        """Generates a tenant maintenance/service request.

        Arguments:
        - ``unit`` (default ``None``): Optional storage unit dictionary used to link fields.
        - ``tenant`` (default ``None``): Optional storage tenant dictionary used to link fields.
        - ``category`` (default ``None``): Category value override.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``request_id``, ``unit_id``, ``property_id``, ``tenant_id``, ``category``, ``priority``, ``description``, ``status``, ``created_at``, ``scheduled_visit_at``, ``assigned_to``, ``cost``, ``currency``.

        Example:
        | ${result}= | Generate Maintenance Request |
        """
        unit = unit or self.generate_rental_unit()
        tenant = tenant or self.generate_tenant()
        category = category or random.choice(self.REQUEST_CATEGORIES)
        if category not in self.REQUEST_CATEGORIES:
            raise ValueError(f"Unsupported category '{category}'")
        created = self._now() - timedelta(hours=random.randint(1, 240))
        return {
            "request_id": f"mnt_{secrets.token_hex(5)}",
            "unit_id": unit.get("unit_id"),
            "property_id": unit.get("property_id"),
            "tenant_id": tenant.get("tenant_id"),
            "category": category,
            "priority": priority or random.choice(self.REQUEST_PRIORITIES),
            "description": f"{category} issue reported in unit {unit.get('unit_number', '01')}",
            "status": random.choice(self.REQUEST_STATUSES),
            "created_at": self._iso(created),
            "scheduled_visit_at": self._iso(created + timedelta(days=random.randint(0, 3))),
            "assigned_to": f"tech_{secrets.token_hex(3)}" if random.random() < 0.7 else None,
            "cost": round(random.uniform(0, 2500), 2),
            "currency": "SAR",
        }
