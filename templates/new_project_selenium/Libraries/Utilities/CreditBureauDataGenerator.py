import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CreditBureauDataGenerator:
    """
    Robot Framework library for credit-bureau test data: credit reports,
    tradelines, inquiries, score factors and disputes.

    Examples:
    | ${report}= | Generate Credit Report |
    | ${tradeline}= | Generate Tradeline | report=${report} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    BUREAUS = ["SIMAH", "AECB", "Experian", "Equifax", "TransUnion"]
    ACCOUNT_TYPES = ["Credit Card", "Auto Loan", "Personal Loan", "Mortgage", "Home Equity", "Student Loan", "Retail Card", "Overdraft"]
    ACCOUNT_STATUSES = ["open", "open", "open", "closed", "delinquent", "charged_off", "settled", "frozen"]
    PAYMENT_STATUSES = ["current", "current", "current", "30_days_late", "60_days_late", "90_days_late", "120_plus_late"]
    INQUIRY_TYPES = ["Hard", "Soft"]
    INQUIRY_PURPOSES = ["Auto Loan", "Mortgage", "Credit Card", "Personal Loan", "Rental", "Employment", "Identity Check"]
    DISPUTE_REASONS = ["Not my account", "Incorrect balance", "Paid in full", "Duplicate account", "Incorrect late payment", "Identity theft"]
    DISPUTE_STATUSES = ["submitted", "under_review", "resolved", "rejected", "withdrawn"]
    SCORE_FACTOR_DESCRIPTIONS = [
        "Payment history", "Credit utilization", "Length of credit history", "New credit inquiries", "Credit mix",
    ]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Credit Bureaus")
    def get_credit_bureaus(self):
        """Returns supported credit bureaus.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Credit Bureaus |
        """
        return list(self.BUREAUS)

    @keyword("Get Account Types")
    def get_account_types(self):
        """Returns supported credit account types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Account Types |
        """
        return list(self.ACCOUNT_TYPES)

    @keyword("Generate Credit Report")
    def generate_credit_report(self, bureau=None, score=None):
        """Generates a credit report header with score, band and summary.

        Arguments:
        - ``bureau`` (default ``None``): Optional bureau value; the default or a generated value is used when omitted.
        - ``score`` (default ``None``): Optional score value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``report_id``, ``bureau``, ``subject_id``, ``full_name``, ``national_id``, ``score``, ``score_band``, ``score_model``, ``report_date``, ``total_accounts``, ``open_accounts``, ``total_debt``, ``credit_limit_total``, ``utilization_percent``, ``delinquencies``, ``hard_inquiries_12m``, ``currency``.

        Example:
        | ${result}= | Generate Credit Report |
        """
        bureau = (bureau or random.choice(self.BUREAUS))
        if bureau not in self.BUREAUS:
            raise ValueError(f"Unsupported bureau '{bureau}'")
        score = int(score) if score is not None else random.randint(300, 850)
        if score >= 800:
            band = "Exceptional"
        elif score >= 740:
            band = "Very Good"
        elif score >= 670:
            band = "Good"
        elif score >= 580:
            band = "Fair"
        else:
            band = "Poor"
        return {
            "report_id": f"cr_{secrets.token_hex(5)}",
            "bureau": bureau,
            "subject_id": f"sub_{secrets.token_hex(4)}",
            "full_name": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi', 'Al-Dosari'])}",
            "national_id": f"1{''.join(random.choices('0123456789', k=9))}",
            "score": score,
            "score_band": band,
            "score_model": random.choice(["FICO 8", "FICO 9", "VantageScore 3.0", "VantageScore 4.0"]),
            "report_date": date.today().isoformat(),
            "total_accounts": random.randint(1, 20),
            "open_accounts": random.randint(1, 12),
            "total_debt": round(random.uniform(0, 500000), 2),
            "credit_limit_total": round(random.uniform(5000, 600000), 2),
            "utilization_percent": round(random.uniform(0, 95), 1),
            "delinquencies": random.randint(0, 4),
            "hard_inquiries_12m": random.randint(0, 8),
            "currency": "SAR",
        }

    @keyword("Generate Tradeline")
    def generate_tradeline(self, report=None, account_type=None, status=None):
        """Generates a credit tradeline/account entry.

        Arguments:
        - ``report`` (default ``None``): Optional report value; the default or a generated value is used when omitted.
        - ``account_type`` (default ``None``): Optional account type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tradeline_id``, ``report_id``, ``creditor``, ``account_type``, ``account_number_masked``, ``status``, ``opened_date``, ``credit_limit``, ``current_balance``, ``monthly_payment``, ``payment_status``, ``days_past_due``, ``last_payment_date``, ``currency``.

        Example:
        | ${result}= | Generate Tradeline |
        """
        report = report or self.generate_credit_report()
        account_type = account_type or random.choice(self.ACCOUNT_TYPES)
        if account_type not in self.ACCOUNT_TYPES:
            raise ValueError(f"Unsupported account_type '{account_type}'")
        status = status or random.choice(self.ACCOUNT_STATUSES)
        limit = round(random.uniform(1000, 300000), 2)
        balance = round(limit * random.uniform(0, 1.05), 2) if status != "closed" else 0.0
        opened = date.today() - timedelta(days=random.randint(30, 3650))
        return {
            "tradeline_id": f"tl_{secrets.token_hex(5)}",
            "report_id": report.get("report_id"),
            "creditor": random.choice(["Al Rajhi Bank", "SNB", "Riyad Bank", "SABB", "Alinma Bank", "Emirates NBD", "STC Pay"]),
            "account_type": account_type,
            "account_number_masked": f"****{random.randint(1000, 9999)}",
            "status": status,
            "opened_date": opened.isoformat(),
            "credit_limit": limit,
            "current_balance": balance,
            "monthly_payment": round(limit * random.uniform(0.01, 0.05), 2),
            "payment_status": random.choice(self.PAYMENT_STATUSES),
            "days_past_due": random.choice([0, 0, 0, 0, 30, 60, 90, 120]),
            "last_payment_date": (date.today() - timedelta(days=random.randint(0, 30))).isoformat(),
            "currency": report.get("currency", "SAR"),
        }

    @keyword("Generate Credit Inquiry")
    def generate_credit_inquiry(self, report=None, inquiry_type=None, purpose=None):
        """Generates a credit inquiry record.

        Arguments:
        - ``report`` (default ``None``): Optional report value; the default or a generated value is used when omitted.
        - ``inquiry_type`` (default ``None``): Optional inquiry type override; a realistic value is chosen when omitted.
        - ``purpose`` (default ``None``): Optional purpose value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inquiry_id``, ``report_id``, ``inquirer``, ``inquiry_type``, ``purpose``, ``inquiry_date``, ``affects_score``.

        Example:
        | ${result}= | Generate Credit Inquiry |
        """
        report = report or self.generate_credit_report()
        inquiry_type = inquiry_type or random.choice(self.INQUIRY_TYPES)
        if inquiry_type not in self.INQUIRY_TYPES:
            raise ValueError(f"Unsupported inquiry_type '{inquiry_type}'")
        return {
            "inquiry_id": f"inq_{secrets.token_hex(5)}",
            "report_id": report.get("report_id"),
            "inquirer": random.choice(["Al Rajhi Bank", "SNB", "Riyad Bank", "SABB", "Alinma Bank", "Landlord", "Employer"]),
            "inquiry_type": inquiry_type,
            "purpose": purpose or random.choice(self.INQUIRY_PURPOSES),
            "inquiry_date": (date.today() - timedelta(days=random.randint(0, 365))).isoformat(),
            "affects_score": inquiry_type == "Hard",
        }

    @keyword("Generate Score Factors")
    def generate_score_factors(self, report=None):
        """Generates score factor ratings that explain a credit score.

        Arguments:
        - ``report`` (default ``None``): Optional report value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``factors_id``, ``report_id``, ``score``, ``factors``.

        Example:
        | ${result}= | Generate Score Factors |
        """
        report = report or self.generate_credit_report()
        factors = []
        for name in self.SCORE_FACTOR_DESCRIPTIONS:
            factors.append(
                {
                    "factor": name,
                    "impact": random.choice(["high", "medium", "low"]),
                    "rating": random.choice(["excellent", "good", "fair", "poor"]),
                    "description": f"{name} has a {random.choice(['positive', 'negative', 'neutral'])} impact on the score.",
                }
            )
        return {
            "factors_id": f"sf_{secrets.token_hex(4)}",
            "report_id": report.get("report_id"),
            "score": report.get("score"),
            "factors": factors,
        }

    @keyword("Generate Credit Dispute")
    def generate_credit_dispute(self, report=None, tradeline=None, reason=None, status=None):
        """Generates a credit report dispute/correction request.

        Arguments:
        - ``report`` (default ``None``): Optional report value; the default or a generated value is used when omitted.
        - ``tradeline`` (default ``None``): Optional tradeline value; the default or a generated value is used when omitted.
        - ``reason`` (default ``None``): Optional reason value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``dispute_id``, ``report_id``, ``tradeline_id``, ``bureau``, ``creditor``, ``reason``, ``description``, ``status``, ``submitted_at``, ``due_date``, ``resolved_at``, ``outcome``, ``supporting_documents``.

        Example:
        | ${result}= | Generate Credit Dispute |
        """
        report = report or self.generate_credit_report()
        tradeline = tradeline or self.generate_tradeline(report)
        submitted = date.today() - timedelta(days=random.randint(0, 45))
        return {
            "dispute_id": f"dsp_{secrets.token_hex(5)}",
            "report_id": report.get("report_id"),
            "tradeline_id": tradeline.get("tradeline_id"),
            "bureau": report.get("bureau"),
            "creditor": tradeline.get("creditor"),
            "reason": reason or random.choice(self.DISPUTE_REASONS),
            "description": "Consumer disputes the accuracy of this tradeline.",
            "status": status or random.choice(self.DISPUTE_STATUSES),
            "submitted_at": submitted.isoformat(),
            "due_date": (submitted + timedelta(days=30)).isoformat(),
            "resolved_at": (submitted + timedelta(days=random.randint(5, 30))).isoformat() if random.random() < 0.5 else None,
            "outcome": random.choice(["upheld", "corrected", "removed", "pending"]),
            "supporting_documents": random.randint(0, 3),
        }

    @keyword("Generate Credit Report Bundle")
    def generate_credit_report_bundle(self, tradeline_count=None, inquiry_count=None):
        """Generates a full report with tradelines, inquiries, factors and score.

        Arguments:
        - ``tradeline_count`` (default ``None``): Optional number of tradeline items; randomized when omitted.
        - ``inquiry_count`` (default ``None``): Optional number of inquiry items; randomized when omitted.

        Returns:
        Dictionary with keys: ``report``, ``tradelines``, ``inquiries``, ``score_factors``.

        Example:
        | ${result}= | Generate Credit Report Bundle |
        """
        report = self.generate_credit_report()
        count = int(tradeline_count) if tradeline_count is not None else random.randint(2, 8)
        inquiries = [self.generate_credit_inquiry(report) for _ in range(int(inquiry_count) if inquiry_count is not None else random.randint(0, 4))]
        tradelines = [self.generate_tradeline(report) for _ in range(count)]
        return {
            "report": report,
            "tradelines": tradelines,
            "inquiries": inquiries,
            "score_factors": self.generate_score_factors(report),
        }
