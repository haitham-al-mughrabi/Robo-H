import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PaymentGatewayDataGenerator:
    """
    Robot Framework library for payment-gateway test data: gateways, merchants,
    payment intents, refunds, settlements, webhooks, disputes, payouts and
    invoices.

    Every generator is dynamic, reconciles fees and totals from related records
    and accepts optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${gateway}= | Generate Payment Gateway | gateway_name=HyperPay |
    | ${merchant}= | Generate Merchant | gateway=${gateway} |
    | ${intent}= | Generate Gateway Payment Intent | amount=250 | currency=SAR |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    GATEWAYS = ["MadaPay", "STC Pay Gateway", "HyperPay", "Tap Payments", "PayTabs", "Stripe", "Adyen", "Checkout.com", "Moyasar", "Neoleap"]
    PAYMENT_METHODS = ["Mada", "Visa", "Mastercard", "Apple Pay", "STC Pay", "Bank Transfer", "Wallet", "Tabby", "Tamara"]
    CURRENCIES = ["SAR", "USD", "AED", "EUR", "GBP", "KWD", "QAR"]
    MERCHANT_CATEGORIES = ["E-commerce", "Retail", "Food Delivery", "Travel", "Education", "Healthcare", "SaaS", "Marketplace", "Government", "Telecom"]
    TRANSACTION_STATUSES = ["initiated", "pending", "authorized", "captured", "captured", "failed", "cancelled", "expired", "refunded"]
    DISPUTE_REASONS = ["Fraudulent", "Product not received", "Product unacceptable", "Duplicate charge", "Subscription canceled", "Credit not processed"]
    WEBHOOK_EVENTS = ["payment_intent.created", "payment_intent.succeeded", "payment_intent.failed", "charge.refunded", "dispute.created", "payout.paid", "invoice.paid"]
    ENVIRONMENTS = ["sandbox", "production", "staging"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    MERCHANT_NAMES = ["Souq Digital", "FastCart", "Nour Market", "Desert Electronics", "Gulf Travel", "Riyadh Store", "Saudi Cloud", "QuickPay Merchant"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(PaymentGatewayDataGenerator.FIRST_NAMES)} {random.choice(PaymentGatewayDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict):
                raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record

    def _date_from_days(self, days_from_now):
        base = self._now().date()
        return base + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 14)))

    @keyword("Get Payment Gateway Names")
    def get_payment_gateway_names(self):
        """Returns supported payment gateway names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Payment Gateway Names |
        """
        return list(self.GATEWAYS)

    @keyword("Get Gateway Payment Methods")
    def get_gateway_payment_methods(self):
        """Returns supported payment methods.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Gateway Payment Methods |
        """
        return list(self.PAYMENT_METHODS)

    @keyword("Generate Payment Gateway")
    def generate_payment_gateway(self, gateway_name=None, environment=None, status=None, overrides=None):
        """Generates a payment gateway configuration with methods, fees, limits and features.

        Arguments:
        - ``gateway_name`` (default ``None``): Optional gateway name override; a realistic value is chosen when omitted.
        - ``environment`` (default ``None``): Optional environment value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``gateway_id``, ``gateway_name``, ``display_name``, ``environment``, ``region``, ``supported_currencies``, ``payment_methods``, ``card_fee_percent``, ``fixed_fee``, ``settlement_cycle_days``, ``min_transaction_amount``, ``max_transaction_amount``, ``supports_3ds``, ``supports_refunds``, ``supports_partial_refunds``, ``supports_recurring``, ``supports_payouts``, ``api_base_url``, ``dashboard_url``, ``webhook_events``, ``rate_limit_per_minute``, ``uptime_percent``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Payment Gateway |
        """
        gateway_name = gateway_name or random.choice(self.GATEWAYS)
        environment = environment or random.choice(self.ENVIRONMENTS)
        record = {
            "gateway_id": f"pgw_{secrets.token_hex(4)}",
            "gateway_name": gateway_name,
            "display_name": f"{gateway_name} {environment}",
            "environment": environment,
            "region": random.choice(["Saudi Arabia", "GCC", "MENA", "Global"]),
            "supported_currencies": random.sample(self.CURRENCIES, k=random.randint(2, 6)),
            "payment_methods": random.sample(self.PAYMENT_METHODS, k=random.randint(3, 8)),
            "card_fee_percent": round(random.uniform(1.2, 3.2), 2),
            "fixed_fee": round(random.uniform(1.0, 3.5), 2),
            "settlement_cycle_days": random.choice([1, 2, 3, 5, 7, 14]),
            "min_transaction_amount": random.choice([1, 5, 10, 20]),
            "max_transaction_amount": random.choice([5000, 20000, 50000, 100000]),
            "supports_3ds": random.choice([True, True, True, False]),
            "supports_refunds": True,
            "supports_partial_refunds": True,
            "supports_recurring": random.choice([True, True, False]),
            "supports_payouts": random.choice([True, True, False]),
            "api_base_url": f"https://api.{gateway_name.lower().replace(' ', '')}.example/v{random.choice([1, 2, 3])}",
            "dashboard_url": f"https://dashboard.{gateway_name.lower().replace(' ', '')}.example",
            "webhook_events": random.sample(self.WEBHOOK_EVENTS, k=random.randint(4, min(8, len(self.WEBHOOK_EVENTS)))),
            "rate_limit_per_minute": random.choice([60, 120, 300, 600, 1000]),
            "uptime_percent": round(random.uniform(99.5, 99.99), 2),
            "status": status or random.choice(["active", "active", "active", "beta", "maintenance", "disabled"]),
            "notes": random.choice(["", "Supports Mada", "Fraud rules enabled", "24-hour settlement", "Requires merchant KYB"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Merchant")
    def generate_merchant(self, gateway=None, merchant_name=None, category=None, status=None, overrides=None):
        """Generates a merchant account with fees, limits, settlement cycle and API keys.

        Arguments:
        - ``gateway`` (default ``None``): Optional gateway value; the default or a generated value is used when omitted.
        - ``merchant_name`` (default ``None``): Optional merchant name override; a realistic value is chosen when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``merchant_id``, ``merchant_code``, ``gateway_id``, ``gateway_name``, ``merchant_name``, ``category``, ``contact_name``, ``email``, ``phone``, ``city``, ``country``, ``commercial_registration``, ``vat_number``, ``iban_masked``, ``fee_percent``, ``fixed_fee``, ``settlement_cycle_days``, ``daily_limit``, ``monthly_limit``, ``api_key_masked``, ``webhook_url``, ``environment``, ``onboarding_date``, ``risk_level``, ``gateway``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Merchant |
        """
        gateway = gateway or self.generate_payment_gateway()
        merchant_name = merchant_name or f"{random.choice(self.MERCHANT_NAMES)} {random.randint(10, 99)}"
        category = category or random.choice(self.MERCHANT_CATEGORIES)
        fee_pct = float(gateway.get("card_fee_percent", 2.5))
        record = {
            "merchant_id": f"pmr_{secrets.token_hex(4)}",
            "merchant_code": f"MRC-{random.randint(100000, 999999)}",
            "gateway_id": gateway.get("gateway_id"),
            "gateway_name": gateway.get("gateway_name"),
            "merchant_name": merchant_name,
            "category": category,
            "contact_name": self._person(),
            "email": f"finance_{secrets.token_hex(3)}@merchant.example.sa",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "city": random.choice(self.CITIES),
            "country": "Saudi Arabia",
            "commercial_registration": f"CR-{random.randint(1000000000, 9999999999)}",
            "vat_number": f"3{random.randint(10000000000000, 99999999999999)}",
            "iban_masked": f"SA**{random.randint(1000, 9999)}****{random.randint(1000, 9999)}",
            "fee_percent": round(fee_pct, 2),
            "fixed_fee": float(gateway.get("fixed_fee", 2.0)),
            "settlement_cycle_days": int(gateway.get("settlement_cycle_days", 2)),
            "daily_limit": random.choice([50000, 100000, 250000, 500000, 1000000]),
            "monthly_limit": random.choice([1000000, 2500000, 5000000, 10000000]),
            "api_key_masked": f"pk_{random.choice(['test', 'live'])}_****{secrets.token_hex(3)}",
            "webhook_url": f"https://merchant.example.sa/webhooks/payments",
            "environment": gateway.get("environment", "sandbox"),
            "onboarding_date": (self._now().date() - timedelta(days=random.randint(30, 1200))).isoformat(),
            "risk_level": random.choice(["Low", "Low", "Medium", "High"]),
            "gateway": gateway,
            "currency": random.choice(gateway.get("supported_currencies", ["SAR"])),
            "status": status or random.choice(["active", "active", "active", "under_review", "restricted", "suspended", "closed"]),
            "notes": random.choice(["", "KYB verified", "High volume account", "Requires additional docs"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Gateway Payment Intent")
    def generate_gateway_payment_intent(self, gateway=None, merchant=None, amount=None, currency=None, payment_method=None, status=None, overrides=None):
        """Generates a payment intent with amount, fee, net amount, auth details and status.

        Arguments:
        - ``gateway`` (default ``None``): Optional gateway value; the default or a generated value is used when omitted.
        - ``merchant`` (default ``None``): Optional merchant value; the default or a generated value is used when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``currency`` (default ``None``): ISO currency code override (for example ``SAR``).
        - ``payment_method`` (default ``None``): Optional payment method value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``intent_id``, ``client_secret``, ``reference``, ``gateway_id``, ``gateway_name``, ``merchant_id``, ``merchant_name``, ``amount``, ``currency``, ``payment_method``, ``capture_method``, ``authentication_required``, ``three_ds_version``, ``fee_percent``, ``fee_fixed``, ``fee_amount``, ``net_amount``, ``risk_score``, ``risk_level``, ``card_last4``, ``card_brand``, ``customer_email``, ``customer_name``, ``description``, ``created_at``, ``expires_at``, ``gateway``, ``merchant``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Gateway Payment Intent |
        """
        gateway = gateway or self.generate_payment_gateway()
        merchant = merchant or self.generate_merchant(gateway=gateway)
        currency = currency or merchant.get("currency", "SAR")
        total = round(float(amount) if amount is not None else random.uniform(10, 5000), 2)
        fee_pct = float(merchant.get("fee_percent", gateway.get("card_fee_percent", 2.5)))
        fixed = float(merchant.get("fixed_fee", gateway.get("fixed_fee", 2.0)))
        fee = round(total * fee_pct / 100.0 + fixed, 2)
        net = round(total - fee, 2)
        status = status or random.choice(self.TRANSACTION_STATUSES)
        created = self._now() - timedelta(minutes=random.randint(1, 500))
        record = {
            "intent_id": f"pi_{secrets.token_hex(8)}",
            "client_secret": f"pi_{secrets.token_hex(4)}_secret_{secrets.token_hex(6)}",
            "reference": f"ORD-{random.randint(100000, 999999)}",
            "gateway_id": gateway.get("gateway_id"),
            "gateway_name": gateway.get("gateway_name"),
            "merchant_id": merchant.get("merchant_id"),
            "merchant_name": merchant.get("merchant_name"),
            "amount": total,
            "currency": currency,
            "payment_method": payment_method or random.choice(gateway.get("payment_methods", self.PAYMENT_METHODS)),
            "capture_method": random.choice(["automatic", "manual"]),
            "authentication_required": random.choice([True, False]),
            "three_ds_version": random.choice(["2.1.0", "2.2.0", "none"]),
            "fee_percent": fee_pct,
            "fee_fixed": fixed,
            "fee_amount": fee,
            "net_amount": net,
            "risk_score": random.randint(0, 100),
            "risk_level": random.choice(["low", "low", "low", "medium", "high"]),
            "card_last4": f"{random.randint(1000, 9999)}",
            "card_brand": random.choice(["mada", "visa", "mastercard", "amex"]),
            "customer_email": f"customer_{random.randint(100, 9999)}@example.sa",
            "customer_name": self._person(),
            "description": random.choice(["Order payment", "Subscription renewal", "Booking deposit", "Online purchase", "Service fee"]),
            "created_at": self._iso(created),
            "expires_at": self._iso(created + timedelta(minutes=30)),
            "gateway": gateway,
            "merchant": merchant,
            "status": status,
            "notes": random.choice(["", "3DS completed", "Customer retried once", "Risk check passed", "Manual capture requested"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Payment Refund")
    def generate_payment_refund(self, intent=None, amount=None, reason=None, status=None, overrides=None):
        """Generates a full or partial refund linked to a payment intent.

        Arguments:
        - ``intent`` (default ``None``): Optional intent value; the default or a generated value is used when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``reason`` (default ``None``): Optional reason value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``refund_id``, ``intent_id``, ``merchant_id``, ``merchant_name``, ``original_amount``, ``refund_amount``, ``is_partial``, ``currency``, ``reason``, ``reason_note``, ``fee_returned``, ``net_amount``, ``created_at``, ``processed_at``, ``gateway_refund_ref``, ``intent``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Payment Refund |
        """
        intent = intent or self.generate_gateway_payment_intent()
        original = float(intent.get("amount", 0.0))
        refund_amount = round(float(amount) if amount is not None else (original if random.choice([True, False]) else original * random.uniform(0.2, 0.8)), 2)
        refund_amount = min(refund_amount, original)
        fee_returned = round(float(intent.get("fee_amount", 0.0)) * (refund_amount / original if original else 0.0), 2)
        record = {
            "refund_id": f"re_{secrets.token_hex(8)}",
            "intent_id": intent.get("intent_id"),
            "merchant_id": intent.get("merchant_id"),
            "merchant_name": intent.get("merchant_name"),
            "original_amount": original,
            "refund_amount": refund_amount,
            "is_partial": refund_amount < original,
            "currency": intent.get("currency", "SAR"),
            "reason": reason or random.choice(["customer_request", "duplicate", "fraudulent", "requested_by_customer", "product_not_received"]),
            "reason_note": random.choice(["Customer changed mind", "Duplicate order", "Cancelled booking", "Damaged item"]),
            "fee_returned": fee_returned,
            "net_amount": round(refund_amount - fee_returned, 2),
            "created_at": self._iso(self._now()),
            "processed_at": self._iso(self._now() + timedelta(minutes=random.randint(1, 120))),
            "gateway_refund_ref": f"rf_{secrets.token_hex(6)}",
            "intent": intent,
            "status": status or random.choice(["pending", "pending", "succeeded", "succeeded", "failed", "cancelled"]),
            "notes": random.choice(["", "Refund to original payment method", "Partial refund", "Customer notified"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Payment Settlement")
    def generate_payment_settlement(self, gateway=None, merchant=None, days_from_now=None, transaction_count=None, status=None, overrides=None):
        """Generates a settlement batch with transactions, fees, refunds and net payout.

        Arguments:
        - ``gateway`` (default ``None``): Optional gateway value; the default or a generated value is used when omitted.
        - ``merchant`` (default ``None``): Optional merchant value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``transaction_count`` (default ``None``): Optional number of transaction items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``settlement_id``, ``settlement_code``, ``gateway_id``, ``gateway_name``, ``merchant_id``, ``merchant_name``, ``period_start``, ``period_end``, ``settlement_date``, ``transaction_count``, ``gross_amount``, ``fee_percent``, ``fee_fixed``, ``total_fees``, ``refund_amount``, ``net_amount``, ``currency``, ``payout_due_date``, ``bank_account_masked``, ``gateway``, ``merchant``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Payment Settlement |
        """
        gateway = gateway or self.generate_payment_gateway()
        merchant = merchant or self.generate_merchant(gateway=gateway)
        day = self._date_from_days(days_from_now)
        count = int(transaction_count) if transaction_count is not None else random.randint(5, 500)
        avg = random.uniform(50, 450)
        gross = round(count * avg, 2)
        fee_pct = float(merchant.get("fee_percent", 2.5))
        fixed = float(merchant.get("fixed_fee", 2.0))
        fees = round(gross * fee_pct / 100.0 + count * fixed, 2)
        refunds = round(gross * random.uniform(0.0, 0.08), 2)
        net = round(gross - fees - refunds, 2)
        record = {
            "settlement_id": f"set_{secrets.token_hex(8)}",
            "settlement_code": f"STL-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "gateway_id": gateway.get("gateway_id"),
            "gateway_name": gateway.get("gateway_name"),
            "merchant_id": merchant.get("merchant_id"),
            "merchant_name": merchant.get("merchant_name"),
            "period_start": (day - timedelta(days=1)).isoformat(),
            "period_end": day.isoformat(),
            "settlement_date": day.isoformat(),
            "transaction_count": count,
            "gross_amount": gross,
            "fee_percent": fee_pct,
            "fee_fixed": fixed,
            "total_fees": fees,
            "refund_amount": refunds,
            "net_amount": net,
            "currency": merchant.get("currency", "SAR"),
            "payout_due_date": (day + timedelta(days=int(merchant.get("settlement_cycle_days", 2)))).isoformat(),
            "bank_account_masked": merchant.get("iban_masked"),
            "gateway": gateway,
            "merchant": merchant,
            "status": status or random.choice(["pending", "processing", "paid", "paid", "paid", "failed", "on_hold"]),
            "notes": random.choice(["", "Includes refunds", "Payout scheduled", "Batch balanced"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Payment Webhook")
    def generate_payment_webhook(self, gateway=None, intent=None, event_type=None, status=None, overrides=None):
        """Generates a payment webhook delivery with payload metadata and retries.

        Arguments:
        - ``gateway`` (default ``None``): Optional gateway value; the default or a generated value is used when omitted.
        - ``intent`` (default ``None``): Optional intent value; the default or a generated value is used when omitted.
        - ``event_type`` (default ``None``): Optional event type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``webhook_id``, ``event_id``, ``event_type``, ``gateway_id``, ``gateway_name``, ``intent_id``, ``merchant_id``, ``endpoint_url``, ``payload``, ``payload_size_bytes``, ``signature``, ``attempts``, ``last_attempt_at``, ``next_retry_at``, ``response_code``, ``latency_ms``, ``gateway``, ``intent``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Payment Webhook |
        """
        gateway = gateway or self.generate_payment_gateway()
        intent = intent or self.generate_gateway_payment_intent(gateway=gateway)
        event_type = event_type or random.choice(self.WEBHOOK_EVENTS)
        payload = {
            "id": f"evt_{secrets.token_hex(8)}",
            "type": event_type,
            "created": int(self._now().timestamp()),
            "data": {"intent_id": intent.get("intent_id"), "amount": intent.get("amount"), "currency": intent.get("currency"), "status": intent.get("status")},
        }
        record = {
            "webhook_id": f"whk_{secrets.token_hex(4)}",
            "event_id": payload["id"],
            "event_type": event_type,
            "gateway_id": gateway.get("gateway_id"),
            "gateway_name": gateway.get("gateway_name"),
            "intent_id": intent.get("intent_id"),
            "merchant_id": intent.get("merchant_id"),
            "endpoint_url": f"https://merchant.example.sa/webhooks/{event_type.replace('.', '/')}",
            "payload": payload,
            "payload_size_bytes": random.randint(300, 4000),
            "signature": f"sha256={secrets.token_hex(16)}",
            "attempts": random.randint(1, 6),
            "last_attempt_at": self._iso(self._now() - timedelta(minutes=random.randint(1, 240))),
            "next_retry_at": None if (status or "") in ("delivered", "succeeded") else self._iso(self._now() + timedelta(minutes=random.choice([5, 15, 60, 180]))),
            "response_code": random.choice([200, 200, 200, 204, 400, 401, 500, 503]),
            "latency_ms": random.randint(40, 2500),
            "gateway": gateway,
            "intent": intent,
            "status": status or random.choice(["pending", "delivered", "delivered", "failed", "retrying", "disabled"]),
            "notes": random.choice(["", "Signature verified", "Retry policy active", "Endpoint slow"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Payment Dispute")
    def generate_payment_dispute(self, intent=None, reason=None, amount=None, status=None, overrides=None):
        """Generates a payment dispute/chargeback with reason, evidence deadline and stage.

        Arguments:
        - ``intent`` (default ``None``): Optional intent value; the default or a generated value is used when omitted.
        - ``reason`` (default ``None``): Optional reason value; the default or a generated value is used when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``dispute_id``, ``case_number``, ``intent_id``, ``merchant_id``, ``merchant_name``, ``amount``, ``currency``, ``reason``, ``reason_code``, ``stage``, ``evidence_required``, ``evidence_due_date``, ``evidence_submitted``, ``created_date``, ``resolved_date``, ``liability``, ``fee``, ``intent``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Payment Dispute |
        """
        intent = intent or self.generate_gateway_payment_intent()
        original = float(intent.get("amount", 0.0))
        dispute_amount = round(float(amount) if amount is not None else original, 2)
        created = self._now().date()
        record = {
            "dispute_id": f"dp_{secrets.token_hex(6)}",
            "case_number": f"CB-{random.randint(100000, 999999)}",
            "intent_id": intent.get("intent_id"),
            "merchant_id": intent.get("merchant_id"),
            "merchant_name": intent.get("merchant_name"),
            "amount": min(dispute_amount, original),
            "currency": intent.get("currency", "SAR"),
            "reason": reason or random.choice(self.DISPUTE_REASONS),
            "reason_code": f"{random.choice(['10.4', '10.5', '13.1', '13.3', '13.6', '13.7'])}",
            "stage": random.choice(["inquiry", "chargeback", "pre_arbitration", "arbitration"]),
            "evidence_required": random.choice([True, True, False]),
            "evidence_due_date": (created + timedelta(days=random.randint(3, 14))).isoformat(),
            "evidence_submitted": random.choice([False, False, True]),
            "created_date": created.isoformat(),
            "resolved_date": None,
            "liability": random.choice(["merchant", "issuer", "pending"]),
            "fee": round(random.uniform(15, 100), 2),
            "intent": intent,
            "status": status or random.choice(["open", "open", "under_review", "won", "lost", "cancelled"]),
            "notes": random.choice(["", "Awaiting delivery proof", "Customer contacted", "Evidence uploaded", "Representment submitted"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Payment Payout")
    def generate_payment_payout(self, merchant=None, settlement=None, amount=None, status=None, overrides=None):
        """Generates a payout to a merchant bank account with fee and net amount.

        Arguments:
        - ``merchant`` (default ``None``): Optional merchant value; the default or a generated value is used when omitted.
        - ``settlement`` (default ``None``): Optional settlement value; the default or a generated value is used when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``payout_id``, ``payout_reference``, ``merchant_id``, ``merchant_name``, ``settlement_id``, ``amount``, ``fee``, ``net_amount``, ``currency``, ``bank_name``, ``account_masked``, ``payout_date``, ``arrival_date``, ``settlement``, ``merchant``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Payment Payout |
        """
        settlement = settlement or self.generate_payment_settlement(merchant=merchant)
        merchant = merchant or settlement.get("merchant")
        payout_amount = round(float(amount) if amount is not None else float(settlement.get("net_amount", 1000.0)), 2)
        fee = round(random.uniform(0, 15), 2)
        record = {
            "payout_id": f"po_{secrets.token_hex(8)}",
            "payout_reference": f"PAY-{random.randint(100000, 999999)}",
            "merchant_id": merchant.get("merchant_id") if merchant else settlement.get("merchant_id"),
            "merchant_name": merchant.get("merchant_name") if merchant else settlement.get("merchant_name"),
            "settlement_id": settlement.get("settlement_id"),
            "amount": payout_amount,
            "fee": fee,
            "net_amount": round(payout_amount - fee, 2),
            "currency": settlement.get("currency", "SAR"),
            "bank_name": random.choice(["Al Rajhi Bank", "SNB", "Riyad Bank", "SABB", "Alinma Bank", "Bank Albilad"]),
            "account_masked": merchant.get("iban_masked") if merchant else f"SA**{random.randint(1000, 9999)}****{random.randint(1000, 9999)}",
            "payout_date": self._date_from_days(random.choice([0, 1, 2, 3])).isoformat(),
            "arrival_date": self._date_from_days(random.choice([1, 2, 3])).isoformat(),
            "settlement": settlement,
            "merchant": merchant,
            "status": status or random.choice(["scheduled", "processing", "paid", "paid", "failed", "returned"]),
            "notes": random.choice(["", "Bank transfer", "Same-day payout", "Beneficiary name verified"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Payment Gateway Invoice")
    def generate_payment_gateway_invoice(self, merchant=None, settlement=None, gateway=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled gateway fee invoice from settlement records.

        Arguments:
        - ``merchant`` (default ``None``): Optional merchant value; the default or a generated value is used when omitted.
        - ``settlement`` (default ``None``): Optional settlement value; the default or a generated value is used when omitted.
        - ``gateway`` (default ``None``): Optional gateway value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``gateway_id``, ``gateway_name``, ``merchant_id``, ``merchant_name``, ``settlement_id``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``settlement``, ``merchant``, ``gateway``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Payment Gateway Invoice |
        """
        settlement = settlement or self.generate_payment_settlement(gateway=gateway, merchant=merchant)
        merchant = merchant or settlement.get("merchant")
        gateway = gateway or settlement.get("gateway") or self.generate_payment_gateway()
        items = [
            {"description": f"Processing fees - {settlement.get('transaction_count', 0)} transactions", "quantity": 1, "unit_price": float(settlement.get("total_fees", 0.0))},
        ]
        if float(settlement.get("refund_amount", 0.0)) > 0:
            items.append({"description": "Refund handling", "quantity": 1, "unit_price": float(settlement.get("refund_amount", 0.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"pgi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-PGW-{random.randint(100000, 999999)}",
            "gateway_id": gateway.get("gateway_id"),
            "gateway_name": gateway.get("gateway_name"),
            "merchant_id": merchant.get("merchant_id") if merchant else settlement.get("merchant_id"),
            "merchant_name": merchant.get("merchant_name") if merchant else settlement.get("merchant_name"),
            "settlement_id": settlement.get("settlement_id"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": settlement.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Bank Transfer", "Card", "Direct Debit"]),
            "settlement": settlement,
            "merchant": merchant,
            "gateway": gateway,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Gateway fees for settlement", "VAT 15%", "Paid from settlement"]),
        }
        return self._merge_overrides(record, overrides)
