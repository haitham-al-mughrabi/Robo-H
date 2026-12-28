import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PayrollDataGenerator:
    """
    Robot Framework library for payroll test data: payroll periods, salary
    structures, payroll runs, overtime, deductions and final settlements.

    Examples:
    | ${period}= | Generate Payroll Period |
    | ${run}= | Generate Payroll Run | period=${period} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    DEPARTMENTS = ["Engineering", "Finance", "HR", "Operations", "Sales", "Marketing", "IT", "Legal"]
    EMPLOYMENT_TYPES = ["Full-Time", "Part-Time", "Contract", "Intern", "Probation"]
    BANKS = ["Al Rajhi Bank", "Saudi National Bank", "Riyad Bank", "SABB", "Alinma Bank", "Bank Albilad"]
    RUN_STATUSES = ["draft", "calculated", "review", "approved", "paid", "paid", "closed", "cancelled"]
    PAYMENT_METHODS = ["bank_transfer", "wps_payroll", "cheque", "cash"]
    OVERTIME_TYPES = ["Weekday", "Weekend", "Public Holiday", "Night Shift"]
    SETTLEMENT_REASONS = ["Resignation", "Termination", "End of Contract", "Retirement"]
    ALLOWANCES = ["Housing", "Transport", "Mobile", "Meal", "Fuel", "Education", "Relocation"]
    DEDUCTIONS = ["GOSI", "Income Tax", "Loan Repayment", "Health Insurance", "Absence", "Advance Recovery"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Departments")
    def get_payroll_departments(self):
        """Returns sample departments.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Departments |
        """
        return list(self.DEPARTMENTS)

    @keyword("Get Run Statuses")
    def get_run_statuses(self):
        """Returns supported payroll run statuses.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Run Statuses |
        """
        return list(self.RUN_STATUSES)

    @keyword("Generate Payroll Period")
    def generate_payroll_period(self, period=None):
        """Generates a monthly payroll period with cut-off and pay dates.

        Arguments:
        - ``period`` (default ``None``): Optional quota period label; a current period is chosen when omitted.

        Returns:
        Dictionary with keys: ``period_id``, ``period``, ``start_date``, ``end_date``, ``cutoff_date``, ``pay_date``, ``working_days``, ``status``.

        Example:
        | ${result}= | Generate Payroll Period |
        """
        today = date.today()
        year, month = today.year, today.month
        if period:
            year, month = [int(part) for part in str(period).split("-")[:2]]
        start = date(year, month, 1)
        end = (start.replace(day=28) + timedelta(days=4)).replace(day=1) - timedelta(days=1)
        return {
            "period_id": f"pp_{year}{month:02d}",
            "period": f"{year}-{month:02d}",
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "cutoff_date": (end - timedelta(days=2)).isoformat(),
            "pay_date": (end + timedelta(days=random.randint(0, 5))).isoformat(),
            "working_days": random.randint(20, 23),
            "status": random.choice(["open", "open", "closed", "processed"]),
        }

    @keyword("Generate Salary Structure")
    def generate_salary_structure(self, employee_id=None, gross_salary=None):
        """Generates an employee salary structure with allowances and deductions.

        Arguments:
        - ``employee_id`` (default ``None``): Optional employee identifier; generated when omitted.
        - ``gross_salary`` (default ``None``): Optional gross salary value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``salary_structure_id``, ``employee_id``, ``department``, ``employment_type``, ``currency``, ``basic_salary``, ``housing_allowance``, ``transport_allowance``, ``other_allowances``, ``gross_salary``, ``employee_gosi``, ``employer_gosi``, ``bank``, ``iban``, ``effective_date``, ``status``.

        Example:
        | ${result}= | Generate Salary Structure |
        """
        gross = round(float(gross_salary), 2) if gross_salary is not None else round(random.uniform(4000, 60000), 2)
        basic = round(gross * random.uniform(0.55, 0.75), 2)
        housing = round(basic * random.choice([0.15, 0.20, 0.25]), 2)
        transport = round(random.uniform(300, 2500), 2)
        other = round(max(0.0, gross - basic - housing - transport), 2)
        gosi = round(basic * 0.0975, 2)
        return {
            "salary_structure_id": f"sal_{secrets.token_hex(4)}",
            "employee_id": employee_id or f"emp_{secrets.token_hex(4)}",
            "department": random.choice(self.DEPARTMENTS),
            "employment_type": random.choice(self.EMPLOYMENT_TYPES),
            "currency": "SAR",
            "basic_salary": basic,
            "housing_allowance": housing,
            "transport_allowance": transport,
            "other_allowances": other,
            "gross_salary": round(basic + housing + transport + other, 2),
            "employee_gosi": gosi,
            "employer_gosi": round(basic * 0.1175, 2),
            "bank": random.choice(self.BANKS),
            "iban": "SA" + str(random.randint(10, 99)) + "".join(random.choices("0123456789", k=20)),
            "effective_date": (date.today() - timedelta(days=random.randint(30, 1000))).isoformat(),
            "status": random.choice(["active", "active", "active", "suspended"]),
        }

    @keyword("Generate Payroll Run")
    def generate_payroll_run(self, period=None, employee_count=None, status=None):
        """Generates a payroll run with employee and total amount.

        Arguments:
        - ``period`` (default ``None``): Optional quota period label; a current period is chosen when omitted.
        - ``employee_count`` (default ``None``): Optional number of employee items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``payroll_run_id``, ``run_number``, ``period_id``, ``period``, ``employee_count``, ``gross_total``, ``deductions_total``, ``net_total``, ``currency``, ``status``, ``payment_method``, ``processed_by``, ``created_at``, ``paid_at``.

        Example:
        | ${result}= | Generate Payroll Run |
        """
        period = period or self.generate_payroll_period()
        count = int(employee_count) if employee_count is not None else random.randint(5, 500)
        gross_total = round(random.uniform(50000, 5000000), 2)
        deductions = round(gross_total * random.uniform(0.05, 0.18), 2)
        net_total = round(gross_total - deductions, 2)
        return {
            "payroll_run_id": f"prun_{secrets.token_hex(5)}",
            "run_number": f"PR-{period.get('period', date.today().strftime('%Y-%m')).replace('-', '')}-{random.randint(1, 9)}",
            "period_id": period.get("period_id"),
            "period": period.get("period"),
            "employee_count": count,
            "gross_total": gross_total,
            "deductions_total": deductions,
            "net_total": net_total,
            "currency": "SAR",
            "status": status or random.choice(self.RUN_STATUSES),
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "processed_by": f"payroll_{secrets.token_hex(3)}",
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 10))),
            "paid_at": self._iso(self._now()) if random.random() < 0.5 else None,
        }

    @keyword("Generate Payslip Line")
    def generate_payslip_line(self, employee_id=None, period=None, gross_salary=None):
        """Generates a single employee payslip with reconciled net pay.

        Arguments:
        - ``employee_id`` (default ``None``): Optional employee identifier; generated when omitted.
        - ``period`` (default ``None``): Optional quota period label; a current period is chosen when omitted.
        - ``gross_salary`` (default ``None``): Optional gross salary value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``payslip_id``, ``employee_id``, ``period``, ``currency``, ``basic_salary``, ``allowances``, ``overtime_pay``, ``gross_pay``, ``deductions``, ``net_pay``, ``bank_iban``, ``issued_at``, ``status``.

        Example:
        | ${result}= | Generate Payslip Line |
        """
        period = period or random.choice(["2026-01", "2026-02", "2026-03", "2026-04"])
        gross = round(float(gross_salary), 2) if gross_salary is not None else round(random.uniform(4000, 60000), 2)
        allowances = round(gross * random.uniform(0.0, 0.15), 2)
        gross_pay = round(gross + allowances, 2)
        deductions = round(gross_pay * random.uniform(0.05, 0.18), 2)
        net = round(gross_pay - deductions, 2)
        return {
            "payslip_id": f"psl_{secrets.token_hex(5)}",
            "employee_id": employee_id or f"emp_{secrets.token_hex(4)}",
            "period": period,
            "currency": "SAR",
            "basic_salary": gross,
            "allowances": allowances,
            "overtime_pay": round(random.uniform(0, gross * 0.1), 2),
            "gross_pay": gross_pay,
            "deductions": deductions,
            "net_pay": net,
            "bank_iban": "SA" + str(random.randint(10, 99)) + "".join(random.choices("0123456789", k=20)),
            "issued_at": date.today().isoformat(),
            "status": random.choice(["issued", "issued", "paid", "revised"]),
        }

    @keyword("Generate Overtime Record")
    def generate_overtime_record(self, employee_id=None, overtime_type=None, hours=None):
        """Generates an overtime claim with computed amount.

        Arguments:
        - ``employee_id`` (default ``None``): Optional employee identifier; generated when omitted.
        - ``overtime_type`` (default ``None``): Optional overtime type override; a realistic value is chosen when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``overtime_id``, ``employee_id``, ``date``, ``overtime_type``, ``hours``, ``hourly_rate``, ``multiplier``, ``amount``, ``currency``, ``approved``, ``approved_by``.

        Example:
        | ${result}= | Generate Overtime Record |
        """
        hours = round(float(hours), 2) if hours is not None else round(random.uniform(1, 40), 2)
        overtime_type = overtime_type or random.choice(self.OVERTIME_TYPES)
        hourly = round(random.uniform(25, 250), 2)
        multiplier = {"Weekday": 1.5, "Weekend": 2.0, "Public Holiday": 2.5, "Night Shift": 1.75}.get(overtime_type, 1.5)
        return {
            "overtime_id": f"ot_{secrets.token_hex(4)}",
            "employee_id": employee_id or f"emp_{secrets.token_hex(4)}",
            "date": (date.today() - timedelta(days=random.randint(0, 30))).isoformat(),
            "overtime_type": overtime_type,
            "hours": hours,
            "hourly_rate": hourly,
            "multiplier": multiplier,
            "amount": round(hours * hourly * multiplier, 2),
            "currency": "SAR",
            "approved": random.choice([True, True, False]),
            "approved_by": f"mgr_{secrets.token_hex(3)}" if random.random() < 0.7 else None,
        }

    @keyword("Generate Final Settlement")
    def generate_final_settlement(self, employee_id=None, reason=None):
        """Generates an end-of-service final settlement with reconciled total.

        Arguments:
        - ``employee_id`` (default ``None``): Optional employee identifier; generated when omitted.
        - ``reason`` (default ``None``): Optional reason value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``settlement_id``, ``employee_id``, ``reason``, ``last_working_day``, ``last_salary``, ``accrued_leave_days``, ``leave_payout``, ``end_of_service_benefit``, ``notice_period_pay``, ``deductions``, ``gross_settlement``, ``net_settlement``, ``currency``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Final Settlement |
        """
        reason = reason or random.choice(self.SETTLEMENT_REASONS)
        last_salary = round(random.uniform(5000, 50000), 2)
        accrued_leave_days = random.randint(0, 45)
        leave_payout = round(last_salary / 30.0 * accrued_leave_days, 2)
        end_of_service = round(last_salary * random.uniform(0.5, 4.0), 2)
        notice_pay = round(last_salary * random.choice([0, 1, 2]), 2)
        deductions = round(random.uniform(0, last_salary * 0.5), 2)
        gross = round(leave_payout + end_of_service + notice_pay, 2)
        return {
            "settlement_id": f"fst_{secrets.token_hex(5)}",
            "employee_id": employee_id or f"emp_{secrets.token_hex(4)}",
            "reason": reason,
            "last_working_day": date.today().isoformat(),
            "last_salary": last_salary,
            "accrued_leave_days": accrued_leave_days,
            "leave_payout": leave_payout,
            "end_of_service_benefit": end_of_service,
            "notice_period_pay": notice_pay,
            "deductions": deductions,
            "gross_settlement": gross,
            "net_settlement": round(gross - deductions, 2),
            "currency": "SAR",
            "status": random.choice(["draft", "calculated", "approved", "paid"]),
            "created_at": self._iso(self._now()),
        }
