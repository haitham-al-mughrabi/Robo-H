import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class InventoryDataGenerator:
    """
    Robot Framework library for inventory/warehouse test data: stock items,
    bins, movements, low-stock alerts, purchase orders and cycle counts.

    Examples:
    | ${item}= | Generate Stock Item | category=Electronics |
    | ${po}= | Generate Purchase Order | ${item} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CATEGORIES = ["Electronics", "Accessories", "Home", "Fashion", "Grocery", "Sports", "Toys", "Beauty"]
    WAREHOUSES = ["RUH-01", "JED-02", "DMM-03", "MED-04"]
    MOVEMENT_TYPES = ["receipt", "issue", "transfer", "adjustment", "return"]
    PO_STATUSES = ["draft", "submitted", "approved", "received", "canceled"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    def _bin(self):
        return f"Z{random.randint(1, 9)}-A{random.randint(1, 20)}-B{random.randint(1, 8)}-{random.randint(1, 4):02d}"

    @keyword("Get Stock Categories")
    def get_stock_categories(self):
        """Returns supported inventory categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Stock Categories |
        """
        return list(self.CATEGORIES)

    @keyword("Get Warehouse Codes")
    def get_warehouse_codes(self):
        """Returns supported warehouse codes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Warehouse Codes |
        """
        return list(self.WAREHOUSES)

    @keyword("Get Movement Types")
    def get_movement_types(self):
        """Returns supported stock movement types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Movement Types |
        """
        return list(self.MOVEMENT_TYPES)

    @keyword("Generate Stock Item")
    def generate_stock_item(
        self,
        sku=None,
        category=None,
        quantity_on_hand=None,
        reorder_point=None,
        warehouse_code=None,
    ):
        """Generates an inventory stock item.

        Returns keys: item_id, sku, name, category, unit_cost, unit_price,
        currency, quantity_on_hand, reorder_point, warehouse_code, bin_location,
        status, updated_at.

        Arguments:
        - ``sku`` (default ``None``): Optional sku value; the default or a generated value is used when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``quantity_on_hand`` (default ``None``): Optional quantity on hand value; the default or a generated value is used when omitted.
        - ``reorder_point`` (default ``None``): Optional reorder point value; the default or a generated value is used when omitted.
        - ``warehouse_code`` (default ``None``): Optional warehouse code value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``item_id``, ``sku``, ``name``, ``category``, ``unit_cost``, ``unit_price``, ``currency``, ``quantity_on_hand``, ``reorder_point``, ``warehouse_code``, ``bin_location``, ``status``, ``updated_at``.

        Example:
        | ${result}= | Generate Stock Item |
        """
        category = category or random.choice(self.CATEGORIES)
        if category not in self.CATEGORIES:
            raise ValueError(f"Unsupported category '{category}'")
        sku = sku or f"SKU-{category[:3].upper()}-{random.randint(10000, 99999)}"
        cost = round(random.uniform(5, 950), 2)
        price = round(cost * random.uniform(1.2, 2.1), 2)
        qty = int(quantity_on_hand) if quantity_on_hand is not None else random.randint(0, 500)
        reorder = int(reorder_point) if reorder_point is not None else random.randint(5, 50)
        if qty == 0:
            status = "out_of_stock"
        elif qty <= reorder:
            status = "low_stock"
        else:
            status = "in_stock"
        return {
            "item_id": f"itm_{secrets.token_hex(5)}",
            "sku": sku,
            "name": f"{category[:-1] if category.endswith('s') else category} Item {random.randint(100, 999)}",
            "category": category,
            "unit_cost": cost,
            "unit_price": price,
            "currency": "SAR",
            "quantity_on_hand": qty,
            "reorder_point": reorder,
            "warehouse_code": warehouse_code or random.choice(self.WAREHOUSES),
            "bin_location": self._bin(),
            "status": status,
            "updated_at": self._iso(self._now()),
        }

    @keyword("Generate Warehouse Bin")
    def generate_warehouse_bin(self, warehouse_code=None, capacity=None):
        """Generates a warehouse bin with capacity and occupancy.

        Arguments:
        - ``warehouse_code`` (default ``None``): Optional warehouse code value; the default or a generated value is used when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.

        Returns:
        Dictionary with keys: ``bin_code``, ``warehouse_code``, ``zone``, ``capacity_units``, ``occupancy_units``, ``utilization_percent``, ``status``.

        Example:
        | ${result}= | Generate Warehouse Bin |
        """
        capacity = int(capacity) if capacity is not None else random.randint(50, 1000)
        occupancy = random.randint(0, capacity)
        return {
            "bin_code": self._bin(),
            "warehouse_code": warehouse_code or random.choice(self.WAREHOUSES),
            "zone": f"Z{random.randint(1, 9)}",
            "capacity_units": capacity,
            "occupancy_units": occupancy,
            "utilization_percent": round(occupancy / capacity * 100, 1) if capacity else 0.0,
            "status": random.choice(["active", "active", "full", "blocked"]),
        }

    @keyword("Generate Stock Movement")
    def generate_stock_movement(self, item=None, movement_type=None, quantity=None):
        """Generates a stock movement record for an item.

        Arguments:
        - ``item`` (default ``None``): Optional item value; the default or a generated value is used when omitted.
        - ``movement_type`` (default ``None``): Optional movement type override; a realistic value is chosen when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.

        Returns:
        Dictionary with keys: ``movement_id``, ``item_id``, ``sku``, ``movement_type``, ``quantity``, ``from_warehouse``, ``to_warehouse``, ``bin_location``, ``reference``, ``operator``, ``created_at``.

        Example:
        | ${result}= | Generate Stock Movement |
        """
        item = item or self.generate_stock_item()
        movement_type = movement_type or random.choice(self.MOVEMENT_TYPES)
        if movement_type not in self.MOVEMENT_TYPES:
            raise ValueError(f"Unsupported movement_type '{movement_type}'")
        max_qty = max(1, int(item.get("quantity_on_hand", 10)))
        quantity = int(quantity) if quantity is not None else random.randint(1, max_qty)
        source = random.choice(self.WAREHOUSES) if movement_type == "transfer" else None
        return {
            "movement_id": f"mov_{secrets.token_hex(6)}",
            "item_id": item.get("item_id"),
            "sku": item.get("sku"),
            "movement_type": movement_type,
            "quantity": quantity,
            "from_warehouse": source,
            "to_warehouse": item.get("warehouse_code"),
            "bin_location": item.get("bin_location"),
            "reference": f"REF-{random.randint(100000, 999999)}",
            "operator": f"usr_{secrets.token_hex(4)}",
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Low Stock Alert")
    def generate_low_stock_alert(self, item=None, shortage=None):
        """Generates a low-stock alert for an item.

        Arguments:
        - ``item`` (default ``None``): Optional item value; the default or a generated value is used when omitted.
        - ``shortage`` (default ``None``): Optional shortage value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``alert_id``, ``item_id``, ``sku``, ``warehouse_code``, ``quantity_on_hand``, ``reorder_point``, ``shortage_units``, ``severity``, ``created_at``.

        Example:
        | ${result}= | Generate Low Stock Alert |
        """
        item = item or self.generate_stock_item()
        on_hand = int(item.get("quantity_on_hand", 0))
        reorder = int(item.get("reorder_point", 10))
        shortage = int(shortage) if shortage is not None else max(1, reorder - on_hand)
        severity = "critical" if on_hand == 0 else ("high" if on_hand < reorder * 0.5 else "medium")
        return {
            "alert_id": f"lal_{secrets.token_hex(5)}",
            "item_id": item.get("item_id"),
            "sku": item.get("sku"),
            "warehouse_code": item.get("warehouse_code"),
            "quantity_on_hand": on_hand,
            "reorder_point": reorder,
            "shortage_units": shortage,
            "severity": severity,
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Purchase Order")
    def generate_purchase_order(self, item=None, quantity=None, status=None):
        """Generates a purchase order for an item with reconciled totals.

        Arguments:
        - ``item`` (default ``None``): Optional item value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``purchase_order_id``, ``supplier_id``, ``supplier_name``, ``item_id``, ``sku``, ``quantity``, ``unit_cost``, ``total``, ``currency``, ``warehouse_code``, ``status``, ``expected_date``, ``created_at``.

        Example:
        | ${result}= | Generate Purchase Order |
        """
        item = item or self.generate_stock_item()
        quantity = int(quantity) if quantity is not None else random.randint(10, 200)
        unit_cost = float(item.get("unit_cost", 10.0))
        created = self._now()
        return {
            "purchase_order_id": f"po_{secrets.token_hex(5)}",
            "supplier_id": f"sup_{secrets.token_hex(4)}",
            "supplier_name": random.choice(["Gulf Supply Co.", "Nile Traders", "Levant Imports", "Desert Logistics"]),
            "item_id": item.get("item_id"),
            "sku": item.get("sku"),
            "quantity": quantity,
            "unit_cost": unit_cost,
            "total": round(quantity * unit_cost, 2),
            "currency": item.get("currency", "SAR"),
            "warehouse_code": item.get("warehouse_code"),
            "status": status or random.choice(self.PO_STATUSES),
            "expected_date": (date.today() + timedelta(days=random.randint(2, 21))).isoformat(),
            "created_at": self._iso(created),
        }

    @keyword("Generate Cycle Count")
    def generate_cycle_count(self, item=None, counted_quantity=None):
        """Generates a cycle-count result with variance.

        Arguments:
        - ``item`` (default ``None``): Optional item value; the default or a generated value is used when omitted.
        - ``counted_quantity`` (default ``None``): Optional counted quantity value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``count_id``, ``item_id``, ``sku``, ``warehouse_code``, ``bin_location``, ``expected_quantity``, ``counted_quantity``, ``variance``, ``status``, ``counted_at``.

        Example:
        | ${result}= | Generate Cycle Count |
        """
        item = item or self.generate_stock_item()
        expected = int(item.get("quantity_on_hand", 0))
        counted = int(counted_quantity) if counted_quantity is not None else max(0, expected + random.randint(-8, 8))
        variance = counted - expected
        return {
            "count_id": f"cnt_{secrets.token_hex(5)}",
            "item_id": item.get("item_id"),
            "sku": item.get("sku"),
            "warehouse_code": item.get("warehouse_code"),
            "bin_location": item.get("bin_location"),
            "expected_quantity": expected,
            "counted_quantity": counted,
            "variance": variance,
            "status": random.choice(["pending", "completed", "approved"]),
            "counted_at": self._iso(self._now()),
        }

    @keyword("Generate Stock Item Batch")
    def generate_stock_item_batch(self, count=3, category=None, warehouse_code=None):
        """Generates a list of stock items.

        Arguments:
        - ``count`` (default ``3``): Number of items to generate or process.
        - ``category`` (default ``None``): Category value override.
        - ``warehouse_code`` (default ``None``): Optional warehouse code value; the default or a generated value is used when omitted.

        Returns:
        List of generated values.

        Example:
        | ${result}= | Generate Stock Item Batch |
        """
        return [
            self.generate_stock_item(category=category, warehouse_code=warehouse_code)
            for _ in range(int(count))
        ]
