import math
import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ManagedITServicesDataGenerator:
    """
    Robot Framework library for managed-IT-services test data: providers,
    technicians, clients, devices, contracts, support tickets, backup jobs,
    security audits and invoices.

    Generators are dynamic, derive contract fees, SLA response times, backup
    durations, audit scores, remediation costs and invoice totals from linked
    records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${company}= | Generate Managed IT Company | city=Riyadh |
    | ${contract}= | Generate Managed IT Contract | months=12 |
    | ${ticket}= | Generate IT Support Ticket | priority=High |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PLANS = ["Essential", "Business", "Business Plus", "Premium", "Enterprise", "Co-Managed"]
    DEVICE_TYPES = ["Laptop", "Desktop", "Server", "Firewall", "Switch", "Router", "NAS", "Printer", "Mobile Device", "Access Point"]
    ISSUE_TYPES = ["Password Reset", "Email Down", "Network Outage", "Slow Computer", "Printer Fault", "Server Alert", "Backup Failure", "Malware Alert", "Software Install", "VPN Issue", "Hardware Failure", "User Access"]
    PRIORITIES = ["Low", "Medium", "High", "Urgent"]
    INDUSTRIES = ["Banking", "Healthcare", "Government", "Retail", "Logistics", "Education", "Legal", "Real Estate", "Manufacturing", "Nonprofit"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANY_NAMES = ["Shield IT", "Desert Tech Support", "Al Noor Managed IT", "ProNet Services", "Falcon IT", "GreenByte", "NorthStar IT", "TechCare Saudi"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(ManagedITServicesDataGenerator.FIRST_NAMES)} {random.choice(ManagedITServicesDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict):
                raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record

    def _date_from_days(self, days_from_now):
        base = self._now().date()
        return base + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 21)))

    @keyword("Get Managed IT Service Plans")
    def get_managed_it_service_plans(self):
        """Returns supported managed IT service plan names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Managed IT Service Plans |
        """
        return list(self.PLANS)

    @keyword("Get Managed IT Device Types")
    def get_managed_it_device_types(self):
        """Returns supported managed IT device types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Managed IT Device Types |
        """
        return list(self.DEVICE_TYPES)

    @keyword("Generate Managed IT Company")
    def generate_managed_it_company(self, name=None, city=None, status=None, overrides=None):
        """Generates a managed IT services company with team, clients, plans, certifications, coverage and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``founder_name``, ``operations_manager``, ``service_manager``, ``city``, ``district``, ``address``, ``phone``, ``support_phone``, ``email``, ``website``, ``technicians_count``, ``clients_count``, ``managed_devices``, ``plans``, ``service_types``, ``remote_support_24x7``, ``onsite_visits``, ``cloud_providers``, ``security_operations_center``, ``iso_27001``, ``microsoft_partner``, ``cisco_partner``, ``response_time_minutes``, ``coverage_areas``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Managed IT Company |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COMPANY_NAMES)} {city}"
        record = {
            "company_id": f"mit_{secrets.token_hex(4)}",
            "company_code": f"MSP-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "founder_name": self._person(),
            "operations_manager": self._person(),
            "service_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "support_phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"support_{secrets.token_hex(3)}@msp.example.sa",
            "website": f"https://www.msp_{secrets.token_hex(2)}.example.sa",
            "technicians_count": random.randint(2, 60),
            "clients_count": random.randint(5, 180),
            "managed_devices": random.randint(50, 6000),
            "plans": random.sample(self.PLANS, k=random.randint(3, 6)),
            "service_types": random.sample(["Helpdesk", "Network Management", "Server Management", "Cloud Management", "Backup & Recovery", "Cybersecurity", "Endpoint Management", "IT Procurement", "Onsite Support", "Vendor Management"], k=random.randint(4, 8)),
            "remote_support_24x7": random.choice([True, True, False]),
            "onsite_visits": random.choice([True, True, False]),
            "cloud_providers": random.sample(["Microsoft 365", "Azure", "AWS", "Google Workspace", "Oracle Cloud"], k=random.randint(2, 4)),
            "security_operations_center": random.choice([True, False]),
            "iso_27001": random.choice([True, False]),
            "microsoft_partner": random.choice([True, True, False]),
            "cisco_partner": random.choice([True, False]),
            "response_time_minutes": random.choice([15, 30, 60, 120]),
            "coverage_areas": random.sample(self.CITIES, k=random.randint(1, 4)),
            "opening_hours": random.choice(["07:00-19:00", "08:00-18:00", "08:00-20:00", "24/7"]),
            "staff_count": random.randint(10, 140),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 900),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "busy", "on_call", "inactive"]),
            "notes": random.choice(["", "24/7 helpdesk", "Microsoft partner", "Serves SMEs", "SOC monitoring included"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate IT Support Technician")
    def generate_it_support_technician(self, company=None, name=None, tier=None, specialty=None, status=None, overrides=None):
        """Generates an IT support technician with tier, specialty, certifications, shift and hourly rate.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``tier``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``shift``, ``remote``, ``on_call``, ``hourly_rate``, ``tickets_resolved``, ``satisfaction_score``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate IT Support Technician |
        """
        company = company or self.generate_managed_it_company()
        name = name or self._person()
        record = {
            "technician_id": f"mittech_{secrets.token_hex(4)}",
            "technician_code": f"TECH-{random.randint(10000, 99999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@msp.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "tier": tier or random.choice(["Tier 1", "Tier 1", "Tier 2", "Tier 2", "Tier 3", "Team Lead", "Security Analyst"]),
            "specialty": specialty or random.choice(["Helpdesk", "Networking", "Windows Server", "Linux", "Microsoft 365", "Cybersecurity", "Backup & Recovery", "Cloud", "Hardware Repair", "Firewalls"]),
            "certifications": random.sample(["CompTIA A+", "CompTIA Network+", "CCNA", "Microsoft MS-900", "Azure Administrator", "Security+", "ITIL Foundation", "Fortinet NSE"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 25),
            "languages": random.sample(["Arabic", "English", "Hindi", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "shift": random.choice(["Morning", "Evening", "Night", "On-call", "Rotating"]),
            "remote": random.choice([True, True, False]),
            "on_call": random.choice([True, False]),
            "hourly_rate": round(random.uniform(80, 320), 2),
            "tickets_resolved": random.randint(50, 6000),
            "satisfaction_score": round(random.uniform(4.0, 5.0), 1),
            "company": company,
            "status": status or random.choice(["active", "active", "active", "on_shift", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Escalation specialist", "Bilingual", "Night shift", "Field visits available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Managed IT Client")
    def generate_managed_it_client(self, company=None, name=None, industry=None, employees=None, status=None, overrides=None):
        """Generates a managed IT client with industry, size, sites, contacts, devices and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``industry`` (default ``None``): Optional industry value; the default or a generated value is used when omitted.
        - ``employees`` (default ``None``): Optional employees value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``client_id``, ``client_code``, ``company_id``, ``name``, ``contact_name``, ``contact_title``, ``email``, ``phone``, ``industry``, ``city``, ``district``, ``address``, ``employees``, ``sites_count``, ``devices_count``, ``servers_count``, ``cloud_services``, ``current_plan``, ``critical_systems``, ``remote_workforce``, ``compliance_required``, ``onboarding_date``, ``monthly_spend``, ``satisfaction_score``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Managed IT Client |
        """
        company = company or self.generate_managed_it_company()
        if name is None:
            name = f"{random.choice(['Al Noor', 'Gulf', 'Saudi', 'Kingdom', 'Desert', 'Blue', 'Prime', 'Future'])} {random.choice(['Holdings', 'Clinic', 'Logistics', 'Retail', 'Law', 'Academy', 'Factory', 'Capital'])}"
        emp = int(employees) if employees is not None else random.choice([15, 25, 50, 100, 250, 500, 1000])
        record = {
            "client_id": f"mitcli_{secrets.token_hex(4)}",
            "client_code": f"CLI-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "name": name,
            "contact_name": self._person(),
            "contact_title": random.choice(["IT Manager", "Operations Director", "CEO", "Office Manager", "CFO", "IT Coordinator"]),
            "email": f"it_{secrets.token_hex(3)}@client.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "industry": industry or random.choice(self.INDUSTRIES),
            "city": random.choice(self.CITIES),
            "district": random.choice(self.DISTRICTS),
            "address": f"Building {random.randint(1, 999)}, {random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}",
            "employees": emp,
            "sites_count": max(1, min(20, int(emp / 120) + 1)),
            "devices_count": max(2, int(emp * random.uniform(1.2, 2.5))),
            "servers_count": random.randint(0, max(1, int(emp / 40))),
            "cloud_services": random.sample(["Microsoft 365", "Azure", "AWS", "Google Workspace", "Dropbox", "Zoom", "Salesforce", "QuickBooks"], k=random.randint(1, 4)),
            "current_plan": random.choice(self.PLANS),
            "critical_systems": random.sample(["ERP", "Email", "Accounting", "CRM", "HR Portal", "POS", "File Server", "Backup"], k=random.randint(2, 4)),
            "remote_workforce": random.choice([True, True, False]),
            "compliance_required": random.choice(["None", "PCI DSS", "ISO 27001", "HIPAA", "NCA ECC", "SOC 2"]),
            "onboarding_date": (self._now().date() - timedelta(days=random.randint(30, 1800))).isoformat(),
            "monthly_spend": round(random.uniform(1500, 60000), 2),
            "satisfaction_score": round(random.uniform(3.8, 5.0), 1),
            "company": company,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "onboarding", "at_risk", "suspended", "churned"]),
            "notes": random.choice(["", "Requires onsite visits", "Cloud migration planned", "Compliance audit upcoming", "Priority support"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Client Device")
    def generate_client_device(self, company=None, client=None, device_type=None, hostname=None, operating_system=None, status=None, overrides=None):
        """Generates a managed client device with type, OS, specs, license, antivirus, last seen and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``device_type`` (default ``None``): Optional device type override; a realistic value is chosen when omitted.
        - ``hostname`` (default ``None``): Optional hostname value; the default or a generated value is used when omitted.
        - ``operating_system`` (default ``None``): Optional operating system value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``device_id``, ``asset_tag``, ``company_id``, ``client_id``, ``client_name``, ``device_type``, ``hostname``, ``assigned_user``, ``manufacturer``, ``model``, ``serial_number``, ``operating_system``, ``cpu``, ``ram_gb``, ``storage_gb``, ``ip_address``, ``mac_address``, ``purchased_date``, ``warranty_expiry``, ``antivirus_installed``, ``antivirus_updated``, ``disk_encrypted``, ``agent_installed``, ``backup_enabled``, ``patch_level``, ``last_seen``, ``online``, ``risk_score``, ``company``, ``client``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Client Device |
        """
        company = company or self.generate_managed_it_company()
        client = client or self.generate_managed_it_client(company=company)
        device_type = device_type or random.choice(self.DEVICE_TYPES)
        os_default = {"Laptop": random.choice(["Windows 11", "Windows 10", "macOS Sonoma", "Ubuntu 24.04"]), "Desktop": random.choice(["Windows 11", "Windows 10"]), "Server": random.choice(["Windows Server 2022", "Ubuntu 22.04", "VMware ESXi 8"]), "Firewall": random.choice(["FortiOS", "pfSense", "Cisco ASA"]), "Switch": random.choice(["Cisco IOS", "Aruba OS"]), "Router": random.choice(["Cisco IOS", "MikroTik"]), "NAS": "Synology DSM", "Printer": "Firmware", "Mobile Device": random.choice(["iOS 18", "Android 15"]), "Access Point": "UniFi OS"}.get(device_type, "Windows 11")
        platform = operating_system or os_default
        hostname = hostname or f"{client.get('client_code', 'CLI')[-4:].lower()}-{device_type.split()[0].lower()}-{random.randint(10, 99)}"
        last_seen = self._now() - timedelta(hours=random.randint(0, 72))
        record = {
            "device_id": f"mitdev_{secrets.token_hex(4)}",
            "asset_tag": f"AST-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "device_type": device_type,
            "hostname": hostname,
            "assigned_user": self._person(),
            "manufacturer": random.choice(["Dell", "HP", "Lenovo", "Apple", "Cisco", "Fortinet", "Synology", "UniFi", "Microsoft", "Samsung"]),
            "model": f"{random.choice(['Latitude', 'EliteBook', 'ThinkPad', 'MacBook Pro', 'PowerEdge', 'OptiPlex'])} {random.randint(1000, 9999)}",
            "serial_number": f"SR{secrets.token_hex(5).upper()}",
            "operating_system": platform,
            "cpu": random.choice(["Intel Core i5", "Intel Core i7", "Intel Xeon", "AMD Ryzen 5", "AMD EPYC", "Apple M3", "ARM Cortex"]),
            "ram_gb": random.choice([8, 16, 16, 32, 64, 128]),
            "storage_gb": random.choice([256, 512, 512, 1024, 2048, 4096, 16384]),
            "ip_address": f"192.168.{random.randint(0, 20)}.{random.randint(2, 254)}",
            "mac_address": ":".join(f"{random.randint(0, 255):02X}" for _ in range(6)),
            "purchased_date": (self._now().date() - timedelta(days=random.randint(60, 2000))).isoformat(),
            "warranty_expiry": self._date_from_days(random.randint(0, 1200)).isoformat(),
            "antivirus_installed": random.choice([True, True, True, False]),
            "antivirus_updated": random.choice([True, True, False]),
            "disk_encrypted": random.choice([True, True, True, False]),
            "agent_installed": random.choice([True, True, True, False]),
            "backup_enabled": random.choice([True, True, False]),
            "patch_level": random.choice(["Current", "Current", "1 patch behind", "2 patches behind", "Outdated"]),
            "last_seen": self._iso(last_seen),
            "online": random.choice([True, True, False]),
            "risk_score": random.randint(1, 10),
            "company": company,
            "client": client,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "offline", "needs_attention", "quarantined", "retired"]),
            "notes": random.choice(["", "Replaced under warranty", "User reported slowness", "Encryption pending", "Ready for retirement"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Managed IT Contract")
    def generate_managed_it_contract(self, company=None, client=None, plan=None, devices_count=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a managed IT contract with plan, devices, monthly per-device fee, discount, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``devices_count`` (default ``None``): Optional number of devices items; randomized when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``contract_id``, ``contract_number``, ``company_id``, ``company_name``, ``client_id``, ``client_name``, ``plan``, ``devices_count``, ``users_count``, ``start_date``, ``end_date``, ``months``, ``price_per_device``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``included_support_hours``, ``onsite_visits_included``, ``response_time_minutes``, ``sla_uptime``, ``auto_renew``, ``renewal_notice_days``, ``payment_terms``, ``company``, ``client``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Managed IT Contract |
        """
        company = company or self.generate_managed_it_company()
        client = client or self.generate_managed_it_client(company=company)
        plan = plan if plan in self.PLANS else random.choice(self.PLANS)
        devices = int(devices_count) if devices_count is not None else int(client.get("devices_count", 50) or 50)
        duration = int(months) if months is not None else random.choice([6, 12, 24, 36])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        per_device = {"Essential": 45.0, "Business": 70.0, "Business Plus": 95.0, "Premium": 120.0, "Enterprise": 150.0, "Co-Managed": 55.0}.get(plan, 70.0)
        monthly_fee = round(per_device * devices, 2)
        if plan in ("Premium", "Enterprise"):
            monthly_fee = round(monthly_fee + 1500.0, 2)
        subtotal = round(monthly_fee * duration, 2)
        discount_pct = 15 if duration >= 24 else (8 if duration >= 12 else 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "contract_id": f"mitc_{secrets.token_hex(4)}",
            "contract_number": f"MSP-CTR-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "plan": plan,
            "devices_count": devices,
            "users_count": max(1, int(devices * 0.7)),
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration * 30)).isoformat(),
            "months": duration,
            "price_per_device": per_device,
            "monthly_fee": monthly_fee,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "included_support_hours": random.choice([0, 5, 10, 20, 40, 80]),
            "onsite_visits_included": random.choice([0, 1, 2, 4]),
            "response_time_minutes": {"Essential": 240, "Business": 120, "Business Plus": 60, "Premium": 30, "Enterprise": 15, "Co-Managed": 120}.get(plan, 60),
            "sla_uptime": random.choice(["99.5%", "99.9%", "99.95%", "99.99%"]),
            "auto_renew": random.choice([True, False]),
            "renewal_notice_days": random.choice([30, 60, 90]),
            "payment_terms": random.choice(["Net 15", "Net 30", "Net 45"]),
            "company": company,
            "client": client,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["draft", "active", "active", "active", "pending_renewal", "expired", "terminated"]),
            "notes": random.choice(["", "Onsite visits included", "Quarterly business review", "Co-managed with internal IT", "Renewal scheduled"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate IT Support Ticket")
    def generate_it_support_ticket(self, company=None, client=None, device=None, technician=None, issue_type=None, priority=None, opened_date=None, status=None, overrides=None):
        """Generates a support ticket with priority, SLA targets, resolution time, billable cost, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``device`` (default ``None``): Optional device value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``issue_type`` (default ``None``): Optional issue type override; a realistic value is chosen when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.
        - ``opened_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``ticket_id``, ``ticket_number``, ``company_id``, ``company_name``, ``client_id``, ``client_name``, ``device_id``, ``hostname``, ``technician_id``, ``technician_name``, ``date``, ``opened_at``, ``issue_type``, ``subject``, ``description``, ``priority``, ``category``, ``sla_response_minutes``, ``sla_resolution_minutes``, ``first_response_minutes``, ``resolution_minutes``, ``sla_met``, ``work_minutes``, ``remote_session``, ``onsite_visit``, ``resolved_on_first_contact``, ``satisfaction_rating``, ``billable``, ``billable_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``company``, ``client``, ``device``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate IT Support Ticket |
        """
        company = company or self.generate_managed_it_company()
        client = client or self.generate_managed_it_client(company=company)
        device = device or self.generate_client_device(company=company, client=client)
        technician = technician or self.generate_it_support_technician(company=company)
        issue_type = issue_type or random.choice(self.ISSUE_TYPES)
        sev = priority if priority in self.PRIORITIES else random.choice(self.PRIORITIES)
        day = date.fromisoformat(str(opened_date)) if opened_date else self._date_from_days(0)
        sla_response = {"Low": 480, "Medium": 240, "High": 60, "Urgent": 15}.get(sev, 120)
        sla_resolution = {"Low": 2880, "Medium": 1440, "High": 480, "Urgent": 120}.get(sev, 480)
        resolution = int(random.uniform(0.2, 1.15) * sla_resolution) if sev != "Urgent" else int(random.uniform(0.1, 1.2) * sla_resolution)
        minutes = random.randint(10, 240)
        billable = 0.0 if random.random() < 0.65 else round(random.uniform(50, 900), 2)
        if billable:
            vat = round(billable * 0.15, 2)
        else:
            vat = 0.0
        record = {
            "ticket_id": f"mitt_{secrets.token_hex(4)}",
            "ticket_number": f"TKT-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "device_id": device.get("device_id"),
            "hostname": device.get("hostname"),
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "date": day.isoformat(),
            "opened_at": self._iso(datetime(day.year, day.month, day.day, random.randint(7, 20), random.choice([0, 5, 10, 15, 20, 30, 40, 50]), tzinfo=timezone.utc)),
            "issue_type": issue_type,
            "subject": random.choice(["User cannot log in", "Email not syncing", "Internet slow", "Printer offline", "Server disk alert", "VPN disconnects", "Backup job failed", "Suspicious email reported"]),
            "description": random.choice(["Reported by user via phone", "Monitoring alert auto-created ticket", "User submitted portal request", "Escalated from Tier 1"]),
            "priority": sev,
            "category": random.choice(["Helpdesk", "Network", "Server", "Security", "Hardware", "Software", "Backup", "Cloud"]),
            "sla_response_minutes": sla_response,
            "sla_resolution_minutes": sla_resolution,
            "first_response_minutes": random.randint(2, max(5, sla_response)),
            "resolution_minutes": resolution,
            "sla_met": resolution <= sla_resolution,
            "work_minutes": minutes,
            "remote_session": random.choice([True, True, False]),
            "onsite_visit": random.choice([False, False, True]),
            "resolved_on_first_contact": random.choice([True, True, False]),
            "satisfaction_rating": random.choice([3, 4, 4, 5, 5]),
            "billable": bool(billable),
            "billable_amount": billable,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(billable + vat, 2),
            "company": company,
            "client": client,
            "device": device,
            "technician": technician,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["open", "open", "in_progress", "pending_user", "resolved", "resolved", "closed", "closed"]),
            "notes": random.choice(["", "User contacted by phone", "Escalated to Tier 2", "Replacement part ordered", "Monitoring confirms recovery"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Backup Job")
    def generate_backup_job(self, company=None, client=None, device=None, backup_date=None, size_gb=None, transfer_speed_mbps=None, status=None, overrides=None):
        """Generates a backup job with size, duration, transfer speed, storage cost, integrity and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``device`` (default ``None``): Optional device value; the default or a generated value is used when omitted.
        - ``backup_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``size_gb`` (default ``None``): Optional backup size in GB; a realistic size is chosen when omitted.
        - ``transfer_speed_mbps`` (default ``None``): Optional backup transfer speed in Mbps; a realistic speed is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``backup_id``, ``backup_code``, ``company_id``, ``client_id``, ``client_name``, ``device_id``, ``hostname``, ``date``, ``backup_type``, ``target``, ``size_gb``, ``transfer_speed_mbps``, ``duration_minutes``, ``compressed``, ``encrypted``, ``retention_days``, ``integrity_verified``, ``restore_test_done``, ``retention_expiry``, ``storage_cost``, ``vat_percent``, ``vat_amount``, ``total``, ``company``, ``client``, ``device``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Backup Job |
        """
        company = company or self.generate_managed_it_company()
        client = client or self.generate_managed_it_client(company=company)
        device = device or self.generate_client_device(company=company, client=client)
        day = date.fromisoformat(str(backup_date)) if backup_date else self._date_from_days(-random.randint(0, 30))
        size = float(size_gb) if size_gb is not None else round(random.uniform(5, 2000), 1)
        speed = float(transfer_speed_mbps) if transfer_speed_mbps is not None else round(random.uniform(15, 250), 1)
        duration = max(1, int(math.ceil(size / speed * 60)))
        storage_rate = round(random.uniform(0.05, 0.22), 2)
        storage_cost = round(size * storage_rate, 2)
        vat = round(storage_cost * 0.15, 2)
        record = {
            "backup_id": f"mitbk_{secrets.token_hex(4)}",
            "backup_code": f"BKP-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "device_id": device.get("device_id"),
            "hostname": device.get("hostname"),
            "date": day.isoformat(),
            "backup_type": random.choice(["Incremental", "Incremental", "Full", "Differential", "Snapshot"]),
            "target": random.choice(["Cloud Vault", "Offsite NAS", "Local NAS", "Tape Library", "Secondary Data Center"]),
            "size_gb": size,
            "transfer_speed_mbps": speed,
            "duration_minutes": duration,
            "compressed": random.choice([True, True, False]),
            "encrypted": True,
            "retention_days": random.choice([14, 30, 60, 90, 365]),
            "integrity_verified": random.choice([True, True, False]),
            "restore_test_done": random.choice([True, False]),
            "retention_expiry": (day + timedelta(days=random.choice([14, 30, 60, 90, 365]))).isoformat(),
            "storage_cost": storage_cost,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(storage_cost + vat, 2),
            "company": company,
            "client": client,
            "device": device,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["completed", "completed", "completed", "completed", "running", "failed", "warning", "missed"]),
            "notes": random.choice(["", "Restore test passed", "Retention policy applied", "Encrypted at rest", "Retry scheduled"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Security Audit")
    def generate_security_audit(self, company=None, client=None, audit_date=None, findings=None, status=None, overrides=None):
        """Generates a security audit with findings, score, risk level, remediation cost, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``audit_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``findings`` (default ``None``): Optional findings value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``audit_id``, ``audit_code``, ``company_id``, ``client_id``, ``client_name``, ``auditor_id``, ``auditor_name``, ``date``, ``framework``, ``scope``, ``findings_count``, ``critical_findings``, ``high_findings``, ``medium_findings``, ``low_findings``, ``findings``, ``score``, ``risk_level``, ``remediation_cost``, ``vat_percent``, ``vat_amount``, ``total``, ``executive_summary_sent``, ``next_audit_date``, ``company``, ``client``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Security Audit |
        """
        company = company or self.generate_managed_it_company()
        client = client or self.generate_managed_it_client(company=company)
        day = date.fromisoformat(str(audit_date)) if audit_date else self._date_from_days(0)
        finding_count = int(findings) if findings is not None else random.randint(0, 18)
        score = max(0, 100 - finding_count * random.randint(3, 7))
        risk = "Low" if score >= 85 else ("Medium" if score >= 70 else ("High" if score >= 50 else "Critical"))
        remediation = round(finding_count * random.uniform(120, 480), 2) if finding_count else 0.0
        vat = round(remediation * 0.15, 2)
        record = {
            "audit_id": f"mitaud_{secrets.token_hex(4)}",
            "audit_code": f"AUD-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "auditor_id": random.choice([None, f"mittech_{secrets.token_hex(2)}"]),
            "auditor_name": self._person(),
            "date": day.isoformat(),
            "framework": random.choice(["NCA ECC", "ISO 27001", "PCI DSS", "SOC 2", "CIS Controls", "Internal Baseline"]),
            "scope": random.choice(["Endpoints", "Network", "Cloud", "Microsoft 365", "Backup", "Full Environment", "Firewall", "Identity"]),
            "findings_count": finding_count,
            "critical_findings": random.randint(0, min(3, finding_count)),
            "high_findings": random.randint(0, min(5, finding_count)),
            "medium_findings": random.randint(0, min(6, finding_count)),
            "low_findings": random.randint(0, min(8, finding_count)),
            "findings": random.sample(["MFA not enabled", "Unpatched servers", "Weak passwords", "Missing backups", "Excessive admin rights", "Open firewall ports", "No logging", "Disabled antivirus", "Legacy OS"], k=min(finding_count, 9)),
            "score": score,
            "risk_level": risk,
            "remediation_cost": remediation,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(remediation + vat, 2),
            "executive_summary_sent": random.choice([True, True, False]),
            "next_audit_date": (day + timedelta(days=random.choice([90, 180, 365]))).isoformat(),
            "company": company,
            "client": client,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "report_sent", "overdue"]),
            "notes": random.choice(["", "Remediation plan shared", "Board report requested", "Critical items escalated", "Follow-up in 30 days"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Managed IT Invoice")
    def generate_managed_it_invoice(self, company=None, contract=None, ticket=None, backup_job=None, security_audit=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled managed IT invoice from contracts, tickets, backups and audits.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``contract`` (default ``None``): Optional contract value; the default or a generated value is used when omitted.
        - ``ticket`` (default ``None``): Optional ticket value; the default or a generated value is used when omitted.
        - ``backup_job`` (default ``None``): Optional backup job value; the default or a generated value is used when omitted.
        - ``security_audit`` (default ``None``): Optional security audit value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Managed IT Invoice |
        """
        company = company or self.generate_managed_it_company()
        items = []
        if contract:
            items.append({"description": f"Managed IT plan {contract.get('plan', '')} ({contract.get('devices_count', 0)} devices, {contract.get('months', 1)} months)", "quantity": 1, "unit_price": float(contract.get("subtotal", 0.0))})
        if ticket and float(ticket.get("billable_amount", 0.0) or 0.0) > 0:
            items.append({"description": f"Support ticket {ticket.get('ticket_number', '')} ({ticket.get('issue_type', '')})", "quantity": 1, "unit_price": float(ticket.get("billable_amount", 0.0))})
        if backup_job:
            items.append({"description": f"Backup storage {backup_job.get('size_gb', 0)} GB", "quantity": 1, "unit_price": float(backup_job.get("storage_cost", 0.0))})
        if security_audit and float(security_audit.get("remediation_cost", 0.0) or 0.0) > 0:
            items.append({"description": f"Security audit remediation ({security_audit.get('framework', '')})", "quantity": 1, "unit_price": float(security_audit.get("remediation_cost", 0.0))})
        if not items:
            items.append({"description": "Managed IT services", "quantity": 1, "unit_price": 2500.0})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"miti_{secrets.token_hex(4)}",
            "invoice_number": f"INV-MSP-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": company.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=15)).isoformat(),
            "payment_method": random.choice(["Bank Transfer", "Bank Transfer", "Card", "Cheque"]),
            "company": company,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "partial", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Contract invoiced", "Support ticket included", "Security audit included"]),
        }
        return self._merge_overrides(record, overrides)
