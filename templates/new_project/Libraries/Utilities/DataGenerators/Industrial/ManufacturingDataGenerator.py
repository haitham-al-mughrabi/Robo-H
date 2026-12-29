import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ManufacturingDataGenerator:
    """
    Robot Framework library for manufacturing test data: production orders,
    work centers, BOMs, quality inspections, machine downtime and batches.

    Examples:
    | ${order}= | Generate Production Order |
    | ${inspection}= | Generate Quality Inspection |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PLANTS = ["Riyadh Plant 1", "Jeddah Plant 2", "Dammam Plant 3", "Jubail Plant 4"]
    PRODUCTS = ["Plastic Bottle 500ml", "Aluminum Can 330ml", "Steel Bracket A1", "Electronic Sensor X2", "Packaged Juice 1L", "Ceramic Tile 60x60", "Medical Syringe Kit"]
    ORDER_STATUSES = ["planned", "released", "in_progress", "in_progress", "completed", "on_hold", "cancelled"]
    WORK_CENTERS = ["Injection Molding", "Assembly Line A", "Packaging Line B", "CNC Machining", "Welding Cell", "Quality Lab"]
    INSPECTION_TYPES = ["Incoming", "In-Process", "Final", "Dimensional", "Visual", "Functional", "Safety"]
    INSPECTION_RESULTS = ["pass", "pass", "pass", "pass", "fail", "conditional"]
    DEFECT_TYPES = ["Scratch", "Crack", "Dimension Out of Tolerance", "Color Mismatch", "Missing Part", "Label Error", "Contamination"]
    DOWNTIME_REASONS = ["Changeover", "Breakdown", "Material Shortage", "Quality Issue", "Scheduled Maintenance", "Operator Absence", "Power Outage"]
    SHIFTS = ["A", "B", "C"]
    UNITS = ["pcs", "kg", "L", "boxes", "rolls"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Plants")
    def get_plants(self):
        """Returns sample manufacturing plant names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Plants |
        """
        return list(self.PLANTS)

    @keyword("Get Work Centers")
    def get_work_centers(self):
        """Returns sample work center names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Work Centers |
        """
        return list(self.WORK_CENTERS)

    @keyword("Generate Production Order")
    def generate_production_order(self, product=None, plan_quantity=None, status=None, plant=None):
        """Generates a production/manufacturing order with schedule and progress.

        Arguments:
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``plan_quantity`` (default ``None``): Optional plan quantity value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``plant`` (default ``None``): Optional plant value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``production_order_id``, ``order_number``, ``product``, ``sku``, ``plant``, ``work_center``, ``planned_quantity``, ``produced_quantity``, ``scrap_quantity``, ``yield_percent``, ``unit``, ``status``, ``priority``, ``start_date``, ``due_date``, ``shift``, ``created_at``.

        Example:
        | ${result}= | Generate Production Order |
        """
        product = product or random.choice(self.PRODUCTS)
        status = status or random.choice(self.ORDER_STATUSES)
        plan = int(plan_quantity) if plan_quantity is not None else random.randint(50, 50000)
        produced = 0 if status in ("planned", "released") else (plan if status == "completed" else random.randint(1, plan))
        start = date.today() - timedelta(days=random.randint(0, 20))
        unit = random.choice(self.UNITS)
        return {
            "production_order_id": f"po_{secrets.token_hex(5)}",
            "order_number": f"PRO-{date.today().year}-{random.randint(100000, 999999)}",
            "product": product,
            "sku": f"SKU-{random.randint(10000, 99999)}",
            "plant": plant or random.choice(self.PLANTS),
            "work_center": random.choice(self.WORK_CENTERS),
            "planned_quantity": plan,
            "produced_quantity": produced,
            "scrap_quantity": random.randint(0, max(1, int(produced * 0.05))) if produced else 0,
            "yield_percent": round(produced / plan * 100, 1) if plan else 0.0,
            "unit": unit,
            "status": status,
            "priority": random.choice(["low", "normal", "normal", "high", "rush"]),
            "start_date": start.isoformat(),
            "due_date": (start + timedelta(days=random.randint(1, 30))).isoformat(),
            "shift": random.choice(self.SHIFTS),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 30))),
        }

    @keyword("Generate Work Center")
    def generate_work_center(self, name=None, plant=None):
        """Generates a work center/capacity record.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``plant`` (default ``None``): Optional plant value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``work_center_id``, ``name``, ``plant``, ``capacity_units_per_hour``, ``current_load_percent``, ``machines``, ``operators_per_shift``, ``shifts``, ``oee_percent``, ``status``.

        Example:
        | ${result}= | Generate Work Center |
        """
        return {
            "work_center_id": f"wc_{secrets.token_hex(4)}",
            "name": name or random.choice(self.WORK_CENTERS),
            "plant": plant or random.choice(self.PLANTS),
            "capacity_units_per_hour": random.randint(10, 2000),
            "current_load_percent": round(random.uniform(0, 100), 1),
            "machines": random.randint(1, 30),
            "operators_per_shift": random.randint(1, 25),
            "shifts": random.choice([1, 2, 2, 3]),
            "oee_percent": round(random.uniform(45, 95), 1),
            "status": random.choice(["operational", "operational", "operational", "maintenance", "down"]),
        }

    @keyword("Generate Bill Of Materials")
    def generate_bill_of_materials(self, product=None, component_count=None):
        """Generates a bill of materials (BOM) with components and cost roll-up.

        Arguments:
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``component_count`` (default ``None``): Optional number of component items; randomized when omitted.

        Returns:
        Dictionary with keys: ``bom_id``, ``product``, ``version``, ``components``, ``component_count``, ``material_cost``, ``labor_cost``, ``overhead_cost``, ``total_unit_cost``, ``currency``, ``effective_date``, ``status``.

        Example:
        | ${result}= | Generate Bill Of Materials |
        """
        product = product or random.choice(self.PRODUCTS)
        count = int(component_count) if component_count is not None else random.randint(2, 8)
        components = []
        total_cost = 0.0
        for index in range(count):
            qty = random.randint(1, 20)
            unit_cost = round(random.uniform(0.5, 250), 2)
            line_cost = round(qty * unit_cost, 2)
            total_cost += line_cost
            components.append(
                {
                    "line": index + 1,
                    "component": random.choice(["Resin Granules", "Colorant", "Carton Box", "Label", "Screw M3", "Motor", "PCB", "Adhesive", "Cap"]),
                    "quantity": qty,
                    "unit": random.choice(["kg", "pcs", "L", "m"]),
                    "unit_cost": unit_cost,
                    "line_cost": line_cost,
                    "scrap_percent": round(random.uniform(0, 5), 1),
                }
            )
        return {
            "bom_id": f"bom_{secrets.token_hex(4)}",
            "product": product,
            "version": f"{random.randint(1, 5)}.{random.randint(0, 9)}",
            "components": components,
            "component_count": count,
            "material_cost": round(total_cost, 2),
            "labor_cost": round(random.uniform(1, 50), 2),
            "overhead_cost": round(random.uniform(0.5, 30), 2),
            "total_unit_cost": round(total_cost + random.uniform(1, 50) + random.uniform(0.5, 30), 2),
            "currency": "SAR",
            "effective_date": date.today().isoformat(),
            "status": random.choice(["active", "active", "draft", "obsolete"]),
        }

    @keyword("Generate Quality Inspection")
    def generate_quality_inspection(self, order=None, inspection_type=None, result=None):
        """Generates a quality inspection with sample size and defects.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``inspection_type`` (default ``None``): Optional inspection type override; a realistic value is chosen when omitted.
        - ``result`` (default ``None``): Optional result value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``order_id``, ``product``, ``inspection_type``, ``result``, ``sample_size``, ``defects_found``, ``defect_rate_percent``, ``defect_types``, ``inspector``, ``inspected_at``, ``notes``.

        Example:
        | ${result}= | Generate Quality Inspection |
        """
        order = order or self.generate_production_order()
        inspection_type = inspection_type or random.choice(self.INSPECTION_TYPES)
        result = result or random.choice(self.INSPECTION_RESULTS)
        sample_size = random.randint(5, 200)
        defects = 0 if result == "pass" else random.randint(1, max(1, sample_size // 5))
        return {
            "inspection_id": f"qin_{secrets.token_hex(5)}",
            "order_id": order.get("production_order_id"),
            "product": order.get("product"),
            "inspection_type": inspection_type,
            "result": result,
            "sample_size": sample_size,
            "defects_found": defects,
            "defect_rate_percent": round(defects / sample_size * 100, 2) if sample_size else 0.0,
            "defect_types": random.sample(self.DEFECT_TYPES, k=min(defects, len(self.DEFECT_TYPES))) if defects else [],
            "inspector": f"qc_{secrets.token_hex(3)}",
            "inspected_at": self._iso(self._now() - timedelta(hours=random.randint(1, 120))),
            "notes": random.choice(["Within AQL limits", "Rework required", "Hold for review", "Accepted with deviation"]),
        }

    @keyword("Generate Machine Downtime")
    def generate_machine_downtime(self, work_center=None, reason=None):
        """Generates a machine downtime event with duration and impact.

        Arguments:
        - ``work_center`` (default ``None``): Optional work center value; the default or a generated value is used when omitted.
        - ``reason`` (default ``None``): Optional reason value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``downtime_id``, ``work_center``, ``machine_id``, ``reason``, ``started_at``, ``ended_at``, ``duration_minutes``, ``planned``, ``units_lost``, ``root_cause``, ``corrective_action``, ``status``.

        Example:
        | ${result}= | Generate Machine Downtime |
        """
        work_center = work_center or random.choice(self.WORK_CENTERS)
        reason = reason or random.choice(self.DOWNTIME_REASONS)
        started = self._now() - timedelta(hours=random.randint(1, 72))
        duration = random.randint(5, 480)
        return {
            "downtime_id": f"dwn_{secrets.token_hex(5)}",
            "work_center": work_center,
            "machine_id": f"MCH-{random.randint(100, 999)}",
            "reason": reason,
            "started_at": self._iso(started),
            "ended_at": self._iso(started + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "planned": reason in ("Changeover", "Scheduled Maintenance"),
            "units_lost": random.randint(0, 5000),
            "root_cause": random.choice(["Worn part", "Sensor fault", "Operator error", "Material jam", "Power dip", "Unknown"]),
            "corrective_action": random.choice(["Replaced part", "Recalibrated", "Retrained operator", "Cleared jam", "Restarted"]),
            "status": random.choice(["resolved", "resolved", "monitoring", "open"]),
        }

    @keyword("Generate Batch Record")
    def generate_batch_record(self, order=None):
        """Generates a batch/lot record with traceability data.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``batch_id``, ``batch_number``, ``order_id``, ``product``, ``lot_number``, ``quantity``, ``unit``, ``manufactured_date``, ``expiry_date``, ``plant``, ``quality_status``, ``storage_location``, ``traceability``, ``raw_batch_ids``, ``operator_id``.

        Example:
        | ${result}= | Generate Batch Record |
        """
        order = order or self.generate_production_order()
        quantity = int(order.get("produced_quantity", 100)) or 100
        manufactured = date.today() - timedelta(days=random.randint(0, 10))
        expiry = manufactured + timedelta(days=random.randint(90, 1095))
        return {
            "batch_id": f"bat_{secrets.token_hex(5)}",
            "batch_number": f"B{date.today().year}{random.randint(100000, 999999)}",
            "order_id": order.get("production_order_id"),
            "product": order.get("product"),
            "lot_number": f"LOT-{secrets.token_hex(4).upper()}",
            "quantity": quantity,
            "unit": order.get("unit", "pcs"),
            "manufactured_date": manufactured.isoformat(),
            "expiry_date": expiry.isoformat(),
            "plant": order.get("plant"),
            "quality_status": random.choice(["released", "released", "released", "quarantine", "rejected"]),
            "storage_location": f"WH-{random.randint(1, 9)}-{random.choice(['A', 'B', 'C'])}{random.randint(1, 99):02d}",
            "traceability": {
                "raw_batch_ids": [f"RAW-{random.randint(10000, 99999)}" for _ in range(random.randint(1, 3))],
                "operator_id": f"op_{secrets.token_hex(3)}",
            },
        }
