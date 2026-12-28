import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ComplianceDataGenerator:
    """
    Robot Framework library for privacy/compliance test data: consent records,
    data-subject requests, processing activities, breaches, retention policies
    and compliance controls.

    Examples:
    | ${consent}= | Generate Consent Record |
    | ${dsar}= | Generate Data Subject Request | request_type=Erasure |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    REGULATIONS = ["GDPR", "Saudi PDPL", "SOC2", "ISO27001", "HIPAA", "PCI-DSS"]
    CONSENT_PURPOSES = ["Marketing", "Analytics", "Essential", "Personalization", "Third-Party Sharing", "Location"]
    CONSENT_CHANNELS = ["web", "mobile", "paper", "api", "call_center"]
    REQUEST_TYPES = ["Access", "Erasure", "Rectification", "Portability", "Restriction", "Objection"]
    REQUEST_STATUSES = ["received", "identity_verification", "in_progress", "completed", "rejected"]
    LEGAL_BASIS = ["consent", "contract", "legal_obligation", "legitimate_interest", "vital_interest"]
    DATA_CATEGORIES = ["identity", "contact", "financial", "health", "location", "device", "biometric", "employment"]
    SUBJECT_TYPES = ["customer", "employee", "prospect", "supplier_contact", "patient", "citizen"]
    BREACH_SEVERITIES = ["low", "medium", "high", "critical"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Regulations")
    def get_regulations(self):
        """Returns supported compliance frameworks.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Regulations |
        """
        return list(self.REGULATIONS)

    @keyword("Get Data Subject Request Types")
    def get_data_subject_request_types(self):
        """Returns supported data subject request types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Data Subject Request Types |
        """
        return list(self.REQUEST_TYPES)

    @keyword("Get Consent Purposes")
    def get_consent_purposes(self):
        """Returns supported consent purposes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Consent Purposes |
        """
        return list(self.CONSENT_PURPOSES)

    @keyword("Generate Consent Record")
    def generate_consent_record(
        self,
        subject_id=None,
        purpose=None,
        status=None,
        channel=None,
    ):
        """Generates a consent/preference record with lifecycle timestamps.

        Arguments:
        - ``subject_id`` (default ``None``): Optional subject identifier; generated when omitted.
        - ``purpose`` (default ``None``): Optional purpose value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``channel`` (default ``None``): Optional channel value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consent_id``, ``subject_id``, ``purpose``, ``status``, ``channel``, ``granted_at``, ``withdrawn_at``, ``expires_at``, ``policy_version``, ``ip_address``, ``evidence``.

        Example:
        | ${result}= | Generate Consent Record |
        """
        purpose = purpose or random.choice(self.CONSENT_PURPOSES)
        if purpose not in self.CONSENT_PURPOSES:
            raise ValueError(f"Unsupported purpose '{purpose}'")
        status = status or random.choice(["granted", "granted", "granted", "withdrawn", "expired"])
        granted = self._now() - timedelta(days=random.randint(1, 365))
        withdrawn = (granted + timedelta(days=random.randint(1, 180))) if status == "withdrawn" else None
        return {
            "consent_id": f"cns_{secrets.token_hex(5)}",
            "subject_id": subject_id or f"sub_{secrets.token_hex(5)}",
            "purpose": purpose,
            "status": status,
            "channel": channel or random.choice(self.CONSENT_CHANNELS),
            "granted_at": self._iso(granted),
            "withdrawn_at": self._iso(withdrawn) if withdrawn else None,
            "expires_at": (date.today() + timedelta(days=random.randint(30, 730))).isoformat(),
            "policy_version": f"v{random.randint(1, 5)}.{random.randint(0, 9)}",
            "ip_address": f"10.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(1, 254)}",
            "evidence": random.choice(["checkbox", "signature", "double_opt_in", "api_call"]),
        }

    @keyword("Generate Data Subject Request")
    def generate_data_subject_request(
        self,
        subject_id=None,
        request_type=None,
        status=None,
    ):
        """Generates a DSAR/privacy request with 30-day due date.

        Arguments:
        - ``subject_id`` (default ``None``): Optional subject identifier; generated when omitted.
        - ``request_type`` (default ``None``): Optional request type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``request_id``, ``subject_id``, ``request_type``, ``status``, ``received_at``, ``due_at``, ``completed_at``, ``assigned_to``, ``notes``.

        Example:
        | ${result}= | Generate Data Subject Request |
        """
        request_type = request_type or random.choice(self.REQUEST_TYPES)
        if request_type not in self.REQUEST_TYPES:
            raise ValueError(f"Unsupported request_type '{request_type}'")
        status = status or random.choice(self.REQUEST_STATUSES)
        received = self._now() - timedelta(days=random.randint(0, 25))
        completed = (received + timedelta(days=random.randint(1, 20))) if status == "completed" else None
        return {
            "request_id": f"dsr_{secrets.token_hex(5)}",
            "subject_id": subject_id or f"sub_{secrets.token_hex(5)}",
            "request_type": request_type,
            "status": status,
            "received_at": self._iso(received),
            "due_at": self._iso(received + timedelta(days=30)),
            "completed_at": self._iso(completed) if completed else None,
            "assigned_to": f"dpo_{secrets.token_hex(3)}" if random.random() < 0.8 else None,
            "notes": random.choice(["", "Identity verified", "Awaiting legal review", "Data exported securely", "Records anonymized"]),
        }

    @keyword("Generate Processing Activity")
    def generate_processing_activity(self, name=None, legal_basis=None, cross_border=None):
        """Generates a record of processing activity (ROPA) entry.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``legal_basis`` (default ``None``): Optional legal basis value; the default or a generated value is used when omitted.
        - ``cross_border`` (default ``None``): Optional cross border value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``activity_id``, ``name``, ``purpose``, ``legal_basis``, ``data_categories``, ``data_subjects``, ``recipients``, ``retention_days``, ``cross_border_transfer``, ``safeguards``, ``reviewed_at``.

        Example:
        | ${result}= | Generate Processing Activity |
        """
        legal_basis = legal_basis or random.choice(self.LEGAL_BASIS)
        if legal_basis not in self.LEGAL_BASIS:
            raise ValueError(f"Unsupported legal_basis '{legal_basis}'")
        categories = random.sample(self.DATA_CATEGORIES, k=random.randint(1, 4))
        return {
            "activity_id": f"act_{secrets.token_hex(5)}",
            "name": name or random.choice(["Customer onboarding", "Payroll processing", "Marketing analytics", "Support ticketing", "Fraud monitoring", "Delivery tracking"]),
            "purpose": random.choice(["Contract performance", "Customer service", "Marketing", "Legal compliance", "Security"]),
            "legal_basis": legal_basis,
            "data_categories": categories,
            "data_subjects": random.sample(self.SUBJECT_TYPES, k=random.randint(1, 3)),
            "recipients": random.sample(["cloud_provider", "payment_processor", "analytics_vendor", "auditor", "regulator"], k=random.randint(1, 3)),
            "retention_days": random.choice([90, 180, 365, 730, 1825, 2555]),
            "cross_border_transfer": bool(cross_border) if cross_border is not None else (random.random() < 0.35),
            "safeguards": random.choice(["SCCs", "adequacy_decision", "binding_corporate_rules", "none"]),
            "reviewed_at": self._iso(self._now()),
        }

    @keyword("Generate Breach Incident")
    def generate_breach_incident(self, severity=None, status=None):
        """Generates a data breach incident with 72-hour notification deadline.

        Arguments:
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``incident_id``, ``title``, ``severity``, ``detected_at``, ``contained_at``, ``affected_records``, ``data_categories``, ``cause``, ``status``, ``notification_due_at``, ``regulator_notified``, ``dpo_name``.

        Example:
        | ${result}= | Generate Breach Incident |
        """
        severity = severity or random.choice(self.BREACH_SEVERITIES)
        if severity not in self.BREACH_SEVERITIES:
            raise ValueError(f"Unsupported severity '{severity}'")
        detected = self._now() - timedelta(hours=random.randint(1, 96))
        contained = detected + timedelta(hours=random.randint(1, 48)) if random.random() < 0.6 else None
        notified = random.random() < 0.5
        return {
            "incident_id": f"brc_{secrets.token_hex(5)}",
            "title": random.choice(["Email exposure", "Misconfigured storage bucket", "Lost laptop", "Unauthorized access", "Vendor breach"]),
            "severity": severity,
            "detected_at": self._iso(detected),
            "contained_at": self._iso(contained) if contained else None,
            "affected_records": random.randint(1, 500000),
            "data_categories": random.sample(self.DATA_CATEGORIES, k=random.randint(1, 3)),
            "cause": random.choice(["Human error", "System misconfiguration", "Insider", "External attacker", "Third-party failure"]),
            "status": status or random.choice(["open", "contained", "notified", "closed"]),
            "notification_due_at": self._iso(detected + timedelta(hours=72)),
            "regulator_notified": notified,
            "dpo_name": f"{random.choice(['Ahmed', 'Sara', 'Khalid'])} {random.choice(['Al-Harbi', 'Al-Qahtani'])}",
        }

    @keyword("Generate Retention Policy")
    def generate_retention_policy(self, data_category=None):
        """Generates a data-retention policy entry.

        Arguments:
        - ``data_category`` (default ``None``): Optional data category value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``policy_id``, ``data_category``, ``retention_days``, ``action_after_retention``, ``legal_basis``, ``owner``, ``review_due_date``, ``active``.

        Example:
        | ${result}= | Generate Retention Policy |
        """
        category = data_category or random.choice(self.DATA_CATEGORIES)
        return {
            "policy_id": f"retp_{secrets.token_hex(4)}",
            "data_category": category,
            "retention_days": random.choice([30, 90, 180, 365, 730, 1825, 2555]),
            "action_after_retention": random.choice(["delete", "anonymize", "archive"]),
            "legal_basis": random.choice(self.LEGAL_BASIS),
            "owner": random.choice(["legal", "security", "hr", "finance", "data_team"]),
            "review_due_date": (date.today() + timedelta(days=random.randint(30, 365))).isoformat(),
            "active": True,
        }

    @keyword("Generate Compliance Control")
    def generate_compliance_control(self, framework=None, status=None):
        """Generates a compliance control assessment for a framework.

        Arguments:
        - ``framework`` (default ``None``): Optional framework value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``control_id``, ``framework``, ``title``, ``status``, ``owner``, ``risk``, ``last_tested_at``, ``next_review_date``, ``evidence_count``.

        Example:
        | ${result}= | Generate Compliance Control |
        """
        framework = framework or random.choice(self.REGULATIONS)
        if framework not in self.REGULATIONS:
            raise ValueError(f"Unsupported framework '{framework}'")
        return {
            "control_id": f"ctl_{framework.lower().replace('-', '')}_{random.randint(100, 999)}",
            "framework": framework,
            "title": random.choice([
                "Access review", "Encryption at rest", "Incident response plan",
                "Vendor risk assessment", "Backup restoration test", "Log monitoring",
                "MFA enforcement", "Data retention enforcement",
            ]),
            "status": status or random.choice(["compliant", "compliant", "non_compliant", "in_progress", "not_applicable"]),
            "owner": random.choice(["security", "it", "compliance", "legal", "platform"]),
            "risk": random.choice(["low", "medium", "high"]),
            "last_tested_at": self._iso(self._now() - timedelta(days=random.randint(1, 180))),
            "next_review_date": (date.today() + timedelta(days=random.randint(30, 365))).isoformat(),
            "evidence_count": random.randint(0, 12),
        }
