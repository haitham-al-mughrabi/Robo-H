import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class RetailBankingDataGenerator:
    """
    Robot Framework library for retail-banking test data: branches, customers,
    accounts, transactions, direct debits and cheques.

    Examples:
    | ${account}= | Generate Bank Account |
    | ${tx}= | Generate Bank Transaction | account=${account} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    BANKS = ["Al Rajhi Bank", "Saudi National Bank", "Riyad Bank", "SABB", "Alinma Bank", "Bank Albilad", "Emirates NBD"]
    ACCOUNT_TYPES = ["Current", "Savings", "Salary", "Student", "Business", "Investment"]
    ACCOUNT_STATUSES = ["active", "active", "active", "dormant", "frozen", "closed"]
    CUSTOMER_TYPES = ["Individual", "Individual", "Business", "VIP"]
    TRANSACTION_TYPES = ["Deposit", "Withdrawal", "Transfer Out", "Transfer In", "POS Purchase", "Online Purchase", "Bill Payment", "Salary Credit", "ATM Withdrawal", "Fee"]
    TRANSACTION_CHANNELS = ["branch", "atm", "mobile_app", "online_banking", "pos", "transfer", "standing_order"]
    TRANSACTION_STATUSES = ["completed", "completed", "completed", "completed", "pending", "failed", "reversed"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina"]
    MERCHANTS = ["Panda", "Danube", "Jarir Bookstore", "STC", "Saudi Electricity", "Aramco", "Amazon.sa", "Careem"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Banks")
    def get_banks(self):
        """Returns sample bank names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Banks |
        """
        return list(self.BANKS)

    @keyword("Get Account Types")
    def get_retail_account_types(self):
        """Returns supported retail account types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Account Types |
        """
        return list(self.ACCOUNT_TYPES)

    @keyword("Generate Bank Branch")
    def generate_bank_branch(self, bank=None, city=None):
        """Generates a bank branch record.

        Arguments:
        - ``bank`` (default ``None``): Optional bank value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.

        Returns:
        Dictionary with keys: ``branch_id``, ``branch_code``, ``bank``, ``name``, ``city``, ``address``, ``phone``, ``opening_hours``, ``services``, ``status``.

        Example:
        | ${result}= | Generate Bank Branch |
        """
        bank = bank or random.choice(self.BANKS)
        city = city or random.choice(self.CITIES)
        return {
            "branch_id": f"br_{secrets.token_hex(4)}",
            "branch_code": f"{random.randint(100, 999)}",
            "bank": bank,
            "name": f"{bank} {city} {random.choice(['Main', 'Olaya', 'Corniche', 'Central', 'North'])} Branch",
            "city": city,
            "address": f"{random.choice(['King Fahd Rd', 'Al Olaya St', 'Tahlia St'])} {random.randint(1, 999)}",
            "phone": f"+966{random.randint(11, 59)}{random.randint(1000000, 9999999)}",
            "opening_hours": random.choice(["08:30-16:30", "09:00-17:00", "09:00-21:00"]),
            "services": random.sample(["Accounts", "Loans", "Cards", "Business Banking", "Safe Deposit", "Remittance", "ATM"], k=random.randint(3, 5)),
            "status": random.choice(["open", "open", "open", "renovation", "closed"]),
        }

    @keyword("Generate Bank Customer")
    def generate_bank_customer(self, name=None, customer_type=None, branch=None):
        """Generates a retail bank customer/KYC profile.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``branch`` (default ``None``): Optional branch value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_number``, ``name``, ``customer_type``, ``national_id``, ``email``, ``mobile``, ``branch_id``, ``kyc_status``, ``risk_rating``, ``occupation``, ``monthly_income``, ``currency``, ``created_at``.

        Example:
        | ${result}= | Generate Bank Customer |
        """
        branch = branch or self.generate_bank_branch()
        customer_type = customer_type or random.choice(self.CUSTOMER_TYPES)
        return {
            "customer_id": f"cus_{secrets.token_hex(5)}",
            "customer_number": f"CIF{random.randint(10000000, 99999999)}",
            "name": name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi', 'Al-Dosari'])}",
            "customer_type": customer_type,
            "national_id": f"1{''.join(random.choices('0123456789', k=9))}",
            "email": f"customer_{secrets.token_hex(3)}@example.com",
            "mobile": f"+9665{''.join(random.choices('0123456789', k=8))}",
            "branch_id": branch.get("branch_id"),
            "kyc_status": random.choice(["verified", "verified", "verified", "pending", "expired", "rejected"]),
            "risk_rating": random.choice(["low", "low", "medium", "high"]),
            "occupation": random.choice(["Employee", "Self-Employed", "Government", "Student", "Retired", "Business Owner"]),
            "monthly_income": round(random.uniform(3000, 60000), 2),
            "currency": "SAR",
            "created_at": (date.today() - timedelta(days=random.randint(30, 3000))).isoformat(),
        }

    @keyword("Generate Bank Account")
    def generate_bank_account(self, customer=None, account_type=None, status=None, balance=None):
        """Generates a bank account with IBAN and balance.

        Arguments:
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``account_type`` (default ``None``): Optional account type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``balance`` (default ``None``): Optional balance override; calculated when omitted.

        Returns:
        Dictionary with keys: ``account_id``, ``account_number``, ``iban``, ``customer_id``, ``account_type``, ``status``, ``balance``, ``available_balance``, ``currency``, ``branch_id``, ``opened_date``, ``monthly_fee``, ``is_primary``.

        Example:
        | ${result}= | Generate Bank Account |
        """
        customer = customer or self.generate_bank_customer()
        account_type = account_type or random.choice(self.ACCOUNT_TYPES)
        if account_type not in self.ACCOUNT_TYPES:
            raise ValueError(f"Unsupported account_type '{account_type}'")
        iban = "SA" + str(random.randint(10, 99)) + "".join(random.choices("0123456789", k=20))
        return {
            "account_id": f"acc_{secrets.token_hex(5)}",
            "account_number": f"{random.randint(1000000000, 9999999999)}",
            "iban": iban,
            "customer_id": customer.get("customer_id"),
            "account_type": account_type,
            "status": status or random.choice(self.ACCOUNT_STATUSES),
            "balance": round(float(balance), 2) if balance is not None else round(random.uniform(0, 250000), 2),
            "available_balance": round(max(0.0, (float(balance) if balance is not None else random.uniform(0, 250000)) * random.uniform(0.85, 1.0)), 2),
            "currency": "SAR",
            "branch_id": customer.get("branch_id", f"br_{secrets.token_hex(3)}"),
            "opened_date": (date.today() - timedelta(days=random.randint(30, 2500))).isoformat(),
            "monthly_fee": random.choice([0.0, 0.0, 15.0, 25.0, 50.0]),
            "is_primary": random.choice([True, True, False]),
        }

    @keyword("Generate Bank Transaction")
    def generate_bank_transaction(self, account=None, transaction_type=None, amount=None, status=None):
        """Generates a bank account transaction with direction and fee.

        Arguments:
        - ``account`` (default ``None``): Optional account value; the default or a generated value is used when omitted.
        - ``transaction_type`` (default ``None``): Optional transaction type override; a realistic value is chosen when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``transaction_id``, ``reference``, ``account_id``, ``account_number_masked``, ``type``, ``direction``, ``amount``, ``fee``, ``total``, ``currency``, ``status``, ``channel``, ``counterparty``, ``description``, ``occurred_at``, ``balance_after``.

        Example:
        | ${result}= | Generate Bank Transaction |
        """
        account = account or self.generate_bank_account()
        transaction_type = transaction_type or random.choice(self.TRANSACTION_TYPES)
        if transaction_type not in self.TRANSACTION_TYPES:
            raise ValueError(f"Unsupported transaction_type '{transaction_type}'")
        amount = round(float(amount), 2) if amount is not None else round(random.uniform(5, 25000), 2)
        debit_types = {"Withdrawal", "Transfer Out", "POS Purchase", "Online Purchase", "Bill Payment", "ATM Withdrawal", "Fee"}
        direction = "debit" if transaction_type in debit_types else "credit"
        fee = round(random.choice([0, 0, 0, 1, 2, 5]), 2) if transaction_type in ("Transfer Out", "ATM Withdrawal", "Bill Payment") else 0.0
        occurred = self._now() - timedelta(hours=random.randint(1, 720))
        return {
            "transaction_id": f"txn_{secrets.token_hex(6)}",
            "reference": f"TRX-{random.randint(100000000, 999999999)}",
            "account_id": account.get("account_id"),
            "account_number_masked": f"****{random.randint(1000, 9999)}",
            "type": transaction_type,
            "direction": direction,
            "amount": amount,
            "fee": fee,
            "total": round(amount + fee, 2),
            "currency": account.get("currency", "SAR"),
            "status": status or random.choice(self.TRANSACTION_STATUSES),
            "channel": random.choice(self.TRANSACTION_CHANNELS),
            "counterparty": random.choice(self.MERCHANTS) if transaction_type in ("POS Purchase", "Online Purchase", "Bill Payment", "Transfer Out") else None,
            "description": random.choice(["Payment", "Salary", "Bill payment", "Card purchase", "Transfer", "ATM cash"]),
            "occurred_at": self._iso(occurred),
            "balance_after": round(float(account.get("balance", 10000.0)) - (amount if direction == "debit" else -amount), 2),
        }

    @keyword("Generate Direct Debit Mandate")
    def generate_direct_debit_mandate(self, customer=None, account=None, status=None):
        """Generates a direct-debit/scheduled payment mandate.

        Arguments:
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``account`` (default ``None``): Optional account value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``mandate_id``, ``reference``, ``customer_id``, ``account_id``, ``creditor``, ``amount_limit``, ``frequency``, ``status``, ``created_at``, ``next_collection_date``, ``currency``.

        Example:
        | ${result}= | Generate Direct Debit Mandate |
        """
        customer = customer or self.generate_bank_customer()
        account = account or self.generate_bank_account(customer=customer)
        return {
            "mandate_id": f"mnd_{secrets.token_hex(5)}",
            "reference": f"DD-{secrets.token_hex(4).upper()}",
            "customer_id": customer.get("customer_id"),
            "account_id": account.get("account_id"),
            "creditor": random.choice(["Saudi Electricity", "STC", "Mobily", "Ministry of Housing", "Insurance Co.", "Riyadh Water"]),
            "amount_limit": round(random.uniform(100, 15000), 2),
            "frequency": random.choice(["monthly", "quarterly", "annual", "on_demand"]),
            "status": status or random.choice(["active", "active", "active", "pending", "cancelled", "expired"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 500))),
            "next_collection_date": (date.today() + timedelta(days=random.randint(1, 30))).isoformat(),
            "currency": account.get("currency", "SAR"),
        }

    @keyword("Generate Cheque")
    def generate_cheque(self, account=None, amount=None, status=None):
        """Generates a cheque deposit/issue record.

        Arguments:
        - ``account`` (default ``None``): Optional account value; the default or a generated value is used when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``cheque_id``, ``cheque_number``, ``account_id``, ``bank``, ``payee``, ``amount``, ``currency``, ``issue_date``, ``due_date``, ``status``, ``clearing_bank``, ``cleared_at``.

        Example:
        | ${result}= | Generate Cheque |
        """
        account = account or self.generate_bank_account()
        issued = date.today() - timedelta(days=random.randint(0, 60))
        return {
            "cheque_id": f"chq_{secrets.token_hex(5)}",
            "cheque_number": f"{random.randint(100000, 999999)}",
            "account_id": account.get("account_id"),
            "bank": random.choice(self.BANKS),
            "payee": random.choice(["Al Noor Trading Co.", "Saudi Retail Group", "Ahmed Al-Harbi", "Gulf Services", "Cash"]),
            "amount": round(float(amount), 2) if amount is not None else round(random.uniform(100, 100000), 2),
            "currency": account.get("currency", "SAR"),
            "issue_date": issued.isoformat(),
            "due_date": issued.isoformat(),
            "status": status or random.choice(["issued", "deposited", "cleared", "cleared", "bounced", "cancelled", "stale"]),
            "clearing_bank": random.choice(self.BANKS),
            "cleared_at": (issued + timedelta(days=random.randint(1, 5))).isoformat() if random.random() < 0.6 else None,
        }
