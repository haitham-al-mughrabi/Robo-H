import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class TaxDataGenerator:
    """
    Robot Framework library for tax/VAT test data: tax periods, VAT returns,
    tax invoices, assessments, refunds and tax payments.

    Examples:
    | ${return}= | Generate VAT Return |
    | ${invoice}= | Generate Tax Invoice |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    TAX_TYPES = ["VAT", "Corporate Income Tax", "Withholding Tax", "Excise Tax", "Customs Duty", "Property Tax"]
    VAT_RATES = [0, 5, 15]
    RETURN_STATUSES = ["draft", "submitted", "under_review", "approved", "rejected", "amended"]
    FILING_STATUSES = ["pending", "filed", "filed", "late", "rejected"]
    PAYMENT_STATUSES = ["paid", "paid", "paid", "pending", "overdue", "refunded"]
    CURRENCIES = ["SAR", "USD", "AED", "EUR"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina"]
    BUSINESSES = [
        "Al Noor Trading Co.", "Gulf Tech Solutions", "Desert Logistics", "Saudi Digital Services",
        "Riyadh Retail Group", "Jeddah Imports", "Modern Construction Co.",
    ]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Tax Types")
    def get_tax_types(self):
        """Returns supported tax types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Tax Types |
        """
        return list(self.TAX_TYPES)

    @keyword("Get VAT Rates")
    def get_vat_rates(self):
        """Returns supported VAT rates.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get VAT Rates |
        """
        return list(self.VAT_RATES)

    @keyword("Generate Tax Period")
    def generate_tax_period(self, period=None):
        """Generates a tax filing period definition.

        Arguments:
        - ``period`` (default ``None``): Optional quota period label; a current period is chosen when omitted.

        Returns:
        Dictionary with keys: ``period_id``, ``period``, ``start_date``, ``end_date``, ``filing_due_date``, ``payment_due_date``, ``status``.

        Example:
        | ${result}= | Generate Tax Period |
        """
        today = date.today()
        year = today.year
        month = today.month
        if period:
            year, month = [int(part) for part in str(period).split("-")[:2]]
        start = date(year, month, 1)
        end = (start.replace(day=28) + timedelta(days=4)).replace(day=1) - timedelta(days=1)
        return {
            "period_id": f"tp_{year}{month:02d}",
            "period": f"{year}-{month:02d}",
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "filing_due_date": (end + timedelta(days=30)).isoformat(),
            "payment_due_date": (end + timedelta(days=30)).isoformat(),
            "status": random.choice(["open", "open", "filed", "closed"]),
        }

    @keyword("Generate Tax Invoice")
    def generate_tax_invoice(self, vat_rate=None, amount=None, currency="SAR"):
        """Generates a tax/VAT invoice with reconciled totals.

        Arguments:
        - ``vat_rate`` (default ``None``): Optional vat rate value; the default or a generated value is used when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``currency`` (default ``'SAR'``): ISO currency code override (for example ``SAR``).

        Returns:
        Dictionary with keys: ``tax_invoice_id``, ``invoice_number``, ``seller``, ``seller_vat_number``, ``buyer``, ``buyer_vat_number``, ``issue_date``, ``currency``, ``net_amount``, ``vat_rate``, ``vat_amount``, ``gross_amount``, ``description``, ``status``.

        Example:
        | ${result}= | Generate Tax Invoice |
        """
        vat_rate = int(vat_rate) if vat_rate is not None else random.choice(self.VAT_RATES)
        if vat_rate not in self.VAT_RATES:
            raise ValueError(f"Unsupported vat_rate '{vat_rate}'")
        net = round(float(amount), 2) if amount is not None else round(random.uniform(100, 100000), 2)
        vat_amount = round(net * vat_rate / 100.0, 2)
        issued = date.today() - timedelta(days=random.randint(0, 30))
        return {
            "tax_invoice_id": f"tinv_{secrets.token_hex(5)}",
            "invoice_number": f"TINV-{issued.year}-{random.randint(100000, 999999)}",
            "seller": random.choice(self.BUSINESSES),
            "seller_vat_number": f"3{''.join(random.choices('0123456789', k=14))}",
            "buyer": random.choice(self.BUSINESSES),
            "buyer_vat_number": f"3{''.join(random.choices('0123456789', k=14))}",
            "issue_date": issued.isoformat(),
            "currency": currency,
            "net_amount": net,
            "vat_rate": vat_rate,
            "vat_amount": vat_amount,
            "gross_amount": round(net + vat_amount, 2),
            "description": random.choice(["Consulting services", "Software license", "Equipment supply", "Maintenance services", "Logistics fee"]),
            "status": random.choice(["issued", "issued", "paid", "void", "credit_note"]),
        }

    @keyword("Generate VAT Return")
    def generate_vat_return(self, period=None, sales_amount=None, purchases_amount=None, status=None):
        """Generates a VAT return with output/input VAT and net payable.

        Arguments:
        - ``period`` (default ``None``): Optional quota period label; a current period is chosen when omitted.
        - ``sales_amount`` (default ``None``): Optional sales amount override; calculated when omitted.
        - ``purchases_amount`` (default ``None``): Optional purchases amount override; calculated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``vat_return_id``, ``tax_number``, ``period``, ``currency``, ``total_sales``, ``total_purchases``, ``output_vat``, ``input_vat``, ``net_vat_payable``, ``is_refund``, ``refund_amount``, ``status``, ``submitted_at``, ``due_date``.

        Example:
        | ${result}= | Generate VAT Return |
        """
        period = period or date.today().strftime("%Y-%m")
        sales = round(float(sales_amount), 2) if sales_amount is not None else round(random.uniform(50000, 2000000), 2)
        purchases = round(float(purchases_amount), 2) if purchases_amount is not None else round(random.uniform(20000, 1500000), 2)
        output_vat = round(sales * 0.15, 2)
        input_vat = round(purchases * 0.15, 2)
        net_vat = round(output_vat - input_vat, 2)
        return {
            "vat_return_id": f"vat_{secrets.token_hex(5)}",
            "tax_number": f"3{''.join(random.choices('0123456789', k=14))}",
            "period": period,
            "currency": "SAR",
            "total_sales": sales,
            "total_purchases": purchases,
            "output_vat": output_vat,
            "input_vat": input_vat,
            "net_vat_payable": net_vat,
            "is_refund": net_vat < 0,
            "refund_amount": round(abs(net_vat), 2) if net_vat < 0 else 0.0,
            "status": status or random.choice(self.RETURN_STATUSES),
            "submitted_at": self._iso(self._now()),
            "due_date": (date.today() + timedelta(days=random.randint(0, 30))).isoformat(),
        }

    @keyword("Generate Tax Assessment")
    def generate_tax_assessment(self, tax_type=None, amount=None, currency="SAR", status=None):
        """Generates a tax authority assessment/audit result.

        Arguments:
        - ``tax_type`` (default ``None``): Optional tax type override; a realistic value is chosen when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``currency`` (default ``'SAR'``): ISO currency code override (for example ``SAR``).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``assessment_id``, ``assessment_number``, ``tax_type``, ``taxpayer``, ``period``, ``currency``, ``assessed_amount``, ``penalty_amount``, ``total_due``, ``status``, ``issued_at``, ``due_date``, ``notes``.

        Example:
        | ${result}= | Generate Tax Assessment |
        """
        tax_type = tax_type or random.choice(self.TAX_TYPES)
        if tax_type not in self.TAX_TYPES:
            raise ValueError(f"Unsupported tax_type '{tax_type}'")
        base = round(float(amount), 2) if amount is not None else round(random.uniform(10000, 1000000), 2)
        penalty = round(base * random.uniform(0.0, 0.25), 2)
        return {
            "assessment_id": f"asm_{secrets.token_hex(5)}",
            "assessment_number": f"TAX-{random.randint(100000, 999999)}",
            "tax_type": tax_type,
            "taxpayer": random.choice(self.BUSINESSES),
            "period": f"{date.today().year}-{random.randint(1, 12):02d}",
            "currency": currency,
            "assessed_amount": base,
            "penalty_amount": penalty,
            "total_due": round(base + penalty, 2),
            "status": status or random.choice(["draft", "issued", "under_objection", "final", "closed"]),
            "issued_at": (date.today() - timedelta(days=random.randint(0, 60))).isoformat(),
            "due_date": (date.today() + timedelta(days=random.randint(5, 30))).isoformat(),
            "notes": random.choice(["", "Documents requested", "Objection filed", "Installment plan approved"]),
        }

    @keyword("Generate Tax Payment")
    def generate_tax_payment(self, assessment=None, amount=None, currency=None, status=None):
        """Generates a tax payment/refund transaction.

        Arguments:
        - ``assessment`` (default ``None``): Optional assessment value; the default or a generated value is used when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``currency`` (default ``None``): ISO currency code override (for example ``SAR``).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tax_payment_id``, ``assessment_id``, ``tax_number``, ``amount``, ``currency``, ``method``, ``reference``, ``status``, ``paid_at``, ``receipt_number``.

        Example:
        | ${result}= | Generate Tax Payment |
        """
        assessment = assessment or self.generate_tax_assessment()
        return {
            "tax_payment_id": f"tpay_{secrets.token_hex(5)}",
            "assessment_id": assessment.get("assessment_id"),
            "tax_number": f"3{''.join(random.choices('0123456789', k=14))}",
            "amount": round(float(amount), 2) if amount is not None else round(float(assessment.get("total_due", 10000.0)), 2),
            "currency": currency or assessment.get("currency", "SAR"),
            "method": random.choice(["sadad", "bank_transfer", "card", "cheque"]),
            "reference": f"PAY-{random.randint(100000000, 999999999)}",
            "status": status or random.choice(self.PAYMENT_STATUSES),
            "paid_at": self._iso(self._now()),
            "receipt_number": f"RCPT-{random.randint(100000, 999999)}",
        }

    @keyword("Generate Tax Refund")
    def generate_tax_refund(self, vat_return=None, amount=None):
        """Generates a tax refund request/approval record.

        Arguments:
        - ``vat_return`` (default ``None``): Optional vat return value; the default or a generated value is used when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).

        Returns:
        Dictionary with keys: ``refund_id``, ``vat_return_id``, ``tax_number``, ``amount``, ``currency``, ``status``, ``requested_at``, ``approved_at``, ``bank_iban``.

        Example:
        | ${result}= | Generate Tax Refund |
        """
        vat_return = vat_return or self.generate_vat_return()
        amount = round(float(amount), 2) if amount is not None else round(float(vat_return.get("refund_amount", 0.0)), 2)
        return {
            "refund_id": f"trf_{secrets.token_hex(5)}",
            "vat_return_id": vat_return.get("vat_return_id"),
            "tax_number": vat_return.get("tax_number"),
            "amount": amount,
            "currency": vat_return.get("currency", "SAR"),
            "status": random.choice(["requested", "under_review", "approved", "paid", "rejected"]),
            "requested_at": self._iso(self._now() - timedelta(days=random.randint(0, 20))),
            "approved_at": self._iso(self._now()) if random.random() < 0.5 else None,
            "bank_iban": f"SA{random.randint(10, 99)}{'0' * 18}"[:24],
        }
