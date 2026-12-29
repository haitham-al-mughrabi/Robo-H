import random
import secrets
from datetime import date, timedelta
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SubscriptionDataGenerator:
    """
    Robot Framework library for SaaS subscription/billing test data:
    subscriptions, invoices, payment methods, usage records and proration.

    Examples:
    | ${sub}= | Generate Subscription | plan=Pro |
    | ${invoice}= | Generate Invoice | subscription=${sub} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PLANS = {
        "Free": 0.0,
        "Basic": 29.0,
        "Pro": 79.0,
        "Business": 149.0,
        "Enterprise": 499.0,
    }
    BILLING_CYCLES = ["monthly", "quarterly", "yearly"]
    STATUSES = ["active", "active", "active", "trialing", "past_due", "canceled", "paused"]
    PAYMENT_TYPES = ["card", "mada", "visa", "mastercard", "apple_pay", "bank_transfer"]
    USAGE_METRICS = ["api_calls", "storage_gb", "seats", "messages", "projects", "exports"]

    @keyword("Get Subscription Plans")
    def get_subscription_plans(self):
        """Returns the plan name to monthly price mapping.

        Arguments:
        No arguments.

        Returns:
        Supported value(s) returned by the keyword.

        Example:
        | ${values}= | Get Subscription Plans |
        """
        return dict(self.PLANS)

    @keyword("Get Billing Cycles")
    def get_billing_cycles(self):
        """Returns the supported billing cycles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Billing Cycles |
        """
        return list(self.BILLING_CYCLES)

    @keyword("Get Usage Metrics")
    def get_usage_metrics(self):
        """Returns the supported usage metrics.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Usage Metrics |
        """
        return list(self.USAGE_METRICS)

    @keyword("Generate Subscription ID")
    def generate_subscription_id(self):
        """Generates a subscription identifier like ``sub_ab12cd34ef56``.

        Arguments:
        No arguments.

        Returns:
        Generated string value.

        Example:
        | ${result}= | Generate Subscription ID |
        """
        return f"sub_{secrets.token_hex(6)}"

    @keyword("Generate Subscription")
    def generate_subscription(
        self,
        customer_id=None,
        plan=None,
        billing_cycle=None,
        status=None,
        currency="SAR",
        seats=None,
    ):
        """Generates a subscription dictionary.

        Returns keys: subscription_id, customer_id, plan, price, currency,
        billing_cycle, status, seats, started_at, current_period_start,
        current_period_end, next_billing_date, auto_renew, trial_ends_at.

        Arguments:
        - ``customer_id`` (default ``None``): Optional customer identifier; generated when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``billing_cycle`` (default ``None``): Optional billing cycle value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``currency`` (default ``'SAR'``): ISO currency code override (for example ``SAR``).
        - ``seats`` (default ``None``): Optional seats value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``customer_id``, ``plan``, ``price``, ``currency``, ``billing_cycle``, ``status``, ``seats``, ``started_at``, ``current_period_start``, ``current_period_end``, ``next_billing_date``, ``auto_renew``, ``trial_ends_at``.

        Example:
        | ${result}= | Generate Subscription |
        """
        plan = plan or random.choice(list(self.PLANS.keys()))
        if plan not in self.PLANS:
            raise ValueError(f"Unsupported plan '{plan}'. Use one of: {', '.join(self.PLANS)}")
        cycle = billing_cycle or random.choice(self.BILLING_CYCLES)
        if cycle not in self.BILLING_CYCLES:
            raise ValueError(f"Unsupported billing_cycle '{cycle}'")
        cycle_days = {"monthly": 30, "quarterly": 90, "yearly": 365}[cycle]
        price_multiplier = {"monthly": 1, "quarterly": 3, "yearly": 10}[cycle]
        start = date.today() - timedelta(days=random.randint(1, 25))
        end = start + timedelta(days=cycle_days)
        status = status or random.choice(self.STATUSES)
        seats = int(seats) if seats is not None else random.choice([1, 3, 5, 10, 25])
        plan_price = round(self.PLANS[plan] * price_multiplier, 2)
        per_seat = plan in ("Business", "Enterprise")
        total = round(plan_price * seats, 2) if per_seat else plan_price
        return {
            "subscription_id": self.generate_subscription_id(),
            "customer_id": customer_id or f"cus_{secrets.token_hex(5)}",
            "plan": plan,
            "price": total,
            "currency": currency,
            "billing_cycle": cycle,
            "status": status,
            "seats": seats,
            "started_at": start.isoformat(),
            "current_period_start": start.isoformat(),
            "current_period_end": end.isoformat(),
            "next_billing_date": end.isoformat(),
            "auto_renew": status not in ("canceled",),
            "trial_ends_at": (start + timedelta(days=14)).isoformat() if status == "trialing" else None,
        }

    @keyword("Generate Invoice")
    def generate_invoice(self, subscription=None, tax_percent=15.0, status=None):
        """Generates an invoice for a subscription (a random subscription when omitted).

        Returns keys: invoice_id, subscription_id, customer_id, issued_date,
        due_date, currency, subtotal, tax_percent, tax_amount, total,
        status, line_items.

        Arguments:
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``tax_percent`` (default ``15.0``): Optional tax percent value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``subscription_id``, ``customer_id``, ``issued_date``, ``due_date``, ``currency``, ``subtotal``, ``tax_percent``, ``tax_amount``, ``total``, ``status``, ``line_items``.

        Example:
        | ${result}= | Generate Invoice |
        """
        subscription = subscription or self.generate_subscription()
        subtotal = round(float(subscription.get("price", 0.0)), 2)
        tax_percent = float(tax_percent)
        tax_amount = round(subtotal * tax_percent / 100.0, 2)
        issued = date.today()
        due = issued + timedelta(days=14)
        line_items = [
            {
                "description": f"{subscription.get('plan')} plan ({subscription.get('billing_cycle')})",
                "quantity": int(subscription.get("seats", 1)),
                "unit_amount": subtotal,
                "amount": subtotal,
            }
        ]
        return {
            "invoice_id": f"inv_{secrets.token_hex(6)}",
            "subscription_id": subscription.get("subscription_id"),
            "customer_id": subscription.get("customer_id"),
            "issued_date": issued.isoformat(),
            "due_date": due.isoformat(),
            "currency": subscription.get("currency", "SAR"),
            "subtotal": subtotal,
            "tax_percent": tax_percent,
            "tax_amount": tax_amount,
            "total": round(subtotal + tax_amount, 2),
            "status": status or random.choice(["paid", "paid", "open", "open", "void"]),
            "line_items": line_items,
        }

    @keyword("Generate Payment Method")
    def generate_payment_method(self, customer_id=None, method_type=None, make_default=True):
        """Generates a tokenized payment-method dictionary (no real card data).

        Arguments:
        - ``customer_id`` (default ``None``): Optional customer identifier; generated when omitted.
        - ``method_type`` (default ``None``): Optional method type override; a realistic value is chosen when omitted.
        - ``make_default`` (default ``True``): Optional make default value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``payment_method_id``, ``customer_id``, ``type``, ``brand``, ``last4``, ``expiry_month``, ``expiry_year``, ``is_default``, ``token``.

        Example:
        | ${result}= | Generate Payment Method |
        """
        method = method_type or random.choice(self.PAYMENT_TYPES)
        brand = method if method in ("visa", "mastercard", "mada", "apple_pay") else random.choice(["visa", "mastercard", "mada"])
        return {
            "payment_method_id": f"pm_{secrets.token_hex(6)}",
            "customer_id": customer_id or f"cus_{secrets.token_hex(5)}",
            "type": method,
            "brand": brand,
            "last4": f"{random.randint(0, 9999):04d}",
            "expiry_month": random.randint(1, 12),
            "expiry_year": date.today().year + random.randint(1, 6),
            "is_default": bool(make_default),
            "token": f"tok_{secrets.token_hex(10)}",
        }

    @keyword("Generate Usage Record")
    def generate_usage_record(self, subscription_id=None, metric=None, quantity=None):
        """Generates a metered usage record for a subscription.

        Arguments:
        - ``subscription_id`` (default ``None``): Optional subscription identifier; generated when omitted.
        - ``metric`` (default ``None``): Optional metric value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.

        Returns:
        Dictionary with keys: ``usage_id``, ``subscription_id``, ``metric``, ``quantity``, ``recorded_at``, ``period_start``.

        Example:
        | ${result}= | Generate Usage Record |
        """
        metric = metric or random.choice(self.USAGE_METRICS)
        if metric not in self.USAGE_METRICS:
            raise ValueError(f"Unsupported usage metric '{metric}'")
        quantity = int(quantity) if quantity is not None else random.randint(1, 5000)
        start = date.today().replace(day=1)
        return {
            "usage_id": f"usg_{secrets.token_hex(5)}",
            "subscription_id": subscription_id or self.generate_subscription_id(),
            "metric": metric,
            "quantity": quantity,
            "recorded_at": date.today().isoformat(),
            "period_start": start.isoformat(),
        }

    @keyword("Calculate Proration")
    def calculate_proration(self, from_plan, to_plan, days_remaining=15, total_days=30):
        """Calculates the prorated amount due when changing plans mid-cycle.

        Returns a positive amount for upgrades, negative for downgrades (credit).

        Arguments:
        - ``from_plan`` (required): From plan value.
        - ``to_plan`` (required): To plan value.
        - ``days_remaining`` (default ``15``): Optional days remaining value; the default or a generated value is used when omitted.
        - ``total_days`` (default ``30``): Optional day offset/value for total days; derived from today when omitted.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Calculate Proration | ${FROM_PLAN} | ${TO_PLAN} |
        """
        if from_plan not in self.PLANS:
            raise ValueError(f"Unsupported from_plan '{from_plan}'")
        if to_plan not in self.PLANS:
            raise ValueError(f"Unsupported to_plan '{to_plan}'")
        ratio = max(0.0, min(1.0, float(days_remaining) / float(total_days)))
        difference = (self.PLANS[to_plan] - self.PLANS[from_plan]) * ratio
        return round(difference, 2)

    @keyword("Generate Subscription Batch")
    def generate_subscription_batch(self, count=3, plan=None, status=None, currency="SAR"):
        """Generates a list of subscriptions sharing the same plan/status when provided.

        Arguments:
        - ``count`` (default ``3``): Number of items to generate or process.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``currency`` (default ``'SAR'``): ISO currency code override (for example ``SAR``).

        Returns:
        List of generated values.

        Example:
        | ${result}= | Generate Subscription Batch |
        """
        return [
            self.generate_subscription(plan=plan, status=status, currency=currency)
            for _ in range(int(count))
        ]
