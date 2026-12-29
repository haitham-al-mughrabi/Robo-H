import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PaymentTransactionDataGenerator:
    """
    Robot Framework library for payment lifecycle test data: payment intents,
    transactions, refunds, chargebacks, payouts, settlements and 3DS challenges.

    Examples:
    | ${intent}= | Generate Payment Intent | amount=120.50 |
    | ${refund}= | Generate Refund | ${transaction} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    METHODS = ["card", "mada", "visa", "mastercard", "apple_pay", "stc_pay", "bank_transfer", "wallet"]
    STATUSES = ["requires_payment_method", "requires_action", "processing", "succeeded", "succeeded", "failed", "canceled"]
    CURRENCIES = ["SAR", "USD", "AED", "EUR"]
    REFUND_REASONS = ["requested_by_customer", "duplicate", "fraudulent", "product_not_received", "other"]
    CHARGEBACK_REASONS = ["fraudulent", "product_not_received", "duplicate", "subscription_canceled", "credit_not_processed"]
    PAYOUT_STATUSES = ["pending", "in_transit", "paid", "paid", "failed"]
    BRANDS = ["visa", "mastercard", "mada", "amex"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Payment Statuses")
    def get_payment_statuses(self):
        """Returns supported payment intent/transaction statuses.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Payment Statuses |
        """
        return list(self.STATUSES)

    @keyword("Get Payment Methods")
    def get_payment_methods(self):
        """Returns supported payment method types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Payment Methods |
        """
        return list(self.METHODS)

    @keyword("Generate Payment Intent")
    def generate_payment_intent(
        self,
        amount=None,
        currency="SAR",
        method=None,
        status=None,
        customer_id=None,
        description=None,
        three_ds_required=None,
    ):
        """Generates a payment intent dictionary.

        Returns keys: payment_intent_id, client_secret, amount, currency, method,
        status, customer_id, description, three_ds_required, created_at, metadata.

        Arguments:
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``currency`` (default ``'SAR'``): ISO currency code override (for example ``SAR``).
        - ``method`` (default ``None``): Optional method value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``customer_id`` (default ``None``): Optional customer identifier; generated when omitted.
        - ``description`` (default ``None``): Optional description text override.
        - ``three_ds_required`` (default ``None``): Optional three ds required value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``payment_intent_id``, ``client_secret``, ``amount``, ``currency``, ``method``, ``status``, ``customer_id``, ``description``, ``three_ds_required``, ``created_at``, ``metadata``, ``environment``, ``order_id``.

        Example:
        | ${result}= | Generate Payment Intent |
        """
        amount = round(float(amount), 2) if amount is not None else round(random.uniform(5, 2500), 2)
        method = method or random.choice(self.METHODS)
        status = status or random.choice(self.STATUSES)
        intent_id = f"pi_{secrets.token_hex(8)}"
        needs_3ds = bool(three_ds_required) if three_ds_required is not None else (random.random() < 0.3)
        return {
            "payment_intent_id": intent_id,
            "client_secret": f"{intent_id}_secret_{secrets.token_hex(12)}",
            "amount": amount,
            "currency": currency,
            "method": method,
            "status": status,
            "customer_id": customer_id or f"cus_{secrets.token_hex(5)}",
            "description": description or random.choice(["Order payment", "Subscription renewal", "Booking deposit", "Wallet top-up"]),
            "three_ds_required": needs_3ds,
            "created_at": self._iso(self._now()),
            "metadata": {"environment": "test", "order_id": f"ORD-{random.randint(100000, 999999)}"},
        }

    @keyword("Generate Payment Transaction")
    def generate_payment_transaction(self, payment_intent=None, method=None):
        """Generates a completed/attempted payment transaction for an intent.

        Arguments:
        - ``payment_intent`` (default ``None``): Optional payment intent value; the default or a generated value is used when omitted.
        - ``method`` (default ``None``): Optional method value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``transaction_id``, ``payment_intent_id``, ``amount``, ``fee_amount``, ``net_amount``, ``currency``, ``method``, ``brand``, ``last4``, ``status``, ``authorization_code``, ``captured_at``.

        Example:
        | ${result}= | Generate Payment Transaction |
        """
        intent = payment_intent or self.generate_payment_intent()
        amount = round(float(intent.get("amount", 0.0)), 2)
        fee = round(amount * 0.029 + 1.0, 2)
        method = method or intent.get("method", random.choice(self.METHODS))
        succeeded = random.random() < 0.82
        return {
            "transaction_id": f"txn_{secrets.token_hex(8)}",
            "payment_intent_id": intent.get("payment_intent_id"),
            "amount": amount,
            "fee_amount": fee,
            "net_amount": round(amount - fee, 2),
            "currency": intent.get("currency", "SAR"),
            "method": method,
            "brand": random.choice(self.BRANDS),
            "last4": f"{random.randint(0, 9999):04d}",
            "status": "succeeded" if succeeded else random.choice(["failed", "processing"]),
            "authorization_code": f"{random.randint(100000, 999999)}" if succeeded else None,
            "captured_at": self._iso(self._now()) if succeeded else None,
        }

    @keyword("Generate Refund")
    def generate_refund(self, transaction=None, amount=None, reason=None, status=None):
        """Generates a refund request/result for a payment transaction.

        Arguments:
        - ``transaction`` (default ``None``): Optional transaction value; the default or a generated value is used when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``reason`` (default ``None``): Optional reason value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``refund_id``, ``transaction_id``, ``payment_intent_id``, ``amount``, ``currency``, ``reason``, ``status``, ``is_partial``, ``created_at``.

        Example:
        | ${result}= | Generate Refund |
        """
        transaction = transaction or self.generate_payment_transaction()
        max_amount = float(transaction.get("amount", 100.0))
        refund_amount = round(float(amount), 2) if amount is not None else round(random.uniform(1, max(1.0, max_amount)), 2)
        return {
            "refund_id": f"re_{secrets.token_hex(8)}",
            "transaction_id": transaction.get("transaction_id"),
            "payment_intent_id": transaction.get("payment_intent_id"),
            "amount": refund_amount,
            "currency": transaction.get("currency", "SAR"),
            "reason": reason or random.choice(self.REFUND_REASONS),
            "status": status or random.choice(["pending", "succeeded", "succeeded", "failed"]),
            "is_partial": refund_amount < max_amount,
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Chargeback")
    def generate_chargeback(self, transaction=None, amount=None, reason=None, status=None):
        """Generates a chargeback/dispute record.

        Arguments:
        - ``transaction`` (default ``None``): Optional transaction value; the default or a generated value is used when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``reason`` (default ``None``): Optional reason value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``chargeback_id``, ``transaction_id``, ``payment_intent_id``, ``amount``, ``currency``, ``reason``, ``status``, ``opened_at``, ``response_due_date``.

        Example:
        | ${result}= | Generate Chargeback |
        """
        transaction = transaction or self.generate_payment_transaction()
        opened = self._now() - timedelta(days=random.randint(1, 20))
        return {
            "chargeback_id": f"cb_{secrets.token_hex(8)}",
            "transaction_id": transaction.get("transaction_id"),
            "payment_intent_id": transaction.get("payment_intent_id"),
            "amount": round(float(amount), 2) if amount is not None else round(float(transaction.get("amount", 100.0)), 2),
            "currency": transaction.get("currency", "SAR"),
            "reason": reason or random.choice(self.CHARGEBACK_REASONS),
            "status": status or random.choice(["open", "under_review", "won", "lost"]),
            "opened_at": self._iso(opened),
            "response_due_date": (opened + timedelta(days=7)).date().isoformat(),
        }

    @keyword("Generate Payout")
    def generate_payout(self, amount=None, currency="SAR", status=None, destination_last4=None):
        """Generates a merchant payout record.

        Arguments:
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``currency`` (default ``'SAR'``): ISO currency code override (for example ``SAR``).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``destination_last4`` (default ``None``): Optional destination last4 value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``payout_id``, ``amount``, ``currency``, ``status``, ``method``, ``destination_last4``, ``arrival_date``, ``created_at``.

        Example:
        | ${result}= | Generate Payout |
        """
        return {
            "payout_id": f"po_{secrets.token_hex(8)}",
            "amount": round(float(amount), 2) if amount is not None else round(random.uniform(100, 25000), 2),
            "currency": currency,
            "status": status or random.choice(self.PAYOUT_STATUSES),
            "method": random.choice(["bank_transfer", "wallet"]),
            "destination_last4": destination_last4 or f"{random.randint(0, 9999):04d}",
            "arrival_date": (date.today() + timedelta(days=random.randint(1, 3))).isoformat(),
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Settlement Report")
    def generate_settlement_report(
        self,
        merchant_id=None,
        currency="SAR",
        transaction_count=None,
    ):
        """Generates a settlement report with internally consistent totals.

        Arguments:
        - ``merchant_id`` (default ``None``): Optional merchant identifier; generated when omitted.
        - ``currency`` (default ``'SAR'``): ISO currency code override (for example ``SAR``).
        - ``transaction_count`` (default ``None``): Optional number of transaction items; randomized when omitted.

        Returns:
        Dictionary with keys: ``report_id``, ``merchant_id``, ``period_start``, ``period_end``, ``currency``, ``transaction_count``, ``gross_amount``, ``refund_amount``, ``fee_amount``, ``net_amount``, ``generated_at``.

        Example:
        | ${result}= | Generate Settlement Report |
        """
        count = int(transaction_count) if transaction_count is not None else random.randint(5, 60)
        gross = round(random.uniform(1000, 100000), 2)
        refunds = round(gross * random.uniform(0.0, 0.12), 2)
        fees = round(gross * random.uniform(0.015, 0.035), 2)
        end = date.today()
        start = end - timedelta(days=1)
        return {
            "report_id": f"set_{secrets.token_hex(6)}",
            "merchant_id": merchant_id or f"mer_{secrets.token_hex(5)}",
            "period_start": start.isoformat(),
            "period_end": end.isoformat(),
            "currency": currency,
            "transaction_count": count,
            "gross_amount": gross,
            "refund_amount": refunds,
            "fee_amount": fees,
            "net_amount": round(gross - refunds - fees, 2),
            "generated_at": self._iso(self._now()),
        }

    @keyword("Generate Three DS Challenge")
    def generate_three_ds_challenge(self, payment_intent=None, status=None):
        """Generates a 3-D Secure authentication/challenge result.

        Arguments:
        - ``payment_intent`` (default ``None``): Optional payment intent value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``challenge_id``, ``payment_intent_id``, ``version``, ``status``, ``eci``, ``cavv``, ``xid``, ``completed_at``.

        Example:
        | ${result}= | Generate Three DS Challenge |
        """
        intent = payment_intent or self.generate_payment_intent()
        status = status or random.choice(["challenge_required", "authenticated", "authenticated", "failed"])
        return {
            "challenge_id": f"3ds_{secrets.token_hex(6)}",
            "payment_intent_id": intent.get("payment_intent_id"),
            "version": "2.2.0",
            "status": status,
            "eci": random.choice(["05", "06", "07"]),
            "cavv": secrets.token_hex(14) if status == "authenticated" else None,
            "xid": secrets.token_hex(10),
            "completed_at": self._iso(self._now()) if status in ("authenticated", "failed") else None,
        }

    @keyword("Generate Payment Batch")
    def generate_payment_batch(self, count=3, currency="SAR"):
        """Generates a list of payment intents.

        Arguments:
        - ``count`` (default ``3``): Number of items to generate or process.
        - ``currency`` (default ``'SAR'``): ISO currency code override (for example ``SAR``).

        Returns:
        List of generated values.

        Example:
        | ${result}= | Generate Payment Batch |
        """
        return [
            self.generate_payment_intent(currency=currency)
            for _ in range(int(count))
        ]
