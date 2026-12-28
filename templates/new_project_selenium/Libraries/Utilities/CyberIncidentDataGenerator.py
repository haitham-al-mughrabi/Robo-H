import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CyberIncidentDataGenerator:
    """
    Robot Framework library for cybersecurity test data: incidents, alerts,
    vulnerabilities, patch records, threat indicators and SOC cases.

    Examples:
    | ${incident}= | Generate Security Incident |
    | ${vuln}= | Generate Vulnerability |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    INCIDENT_TYPES = ["Phishing", "Malware", "Ransomware", "Unauthorized Access", "Data Exfiltration", "DDoS", "Insider Threat", "Misconfiguration", "Credential Stuffing"]
    SEVERITIES = ["low", "medium", "high", "critical"]
    INCIDENT_STATUSES = ["new", "triaged", "investigating", "contained", "eradicated", "recovered", "closed"]
    CATEGORIES = ["malware", "phishing", "vulnerability", "policy_violation", "unauthorized_access", "reconnaissance"]
    VULN_SEVERITIES = ["low", "medium", "high", "critical"]
    VULN_STATUSES = ["open", "triaged", "in_progress", "fixed", "accepted_risk", "false_positive"]
    PATCH_STATUSES = ["missing", "scheduled", "applied", "failed", "not_applicable"]
    ENVIRONMENTS = ["prod", "staging", "test", "dev", "corporate"]
    ASSETS = ["web-server-01", "db-server-02", "vpn-gateway", "mail-relay", "k8s-cluster-a", "hr-laptop-104", "s3-customer-data", "api-gateway"]
    ATTACK_VECTORS = ["email", "web", "network", "usb", "supply_chain", "insider", "misconfiguration", "credential_leak"]
    TACTICS = ["Initial Access", "Execution", "Persistence", "Privilege Escalation", "Defense Evasion", "Credential Access", "Lateral Movement", "Exfiltration", "Impact"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Incident Types")
    def get_incident_types(self):
        """Returns supported security incident types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Incident Types |
        """
        return list(self.INCIDENT_TYPES)

    @keyword("Get Vulnerability Severities")
    def get_vulnerability_severities(self):
        """Returns supported vulnerability severities.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Vulnerability Severities |
        """
        return list(self.VULN_SEVERITIES)

    @keyword("Generate Security Incident")
    def generate_security_incident(
        self,
        incident_type=None,
        severity=None,
        status=None,
        environment=None,
    ):
        """Generates a security incident case with timeline and affected assets.

        Arguments:
        - ``incident_type`` (default ``None``): Optional incident type override; a realistic value is chosen when omitted.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``environment`` (default ``None``): Optional environment value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``incident_id``, ``title``, ``incident_type``, ``severity``, ``status``, ``environment``, ``attack_vector``, ``affected_assets``, ``detected_at``, ``contained_at``, ``resolved_at``, ``reported_by``, ``assigned_to``, ``affected_records``, ``root_cause``, ``containment_actions``.

        Example:
        | ${result}= | Generate Security Incident |
        """
        incident_type = incident_type or random.choice(self.INCIDENT_TYPES)
        if incident_type not in self.INCIDENT_TYPES:
            raise ValueError(f"Unsupported incident_type '{incident_type}'")
        severity = severity or random.choice(self.SEVERITIES)
        detected = self._now() - timedelta(hours=random.randint(1, 240))
        contained_at = detected + timedelta(hours=random.randint(1, 48)) if random.random() < 0.6 else None
        resolved_at = contained_at + timedelta(hours=random.randint(1, 72)) if contained_at and random.random() < 0.6 else None
        return {
            "incident_id": f"inc_{secrets.token_hex(6)}",
            "title": f"{incident_type} detected in {environment or random.choice(self.ENVIRONMENTS)}",
            "incident_type": incident_type,
            "severity": severity,
            "status": status or random.choice(self.INCIDENT_STATUSES),
            "environment": environment or random.choice(self.ENVIRONMENTS),
            "attack_vector": random.choice(self.ATTACK_VECTORS),
            "affected_assets": random.sample(self.ASSETS, k=random.randint(1, 3)),
            "detected_at": self._iso(detected),
            "contained_at": self._iso(contained_at) if contained_at else None,
            "resolved_at": self._iso(resolved_at) if resolved_at else None,
            "reported_by": random.choice(["SIEM", "EDR", "User Report", "Vulnerability Scanner", "Threat Intel", "SOC Analyst"]),
            "assigned_to": f"soc_{secrets.token_hex(3)}",
            "affected_records": random.randint(0, 100000),
            "root_cause": random.choice(["Phishing email", "Unpatched system", "Weak credentials", "Misconfigured firewall", "Insider action", "Third-party compromise"]),
            "containment_actions": random.sample(["Isolated host", "Disabled account", "Blocked IP", "Revoked tokens", "Quarantined email", "Rotated credentials"], k=random.randint(1, 3)),
        }

    @keyword("Generate Security Alert")
    def generate_security_alert(self, category=None, severity=None):
        """Generates a SIEM/EDR alert.

        Arguments:
        - ``category`` (default ``None``): Category value override.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``alert_id``, ``category``, ``severity``, ``title``, ``source``, ``source_ip``, ``destination_ip``, ``asset``, ``user``, ``created_at``, ``status``, ``mitre_tactic``, ``false_positive``.

        Example:
        | ${result}= | Generate Security Alert |
        """
        return {
            "alert_id": f"alr_{secrets.token_hex(6)}",
            "category": category or random.choice(self.CATEGORIES),
            "severity": severity or random.choice(self.SEVERITIES),
            "title": random.choice(["Suspicious login attempt", "Malware detected on endpoint", "Unusual outbound traffic", "Repeated failed logins", "Malicious email attachment"]),
            "source": random.choice(["SIEM", "EDR", "IDS/IPS", "Email Gateway", "Cloud Trail", "WAF"]),
            "source_ip": f"10.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(1, 254)}",
            "destination_ip": f"10.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(1, 254)}",
            "asset": random.choice(self.ASSETS),
            "user": f"usr_{secrets.token_hex(3)}",
            "created_at": self._iso(self._now()),
            "status": random.choice(["new", "new", "acknowledged", "suppressed", "escalated"]),
            "mitre_tactic": random.choice(self.TACTICS),
            "false_positive": random.choice([False, False, False, True]),
        }

    @keyword("Generate Vulnerability")
    def generate_vulnerability(self, severity=None, status=None, cve_year=None):
        """Generates a vulnerability finding with CVSS and affected components.

        Arguments:
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``cve_year`` (default ``None``): Optional cve year value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``vulnerability_id``, ``cve_id``, ``title``, ``severity``, ``cvss_score``, ``status``, ``affected_asset``, ``component``, ``port``, ``exploit_available``, ``discovered_at``, ``due_date``, ``assignee``, ``critical``, ``high``, ``medium``, ``low``.

        Example:
        | ${result}= | Generate Vulnerability |
        """
        severity = severity or random.choice(self.VULN_SEVERITIES)
        if severity not in self.VULN_SEVERITIES:
            raise ValueError(f"Unsupported severity '{severity}'")
        cvss_ranges = {"low": (0.1, 3.9), "medium": (4.0, 6.9), "high": (7.0, 8.9), "critical": (9.0, 10.0)}
        low, high = cvss_ranges[severity]
        year = int(cve_year) if cve_year is not None else date.today().year
        discovered = date.today() - timedelta(days=random.randint(1, 120))
        return {
            "vulnerability_id": f"vuln_{secrets.token_hex(5)}",
            "cve_id": f"CVE-{year}-{random.randint(1000, 99999)}",
            "title": random.choice(["Remote code execution", "SQL injection", "Cross-site scripting", "Path traversal", "Authentication bypass", "Insecure deserialization", "Open redirect", "Weak TLS configuration"]),
            "severity": severity,
            "cvss_score": round(random.uniform(low, high), 1),
            "status": status or random.choice(self.VULN_STATUSES),
            "affected_asset": random.choice(self.ASSETS),
            "component": random.choice(["nginx 1.24", "Spring Boot 3.1", "OpenSSL 3.0", "Kubernetes 1.29", "WordPress 6.4", "Node.js 20"]),
            "port": random.choice([22, 80, 443, 5432, 6379, 8080, 8443]),
            "exploit_available": random.choice([True, False]),
            "discovered_at": discovered.isoformat(),
            "due_date": (discovered + timedelta(days={"critical": 7, "high": 30, "medium": 90, "low": 180}[severity])).isoformat(),
            "assignee": f"owner_{secrets.token_hex(3)}",
        }

    @keyword("Generate Patch Record")
    def generate_patch_record(self, vulnerability=None, status=None):
        """Generates a vulnerability remediation/patch record.

        Arguments:
        - ``vulnerability`` (default ``None``): Optional vulnerability value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``patch_id``, ``vulnerability_id``, ``cve_id``, ``asset``, ``patch_name``, ``vendor``, ``status``, ``scheduled_at``, ``applied_at``, ``requires_reboot``, ``change_ticket``.

        Example:
        | ${result}= | Generate Patch Record |
        """
        vulnerability = vulnerability or self.generate_vulnerability()
        return {
            "patch_id": f"ptc_{secrets.token_hex(5)}",
            "vulnerability_id": vulnerability.get("vulnerability_id"),
            "cve_id": vulnerability.get("cve_id"),
            "asset": vulnerability.get("affected_asset"),
            "patch_name": f"KB{random.randint(100000, 9999999)}",
            "vendor": random.choice(["Microsoft", "Red Hat", "Canonical", "Oracle", "Cisco", "Apache"]),
            "status": status or random.choice(self.PATCH_STATUSES),
            "scheduled_at": self._iso(self._now() + timedelta(days=random.randint(0, 14))),
            "applied_at": self._iso(self._now()) if random.random() < 0.4 else None,
            "requires_reboot": random.choice([True, False]),
            "change_ticket": f"CHG-{random.randint(100000, 999999)}",
        }

    @keyword("Generate Threat Indicator")
    def generate_threat_indicator(self, indicator_type=None):
        """Generates a threat-intelligence indicator (IOC).

        Arguments:
        - ``indicator_type`` (default ``None``): Optional indicator type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``indicator_id``, ``type``, ``value``, ``confidence``, ``severity``, ``source``, ``first_seen``, ``last_seen``, ``tags``, ``active``.

        Example:
        | ${result}= | Generate Threat Indicator |
        """
        kind = indicator_type or random.choice(["ip", "domain", "url", "sha256", "email"])
        if kind == "ip":
            value = f"{random.randint(1, 223)}.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(1, 254)}"
        elif kind == "domain":
            value = f"{secrets.token_hex(4)}.{random.choice(['bad.example', 'malware.test', 'phish.test'])}"
        elif kind == "url":
            value = f"https://{secrets.token_hex(4)}.bad.example/{random.choice(['login', 'invoice', 'update'])}"
        elif kind == "email":
            value = f"attacker{random.randint(1, 99)}@{secrets.token_hex(3)}.bad.example"
        else:
            value = secrets.token_hex(32)
        return {
            "indicator_id": f"ioc_{secrets.token_hex(5)}",
            "type": kind,
            "value": value,
            "confidence": random.choice([50, 65, 75, 85, 95]),
            "severity": random.choice(self.SEVERITIES),
            "source": random.choice(["Internal SOC", "Vendor Feed", "CERT", "ISAC", "OSINT"]),
            "first_seen": self._iso(self._now() - timedelta(days=random.randint(1, 90))),
            "last_seen": self._iso(self._now()),
            "tags": random.sample(["malware", "phishing", "c2", "bruteforce", "scanner", "botnet"], k=random.randint(1, 2)),
            "active": random.choice([True, True, False]),
        }

    @keyword("Generate SOAR Playbook Run")
    def generate_soar_playbook_run(self, incident=None, playbook_name=None):
        """Generates an automated security playbook execution record.

        Arguments:
        - ``incident`` (default ``None``): Optional incident value; the default or a generated value is used when omitted.
        - ``playbook_name`` (default ``None``): Optional playbook name override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``run_id``, ``playbook_name``, ``incident_id``, ``triggered_by``, ``status``, ``started_at``, ``duration_seconds``, ``steps_executed``, ``failed_step``.

        Example:
        | ${result}= | Generate SOAR Playbook Run |
        """
        incident = incident or self.generate_security_incident()
        steps = ["Enrich alert", "Block indicator", "Isolate endpoint", "Notify analyst", "Create ticket"]
        executed = random.sample(steps, k=random.randint(2, len(steps)))
        return {
            "run_id": f"run_{secrets.token_hex(5)}",
            "playbook_name": playbook_name or random.choice(["Phishing Triage", "Malware Containment", "Credential Compromise", "Vulnerability Escalation"]),
            "incident_id": incident.get("incident_id"),
            "triggered_by": random.choice(["SIEM Alert", "Analyst", "Schedule", "Webhook"]),
            "status": random.choice(["running", "completed", "completed", "completed", "failed"]),
            "started_at": self._iso(self._now() - timedelta(minutes=random.randint(1, 120))),
            "duration_seconds": random.randint(5, 900),
            "steps_executed": executed,
            "failed_step": random.choice(executed) if random.random() < 0.2 else None,
        }
