import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class GovernmentServiceDataGenerator:
    """
    Robot Framework library for government/e-government test data: service
    requests, permits, licenses, cases, appointments and service catalog items.

    Examples:
    | ${request}= | Generate Service Request |
    | ${permit}= | Generate Permit |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SERVICES = [
        "Business License Renewal", "Building Permit", "Commercial Registration",
        "Health Card Renewal", "Residency Renewal", "Vehicle Registration",
        "Water Connection", "Electricity Connection", "Municipality Complaint",
    ]
    SERVICE_CATEGORIES = ["Licensing", "Permits", "Civil", "Health", "Municipal", "Utilities", "Transport"]
    REQUEST_STATUSES = ["submitted", "under_review", "pending_documents", "approved", "rejected", "completed"]
    PRIORITIES = ["low", "normal", "normal", "high", "urgent"]
    PERMIT_TYPES = ["Building", "Renovation", "Signage", "Event", "Street Vending", "Demolition"]
    LICENSE_TYPES = ["Commercial", "Industrial", "Professional", "Health", "Transport", "Import/Export"]
    CASE_TYPES = ["Violation", "Complaint", "Inspection", "Appeal", "Fine Collection"]
    CHANNELS = ["portal", "mobile_app", "service_center", "call_center", "api"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina", "Abha", "Tabuk"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    def _person(self):
        return {
            "name": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla', 'Faisal'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi', 'Al-Dosari', 'Al-Ghamdi', 'Al-Zahrani'])}",
            "national_id": f"1{''.join(random.choices('0123456789', k=9))}",
            "phone": f"+9665{''.join(random.choices('0123456789', k=8))}",
        }

    @keyword("Get Government Services")
    def get_government_services(self):
        """Returns the supported service catalog names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Government Services |
        """
        return list(self.SERVICES)

    @keyword("Get Service Categories")
    def get_service_categories(self):
        """Returns the supported service categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Service Categories |
        """
        return list(self.SERVICE_CATEGORIES)

    @keyword("Generate Service Catalog Item")
    def generate_service_catalog_item(self, service_name=None):
        """Generates a government service catalog definition.

        Arguments:
        - ``service_name`` (default ``None``): Optional service name override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``service_id``, ``name``, ``category``, ``fees``, ``currency``, ``sla_days``, ``requires_documents``, ``available_channels``, ``active``.

        Example:
        | ${result}= | Generate Service Catalog Item |
        """
        name = service_name or random.choice(self.SERVICES)
        return {
            "service_id": f"svc_{secrets.token_hex(4)}",
            "name": name,
            "category": random.choice(self.SERVICE_CATEGORIES),
            "fees": round(random.choice([0, 50, 100, 200, 350, 500, 1000]), 2),
            "currency": "SAR",
            "sla_days": random.choice([1, 2, 3, 5, 10, 15]),
            "requires_documents": random.choice([True, True, False]),
            "available_channels": random.sample(self.CHANNELS, k=random.randint(1, 4)),
            "active": True,
        }

    @keyword("Generate Service Request")
    def generate_service_request(
        self,
        service_name=None,
        status=None,
        priority=None,
        applicant=None,
    ):
        """Generates a government service request with SLA dates.

        Arguments:
        - ``service_name`` (default ``None``): Optional service name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.
        - ``applicant`` (default ``None``): Optional applicant value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``request_id``, ``service_name``, ``category``, ``status``, ``priority``, ``channel``, ``applicant``, ``assigned_to``, ``submitted_at``, ``sla_due_at``, ``city``, ``attachments``, ``fees``, ``currency``.

        Example:
        | ${result}= | Generate Service Request |
        """
        service_name = service_name or random.choice(self.SERVICES)
        applicant = applicant or self._person()
        created = self._now() - timedelta(days=random.randint(0, 10))
        sla_days = random.choice([1, 2, 3, 5, 10, 15])
        return {
            "request_id": f"REQ-{secrets.token_hex(4).upper()}",
            "service_name": service_name,
            "category": random.choice(self.SERVICE_CATEGORIES),
            "status": status or random.choice(self.REQUEST_STATUSES),
            "priority": priority or random.choice(self.PRIORITIES),
            "channel": random.choice(self.CHANNELS),
            "applicant": applicant,
            "assigned_to": f"emp_{secrets.token_hex(3)}" if random.random() < 0.7 else None,
            "submitted_at": self._iso(created),
            "sla_due_at": self._iso(created + timedelta(days=sla_days)),
            "city": random.choice(self.CITIES),
            "attachments": random.randint(0, 5),
            "fees": round(random.choice([0, 50, 100, 200, 350, 500]), 2),
            "currency": "SAR",
        }

    @keyword("Generate Permit")
    def generate_permit(self, permit_type=None, status=None):
        """Generates a permit application/record with validity dates.

        Arguments:
        - ``permit_type`` (default ``None``): Optional permit type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``permit_id``, ``permit_type``, ``status``, ``applicant``, ``property_number``, ``city``, ``district``, ``area_sqm``, ``issued_date``, ``valid_until``, ``fees``, ``currency``.

        Example:
        | ${result}= | Generate Permit |
        """
        issued = date.today() - timedelta(days=random.randint(0, 30))
        valid_days = random.choice([180, 365, 730])
        return {
            "permit_id": f"PRM-{secrets.token_hex(4).upper()}",
            "permit_type": permit_type or random.choice(self.PERMIT_TYPES),
            "status": status or random.choice(["submitted", "under_review", "approved", "issued", "expired", "rejected"]),
            "applicant": self._person(),
            "property_number": f"{random.randint(1000, 9999)}-{random.randint(1000, 9999)}",
            "city": random.choice(self.CITIES),
            "district": random.choice(["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin"]),
            "area_sqm": round(random.uniform(80, 2500), 1),
            "issued_date": issued.isoformat(),
            "valid_until": (issued + timedelta(days=valid_days)).isoformat(),
            "fees": round(random.uniform(100, 15000), 2),
            "currency": "SAR",
        }

    @keyword("Generate License")
    def generate_license(self, license_type=None, status=None):
        """Generates a business/professional license record.

        Arguments:
        - ``license_type`` (default ``None``): Optional license type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``license_number``, ``license_type``, ``business_name``, ``status``, ``issued_date``, ``expiry_date``, ``city``, ``activity``, ``owner``.

        Example:
        | ${result}= | Generate License |
        """
        issued = date.today() - timedelta(days=random.randint(0, 365))
        expiry = issued + timedelta(days=365 * random.randint(1, 3))
        return {
            "license_number": f"LIC-{random.randint(10000000, 99999999)}",
            "license_type": license_type or random.choice(self.LICENSE_TYPES),
            "business_name": random.choice(["Al Noor Trading Llc", "Gulf Tech Solutions", "Desert Logistics Co.", "Saudi Digital Services", "Riyadh Retail Group"]),
            "status": status or random.choice(["active", "active", "active", "pending_renewal", "expired", "suspended"]),
            "issued_date": issued.isoformat(),
            "expiry_date": expiry.isoformat(),
            "city": random.choice(self.CITIES),
            "activity": random.choice(["Retail", "Construction", "IT Services", "Restaurant", "Logistics", "Manufacturing"]),
            "owner": self._person(),
        }

    @keyword("Generate Case")
    def generate_case(self, case_type=None, status=None):
        """Generates a municipal/compliance case record.

        Arguments:
        - ``case_type`` (default ``None``): Optional case type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``case_id``, ``case_type``, ``status``, ``priority``, ``subject``, ``location``, ``reported_by``, ``opened_date``, ``due_date``, ``fine_amount``, ``currency``.

        Example:
        | ${result}= | Generate Case |
        """
        opened = date.today() - timedelta(days=random.randint(1, 60))
        return {
            "case_id": f"CASE-{secrets.token_hex(4).upper()}",
            "case_type": case_type or random.choice(self.CASE_TYPES),
            "status": status or random.choice(["open", "under_investigation", "action_required", "closed", "escalated"]),
            "priority": random.choice(self.PRIORITIES),
            "subject": random.choice(["Unauthorized signage", "Noise complaint", "Building violation", "Late permit renewal", "Waste disposal"]),
            "location": f"{random.choice(self.CITIES)} - {random.choice(['Al Olaya', 'Al Malqa', 'Al Hamra', 'Al Rawdah'])}",
            "reported_by": random.choice(["Citizen", "Inspector", "System", "Municipality"]),
            "opened_date": opened.isoformat(),
            "due_date": (opened + timedelta(days=random.randint(3, 30))).isoformat(),
            "fine_amount": round(random.choice([0, 100, 500, 1000, 2500, 5000]), 2),
            "currency": "SAR",
        }

    @keyword("Generate Appointment")
    def generate_appointment(self, service_name=None, status=None):
        """Generates a government service-center appointment.

        Arguments:
        - ``service_name`` (default ``None``): Optional service name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``service_name``, ``status``, ``applicant``, ``center``, ``slot``, ``queue_number``, ``duration_minutes``.

        Example:
        | ${result}= | Generate Appointment |
        """
        service_name = service_name or random.choice(self.SERVICES)
        slot = self._now() + timedelta(days=random.randint(1, 21), hours=random.randint(0, 7))
        return {
            "appointment_id": f"APPT-{secrets.token_hex(4).upper()}",
            "service_name": service_name,
            "status": status or random.choice(["booked", "confirmed", "completed", "cancelled", "no_show"]),
            "applicant": self._person(),
            "center": f"{random.choice(self.CITIES)} Service Center {random.randint(1, 9)}",
            "slot": self._iso(slot),
            "queue_number": random.randint(1, 999),
            "duration_minutes": random.choice([15, 20, 30, 45, 60]),
        }
