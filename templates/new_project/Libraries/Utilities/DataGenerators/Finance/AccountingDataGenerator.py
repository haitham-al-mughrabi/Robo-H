import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class AccountingDataGenerator:
    """
    Robot Framework library for accounting/finance test data: chart of accounts,
    journal entries, invoices, bank reconciliations, fixed assets, budgets,
    expense claims and trial balances.

    Examples:
    | ${account}= | Generate Chart Of Accounts Entry | account_type="Asset" |
    | ${journal}= | Generate Journal Entry | lines_count=2 |
    | ${invoice}= | Generate Accounting Invoice | items_count=3 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    ACCOUNT_TYPES = ["Asset", "Liability", "Equity", "Revenue", "Expense"]
    ACCOUNT_SUBTYPES = {
        "Asset": ["Current Asset", "Fixed Asset", "Cash & Bank", "Accounts Receivable", "Inventory", "Prepaid Expense"],
        "Liability": ["Current Liability", "Long-Term Liability", "Accounts Payable", "Tax Payable", "Loans", "Accruals"],
        "Equity": ["Share Capital", "Retained Earnings", "Owner's Equity", "Reserves"],
        "Revenue": ["Operating Revenue", "Service Revenue", "Sales Revenue", "Other Income"],
        "Expense": ["Operating Expense", "Cost of Goods Sold", "Payroll Expense", "Rent", "Utilities", "Marketing", "Depreciation"],
    }
    ACCOUNTS = [
        ("1000", "Cash", "Asset"), ("1010", "Bank - Main Account", "Asset"), ("1100", "Accounts Receivable", "Asset"),
        ("1200", "Inventory", "Asset"), ("1500", "Furniture & Equipment", "Asset"), ("1600", "Accumulated Depreciation", "Asset"),
        ("2000", "Accounts Payable", "Liability"), ("2100", "VAT Payable", "Liability"), ("2200", "Accrued Expenses", "Liability"),
        ("2300", "Bank Loan", "Liability"), ("3000", "Share Capital", "Equity"), ("3100", "Retained Earnings", "Equity"),
        ("4000", "Sales Revenue", "Revenue"), ("4100", "Service Revenue", "Revenue"), ("4200", "Other Income", "Revenue"),
        ("5000", "Cost of Goods Sold", "Expense"), ("5100", "Salaries & Wages", "Expense"), ("5200", "Rent Expense", "Expense"),
        ("5300", "Utilities Expense", "Expense"), ("5400", "Marketing Expense", "Expense"), ("5500", "Office Supplies", "Expense"),
        ("5600", "Depreciation Expense", "Expense"), ("5700", "Bank Charges", "Expense"),
    ]
    ASSET_CATEGORIES = ["Computers & IT", "Office Furniture", "Vehicles", "Machinery", "Buildings", "Leasehold Improvements", "Kitchen Equipment", "Tools"]
    EXPENSE_CATEGORIES = ["Travel", "Meals & Entertainment", "Office Supplies", "Client Gifts", "Training", "Fuel", "Parking", "Communication", "Software", "Courier"]
    DEPRECIATION_METHODS = ["Straight Line", "Declining Balance", "Units of Production", "Sum of Years Digits"]
    PAYMENT_TERMS = ["Net 15", "Net 30", "Net 45", "Due on receipt", "50% deposit"]
    CUSTOMERS = ["Al Noor Group", "Saudi Tech Co.", "Riyadh Holdings", "Gulf Logistics", "Desert Retail", "Public Authority", "Modern Contracting", "Green Energy Co."]
    VENDORS = ["Saudi Office Supplies", "Gulf Trading Co.", "Cloud Hosting Inc.", "City Properties", "Telecom Services", "Marketing Agency", "IT Solutions"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(AccountingDataGenerator.FIRST_NAMES)} {random.choice(AccountingDataGenerator.LAST_NAMES)}"

    @keyword("Get Accounting Account Types")
    def get_accounting_account_types(self):
        """Returns supported accounting account types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Accounting Account Types |
        """
        return list(self.ACCOUNT_TYPES)

    @keyword("Generate Chart Of Accounts Entry")
    def generate_chart_of_accounts_entry(self, account_type=None, subtype=None, account_name=None, code=None):
        """Generates a chart-of-accounts entry with code, type, normal balance and tax flags.

        Arguments:
        - ``account_type`` (default ``None``): Optional account type override; a realistic value is chosen when omitted.
        - ``subtype`` (default ``None``): Optional subtype value; the default or a generated value is used when omitted.
        - ``account_name`` (default ``None``): Optional account name override; a realistic value is chosen when omitted.
        - ``code`` (default ``None``): Optional code value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``account_id``, ``account_code``, ``account_name``, ``account_type``, ``account_subtype``, ``normal_balance``, ``parent_account``, ``currency``, ``is_bank_account``, ``is_control_account``, ``tax_relevant``, ``reconciliation_required``, ``budget_tracked``, ``opening_balance``, ``opening_balance_date``, ``description``, ``active``, ``created_at``.

        Example:
        | ${result}= | Generate Chart Of Accounts Entry |
        """
        account_type = account_type or random.choice(self.ACCOUNT_TYPES)
        if account_type not in self.ACCOUNT_TYPES:
            raise ValueError(f"Unsupported account_type '{account_type}'")
        subtype = subtype or random.choice(self.ACCOUNT_SUBTYPES[account_type])
        if account_name:
            entry_name = account_name
            entry_code = code or f"{random.randint(1000, 9999)}"
        else:
            pool = [a for a in self.ACCOUNTS if a[2] == account_type] or self.ACCOUNTS
            entry_code, entry_name, account_type = random.choice(pool) if not code else (code, random.choice(pool)[1], account_type)
        normal_balance = "Debit" if account_type in ("Asset", "Expense") else "Credit"
        return {
            "account_id": f"acc_{secrets.token_hex(4)}",
            "account_code": str(entry_code),
            "account_name": entry_name,
            "account_type": account_type,
            "account_subtype": subtype,
            "normal_balance": normal_balance,
            "parent_account": random.choice(["None", "Assets", "Liabilities", "Equity", "Revenue", "Expenses"]) if entry_code.endswith("00") else None,
            "currency": random.choice(["SAR", "SAR", "SAR", "USD", "EUR"]),
            "is_bank_account": "Bank" in entry_name or "Cash" in entry_name,
            "is_control_account": random.choice([False, False, True]),
            "tax_relevant": account_type in ("Asset", "Liability", "Revenue", "Expense") and random.choice([True, False]),
            "reconciliation_required": "Bank" in entry_name or "Receivable" in entry_name or "Payable" in entry_name,
            "budget_tracked": account_type in ("Revenue", "Expense") and random.choice([True, True, False]),
            "opening_balance": round(random.uniform(0, 500000), 2),
            "opening_balance_date": date.today().replace(month=1, day=1).isoformat(),
            "description": f"{entry_name} - {subtype}",
            "active": random.choice([True, True, True, False]),
            "created_at": (date.today() - timedelta(days=random.randint(30, 2500))).isoformat(),
        }

    @keyword("Generate Journal Entry")
    def generate_journal_entry(self, entry_date=None, description=None, lines_count=None, amount=None, status=None):
        """Generates a balanced journal entry with debit/credit lines and posting metadata.

        Arguments:
        - ``entry_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``description`` (default ``None``): Optional description text override.
        - ``lines_count`` (default ``None``): Optional number of lines items; randomized when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``journal_id``, ``entry_number``, ``entry_date``, ``posting_period``, ``description``, ``reference``, ``lines``, ``lines_count``, ``total_debit``, ``total_credit``, ``balanced``, ``currency``, ``posted``, ``posted_at``, ``prepared_by``, ``approved_by``, ``recurring``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Journal Entry |
        """
        day = date.fromisoformat(str(entry_date)[:10]) if entry_date else date.today() - timedelta(days=random.randint(0, 60))
        count = int(lines_count) if lines_count is not None else random.choice([2, 2, 2, 3, 4])
        base_amount = round(float(amount), 2) if amount is not None else round(random.uniform(50, 50000), 2)
        accounts = random.sample(self.ACCOUNTS, k=max(2, count))
        lines = []
        remaining = base_amount
        for index in range(count - 1):
            acct = accounts[index]
            debit = round(remaining / (count - index) * random.uniform(0.5, 1.0), 2) if index == 0 else round(random.uniform(1, max(2, remaining / 2)), 2)
            debit = min(debit, remaining)
            remaining = round(remaining - debit, 2)
            if random.random() < 0.5:
                lines.append({"line": index + 1, "account_code": acct[0], "account_name": acct[1], "description": random.choice(["Payment received", "Invoice issue", "Expense incurred", "Adjustment"]), "debit": debit, "credit": 0.0, "cost_center": f"CC-{random.randint(100, 999)}"})
            else:
                lines.append({"line": index + 1, "account_code": acct[0], "account_name": acct[1], "description": random.choice(["Cash movement", "Revenue recognized", "Liability recorded", "Accrual"]), "debit": 0.0, "credit": debit, "cost_center": f"CC-{random.randint(100, 999)}"})
        last = accounts[-1]
        if random.random() < 0.5:
            lines.append({"line": count, "account_code": last[0], "account_name": last[1], "description": "Balancing line", "debit": round(remaining, 2), "credit": 0.0, "cost_center": f"CC-{random.randint(100, 999)}"})
        else:
            lines.append({"line": count, "account_code": last[0], "account_name": last[1], "description": "Balancing line", "debit": 0.0, "credit": round(remaining, 2), "cost_center": f"CC-{random.randint(100, 999)}"})
        total_debit = round(sum(l["debit"] for l in lines), 2)
        total_credit = round(sum(l["credit"] for l in lines), 2)
        if total_debit != total_credit:
            diff = round(total_debit - total_credit, 2)
            if diff > 0:
                lines[-1]["credit"] = round(lines[-1]["credit"] + diff, 2)
            else:
                lines[-1]["debit"] = round(lines[-1]["debit"] + abs(diff), 2)
        total_debit = round(sum(l["debit"] for l in lines), 2)
        total_credit = round(sum(l["credit"] for l in lines), 2)
        posted = random.choice([True, True, True, False])
        return {
            "journal_id": f"jv_{secrets.token_hex(4)}",
            "entry_number": f"JE-{day.year}-{random.randint(10000, 99999)}",
            "entry_date": day.isoformat(),
            "posting_period": f"{day.year}-{day.month:02d}",
            "description": description or random.choice(["Customer invoice", "Supplier bill", "Payroll accrual", "Bank fees", "Depreciation", "VAT settlement", "Rent payment", "Cash receipt"]),
            "reference": random.choice([f"INV-{random.randint(1000, 9999)}", f"BILL-{random.randint(1000, 9999)}", f"PAY-{random.randint(1000, 9999)}", f"ADJ-{random.randint(1000, 9999)}"]),
            "lines": lines,
            "lines_count": len(lines),
            "total_debit": total_debit,
            "total_credit": total_credit,
            "balanced": total_debit == total_credit,
            "currency": random.choice(["SAR", "SAR", "SAR", "USD", "EUR"]),
            "posted": posted,
            "posted_at": self._iso(self._now() - timedelta(days=random.randint(0, 30))) if posted else None,
            "prepared_by": self._person(),
            "approved_by": self._person() if posted else None,
            "recurring": random.choice([False, False, False, True]),
            "status": status or ("posted" if posted else random.choice(["draft", "pending_approval", "void"])),
            "notes": random.choice(["", "Accrual for month-end", "Reversal next period", "Supporting document attached"]),
        }

    @keyword("Generate Accounting Invoice")
    def generate_accounting_invoice(self, customer_name=None, items_count=None, issue_days_ago=None, due_days=None, status=None):
        """Generates a sales invoice with line items, discount, VAT, payments and aging.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``issue_days_ago`` (default ``None``): Optional day offset/value for issue days ago; derived from today when omitted.
        - ``due_days`` (default ``None``): Optional day offset/value for due days; derived from today when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``customer_name``, ``customer_vat``, ``issue_date``, ``due_date``, ``payment_terms``, ``items``, ``items_count``, ``subtotal``, ``discount``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_status``, ``days_overdue``, ``aging_bucket``, ``payment_method``, ``last_payment_date``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Accounting Invoice |
        """
        customer_name = customer_name or random.choice(self.CUSTOMERS)
        count = int(items_count) if items_count is not None else random.randint(1, 5)
        issued = date.today() - timedelta(days=int(issue_days_ago) if issue_days_ago is not None else random.randint(0, 45))
        terms_days = int(due_days) if due_days is not None else random.choice([0, 15, 30, 45])
        due = issued + timedelta(days=terms_days)
        items = []
        subtotal = 0.0
        for _ in range(count):
            desc, unit_price = random.choice([("Consulting services", random.uniform(500, 8000)), ("Software subscription", random.uniform(200, 3000)), ("Equipment supply", random.uniform(300, 12000)), ("Maintenance visit", random.uniform(250, 2500)), ("Training workshop", random.uniform(800, 6000)), ("Licensing fee", random.uniform(1000, 15000))])
            qty = random.randint(1, 5)
            price = round(unit_price, 2)
            line = round(qty * price, 2)
            subtotal += line
            items.append({"description": desc, "quantity": qty, "unit_price": price, "line_total": line, "tax_rate": 0.15})
        subtotal = round(subtotal, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = random.choice([0.0, 0.0, round(total * random.uniform(0.2, 0.7), 2), total, total])
        paid = round(min(total, paid), 2)
        balance = round(total - paid, 2)
        overdue = due < date.today() and balance > 0
        return {
            "invoice_id": f"ainv_{secrets.token_hex(5)}",
            "invoice_number": f"INV-{issued.year}-{random.randint(100000, 999999)}",
            "customer_name": customer_name,
            "customer_vat": f"3{''.join(random.choices('0123456789', k=12))}03",
            "issue_date": issued.isoformat(),
            "due_date": due.isoformat(),
            "payment_terms": f"Net {terms_days}" if terms_days else "Due on receipt",
            "items": items,
            "items_count": len(items),
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": balance,
            "currency": "SAR",
            "payment_status": "paid" if balance <= 0 else ("partial" if paid > 0 else "unpaid"),
            "days_overdue": max(0, (date.today() - due).days) if overdue else 0,
            "aging_bucket": "Current" if not overdue else ("1-30 days" if (date.today() - due).days <= 30 else ("31-60 days" if (date.today() - due).days <= 60 else "60+ days")),
            "payment_method": random.choice(["Bank Transfer", "Mada", "Cheque", "Credit Card", "Cash"]) if paid > 0 else None,
            "last_payment_date": (date.today() - timedelta(days=random.randint(0, 15))).isoformat() if paid > 0 else None,
            "status": status or ("paid" if balance <= 0 else ("overdue" if overdue else random.choice(["issued", "sent", "partial", "draft"]))),
            "notes": random.choice(["", "Please quote invoice number in payment", "Late payment fee applies", "Thank you for your business"]),
            "created_at": self._iso(self._now() - timedelta(days=(date.today() - issued).days)),
        }

    @keyword("Generate Bank Reconciliation")
    def generate_bank_reconciliation(self, bank_account="1010 - Bank - Main Account", statement_date=None, status=None):
        """Generates a bank reconciliation with balances, timing differences and status.

        Arguments:
        - ``bank_account`` (default ``'1010 - Bank - Main Account'``): Optional bank account value; the default or a generated value is used when omitted.
        - ``statement_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``reconciliation_id``, ``reconciliation_number``, ``bank_account``, ``bank_name``, ``statement_date``, ``statement_number``, ``opening_balance``, ``statement_closing_balance``, ``book_balance``, ``deposits_in_transit``, ``outstanding_cheques``, ``bank_charges``, ``interest_earned``, ``adjusted_book_balance``, ``adjusted_bank_balance``, ``difference``, ``unmatched_transactions``, ``matched_transactions``, ``is_balanced``, ``currency``, ``prepared_by``, ``reviewed_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bank Reconciliation |
        """
        statement_day = date.fromisoformat(str(statement_date)[:10]) if statement_date else date.today() - timedelta(days=random.randint(0, 10))
        book_balance = round(random.uniform(50000, 2000000), 2)
        deposits_transit = round(random.uniform(0, 80000), 2)
        outstanding_cheques = round(random.uniform(0, 70000), 2)
        bank_charges = round(random.uniform(0, 500), 2)
        interest = round(random.uniform(0, 250), 2)
        statement_balance = round(book_balance + deposits_transit - outstanding_cheques - bank_charges + interest, 2)
        adjusted_book = round(book_balance - bank_charges + interest, 2)
        adjusted_bank = round(statement_balance + deposits_transit - outstanding_cheques, 2)
        difference = round(adjusted_book - adjusted_bank, 2)
        matched = int(difference == 0 and random.random() < 0.8)
        return {
            "reconciliation_id": f"brec_{secrets.token_hex(4)}",
            "reconciliation_number": f"BR-{statement_day.year}-{random.randint(1000, 9999)}",
            "bank_account": bank_account,
            "bank_name": random.choice(["Al Rajhi Bank", "Saudi National Bank", "Riyad Bank", "Alinma Bank", "Bank Albilad"]),
            "statement_date": statement_day.isoformat(),
            "statement_number": f"ST-{random.randint(100000, 999999)}",
            "opening_balance": round(book_balance - random.uniform(0, 20000), 2),
            "statement_closing_balance": statement_balance,
            "book_balance": book_balance,
            "deposits_in_transit": deposits_transit,
            "outstanding_cheques": outstanding_cheques,
            "bank_charges": bank_charges,
            "interest_earned": interest,
            "adjusted_book_balance": adjusted_book,
            "adjusted_bank_balance": adjusted_bank,
            "difference": difference,
            "unmatched_transactions": random.randint(0, 5) if difference == 0 else random.randint(1, 12),
            "matched_transactions": random.randint(20, 400),
            "is_balanced": difference == 0,
            "currency": "SAR",
            "prepared_by": self._person(),
            "reviewed_by": self._person(),
            "status": status or ("approved" if matched and difference == 0 else random.choice(["in_progress", "prepared", "review", "discrepancy"])),
            "notes": random.choice(["", "Outstanding cheque #1042 cleared next month", "Bank fee posted", "Deposit in transit confirmed", "Variance under investigation"]),
        }

    @keyword("Generate Fixed Asset")
    def generate_fixed_asset(self, asset_name=None, category=None, cost=None, useful_life_years=None, status=None):
        """Generates a fixed asset with cost, depreciation schedule and net book value.

        Arguments:
        - ``asset_name`` (default ``None``): Optional asset name override; a realistic value is chosen when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``cost`` (default ``None``): Optional cost override; calculated when omitted.
        - ``useful_life_years`` (default ``None``): Optional duration/value for useful life years; generated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``asset_id``, ``asset_tag``, ``asset_name``, ``category``, ``serial_number``, ``purchase_date``, ``capitalization_date``, ``cost``, ``salvage_value``, ``useful_life_years``, ``depreciation_method``, ``annual_depreciation``, ``accumulated_depreciation``, ``net_book_value``, ``depreciation_through``, ``fully_depreciated``, ``currency``, ``location``, ``department``, ``custodian``, ``supplier``, ``warranty_expiry``, ``insurance_policy``, ``last_verification_date``, ``disposal_planned``, ``status``.

        Example:
        | ${result}= | Generate Fixed Asset |
        """
        category = category or random.choice(self.ASSET_CATEGORIES)
        if category not in self.ASSET_CATEGORIES:
            category = random.choice(self.ASSET_CATEGORIES)
        cost = round(float(cost), 2) if cost is not None else round(random.uniform(2000, 500000), 2)
        life = int(useful_life_years) if useful_life_years is not None else random.choice([3, 5, 5, 7, 10, 15, 20])
        purchase = date.today() - timedelta(days=random.randint(30, life * 365 + 200))
        salvage = round(cost * random.uniform(0.0, 0.1), 2)
        method = random.choice(self.DEPRECIATION_METHODS)
        annual_dep = round((cost - salvage) / max(1, life), 2) if method == "Straight Line" else round((cost - salvage) / max(1, life) * random.uniform(1.1, 1.8), 2)
        years_used = max(0, min(life, (date.today() - purchase).days / 365.0))
        accumulated = round(min(cost - salvage, annual_dep * years_used), 2)
        nbv = round(cost - accumulated, 2)
        return {
            "asset_id": f"fa_{secrets.token_hex(4)}",
            "asset_tag": f"FA-{random.randint(10000, 99999)}",
            "asset_name": asset_name or f"{random.choice(['Dell', 'HPE', 'Toyota', 'KIA', 'HP', 'Siemens', 'Generic'])} {category} {random.randint(1, 99)}",
            "category": category,
            "serial_number": f"SN-{secrets.token_hex(4).upper()}",
            "purchase_date": purchase.isoformat(),
            "capitalization_date": (purchase + timedelta(days=random.randint(0, 15))).isoformat(),
            "cost": cost,
            "salvage_value": salvage,
            "useful_life_years": life,
            "depreciation_method": method,
            "annual_depreciation": annual_dep,
            "accumulated_depreciation": accumulated,
            "net_book_value": nbv,
            "depreciation_through": date.today().replace(day=28).isoformat(),
            "fully_depreciated": nbv <= salvage,
            "currency": "SAR",
            "location": random.choice(["Head Office", "Riyadh Branch", "Jeddah Warehouse", "Dammam Office", "Remote Site", "Employee Assigned"]),
            "department": random.choice(["IT", "Finance", "Operations", "Sales", "HR", "Facilities", "Logistics"]),
            "custodian": self._person(),
            "supplier": random.choice(["Saudi IT Solutions", "Gulf Motors", "Office World", "Industrial Supply Co.", "Local Vendor"]),
            "warranty_expiry": (purchase + timedelta(days=random.choice([365, 730, 1095, 1825]))).isoformat(),
            "insurance_policy": f"POL-{random.randint(100000, 999999)}",
            "last_verification_date": (date.today() - timedelta(days=random.randint(0, 365))).isoformat(),
            "disposal_planned": random.choice([False, False, False, True]),
            "status": status or random.choice(["active", "active", "active", "active", "in_maintenance", "idle", "disposed", "impaired"]),
        }

    @keyword("Generate Budget")
    def generate_budget(self, budget_name=None, department=None, period=None, accounts_count=None, status=None):
        """Generates a department budget with account lines, actuals, variance and approval.

        Arguments:
        - ``budget_name`` (default ``None``): Optional budget name override; a realistic value is chosen when omitted.
        - ``department`` (default ``None``): Optional department value; the default or a generated value is used when omitted.
        - ``period`` (default ``None``): Optional quota period label; a current period is chosen when omitted.
        - ``accounts_count`` (default ``None``): Optional number of accounts items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``budget_id``, ``budget_code``, ``name``, ``department``, ``period``, ``start_date``, ``end_date``, ``quarter``, ``lines``, ``accounts_count``, ``total_budget``, ``total_actual``, ``variance``, ``variance_percent``, ``budget_utilization_percent``, ``over_budget``, ``currency``, ``owner``, ``approved_by``, ``revision``, ``status``, ``created_at``, ``notes``.

        Example:
        | ${result}= | Generate Budget |
        """
        department = department or random.choice(["Finance", "IT", "Operations", "Marketing", "Sales", "HR", "Facilities", "Logistics", "Legal"])
        today = date.today()
        period = period or f"FY{today.year}"
        count = int(accounts_count) if accounts_count is not None else random.randint(3, 7)
        lines = []
        total_budget = 0.0
        total_actual = 0.0
        for acct_code, acct_name, acct_type in random.sample([a for a in self.ACCOUNTS if a[2] == "Expense"], k=min(len([a for a in self.ACCOUNTS if a[2] == "Expense"]), min(count, 10))):
            budget_value = round(random.uniform(5000, 300000), 2)
            actual = round(budget_value * random.uniform(0.4, 1.25), 2)
            total_budget += budget_value
            total_actual += actual
            lines.append({"account_code": acct_code, "account_name": acct_name, "budget": budget_value, "actual": actual, "variance": round(budget_value - actual, 2), "variance_percent": round((actual - budget_value) * 100.0 / max(1.0, budget_value), 1), "utilization_percent": round(actual * 100.0 / max(1.0, budget_value), 1)})
        total_budget = round(total_budget, 2)
        total_actual = round(total_actual, 2)
        variance = round(total_budget - total_actual, 2)
        return {
            "budget_id": f"bgt_{secrets.token_hex(4)}",
            "budget_code": f"BDG-{random.randint(1000, 9999)}",
            "name": budget_name or f"{department} {period} Budget",
            "department": department,
            "period": period,
            "start_date": today.replace(month=1, day=1).isoformat(),
            "end_date": today.replace(month=12, day=31).isoformat(),
            "quarter": random.choice(["Q1", "Q2", "Q3", "Q4", "Full Year"]),
            "lines": lines,
            "accounts_count": len(lines),
            "total_budget": total_budget,
            "total_actual": total_actual,
            "variance": variance,
            "variance_percent": round(variance * 100.0 / max(1.0, total_budget), 1),
            "budget_utilization_percent": round(total_actual * 100.0 / max(1.0, total_budget), 1),
            "over_budget": total_actual > total_budget,
            "currency": "SAR",
            "owner": self._person(),
            "approved_by": self._person() if random.random() < 0.7 else None,
            "revision": random.randint(1, 4),
            "status": status or random.choice(["draft", "submitted", "approved", "approved", "active", "active", "closed", "rejected"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 120))),
            "notes": random.choice(["", "Includes Q4 marketing campaign", "Hiring costs included", "Pending board approval"]),
        }

    @keyword("Generate Expense Claim")
    def generate_expense_claim(self, employee_name=None, department=None, items_count=None, submitted_days_ago=None, status=None):
        """Generates an expense claim with receipts, categories, VAT and approval status.

        Arguments:
        - ``employee_name`` (default ``None``): Optional employee name override; a realistic value is chosen when omitted.
        - ``department`` (default ``None``): Optional department value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``submitted_days_ago`` (default ``None``): Optional day offset/value for submitted days ago; derived from today when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``claim_id``, ``claim_number``, ``employee_name``, ``employee_number``, ``department``, ``cost_center``, ``submitted_date``, ``lines``, ``items_count``, ``receipts_count``, ``subtotal``, ``vat_amount``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``advance_taken``, ``advance_amount``, ``manager_approval``, ``finance_approval``, ``approved_by``, ``approval_date``, ``reimbursable``, ``policy_violation``, ``policy_notes``, ``status``.

        Example:
        | ${result}= | Generate Expense Claim |
        """
        employee_name = employee_name or self._person()
        department = department or random.choice(["Finance", "IT", "Operations", "Marketing", "Sales", "HR", "Facilities", "Logistics", "Legal"])
        count = int(items_count) if items_count is not None else random.randint(1, 5)
        submitted = date.today() - timedelta(days=int(submitted_days_ago) if submitted_days_ago is not None else random.randint(0, 30))
        lines = []
        subtotal = 0.0
        for _ in range(count):
            category = random.choice(self.EXPENSE_CATEGORIES)
            amount = round(random.uniform(25, 4500), 2)
            vat_included = random.choice([True, False])
            subtotal += amount
            lines.append({"expense_date": (submitted - timedelta(days=random.randint(0, 10))).isoformat(), "category": category, "description": random.choice(["Client meeting", "Flight ticket", "Hotel stay", "Team lunch", "Taxi ride", "Office chairs", "Online course", "Courier shipment"]), "amount": amount, "vat_included": vat_included, "receipt_number": f"RCP-{random.randint(10000, 99999)}", "billable": random.choice([True, False])})
        subtotal = round(subtotal, 2)
        vat = round(sum(l["amount"] for l in lines if l["vat_included"]) * 0.15 / 1.15, 2)
        approved = random.choice([True, True, False])
        return {
            "claim_id": f"exp_{secrets.token_hex(5)}",
            "claim_number": f"EXP-{submitted.year}-{random.randint(10000, 99999)}",
            "employee_name": employee_name,
            "employee_number": f"EMP-{random.randint(1000, 9999)}",
            "department": department,
            "cost_center": f"CC-{random.randint(100, 999)}",
            "submitted_date": submitted.isoformat(),
            "lines": lines,
            "items_count": len(lines),
            "receipts_count": len(lines),
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": subtotal,
            "currency": "SAR",
            "payment_method": random.choice(["Bank Transfer", "Cash", "Payroll Reimbursement", "Company Card"]),
            "payment_status": random.choice(["paid", "paid", "pending", "scheduled"]),
            "advance_taken": random.choice([False, False, False, True]),
            "advance_amount": round(random.uniform(0, 1000), 2) if random.random() < 0.2 else 0.0,
            "manager_approval": "approved" if approved else random.choice(["pending", "rejected"]),
            "finance_approval": "approved" if approved and random.random() < 0.8 else random.choice(["pending", "rejected"]),
            "approved_by": self._person() if approved else None,
            "approval_date": (submitted + timedelta(days=random.randint(1, 7))).isoformat() if approved else None,
            "reimbursable": approved,
            "policy_violation": random.choice([False, False, False, True]),
            "policy_notes": random.choice(["", "", "Receipt missing for one line", "Hotel exceeds per-night limit", "Pre-approval required"]),
            "status": status or ("reimbursed" if approved and random.random() < 0.6 else ("approved" if approved else random.choice(["submitted", "under_review", "rejected", "on_hold"]))),
        }

    @keyword("Generate Trial Balance")
    def generate_trial_balance(self, period=None, accounts_count=None, status=None):
        """Generates a trial balance with account debit/credit balances and totals.

        Arguments:
        - ``period`` (default ``None``): Optional quota period label; a current period is chosen when omitted.
        - ``accounts_count`` (default ``None``): Optional number of accounts items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``trial_balance_id``, ``report_number``, ``period``, ``as_of_date``, ``lines``, ``accounts_count``, ``total_debit``, ``total_credit``, ``balanced``, ``difference``, ``currency``, ``prepared_by``, ``reviewed_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Trial Balance |
        """
        today = date.today()
        period = period or f"{today.year}-{today.month:02d}"
        count = int(accounts_count) if accounts_count is not None else random.randint(5, 12)
        lines = []
        total_debit = 0.01
        total_credit = 0.01
        for acct_code, acct_name, acct_type in random.sample(self.ACCOUNTS, k=min(count, len(self.ACCOUNTS))):
            debit = round(random.uniform(0, 250000), 2) if acct_type in ("Asset", "Expense") else 0.0
            credit = round(random.uniform(0, 250000), 2) if acct_type in ("Liability", "Equity", "Revenue") else 0.0
            if debit == 0.0 and credit == 0.0:
                debit = round(random.uniform(1, 5000), 2)
            total_debit += debit
            total_credit += credit
            lines.append({"account_code": acct_code, "account_name": acct_name, "account_type": acct_type, "debit": debit, "credit": credit})
        total_debit = round(total_debit, 2)
        total_credit = round(total_credit, 2)
        if total_debit != total_credit:
            diff = round(total_debit - total_credit, 2)
            if diff > 0:
                line = next((l for l in lines if l["account_type"] in ("Liability", "Equity", "Revenue")), None)
                if line:
                    line["credit"] = round(line["credit"] + diff, 2)
                    total_credit = round(total_credit + diff, 2)
                else:
                    lines[-1]["credit"] = round(lines[-1]["credit"] + diff, 2)
                    total_credit = round(total_credit + diff, 2)
            else:
                line = next((l for l in lines if l["account_type"] in ("Asset", "Expense")), None)
                if line:
                    line["debit"] = round(line["debit"] + abs(diff), 2)
                    total_debit = round(total_debit + abs(diff), 2)
                else:
                    lines[-1]["debit"] = round(lines[-1]["debit"] + abs(diff), 2)
                    total_debit = round(total_debit + abs(diff), 2)
        return {
            "trial_balance_id": f"tbal_{secrets.token_hex(4)}",
            "report_number": f"TB-{random.randint(10000, 99999)}",
            "period": period,
            "as_of_date": today.isoformat(),
            "lines": lines,
            "accounts_count": len(lines),
            "total_debit": round(total_debit, 2),
            "total_credit": round(total_credit, 2),
            "balanced": round(total_debit, 2) == round(total_credit, 2),
            "difference": round(total_debit - total_credit, 2),
            "currency": "SAR",
            "prepared_by": self._person(),
            "reviewed_by": self._person(),
            "status": status or random.choice(["draft", "prepared", "reviewed", "approved", "final"]),
            "notes": random.choice(["", "Before closing entries", "Adjusted trial balance", "Pending VAT postings"]),
        }
