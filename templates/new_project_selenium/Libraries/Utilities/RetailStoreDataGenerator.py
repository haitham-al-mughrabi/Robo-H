import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class RetailStoreDataGenerator:
    """
    Robot Framework library for retail-store/POS test data: stores, POS
    terminals, cashier shifts, receipts and store returns.

    Examples:
    | ${store}= | Generate Store |
    | ${receipt}= | Generate Receipt | store=${store} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    STORE_TYPES = ["Flagship", "Mall", "Airport", "Neighborhood", "Outlet"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina", "Abha", "Tabuk"]
    TENDERS = ["cash", "card", "mada", "apple_pay", "stc_pay", "gift_card"]
    RETURN_REASONS = ["damaged", "wrong_item", "not_as_described", "changed_mind", "late_delivery"]
    PRODUCTS = [
        ("Wireless Headphones", 299.0),
        ("Coffee Maker", 189.0),
        ("Running Shoes", 249.0),
        ("Smart Watch", 599.0),
        ("Backpack", 129.0),
        ("Water Bottle", 39.0),
        ("Phone Case", 49.0),
        ("Desk Lamp", 89.0),
    ]
    VAT_RATE = 15.0

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Store Types")
    def get_store_types(self):
        """Returns supported retail store types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Store Types |
        """
        return list(self.STORE_TYPES)

    @keyword("Get Payment Tenders")
    def get_payment_tenders(self):
        """Returns supported POS payment tenders.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Payment Tenders |
        """
        return list(self.TENDERS)

    @keyword("Generate Store")
    def generate_store(self, name=None, city=None, store_type=None):
        """Generates a retail store profile.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``store_type`` (default ``None``): Optional store type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``store_id``, ``name``, ``store_type``, ``city``, ``address``, ``phone``, ``manager``, ``opening_date``, ``status``, ``currency``.

        Example:
        | ${result}= | Generate Store |
        """
        city = city or random.choice(self.CITIES)
        store_type = store_type or random.choice(self.STORE_TYPES)
        if store_type not in self.STORE_TYPES:
            raise ValueError(f"Unsupported store_type '{store_type}'")
        return {
            "store_id": f"str_{secrets.token_hex(4)}",
            "name": name or f"{city} {store_type} Store {random.randint(1, 99)}",
            "store_type": store_type,
            "city": city,
            "address": f"{random.choice(['King Fahd Rd', 'Al Olaya St', 'Tahlia St', 'Corniche Rd'])} {random.randint(1, 999)}",
            "phone": f"+9665{''.join(random.choices('0123456789', k=8))}",
            "manager": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "opening_date": (date.today() - timedelta(days=random.randint(90, 2500))).isoformat(),
            "status": random.choice(["open", "open", "open", "closed_temporarily", "closed"]),
            "currency": "SAR",
        }

    @keyword("Generate POS Terminal")
    def generate_pos_terminal(self, store=None):
        """Generates a POS terminal assigned to a store.

        Arguments:
        - ``store`` (default ``None``): Optional store value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``terminal_id``, ``store_id``, ``terminal_code``, ``status``, ``software_version``, ``last_sync_at``.

        Example:
        | ${result}= | Generate POS Terminal |
        """
        store = store or self.generate_store()
        return {
            "terminal_id": f"pos_{secrets.token_hex(4)}",
            "store_id": store.get("store_id"),
            "terminal_code": f"{store.get('store_type', 'POS')[:3].upper()}-{random.randint(1, 99):02d}",
            "status": random.choice(["online", "online", "online", "offline", "maintenance"]),
            "software_version": f"{random.randint(1, 4)}.{random.randint(0, 9)}.{random.randint(0, 9)}",
            "last_sync_at": self._iso(self._now()),
        }

    @keyword("Generate Cashier Shift")
    def generate_cashier_shift(self, store=None, cashier_id=None, opened_at=None):
        """Generates a cashier shift with reconciled cash variance.

        Arguments:
        - ``store`` (default ``None``): Optional store value; the default or a generated value is used when omitted.
        - ``cashier_id`` (default ``None``): Optional cashier identifier; generated when omitted.
        - ``opened_at`` (default ``None``): Optional opened at value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``shift_id``, ``store_id``, ``cashier_id``, ``terminal_id``, ``opened_at``, ``closed_at``, ``opening_float``, ``cash_sales``, ``card_sales``, ``expected_cash``, ``counted_cash``, ``variance``, ``status``, ``currency``.

        Example:
        | ${result}= | Generate Cashier Shift |
        """
        store = store or self.generate_store()
        opened = opened_at or self._iso(self._now() - timedelta(hours=random.randint(2, 10)))
        opening_float = round(random.choice([200.0, 300.0, 500.0]), 2)
        cash_sales = round(random.uniform(100, 5000), 2)
        card_sales = round(random.uniform(200, 15000), 2)
        expected_cash = round(opening_float + cash_sales, 2)
        counted_cash = round(expected_cash + random.choice([0, 0, 0, 5, -5, 10, -10]), 2)
        return {
            "shift_id": f"shf_{secrets.token_hex(4)}",
            "store_id": store.get("store_id"),
            "cashier_id": cashier_id or f"emp_{secrets.token_hex(4)}",
            "terminal_id": f"pos_{secrets.token_hex(3)}",
            "opened_at": opened,
            "closed_at": self._iso(self._now()),
            "opening_float": opening_float,
            "cash_sales": cash_sales,
            "card_sales": card_sales,
            "expected_cash": expected_cash,
            "counted_cash": counted_cash,
            "variance": round(counted_cash - expected_cash, 2),
            "status": random.choice(["closed", "closed", "open"]),
            "currency": "SAR",
        }

    @keyword("Generate Receipt")
    def generate_receipt(self, store=None, item_count=None, tender=None):
        """Generates a POS receipt with consistent subtotal, VAT and total.

        Arguments:
        - ``store`` (default ``None``): Optional store value; the default or a generated value is used when omitted.
        - ``item_count`` (default ``None``): Optional number of item items; randomized when omitted.
        - ``tender`` (default ``None``): Optional tender value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``receipt_id``, ``store_id``, ``terminal_id``, ``cashier_id``, ``items``, ``item_count``, ``subtotal``, ``vat_rate``, ``vat_amount``, ``total``, ``currency``, ``tender``, ``amount_paid``, ``change_due``, ``issued_at``.

        Example:
        | ${result}= | Generate Receipt |
        """
        store = store or self.generate_store()
        count = int(item_count) if item_count is not None else random.randint(1, 5)
        items = []
        subtotal = 0.0
        for index in range(count):
            name, price = random.choice(self.PRODUCTS)
            quantity = random.randint(1, 3)
            line_total = round(price * quantity, 2)
            subtotal += line_total
            items.append(
                {
                    "line": index + 1,
                    "name": name,
                    "sku": f"SKU-{random.randint(10000, 99999)}",
                    "quantity": quantity,
                    "unit_price": price,
                    "line_total": line_total,
                }
            )
        subtotal = round(subtotal, 2)
        vat = round(subtotal * self.VAT_RATE / 100.0, 2)
        total = round(subtotal + vat, 2)
        tender = tender or random.choice(self.TENDERS)
        paid = total if tender != "cash" else float(random.choice([500, 1000, 2000]))
        return {
            "receipt_id": f"RCPT-{secrets.token_hex(4).upper()}",
            "store_id": store.get("store_id"),
            "terminal_id": f"pos_{secrets.token_hex(3)}",
            "cashier_id": f"emp_{secrets.token_hex(3)}",
            "items": items,
            "item_count": count,
            "subtotal": subtotal,
            "vat_rate": self.VAT_RATE,
            "vat_amount": vat,
            "total": total,
            "currency": "SAR",
            "tender": tender,
            "amount_paid": paid,
            "change_due": round(paid - total, 2) if tender == "cash" else 0.0,
            "issued_at": self._iso(self._now()),
        }

    @keyword("Generate Store Return")
    def generate_store_return(self, receipt=None, reason=None):
        """Generates a return/refund request for a receipt.

        Arguments:
        - ``receipt`` (default ``None``): Optional receipt value; the default or a generated value is used when omitted.
        - ``reason`` (default ``None``): Optional reason value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``return_id``, ``receipt_id``, ``store_id``, ``item_name``, ``refund_amount``, ``currency``, ``reason``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Store Return |
        """
        receipt = receipt or self.generate_receipt()
        item = random.choice(receipt.get("items", [{"name": "Item", "line_total": 100.0}]))
        refund = round(float(item.get("line_total", 100.0)), 2)
        return {
            "return_id": f"ret_{secrets.token_hex(4)}",
            "receipt_id": receipt.get("receipt_id"),
            "store_id": receipt.get("store_id"),
            "item_name": item.get("name"),
            "refund_amount": refund,
            "currency": receipt.get("currency", "SAR"),
            "reason": reason or random.choice(self.RETURN_REASONS),
            "status": random.choice(["requested", "approved", "refunded", "rejected"]),
            "created_at": self._iso(self._now()),
        }
