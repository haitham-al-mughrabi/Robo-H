import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ProcurementDataGenerator:
    """
    Robot Framework library for procurement test data: suppliers, purchase
    requisitions, RFQs, supplier bids, purchase orders and scorecards.

    Examples:
    | ${supplier}= | Generate Supplier |
    | ${rfq}= | Generate RFQ |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CATEGORIES = ["IT Equipment", "Office Supplies", "Construction Materials", "Medical Supplies", "Logistics Services", "Catering", "Security Services", "Software Licenses"]
    SUPPLIER_STATUSES = ["active", "active", "approved", "pending_approval", "suspended", "blacklisted"]
    REQUISITION_STATUSES = ["draft", "submitted", "approved", "rejected", "converted_to_po", "cancelled"]
    RFQ_STATUSES = ["draft", "published", "receiving_bids", "evaluating", "awarded", "cancelled"]
    PO_STATUSES = ["issued", "acknowledged", "partially_received", "received", "closed", "cancelled"]
    PAYMENT_TERMS = ["Net 15", "Net 30", "Net 45", "Net 60", "Advance Payment", "COD"]
    SUPPLIERS = [
        "Al Noor Trading Co.", "Gulf Tech Supplies", "Desert Logistics", "Saudi Office Solutions",
        "Riyadh Medical Supplies", "Modern Construction Materials", "Elite Catering Services",
        "SecureGuard Services", "CloudPro Licensing",
    ]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Procurement Categories")
    def get_procurement_categories(self):
        """Returns supported procurement spend categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Procurement Categories |
        """
        return list(self.CATEGORIES)

    @keyword("Get Payment Terms")
    def get_payment_terms(self):
        """Returns supported supplier payment terms.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Payment Terms |
        """
        return list(self.PAYMENT_TERMS)

    @keyword("Generate Supplier")
    def generate_supplier(self, name=None, category=None, status=None):
        """Generates a supplier master-data record.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``supplier_id``, ``name``, ``category``, ``status``, ``contact_name``, ``email``, ``phone``, ``tax_id``, ``payment_terms``, ``rating``, ``on_time_delivery_percent``, ``city``, ``created_at``.

        Example:
        | ${result}= | Generate Supplier |
        """
        category = category or random.choice(self.CATEGORIES)
        return {
            "supplier_id": f"sup_{secrets.token_hex(5)}",
            "name": name or random.choice(self.SUPPLIERS),
            "category": category,
            "status": status or random.choice(self.SUPPLIER_STATUSES),
            "contact_name": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "email": f"supplier_{secrets.token_hex(3)}@example.com",
            "phone": f"+966{random.randint(11, 59)}{random.randint(1000000, 9999999)}",
            "tax_id": f"VAT{random.randint(300000000000, 399999999999)}",
            "payment_terms": random.choice(self.PAYMENT_TERMS),
            "rating": round(random.uniform(2.5, 5.0), 1),
            "on_time_delivery_percent": round(random.uniform(60, 100), 1),
            "city": random.choice(["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(30, 1500))),
        }

    @keyword("Generate Purchase Requisition")
    def generate_purchase_requisition(
        self,
        category=None,
        item_count=None,
        status=None,
        requester=None,
    ):
        """Generates a purchase requisition with item lines and estimated total.

        Arguments:
        - ``category`` (default ``None``): Category value override.
        - ``item_count`` (default ``None``): Optional number of item items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``requester`` (default ``None``): Optional requester value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``requisition_id``, ``title``, ``category``, ``requester``, ``department``, ``status``, ``priority``, ``items``, ``item_count``, ``estimated_total``, ``currency``, ``needed_by``, ``created_at``.

        Example:
        | ${result}= | Generate Purchase Requisition |
        """
        category = category or random.choice(self.CATEGORIES)
        count = int(item_count) if item_count is not None else random.randint(1, 5)
        items = []
        total = 0.0
        for index in range(count):
            qty = random.randint(1, 100)
            unit_cost = round(random.uniform(20, 12000), 2)
            line_total = round(qty * unit_cost, 2)
            total += line_total
            items.append(
                {
                    "line": index + 1,
                    "description": f"{category} item {random.randint(100, 999)}",
                    "quantity": qty,
                    "unit_cost": unit_cost,
                    "line_total": line_total,
                }
            )
        created = self._now() - timedelta(days=random.randint(0, 20))
        return {
            "requisition_id": f"pr_{secrets.token_hex(5)}",
            "title": f"{category} purchase request",
            "category": category,
            "requester": requester or f"emp_{secrets.token_hex(3)}",
            "department": random.choice(["IT", "Operations", "Finance", "HR", "Facilities", "Projects"]),
            "status": status or random.choice(self.REQUISITION_STATUSES),
            "priority": random.choice(["low", "normal", "normal", "high", "urgent"]),
            "items": items,
            "item_count": count,
            "estimated_total": round(total, 2),
            "currency": "SAR",
            "needed_by": (date.today() + timedelta(days=random.randint(3, 60))).isoformat(),
            "created_at": self._iso(created),
        }

    @keyword("Generate RFQ")
    def generate_rfq(self, category=None, status=None, supplier_count=None):
        """Generates a request for quotation with invited suppliers.

        Arguments:
        - ``category`` (default ``None``): Category value override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``supplier_count`` (default ``None``): Optional number of supplier items; randomized when omitted.

        Returns:
        Dictionary with keys: ``rfq_id``, ``rfq_number``, ``title``, ``category``, ``status``, ``buyer``, ``invited_suppliers``, ``issued_date``, ``closing_date``, ``estimated_budget``, ``currency``.

        Example:
        | ${result}= | Generate RFQ |
        """
        category = category or random.choice(self.CATEGORIES)
        count = int(supplier_count) if supplier_count is not None else random.randint(2, 5)
        suppliers = [self.generate_supplier(category=category) for _ in range(count)]
        issued = date.today() - timedelta(days=random.randint(0, 10))
        return {
            "rfq_id": f"rfq_{secrets.token_hex(5)}",
            "rfq_number": f"RFQ-{date.today().year}-{random.randint(1000, 9999)}",
            "title": f"{category} supply RFQ",
            "category": category,
            "status": status or random.choice(self.RFQ_STATUSES),
            "buyer": f"emp_{secrets.token_hex(3)}",
            "invited_suppliers": [supplier["supplier_id"] for supplier in suppliers],
            "issued_date": issued.isoformat(),
            "closing_date": (issued + timedelta(days=random.randint(7, 30))).isoformat(),
            "estimated_budget": round(random.uniform(10000, 1500000), 2),
            "currency": "SAR",
        }

    @keyword("Generate Supplier Bid")
    def generate_supplier_bid(self, rfq=None, supplier=None, amount=None):
        """Generates a supplier quotation/bid against an RFQ.

        Arguments:
        - ``rfq`` (default ``None``): Optional rfq value; the default or a generated value is used when omitted.
        - ``supplier`` (default ``None``): Optional supplier value; the default or a generated value is used when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).

        Returns:
        Dictionary with keys: ``bid_id``, ``rfq_id``, ``supplier_id``, ``supplier_name``, ``amount``, ``currency``, ``lead_time_days``, ``validity_days``, ``payment_terms``, ``status``, ``submitted_at``, ``notes``.

        Example:
        | ${result}= | Generate Supplier Bid |
        """
        rfq = rfq or self.generate_rfq()
        supplier = supplier or self.generate_supplier(category=rfq.get("category"))
        budget = float(rfq.get("estimated_budget", 100000.0))
        amount = round(float(amount), 2) if amount is not None else round(budget * random.uniform(0.72, 1.18), 2)
        return {
            "bid_id": f"bid_{secrets.token_hex(5)}",
            "rfq_id": rfq.get("rfq_id"),
            "supplier_id": supplier.get("supplier_id"),
            "supplier_name": supplier.get("name"),
            "amount": amount,
            "currency": rfq.get("currency", "SAR"),
            "lead_time_days": random.randint(3, 90),
            "validity_days": random.choice([30, 60, 90]),
            "payment_terms": supplier.get("payment_terms", random.choice(self.PAYMENT_TERMS)),
            "status": random.choice(["submitted", "submitted", "shortlisted", "rejected", "awarded"]),
            "submitted_at": self._iso(self._now()),
            "notes": random.choice(["Compliant with specifications", "Partial compliance", "Discount offered for bulk order"]),
        }

    @keyword("Generate Procurement Purchase Order")
    def generate_procurement_purchase_order(self, bid=None, status=None):
        """Generates a purchase order from an awarded bid (or random values).

        Arguments:
        - ``bid`` (default ``None``): Optional bid value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``purchase_order_id``, ``po_number``, ``supplier_id``, ``supplier_name``, ``amount``, ``currency``, ``status``, ``payment_terms``, ``issued_date``, ``expected_delivery_date``, ``buyer``, ``created_at``.

        Example:
        | ${result}= | Generate Procurement Purchase Order |
        """
        bid = bid or self.generate_supplier_bid()
        issued = date.today() - timedelta(days=random.randint(0, 15))
        return {
            "purchase_order_id": f"po_{secrets.token_hex(5)}",
            "po_number": f"PO-{date.today().year}-{random.randint(10000, 99999)}",
            "supplier_id": bid.get("supplier_id"),
            "supplier_name": bid.get("supplier_name"),
            "amount": round(float(bid.get("amount", 50000.0)), 2),
            "currency": bid.get("currency", "SAR"),
            "status": status or random.choice(self.PO_STATUSES),
            "payment_terms": bid.get("payment_terms", "Net 30"),
            "issued_date": issued.isoformat(),
            "expected_delivery_date": (issued + timedelta(days=random.randint(5, 60))).isoformat(),
            "buyer": f"emp_{secrets.token_hex(3)}",
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Supplier Scorecard")
    def generate_supplier_scorecard(self, supplier=None):
        """Generates a supplier performance scorecard with weighted overall score.

        Arguments:
        - ``supplier`` (default ``None``): Optional supplier value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``scorecard_id``, ``supplier_id``, ``supplier_name``, ``period``, ``quality_score``, ``delivery_score``, ``cost_score``, ``responsiveness_score``, ``overall_score``, ``rating``, ``evaluated_at``.

        Example:
        | ${result}= | Generate Supplier Scorecard |
        """
        supplier = supplier or self.generate_supplier()
        quality = round(random.uniform(55, 100), 1)
        delivery = round(random.uniform(50, 100), 1)
        cost = round(random.uniform(55, 100), 1)
        responsiveness = round(random.uniform(50, 100), 1)
        overall = round(quality * 0.35 + delivery * 0.30 + cost * 0.20 + responsiveness * 0.15, 1)
        return {
            "scorecard_id": f"scc_{secrets.token_hex(4)}",
            "supplier_id": supplier.get("supplier_id"),
            "supplier_name": supplier.get("name"),
            "period": f"{date.today().year}-Q{(date.today().month - 1) // 3 + 1}",
            "quality_score": quality,
            "delivery_score": delivery,
            "cost_score": cost,
            "responsiveness_score": responsiveness,
            "overall_score": overall,
            "rating": "A" if overall >= 90 else ("B" if overall >= 80 else ("C" if overall >= 65 else "D")),
            "evaluated_at": self._iso(self._now()),
        }
