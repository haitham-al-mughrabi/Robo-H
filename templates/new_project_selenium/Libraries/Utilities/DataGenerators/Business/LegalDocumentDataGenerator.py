import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class LegalDocumentDataGenerator:
    """
    Robot Framework library for legal/e-signature test data: contracts, clauses,
    signature requests, document versions and legal matters.

    Examples:
    | ${contract}= | Generate Contract | contract_type=NDA |
    | ${sign}= | Generate Signature Request |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CONTRACT_TYPES = ["NDA", "Service Agreement", "Employment Contract", "Lease", "Purchase Agreement", "Partnership Agreement", "License Agreement"]
    CLAUSE_TYPES = ["Confidentiality", "Term", "Termination", "Payment", "Liability", "Indemnity", "Governing Law", "Force Majeure", "IP Ownership"]
    SIGNER_ROLES = ["Signer", "Witness", "Approver"]
    SIGNATURE_STATUSES = ["pending", "sent", "viewed", "signed", "declined", "expired"]
    MATTER_STATUSES = ["open", "in_review", "negotiation", "executed", "closed"]
    PARTIES = ["Al Noor Trading LLC", "Gulf Tech Solutions", "Desert Logistics Co.", "Saudi Digital Services", "Riyadh Holdings", "Jeddah Partners"]
    PEOPLE = ["Ahmed Al-Harbi", "Sara Al-Qahtani", "Khalid Al-Otaibi", "Noura Al-Dosari", "Omar Al-Ghamdi"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Contract Types")
    def get_contract_types(self):
        """Returns supported contract types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Contract Types |
        """
        return list(self.CONTRACT_TYPES)

    @keyword("Get Clause Types")
    def get_clause_types(self):
        """Returns supported clause types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Clause Types |
        """
        return list(self.CLAUSE_TYPES)

    @keyword("Generate Clause")
    def generate_clause(self, clause_type=None, clause_number=None):
        """Generates a contract clause with placeholder legal text.

        Arguments:
        - ``clause_type`` (default ``None``): Optional clause type override; a realistic value is chosen when omitted.
        - ``clause_number`` (default ``None``): Optional clause number value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``clause_number``, ``type``, ``title``, ``text``, ``mandatory``, ``risk_level``.

        Example:
        | ${result}= | Generate Clause |
        """
        clause_type = clause_type or random.choice(self.CLAUSE_TYPES)
        number = clause_number or f"{random.randint(1, 15)}.{random.randint(1, 6)}"
        return {
            "clause_number": str(number),
            "type": clause_type,
            "title": f"{clause_type} Obligations",
            "text": f"The parties agree to comply with the {clause_type.lower()} obligations set out in this agreement.",
            "mandatory": random.choice([True, True, False]),
            "risk_level": random.choice(["low", "medium", "high"]),
        }

    @keyword("Generate Contract")
    def generate_contract(self, contract_type=None, parties=None, clauses=None, currency="SAR"):
        """Generates a contract with parties, clauses, value and lifecycle dates.

        Arguments:
        - ``contract_type`` (default ``None``): Optional contract type override; a realistic value is chosen when omitted.
        - ``parties`` (default ``None``): Optional parties value; the default or a generated value is used when omitted.
        - ``clauses`` (default ``None``): Optional clauses value; the default or a generated value is used when omitted.
        - ``currency`` (default ``'SAR'``): ISO currency code override (for example ``SAR``).

        Returns:
        Dictionary with keys: ``contract_id``, ``title``, ``contract_type``, ``status``, ``parties``, ``clauses``, ``contract_value``, ``currency``, ``start_date``, ``end_date``, ``renewal_type``, ``created_at``.

        Example:
        | ${result}= | Generate Contract |
        """
        contract_type = contract_type or random.choice(self.CONTRACT_TYPES)
        if contract_type not in self.CONTRACT_TYPES:
            raise ValueError(f"Unsupported contract_type '{contract_type}'")
        if parties is None:
            first, second = random.sample(self.PARTIES, 2)
            parties = [
                {"name": first, "role": "Party A", "representative": random.choice(self.PEOPLE)},
                {"name": second, "role": "Party B", "representative": random.choice(self.PEOPLE)},
            ]
        if clauses is None:
            chosen = random.sample(self.CLAUSE_TYPES, k=random.randint(3, 6))
            clauses = [self.generate_clause(clause_type=item, clause_number=index + 1) for index, item in enumerate(chosen)]
        start = date.today()
        end = start + timedelta(days=random.choice([180, 365, 730, 1095]))
        return {
            "contract_id": f"ctr_{secrets.token_hex(5)}",
            "title": f"{contract_type} - {parties[0]['name']} / {parties[1]['name']}",
            "contract_type": contract_type,
            "status": random.choice(["draft", "in_review", "signing", "active", "expired", "terminated"]),
            "parties": parties,
            "clauses": clauses,
            "contract_value": round(random.uniform(5000, 1000000), 2),
            "currency": currency,
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "renewal_type": random.choice(["manual", "auto_renew", "none"]),
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Signature Request")
    def generate_signature_request(self, contract=None, signer_count=None, status=None):
        """Generates an e-signature request with ordered signers.

        Arguments:
        - ``contract`` (default ``None``): Optional contract value; the default or a generated value is used when omitted.
        - ``signer_count`` (default ``None``): Optional number of signer items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``signature_request_id``, ``contract_id``, ``document_name``, ``status``, ``signers``, ``created_at``, ``expires_at``, ``reminder_enabled``.

        Example:
        | ${result}= | Generate Signature Request |
        """
        contract = contract or self.generate_contract()
        if signer_count is not None:
            count = max(1, int(signer_count))
        else:
            count = random.randint(1, 3)
        signers = []
        for index in range(count):
            signers.append(
                {
                    "signer_id": f"sgn_{secrets.token_hex(4)}",
                    "name": random.choice(self.PEOPLE),
                    "email": f"signer{index + 1}@{random.choice(['example.com', 'mail.test'])}",
                    "role": "Signer" if index == 0 else random.choice(self.SIGNER_ROLES),
                    "order": index + 1,
                    "status": random.choice(self.SIGNATURE_STATUSES),
                    "signed_at": self._iso(self._now()) if random.random() < 0.4 else None,
                }
            )
        return {
            "signature_request_id": f"sig_{secrets.token_hex(5)}",
            "contract_id": contract.get("contract_id"),
            "document_name": f"{contract.get('contract_type', 'Contract')}.pdf",
            "status": status or random.choice(["sent", "pending", "completed", "declined", "expired"]),
            "signers": signers,
            "created_at": self._iso(self._now()),
            "expires_at": (date.today() + timedelta(days=random.randint(3, 14))).isoformat(),
            "reminder_enabled": random.choice([True, False]),
        }

    @keyword("Generate Document Version")
    def generate_document_version(self, contract_id=None, version_number=None):
        """Generates a document version history entry.

        Arguments:
        - ``contract_id`` (default ``None``): Optional contract identifier; generated when omitted.
        - ``version_number`` (default ``None``): Optional version number value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``version_id``, ``contract_id``, ``version_number``, ``created_by``, ``created_at``, ``change_summary``, ``file_hash``, ``file_size_bytes``, ``is_current``.

        Example:
        | ${result}= | Generate Document Version |
        """
        return {
            "version_id": f"ver_{secrets.token_hex(5)}",
            "contract_id": contract_id or f"ctr_{secrets.token_hex(5)}",
            "version_number": int(version_number) if version_number is not None else random.randint(1, 12),
            "created_by": random.choice(self.PEOPLE),
            "created_at": self._iso(self._now()),
            "change_summary": random.choice(["Initial draft", "Updated payment terms", "Added confidentiality clause", "Revised termination terms", "Final review changes"]),
            "file_hash": secrets.token_hex(16),
            "file_size_bytes": random.randint(20000, 2500000),
            "is_current": random.choice([True, False]),
        }

    @keyword("Generate Legal Matter")
    def generate_legal_matter(self, matter_type=None, status=None):
        """Generates a legal matter/case tracker record.

        Arguments:
        - ``matter_type`` (default ``None``): Optional matter type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``matter_id``, ``matter_type``, ``title``, ``status``, ``priority``, ``owner``, ``client``, ``opened_date``, ``due_date``, ``billable_hours``.

        Example:
        | ${result}= | Generate Legal Matter |
        """
        return {
            "matter_id": f"mat_{secrets.token_hex(5)}",
            "matter_type": matter_type or random.choice(["Contract Review", "Dispute", "Compliance", "Intellectual Property", "Employment", "Corporate"]),
            "title": random.choice(["Vendor agreement review", "Trademark filing", "Data privacy assessment", "Dispute resolution", "Policy update"]),
            "status": status or random.choice(self.MATTER_STATUSES),
            "priority": random.choice(["low", "medium", "high", "urgent"]),
            "owner": random.choice(self.PEOPLE),
            "client": random.choice(self.PARTIES),
            "opened_date": (date.today() - timedelta(days=random.randint(1, 120))).isoformat(),
            "due_date": (date.today() + timedelta(days=random.randint(1, 60))).isoformat(),
            "billable_hours": round(random.uniform(0.5, 80), 1),
        }
