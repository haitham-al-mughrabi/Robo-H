import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class LendingDataGenerator:
    """
    Robot Framework library for lending/loan test data: loan applications,
    credit assessments, decisions, repayment schedules, disbursements and collateral.

    Examples:
    | ${app}= | Generate Loan Application |
    | ${schedule}= | Generate Repayment Schedule | loan=${loan} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    LOAN_TYPES = ["Personal", "Auto", "Home", "Business", "Education", "Islamic Murabaha", "Islamic Ijara"]
    EMPLOYMENT_TYPES = ["Salaried", "Self-Employed", "Government", "Retired", "Student", "Unemployed"]
    DECISION_STATUSES = ["approved", "approved", "conditional", "rejected", "pending"]
    RISK_GRADES = ["A", "B", "C", "D", "E"]
    COLLATERAL_TYPES = ["Property", "Vehicle", "Gold", "Deposit", "Equipment", "None"]
    PURPOSES = ["Debt consolidation", "Home renovation", "Vehicle purchase", "Business expansion", "Education", "Medical", "Wedding"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Loan Types")
    def get_loan_types(self):
        """Returns supported loan product types."""
        return list(self.LOAN_TYPES)

    @keyword("Get Risk Grades")
    def get_risk_grades(self):
        """Returns supported credit risk grades."""
        return list(self.RISK_GRADES)

    @keyword("Generate Loan Application")
    def generate_loan_application(
        self,
        loan_type=None,
        amount=None,
        tenor_months=None,
        employment_type=None,
        status=None,
    ):
        """Generates a loan application with applicant and affordability data."""
        loan_type = loan_type or random.choice(self.LOAN_TYPES)
        if loan_type not in self.LOAN_TYPES:
            raise ValueError(f"Unsupported loan_type '{loan_type}'")
        amount = round(float(amount), 2) if amount is not None else round(random.uniform(5000, 800000), 2)
        tenor = int(tenor_months) if tenor_months is not None else random.choice([12, 24, 36, 48, 60, 84, 120, 240, 360])
        income = round(random.uniform(4000, 60000), 2)
        created = self._now() - timedelta(days=random.randint(0, 20))
        return {
            "application_id": f"app_{secrets.token_hex(6)}",
            "applicant": {
                "name": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi', 'Al-Dosari'])}",
                "national_id": f"1{''.join(random.choices('0123456789', k=9))}",
                "age": random.randint(21, 65),
                "employment_type": employment_type or random.choice(self.EMPLOYMENT_TYPES),
                "monthly_income": income,
            },
            "loan_type": loan_type,
            "amount": amount,
            "tenor_months": tenor,
            "purpose": random.choice(self.PURPOSES),
            "status": status or random.choice(["submitted", "under_review", "under_review", "approved", "rejected", "withdrawn"]),
            "collateral_type": random.choice(self.COLLATERAL_TYPES),
            "monthly_obligations": round(income * random.uniform(0.05, 0.35), 2),
            "currency": "SAR",
            "submitted_at": self._iso(created),
        }

    @keyword("Generate Credit Assessment")
    def generate_credit_assessment(self, application=None, credit_score=None):
        """Generates a credit assessment with score, risk grade and DTI."""
        application = application or self.generate_loan_application()
        applicant = application.get("applicant", {})
        income = max(1.0, float(applicant.get("monthly_income", 10000.0)))
        obligations = float(application.get("monthly_obligations", 0.0))
        credit_score = int(credit_score) if credit_score is not None else random.randint(450, 850)
        if credit_score >= 780:
            grade = "A"
        elif credit_score >= 700:
            grade = "B"
        elif credit_score >= 620:
            grade = "C"
        elif credit_score >= 560:
            grade = "D"
        else:
            grade = "E"
        dti = round((obligations + float(application.get("amount", 0.0)) / max(1, int(application.get("tenor_months", 24))) * 0.03) / income * 100, 1)
        return {
            "assessment_id": f"crd_{secrets.token_hex(5)}",
            "application_id": application.get("application_id"),
            "credit_score": credit_score,
            "risk_grade": grade,
            "debt_to_income_percent": dti,
            "existing_obligations": obligations,
            "delinquencies_12m": random.randint(0, 3),
            "bureau": random.choice(["SIMAH", "AECB", "Experian", "Equifax"]),
            "assessed_at": self._iso(self._now()),
            "recommendation": "approve" if credit_score >= 700 and dti < 45 else ("refer" if credit_score >= 600 else "reject"),
        }

    @keyword("Generate Loan Decision")
    def generate_loan_decision(self, application=None, assessment=None, decision=None):
        """Generates a loan decision with approved amount/rate if applicable."""
        application = application or self.generate_loan_application()
        assessment = assessment or self.generate_credit_assessment(application)
        decision = decision or assessment.get("recommendation", "approve")
        if decision == "refer":
            decision = random.choice(["approved", "conditional", "rejected"])
        if decision == "approve":
            decision = "approved"
        status = {"approve": "approved", "reject": "rejected"}.get(decision, decision)
        amount = float(application.get("amount", 50000.0))
        approved_amount = amount if status == "approved" else (round(amount * random.uniform(0.5, 0.85), 2) if status == "conditional" else 0.0)
        rate = round(random.uniform(3.9, 12.5) if application.get("loan_type") in ("Home",) else random.uniform(5.5, 18.5), 2)
        return {
            "decision_id": f"dec_{secrets.token_hex(5)}",
            "application_id": application.get("application_id"),
            "assessment_id": assessment.get("assessment_id"),
            "status": status,
            "approved_amount": approved_amount,
            "approved_tenor_months": int(application.get("tenor_months", 24)),
            "apr_percent": rate,
            "reason": "Meets credit policy" if status == "approved" else random.choice(["Insufficient income", "High debt ratio", "Low credit score", "Missing documents"]),
            "decided_by": f"underwriter_{secrets.token_hex(3)}",
            "decided_at": self._iso(self._now()),
        }

    @keyword("Generate Repayment Schedule")
    def generate_repayment_schedule(self, loan=None, schedule_type="annuity"):
        """Generates a full monthly repayment schedule with consistent amortization."""
        loan = loan or self.generate_loan_decision(decision="approved")
        principal = float(loan.get("approved_amount", 50000.0)) or 50000.0
        months = max(1, int(loan.get("approved_tenor_months", 24)))
        annual_rate = float(loan.get("apr_percent", 8.0))
        monthly_rate = annual_rate / 100.0 / 12.0
        if monthly_rate > 0:
            payment = principal * monthly_rate / (1 - (1 + monthly_rate) ** (-months))
        else:
            payment = principal / months
        payment = round(payment, 2)
        balance = principal
        schedule = []
        start = date.today().replace(day=1)
        for month in range(1, months + 1):
            interest = round(balance * monthly_rate, 2)
            principal_part = round(min(balance, payment - interest), 2)
            if month == months:
                principal_part = round(balance, 2)
                payment_row = round(principal_part + interest, 2)
            else:
                payment_row = payment
            balance = round(balance - principal_part, 2)
            due = start + timedelta(days=30 * month)
            schedule.append(
                {
                    "installment_no": month,
                    "due_date": due.isoformat(),
                    "payment": payment_row,
                    "principal": principal_part,
                    "interest": interest,
                    "remaining_balance": balance,
                }
            )
        return {
            "schedule_id": f"sch_{secrets.token_hex(4)}",
            "loan_id": loan.get("decision_id"),
            "principal": round(principal, 2),
            "tenor_months": months,
            "apr_percent": annual_rate,
            "monthly_payment": payment,
            "total_payable": round(sum(row["payment"] for row in schedule), 2),
            "total_interest": round(sum(row["interest"] for row in schedule), 2),
            "currency": loan.get("currency", "SAR"),
            "schedule_type": schedule_type,
            "installments": schedule,
        }

    @keyword("Generate Disbursement")
    def generate_disbursement(self, loan=None, amount=None):
        """Generates a loan disbursement record."""
        loan = loan or self.generate_loan_decision(decision="approved")
        max_amount = float(loan.get("approved_amount", 50000.0)) or 50000.0
        return {
            "disbursement_id": f"dsb_{secrets.token_hex(5)}",
            "application_id": loan.get("application_id"),
            "decision_id": loan.get("decision_id"),
            "amount": round(float(amount), 2) if amount is not None else round(max_amount, 2),
            "currency": loan.get("currency", "SAR"),
            "channel": random.choice(["bank_transfer", "cheque", "wallet", "supplier_payment"]),
            "beneficiary_iban": f"SA{random.randint(10, 99)}{'0' * 18}"[:24],
            "status": random.choice(["pending", "processing", "completed", "completed", "failed"]),
            "disbursed_at": self._iso(self._now()),
        }

    @keyword("Generate Collateral")
    def generate_collateral(self, collateral_type=None, owner_id=None):
        """Generates a collateral record with valuation and loan-to-value."""
        kind = collateral_type or random.choice([c for c in LendingDataGenerator.COLLATERAL_TYPES if c != "None"])
        value = round(random.uniform(20000, 3000000), 2)
        ltv = round(random.uniform(40, 85), 1)
        return {
            "collateral_id": f"col_{secrets.token_hex(5)}",
            "owner_id": owner_id or f"cus_{secrets.token_hex(4)}",
            "type": kind,
            "description": f"{kind} collateral asset {random.randint(100, 999)}",
            "estimated_value": value,
            "loan_to_value_percent": ltv,
            "max_loan_amount": round(value * ltv / 100.0, 2),
            "currency": "SAR",
            "valuation_date": date.today().isoformat(),
            "valuer": random.choice(["Taqdeer Valuation", "Gulf Appraisals", "Riyadh Real Estate Valuers"]),
            "status": random.choice(["active", "active", "released", "under_review"]),
        }
