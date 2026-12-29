import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class WarehouseDataGenerator:
    """
    Robot Framework library for warehouse and fulfillment test data: warehouses,
    zones, products, inventory records, inbound shipments, outbound orders,
    equipment, inspections and invoices.

    Every generator is dynamic, links records through IDs and accepts an optional
    ``overrides`` dictionary to customize any generated field.

    Examples:
    | ${warehouse}= | Generate Warehouse | city=Riyadh |
    | ${zone}= | Generate Warehouse Zone | zone_type="Cold Storage" |
    | ${order}= | Generate Outbound Order | lines=4 | priority=High |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    ZONE_TYPES = ["Ambient", "Cold Storage", "Frozen", "Hazmat", "High Value", "Bulk", "Returns", "Cross-dock", "Bonded"]
    EQUIPMENT_TYPES = ["Forklift", "Pallet Jack", "Reach Truck", "Order Picker", "Conveyor", "Barcode Scanner", "Dock Leveler", "Crane", "AGV", "Shrink Wrapper"]
    PRODUCT_CATEGORIES = ["Electronics", "Apparel", "Grocery", "Pharma", "Automotive Parts", "Home Goods", "Industrial Supplies", "Cosmetics", "Perishables", "Toys"]
    UNITS = ["Each", "Case", "Pallet", "Box", "Kg", "Litre"]
    INSPECTION_TYPES = ["Safety", "Fire", "Temperature", "Pest Control", "Inventory Audit", "Dock Safety", "Equipment", "Housekeeping"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Sudair"]
    DISTRICTS = ["Industrial City", "Al Kharj Road", "Second Industrial Area", "Dry Port", "Logistics Park", "Al Malqa", "Al Olaya", "Port Area"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    WAREHOUSE_NAMES = ["Riyadh Logistics Hub", "Jeddah Distribution Center", "Dammam Fulfillment Center", "Central Warehouse", "North Hub", "Dry Port Facility", "Cross-Dock Center", "Cold Chain Hub"]
    SUPPLIER_NAMES = ["Gulf Supply Co", "Al Noor Trading", "Saudi Import Partners", "Desert Distribution", "United Wholesale", "Red Sea Logistics", "Global Source Ltd"]
    CUSTOMER_NAMES = ["Al Olaya Market", "Nour Retail", "Saudi Mart", "City Pharmacy", "Falcon Electronics", "Home Style", "Quick Buy Online"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(WarehouseDataGenerator.FIRST_NAMES)} {random.choice(WarehouseDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict):
                raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record

    def _date_from_days(self, days_from_now):
        base = self._now().date()
        return base + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 21)))

    @keyword("Get Warehouse Zone Types")
    def get_warehouse_zone_types(self):
        """Returns supported warehouse zone types.
        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Warehouse Zone Types |
        """
        return list(self.ZONE_TYPES)

    @keyword("Get Warehouse Equipment Types")
    def get_warehouse_equipment_types(self):
        """Returns supported warehouse equipment types.
        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Warehouse Equipment Types |
        """
        return list(self.EQUIPMENT_TYPES)

    @keyword("Get Warehouse Product Categories")
    def get_warehouse_product_categories(self):
        """Returns supported warehouse product categories.
        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Warehouse Product Categories |
        """
        return list(self.PRODUCT_CATEGORIES)

    @keyword("Generate Warehouse")
    def generate_warehouse(self, name=None, city=None, status=None, overrides=None):
        """Generates a warehouse facility with zones, docks, capacity and staffing.
        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``warehouse_id``, ``warehouse_code``, ``name``, ``operator_name``, ``warehouse_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``floor_area_sqm``, ``zones_count``, ``zone_types``, ``storage_capacity_pallets``, ``pallets_in_use``, ``docks_count``, ``dock_levelers``, ``forklifts_count``, ``cold_storage``, ``hazmat_certified``, ``bonded_zone``, ``temperature_monitored``, ``wms_system``, ``operating_hours``, ``staff_count``, ``security_guards``, ``cctv_coverage``, ``fire_suppression``, ``rating``, ``audits_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Warehouse |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.WAREHOUSE_NAMES)} {city}"
        docks = random.randint(4, 40)
        record = {
            "warehouse_id": f"whs_{secrets.token_hex(4)}",
            "warehouse_code": f"WH-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "operator_name": self._person(),
            "warehouse_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"ops_{secrets.token_hex(3)}@warehouse.example.sa",
            "website": f"https://www.warehouse_{secrets.token_hex(2)}.example.sa",
            "floor_area_sqm": random.randint(2000, 40000),
            "zones_count": random.randint(4, 18),
            "zone_types": random.sample(self.ZONE_TYPES, k=random.randint(3, 7)),
            "storage_capacity_pallets": random.randint(1000, 40000),
            "pallets_in_use": random.randint(200, 30000),
            "docks_count": docks,
            "dock_levelers": random.randint(0, docks),
            "forklifts_count": random.randint(2, 30),
            "cold_storage": random.choice([True, True, False]),
            "hazmat_certified": random.choice([True, False]),
            "bonded_zone": random.choice([True, False]),
            "temperature_monitored": True,
            "wms_system": random.choice(["SAP EWM", "Oracle WMS", "Manhattan", "Infor", "Custom WMS"]),
            "operating_hours": random.choice(["24/7", "06:00-22:00", "08:00-20:00", "07:00-23:00"]),
            "staff_count": random.randint(15, 220),
            "security_guards": random.randint(2, 20),
            "cctv_coverage": True,
            "fire_suppression": True,
            "rating": round(random.uniform(4.0, 4.9), 1),
            "audits_count": random.randint(0, 40),
            "currency": "SAR",
            "status": status or random.choice(["operational", "operational", "operational", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "High throughput", "Cold chain certified", "Customs bonded", "Weekend operations"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Warehouse Zone")
    def generate_warehouse_zone(self, warehouse=None, zone_type=None, capacity=None, status=None, overrides=None):
        """Generates a warehouse zone with capacity, occupancy, temperature and equipment.
        Arguments:
        - ``warehouse`` (default ``None``): Optional warehouse value; the default or a generated value is used when omitted.
        - ``zone_type`` (default ``None``): Optional zone type override; a realistic value is chosen when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``zone_id``, ``zone_code``, ``warehouse_id``, ``warehouse_name``, ``zone_name``, ``zone_type``, ``temperature_c``, ``capacity_pallets``, ``pallets_used``, ``utilization_percent``, ``area_sqm``, ``racks_count``, ``shelves_levels``, ``security_level``, ``equipment``, ``hazmat_allowed``, ``temperature_monitored``, ``warehouse``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Warehouse Zone |
        """
        warehouse = warehouse or self.generate_warehouse()
        zone_type = zone_type or random.choice(self.ZONE_TYPES)
        cap = int(capacity) if capacity is not None else random.randint(50, 2000)
        used = random.randint(0, cap)
        temp = None
        if zone_type == "Cold Storage":
            temp = random.choice([2, 4, 5, 8])
        elif zone_type == "Frozen":
            temp = random.choice([-18, -20, -25])
        record = {
            "zone_id": f"whz_{secrets.token_hex(4)}",
            "zone_code": f"Z-{zone_type[:3].upper()}-{random.randint(10, 99)}",
            "warehouse_id": warehouse.get("warehouse_id"),
            "warehouse_name": warehouse.get("name"),
            "zone_name": f"{zone_type} Zone {random.choice('ABCDEFGH')}",
            "zone_type": zone_type,
            "temperature_c": temp,
            "capacity_pallets": cap,
            "pallets_used": used,
            "utilization_percent": round((used / cap) * 100.0, 1) if cap else 0.0,
            "area_sqm": random.randint(100, 3500),
            "racks_count": random.randint(20, 600),
            "shelves_levels": random.choice([2, 3, 4, 5]),
            "security_level": random.choice(["Standard", "Restricted", "High Security"]),
            "equipment": random.sample(["Forklift", "Pallet Jack", "Reach Truck", "Barcode Scanner"], k=random.randint(1, 4)),
            "hazmat_allowed": zone_type == "Hazmat",
            "temperature_monitored": temp is not None,
            "warehouse": warehouse,
            "status": status or random.choice(["available", "available", "available", "near_full", "full", "maintenance", "blocked"]),
            "notes": random.choice(["", "Fast-moving items", "Bulk storage", "Restricted access", "Temperature log active"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Warehouse Product")
    def generate_warehouse_product(self, warehouse=None, sku=None, category=None, status=None, overrides=None):
        """Generates a warehouse product with SKU, dimensions, weights, stock and costs.
        Arguments:
        - ``warehouse`` (default ``None``): Optional warehouse value; the default or a generated value is used when omitted.
        - ``sku`` (default ``None``): Optional sku value; the default or a generated value is used when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``barcode``, ``name``, ``category``, ``brand``, ``unit``, ``unit_cost``, ``selling_price``, ``length_cm``, ``width_cm``, ``height_cm``, ``weight_kg``, ``stock_quantity``, ``available_quantity``, ``reserved_quantity``, ``reorder_point``, ``reorder_quantity``, ``shelf_life_days``, ``batch_tracked``, ``serial_tracked``, ``hazmat``, ``warehouse``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Warehouse Product |
        """
        warehouse = warehouse or self.generate_warehouse()
        category = category or random.choice(self.PRODUCT_CATEGORIES)
        sku = sku or f"{category[:3].upper()}-{random.randint(100000, 999999)}"
        unit_cost = round(random.uniform(5, 2500), 2)
        stock = random.randint(0, 5000)
        record = {
            "product_id": f"whp_{secrets.token_hex(4)}",
            "sku": sku,
            "barcode": f"BC-{random.randint(100000000000, 999999999999)}",
            "name": f"{category} {random.choice(['Standard', 'Premium', 'Pro', 'Value', 'Classic', 'Deluxe'])} {random.randint(1, 99)}",
            "category": category,
            "brand": random.choice(["Saudi Home", "GulfTech", "Nova", "Vertex", "Sunrise", "Al Waha", "Prime"]),
            "unit": random.choice(self.UNITS),
            "unit_cost": unit_cost,
            "selling_price": round(unit_cost * random.uniform(1.25, 2.2), 2),
            "length_cm": round(random.uniform(5, 120), 1),
            "width_cm": round(random.uniform(5, 80), 1),
            "height_cm": round(random.uniform(2, 60), 1),
            "weight_kg": round(random.uniform(0.1, 35), 2),
            "stock_quantity": stock,
            "available_quantity": max(0, stock - random.randint(0, min(stock, 50))),
            "reserved_quantity": random.randint(0, min(stock, 100)),
            "reorder_point": random.randint(10, 500),
            "reorder_quantity": random.choice([50, 100, 250, 500, 1000]),
            "shelf_life_days": random.choice([None, None, 30, 90, 180, 365]),
            "batch_tracked": random.choice([True, True, False]),
            "serial_tracked": category in ("Electronics", "Automotive Parts") and random.choice([True, False]),
            "hazmat": category == "Pharma" and random.choice([False, True]),
            "warehouse": warehouse,
            "currency": warehouse.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "low_stock", "out_of_stock", "discontinued"]),
            "notes": random.choice(["", "High turnover", "Fragile", "Keep dry", "New product"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Warehouse Inventory Record")
    def generate_warehouse_inventory_record(self, warehouse=None, product=None, zone=None, quantity=None, status=None, overrides=None):
        """Generates an inventory record with batch, bin location, quantities and value.
        Arguments:
        - ``warehouse`` (default ``None``): Optional warehouse value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``zone`` (default ``None``): Optional desk zone override.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``inventory_id``, ``inventory_code``, ``warehouse_id``, ``zone_id``, ``zone_name``, ``bin_location``, ``product_id``, ``sku``, ``product_name``, ``quantity``, ``available_quantity``, ``reserved_quantity``, ``damaged_quantity``, ``batch_number``, ``expiry_date``, ``received_date``, ``last_counted_date``, ``unit_cost``, ``total_value``, ``warehouse``, ``product``, ``zone``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Warehouse Inventory Record |
        """
        warehouse = warehouse or self.generate_warehouse()
        product = product or self.generate_warehouse_product(warehouse=warehouse)
        zone = zone or self.generate_warehouse_zone(warehouse=warehouse)
        qty = int(quantity) if quantity is not None else random.randint(1, 2000)
        available = max(0, qty - random.randint(0, min(qty, 100)))
        reserved = min(qty - available, random.randint(0, 50))
        unit_cost = float(product.get("unit_cost", 50.0))
        record = {
            "inventory_id": f"whi_{secrets.token_hex(4)}",
            "inventory_code": f"INV-{random.randint(100000, 999999)}",
            "warehouse_id": warehouse.get("warehouse_id"),
            "zone_id": zone.get("zone_id"),
            "zone_name": zone.get("zone_name"),
            "bin_location": f"{random.choice('ABCDEFGH')}-{random.randint(1, 40)}-{random.randint(1, 8)}",
            "product_id": product.get("product_id"),
            "sku": product.get("sku"),
            "product_name": product.get("name"),
            "quantity": qty,
            "available_quantity": available,
            "reserved_quantity": reserved,
            "damaged_quantity": random.randint(0, min(qty, 10)),
            "batch_number": f"BATCH-{random.randint(100000, 999999)}",
            "expiry_date": (self._now().date() + timedelta(days=int(product.get("shelf_life_days") or 365))).isoformat() if product.get("shelf_life_days") else None,
            "received_date": (self._now().date() - timedelta(days=random.randint(1, 90))).isoformat(),
            "last_counted_date": (self._now().date() - timedelta(days=random.randint(0, 60))).isoformat(),
            "unit_cost": unit_cost,
            "total_value": round(qty * unit_cost, 2),
            "warehouse": warehouse,
            "product": product,
            "zone": zone,
            "currency": warehouse.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "available", "quarantine", "damaged", "expired", "reserved"]),
            "notes": random.choice(["", "Cycle count needed", "FIFO rotation", "High value", "Near expiry"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Inbound Shipment")
    def generate_inbound_shipment(self, warehouse=None, supplier_name=None, pallets=None, days_from_now=None, status=None, overrides=None):
        """Generates an inbound shipment with supplier, pallets, dock, dates and inspection.
        Arguments:
        - ``warehouse`` (default ``None``): Optional warehouse value; the default or a generated value is used when omitted.
        - ``supplier_name`` (default ``None``): Optional supplier name override; a realistic value is chosen when omitted.
        - ``pallets`` (default ``None``): Optional pallets value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``inbound_id``, ``inbound_code``, ``purchase_order_number``, ``warehouse_id``, ``warehouse_name``, ``supplier_name``, ``carrier``, ``vehicle_plate``, ``driver_name``, ``expected_date``, ``expected_time``, ``dock_number``, ``pallets_count``, ``units_expected``, ``units_received``, ``cartons_count``, ``gross_weight_kg``, ``temperature_required``, ``inspection_required``, ``inspection_result``, ``asn_number``, ``warehouse``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Inbound Shipment |
        """
        warehouse = warehouse or self.generate_warehouse()
        supplier = supplier_name or random.choice(self.SUPPLIER_NAMES)
        pallet_count = int(pallets) if pallets is not None else random.randint(1, 40)
        day = self._date_from_days(days_from_now)
        dock = random.randint(1, max(1, int(warehouse.get("docks_count", 8) or 8)))
        units = pallet_count * random.randint(20, 120)
        record = {
            "inbound_id": f"whin_{secrets.token_hex(4)}",
            "inbound_code": f"IN-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "purchase_order_number": f"PO-{random.randint(100000, 999999)}",
            "warehouse_id": warehouse.get("warehouse_id"),
            "warehouse_name": warehouse.get("name"),
            "supplier_name": supplier,
            "carrier": random.choice(["SMSA", "Aramex", "DHL", "Saudi Post", "Naqel", "Own Fleet"]),
            "vehicle_plate": f"{random.randint(1000, 9999)} {random.choice('ABCDEFGH')}{random.choice('ABCDEFGH')}{random.choice('ABCDEFGH')}",
            "driver_name": self._person(),
            "expected_date": day.isoformat(),
            "expected_time": random.choice(["07:00", "08:00", "09:30", "11:00", "13:00", "15:00", "17:00"]),
            "dock_number": f"Dock {dock}",
            "pallets_count": pallet_count,
            "units_expected": units,
            "units_received": units if (status or "") == "received" else random.randint(0, units),
            "cartons_count": pallet_count * random.randint(4, 25),
            "gross_weight_kg": round(pallet_count * random.uniform(120, 700), 1),
            "temperature_required": random.choice([None, None, 2, 4, -18]),
            "inspection_required": random.choice([True, True, False]),
            "inspection_result": random.choice(["pending", "passed", "passed", "partial", "failed"]) if random.choice([True, False]) else "not_required",
            "asn_number": f"ASN-{random.randint(100000, 999999)}",
            "warehouse": warehouse,
            "status": status or random.choice(["scheduled", "scheduled", "in_transit", "at_gate", "receiving", "received", "received", "delayed", "cancelled"]),
            "notes": random.choice(["", "Priority delivery", "Check seals", "Temperature logger attached", "Partial shipment expected"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Outbound Order")
    def generate_outbound_order(self, warehouse=None, customer_name=None, lines=None, priority=None, status=None, overrides=None):
        """Generates an outbound order with customer, lines, pick status, shipping and total.
        Arguments:
        - ``warehouse`` (default ``None``): Optional warehouse value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``lines`` (default ``None``): Optional lines value; the default or a generated value is used when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``warehouse_id``, ``warehouse_name``, ``customer_name``, ``customer_order_ref``, ``lines_count``, ``lines``, ``units_count``, ``priority``, ``order_date``, ``promised_date``, ``wave_number``, ``picker_name``, ``packer_name``, ``picked_at``, ``subtotal``, ``shipping_cost``, ``discount``, ``vat_amount``, ``total``, ``total_weight_kg``, ``shipping_method``, ``tracking_number``, ``warehouse``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Outbound Order |
        """
        warehouse = warehouse or self.generate_warehouse()
        customer = customer_name or random.choice(self.CUSTOMER_NAMES)
        line_count = int(lines) if lines is not None else random.randint(1, 8)
        order_lines = []
        subtotal = 0.0
        for index in range(max(1, line_count)):
            qty = random.randint(1, 12)
            unit_price = round(random.uniform(20, 600), 2)
            line_total = round(qty * unit_price, 2)
            subtotal += line_total
            order_lines.append({
                "line": index + 1,
                "sku": f"SKU-{random.randint(100000, 999999)}",
                "quantity": qty,
                "unit_price": unit_price,
                "line_total": line_total,
            })
        subtotal = round(subtotal, 2)
        shipping = round(random.uniform(15, 120), 2)
        discount = round(random.uniform(0, subtotal * 0.1), 2) if random.choice([True, False]) else 0.0
        vat = round((subtotal + shipping - discount) * 0.15, 2)
        priority = priority or random.choice(["Standard", "Standard", "Express", "Same Day", "Scheduled"])
        day = self._date_from_days(None)
        record = {
            "order_id": f"who_{secrets.token_hex(4)}",
            "order_number": f"SO-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "warehouse_id": warehouse.get("warehouse_id"),
            "warehouse_name": warehouse.get("name"),
            "customer_name": customer,
            "customer_order_ref": f"CUST-{random.randint(10000, 99999)}",
            "lines_count": len(order_lines),
            "lines": order_lines,
            "units_count": sum(int(line["quantity"]) for line in order_lines),
            "priority": priority,
            "order_date": day.isoformat(),
            "promised_date": (day + timedelta(days=0 if priority in ("Same Day", "Express") else random.randint(1, 5))).isoformat(),
            "wave_number": f"WAVE-{random.randint(100, 999)}",
            "picker_name": self._person(),
            "packer_name": self._person(),
            "picked_at": self._iso(self._now() - timedelta(hours=random.randint(1, 10))) if random.choice([True, False]) else None,
            "subtotal": subtotal,
            "shipping_cost": shipping,
            "discount": discount,
            "vat_amount": vat,
            "total": round(subtotal + shipping - discount + vat, 2),
            "total_weight_kg": round(len(order_lines) * random.uniform(0.5, 18), 2),
            "shipping_method": random.choice(["Courier", "Fleet", "Pickup", "Third-party Logistics", "Same Day Bike"]),
            "tracking_number": f"TRK-{secrets.token_hex(4).upper()}",
            "warehouse": warehouse,
            "status": status or random.choice(["new", "new", "allocated", "picking", "packed", "shipped", "shipped", "delivered", "cancelled", "returned"]),
            "notes": random.choice(["", "Fragile handling", "Gift wrapping", "Leave at reception", "Priority customer"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Warehouse Equipment")
    def generate_warehouse_equipment(self, warehouse=None, equipment_type=None, status=None, overrides=None):
        """Generates warehouse equipment with capacity, battery/usage, service and status.
        Arguments:
        - ``warehouse`` (default ``None``): Optional warehouse value; the default or a generated value is used when omitted.
        - ``equipment_type`` (default ``None``): Optional equipment type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``equipment_id``, ``equipment_code``, ``warehouse_id``, ``warehouse_name``, ``equipment_type``, ``name``, ``manufacturer``, ``model``, ``serial_number``, ``capacity_kg``, ``battery_type``, ``battery_percent``, ``hours_used``, ``purchase_date``, ``last_service_date``, ``next_service_date``, ``operator_certified``, ``assigned_zone``, ``warehouse``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Warehouse Equipment |
        """
        warehouse = warehouse or self.generate_warehouse()
        equipment_type = equipment_type or random.choice(self.EQUIPMENT_TYPES)
        last_service = self._now().date() - timedelta(days=random.randint(1, 180))
        record = {
            "equipment_id": f"whe_{secrets.token_hex(4)}",
            "equipment_code": f"EQ-{random.randint(1000, 9999)}",
            "warehouse_id": warehouse.get("warehouse_id"),
            "warehouse_name": warehouse.get("name"),
            "equipment_type": equipment_type,
            "name": f"{equipment_type} #{random.randint(1, 20)}",
            "manufacturer": random.choice(["Toyota", "Crown", "Linde", "Hyster", "Zebra", "Honeywell", "Interroll", "Dematic"]),
            "model": f"{equipment_type[:3].upper()}-{random.randint(100, 999)}",
            "serial_number": f"EQSN-{secrets.token_hex(4).upper()}",
            "capacity_kg": random.randint(100, 5000) if equipment_type in ("Forklift", "Pallet Jack", "Reach Truck", "Order Picker", "Crane") else 0,
            "battery_type": random.choice(["Electric", "Diesel", "LPG", "Manual"]) if equipment_type in ("Forklift", "Pallet Jack", "Reach Truck", "Order Picker") else "N/A",
            "battery_percent": random.randint(20, 100),
            "hours_used": random.randint(10, 6000),
            "purchase_date": (self._now().date() - timedelta(days=random.randint(180, 2000))).isoformat(),
            "last_service_date": last_service.isoformat(),
            "next_service_date": (last_service + timedelta(days=random.choice([30, 60, 90, 180]))).isoformat(),
            "operator_certified": random.choice([True, True, True, False]),
            "assigned_zone": random.choice([None, "Ambient", "Cold Storage", "Bulk", "Cross-dock"]),
            "warehouse": warehouse,
            "status": status or random.choice(["available", "available", "in_use", "maintenance", "charging", "out_of_service"]),
            "notes": random.choice(["", "Check forks", "Battery health good", "New tires", "Operator training required"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Warehouse Inspection")
    def generate_warehouse_inspection(self, warehouse=None, zone=None, inspector=None, start_date=None, status=None, overrides=None):
        """Generates a warehouse inspection with score, findings and corrective actions.
        Arguments:
        - ``warehouse`` (default ``None``): Optional warehouse value; the default or a generated value is used when omitted.
        - ``zone`` (default ``None``): Optional desk zone override.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``warehouse_id``, ``warehouse_name``, ``zone_id``, ``zone_name``, ``inspection_type``, ``inspector_name``, ``date``, ``findings_count``, ``critical_findings``, ``findings``, ``score``, ``result``, ``corrective_actions``, ``due_date``, ``follow_up_required``, ``warehouse``, ``zone``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Warehouse Inspection |
        """
        warehouse = warehouse or self.generate_warehouse()
        zone = zone or self.generate_warehouse_zone(warehouse=warehouse)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        inspection_type = random.choice(self.INSPECTION_TYPES)
        findings_count = random.randint(0, 8)
        score = max(0, 100 - findings_count * random.randint(3, 8))
        record = {
            "inspection_id": f"whq_{secrets.token_hex(4)}",
            "inspection_code": f"INS-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "warehouse_id": warehouse.get("warehouse_id"),
            "warehouse_name": warehouse.get("name"),
            "zone_id": zone.get("zone_id"),
            "zone_name": zone.get("zone_name"),
            "inspection_type": inspection_type,
            "inspector_name": inspector or self._person(),
            "date": day.isoformat(),
            "findings_count": findings_count,
            "critical_findings": random.randint(0, min(2, findings_count)),
            "findings": random.sample(["Blocked aisle", "Expired extinguisher", "Damaged rack", "Temperature deviation", "Missing signage", "Spill kit missing", "Pest evidence", "Label mismatch"], k=min(findings_count, 8)),
            "score": score,
            "result": "pass" if score >= 85 else ("conditional" if score >= 70 else "fail"),
            "corrective_actions": random.randint(0 if findings_count == 0 else 1, findings_count + 1),
            "due_date": (day + timedelta(days=random.randint(3, 30))).isoformat(),
            "follow_up_required": score < 85,
            "warehouse": warehouse,
            "zone": zone,
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "completed", "completed", "overdue"]),
            "notes": random.choice(["", "Close corrective actions before next audit", "Excellent housekeeping", "Re-inspect next week"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Warehouse Shipment Invoice")
    def generate_warehouse_shipment_invoice(self, warehouse=None, order=None, inbound=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled invoice for outbound orders and/or inbound handling.
        Arguments:
        - ``warehouse`` (default ``None``): Optional warehouse value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``inbound`` (default ``None``): Optional inbound value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``warehouse_id``, ``warehouse_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``warehouse``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Warehouse Shipment Invoice |
        """
        warehouse = warehouse or self.generate_warehouse()
        items = []
        if order:
            items.append({"description": f"Outbound order {order.get('order_number', '')} ({order.get('units_count', 0)} units)", "quantity": 1, "unit_price": float(order.get("subtotal", 0.0))})
            if float(order.get("shipping_cost", 0.0) or 0.0) > 0:
                items.append({"description": f"Shipping - {order.get('shipping_method', 'Standard')}", "quantity": 1, "unit_price": float(order.get("shipping_cost", 0.0))})
        if inbound:
            handling = round(float(inbound.get("pallets_count", 1)) * random.uniform(30, 90), 2)
            items.append({"description": f"Inbound handling {inbound.get('inbound_code', '')}", "quantity": int(inbound.get("pallets_count", 1)), "unit_price": round(handling / max(1, int(inbound.get("pallets_count", 1))), 2)})
        if not items:
            items.append({"description": "Warehouse storage service", "quantity": 1, "unit_price": round(random.uniform(250, 1500), 2)})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"whfi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-WH-{random.randint(100000, 999999)}",
            "warehouse_id": warehouse.get("warehouse_id"),
            "warehouse_name": warehouse.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": warehouse.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=14)).isoformat(),
            "payment_method": random.choice(["Bank Transfer", "Card", "Credit Terms", "Cash"]),
            "warehouse": warehouse,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Logistics services", "VAT 15%", "Payment due within 14 days"]),
        }
        return self._merge_overrides(record, overrides)
