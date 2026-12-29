import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class LaundryDataGenerator:
    """
    Robot Framework library for laundry/dry-cleaning test data: orders, items,
    garment tags, pickup requests, machine cycles, subscriptions and claims.

    Examples:
    | ${order}= | Generate Laundry Order |
    | ${item}= | Generate Laundry Item | order=${order} |
    | ${claim}= | Generate Laundry Damage Claim | order=${order} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SERVICES = [("غسيل عادي", "Wash & Fold"), ("تنظيف جاف", "Dry Clean"), ("كوي", "Ironing"), ("تنظيف بقع", "Stain Removal"), ("تنظيف مفروشات", "Home Textiles"), ("تنظيف أحذية", "Shoe Care")]
    FABRICS = ["Cotton", "Linen", "Wool", "Silk", "Polyester", "Denim", "Leather", "Cashmere", "Viscose"]
    GARMENT_TYPES = ["Thobe", "Abaya", "Shirt", "Trousers", "Dress", "Suit", "Blanket", "Duvet", "Curtain", "Carpet", "Jacket", "Sweater"]
    COLORS = ["White", "Black", "Navy", "Beige", "Grey", "Blue", "Red", "Green", "Cream"]
    ORDER_STATUSES = ["received", "received", "washing", "ironing", "ready", "out_for_delivery", "delivered", "cancelled"]
    MACHINE_PROGRAMS = ["Normal", "Delicate", "Heavy Duty", "Quick Wash", "Sanitize", "Wool", "Dry Clean", "Rinse & Spin"]
    PLANS = ["Pay As You Go", "Monthly Basic", "Monthly Unlimited", "Family Plan", "Corporate Plan"]
    STAIN_TYPES = ["Oil", "Coffee", "Ink", "Grass", "Blood", "Makeup", "Food", "Rust", "None"]
    CLAIM_ISSUES = ["Color fading", "Shrinkage", "Torn fabric", "Lost button", "Stain not removed", "Missing item", "Damaged zipper", "Discoloration"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Laundry Services")
    def get_laundry_services(self):
        """Returns laundry service types in Arabic and English.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``name_ar``, ``name_en``.

        Example:
        | ${values}= | Get Laundry Services |
        """
        return [{"name_ar": a, "name_en": b} for a, b in self.SERVICES]

    @keyword("Get Laundry Fabric Types")
    def get_laundry_fabric_types(self):
        """Returns supported fabric types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Laundry Fabric Types |
        """
        return list(self.FABRICS)

    @keyword("Generate Laundry Item")
    def generate_laundry_item(self, order=None, garment_type=None, fabric=None, quantity=None):
        """Generates a laundry order line item with fabric, color, stain and price.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``garment_type`` (default ``None``): Optional garment type override; a realistic value is chosen when omitted.
        - ``fabric`` (default ``None``): Optional fabric value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.

        Returns:
        Dictionary with keys: ``item_id``, ``order_id``, ``garment_type``, ``fabric``, ``color``, ``pattern``, ``quantity``, ``unit_price``, ``line_total``, ``stain_type``, ``stain_location``, ``care_label``, ``wash_temperature_c``, ``special_instructions``, ``damage_noted_on_intake``, ``status``.

        Example:
        | ${result}= | Generate Laundry Item |
        """
        garment_type = garment_type or random.choice(self.GARMENT_TYPES)
        fabric = fabric or random.choice(self.FABRICS)
        qty = int(quantity) if quantity is not None else random.randint(1, 5)
        price = round(random.uniform(8, 120), 2)
        return {
            "item_id": f"lit_{secrets.token_hex(4)}",
            "order_id": (order or {}).get("order_id"),
            "garment_type": garment_type,
            "fabric": fabric,
            "color": random.choice(self.COLORS),
            "pattern": random.choice(["Plain", "Striped", "Checkered", "Embroidered", "Printed"]),
            "quantity": qty,
            "unit_price": price,
            "line_total": round(price * qty, 2),
            "stain_type": random.choice(self.STAIN_TYPES),
            "stain_location": random.choice(["Front", "Collar", "Sleeve", "Hem", "Back", "None"]),
            "care_label": random.choice(["Wash cold", "Dry clean only", "Hand wash", "Iron low", "Do not bleach", "Machine wash 30C"]),
            "wash_temperature_c": random.choice([20, 30, 40, 60]),
            "special_instructions": random.choice(["", "Handle with care", "Separate colors", "Use mild detergent", "Check pockets"]),
            "damage_noted_on_intake": random.choice([False, False, False, True]),
            "status": random.choice(["pending", "pending", "washing", "ironing", "ready", "completed"]),
        }

    @keyword("Generate Laundry Order")
    def generate_laundry_order(self, customer_name=None, service_type=None, item_count=None, status=None, city=None, express=False):
        """Generates a laundry order with items, weights, taxes and ready time.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``item_count`` (default ``None``): Optional number of item items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``express`` (default ``False``): Optional express value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``customer_name``, ``customer_phone``, ``city``, ``branch``, ``service_type``, ``service_type_en``, ``express``, ``items``, ``received_at``.

        Example:
        | ${result}= | Generate Laundry Order |
        """
        if service_type:
            found = next((s for s in self.SERVICES if service_type in s), None)
            svc_ar, svc_en = found if found else (service_type, service_type)
        else:
            svc_ar, svc_en = random.choice(self.SERVICES)
        city = city or random.choice(self.CITIES)
        customer = customer_name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi', 'Al-Ghamdi'])}"
        count = int(item_count) if item_count is not None else random.randint(1, 8)
        now = self._now()
        order = {
            "order_id": f"ord_{secrets.token_hex(5)}",
            "order_number": f"LDR-{now.year}-{random.randint(10000, 99999)}",
            "customer_name": customer,
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "city": city,
            "branch": f"{city} Branch {random.randint(1, 5)}",
            "service_type": svc_ar,
            "service_type_en": svc_en,
            "express": bool(express) if express else random.choice([False, False, True]),
            "items": [],
            "received_at": self._iso(now),
        }
        items = [self.generate_laundry_item(order) for _ in range(count)]
        order["items"] = items
        subtotal = round(sum(item["line_total"] for item in items), 2)
        weight_kg = round(random.uniform(0.5, 18.0) * count, 1)
        express_fee = round(subtotal * 0.35, 2) if order["express"] else 0.0
        delivery_fee = random.choice([0.0, 0.0, 15.0, 25.0])
        vat = round((subtotal + express_fee + delivery_fee) * 0.15, 2)
        ready_hours = random.randint(4, 12) if order["express"] else random.randint(24, 72)
        ready_at = now + timedelta(hours=ready_hours)
        order.update({
            "items_count": len(items),
            "total_pieces": sum(item["quantity"] for item in items),
            "weight_kg": weight_kg,
            "subtotal": subtotal,
            "express_fee": express_fee,
            "delivery_fee": delivery_fee,
            "vat": vat,
            "total": round(subtotal + express_fee + delivery_fee + vat, 2),
            "currency": "SAR",
            "status": status or random.choice(self.ORDER_STATUSES),
            "ready_at": self._iso(ready_at),
            "promised_at": self._iso(ready_at + timedelta(hours=random.choice([0, 2, 6, 12]))),
            "payment_status": random.choice(["paid", "paid", "unpaid", "partial"]),
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Cash", "Credit Card"]),
            "pickup_required": order["express"] or random.choice([False, True]),
            "notes": random.choice(["", "Customer will pick up", "Call before delivery", "Fragile buttons", "Use hypoallergenic detergent"]),
        })
        return order

    @keyword("Generate Garment Tag")
    def generate_garment_tag(self, order=None, item=None):
        """Generates a barcode garment tag with care symbols and ready date.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``item`` (default ``None``): Optional item value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``tag_id``, ``tag_number``, ``barcode``, ``qr_code``, ``order_id``, ``order_number``, ``item_id``, ``garment_type``, ``fabric``, ``color``, ``sequence``, ``wash_temperature_c``, ``care_symbols``, ``ready_date``, ``branch``, ``status``, ``printed_at``.

        Example:
        | ${result}= | Generate Garment Tag |
        """
        order = order or self.generate_laundry_order()
        item = item or (order.get("items") or [self.generate_laundry_item(order)])[0]
        ready = date.today() + timedelta(days=random.randint(1, 4))
        return {
            "tag_id": f"tag_{secrets.token_hex(4)}",
            "tag_number": f"{random.randint(100000000, 999999999)}",
            "barcode": f"LDR{random.randint(1000000000000, 9999999999999)}",
            "qr_code": f"QR-{secrets.token_hex(5).upper()}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "item_id": item.get("item_id"),
            "garment_type": item.get("garment_type"),
            "fabric": item.get("fabric"),
            "color": item.get("color"),
            "sequence": random.randint(1, 20),
            "wash_temperature_c": item.get("wash_temperature_c", 30),
            "care_symbols": random.sample(["Wash 30C", "Do not bleach", "Iron low", "Dry clean", "Do not tumble dry", "Hand wash"], k=random.randint(2, 4)),
            "ready_date": ready.isoformat(),
            "branch": order.get("branch"),
            "status": random.choice(["active", "active", "processing", "detached", "archived"]),
            "printed_at": self._iso(self._now()),
        }

    @keyword("Generate Laundry Pickup Request")
    def generate_laundry_pickup_request(self, customer_name=None, city=None, address=None, slot_hours=None):
        """Generates a laundry pickup request with time slot, driver and estimated weight.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``address`` (default ``None``): Optional address value; the default or a generated value is used when omitted.
        - ``slot_hours`` (default ``None``): Optional duration/value for slot hours; generated when omitted.

        Returns:
        Dictionary with keys: ``request_id``, ``request_number``, ``customer_name``, ``customer_phone``, ``city``, ``address``, ``pickup_date``, ``slot_start``, ``slot_end``, ``slot_hours``, ``estimated_weight_kg``, ``estimated_items``, ``driver_name``, ``vehicle``, ``status``, ``collection_fee``, ``currency``, ``created_at``.

        Example:
        | ${result}= | Generate Laundry Pickup Request |
        """
        city = city or random.choice(self.CITIES)
        slot = self._now() + timedelta(hours=int(slot_hours) if slot_hours is not None else random.randint(1, 48))
        duration = random.choice([1, 2, 3])
        return {
            "request_id": f"pck_{secrets.token_hex(4)}",
            "request_number": f"PU-{random.randint(100000, 999999)}",
            "customer_name": customer_name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "city": city,
            "address": address or f"{random.choice(['Olaya Street', 'King Fahd Road', 'Tahlia Street', 'Corniche Road'])}, Building {random.randint(1000, 9999)}",
            "pickup_date": slot.date().isoformat(),
            "slot_start": self._iso(slot),
            "slot_end": self._iso(slot + timedelta(hours=duration)),
            "slot_hours": duration,
            "estimated_weight_kg": round(random.uniform(1, 20), 1),
            "estimated_items": random.randint(1, 15),
            "driver_name": f"{random.choice(['Ahmed', 'Khalid', 'Omar', 'Faisal'])} {random.choice(['Al-Harbi', 'Al-Qahtani'])}",
            "vehicle": random.choice(["Van 1", "Van 2", "Motorbike 1", "Pickup 1"]),
            "status": random.choice(["requested", "scheduled", "en_route", "picked_up", "failed", "cancelled"]),
            "collection_fee": random.choice([0.0, 0.0, 10.0, 20.0]),
            "currency": "SAR",
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Laundry Machine Cycle")
    def generate_laundry_machine_cycle(self, machine_number=None, program=None, load_weight_kg=None):
        """Generates a washing/drying machine cycle with program, temperature and timing.

        Arguments:
        - ``machine_number`` (default ``None``): Optional machine number value; the default or a generated value is used when omitted.
        - ``program`` (default ``None``): Optional program value; the default or a generated value is used when omitted.
        - ``load_weight_kg`` (default ``None``): Optional load weight kg value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``cycle_id``, ``machine_number``, ``machine_type``, ``program``, ``temperature_c``, ``spin_rpm``, ``capacity_kg``, ``load_weight_kg``, ``detergent_ml``, ``water_litres``, ``power_kwh``, ``started_at``, ``ended_at``, ``duration_minutes``, ``operator``, ``status``, ``error_code``.

        Example:
        | ${result}= | Generate Laundry Machine Cycle |
        """
        program = program or random.choice(self.MACHINE_PROGRAMS)
        start = self._now() - timedelta(minutes=random.randint(0, 300))
        duration = random.randint(20, 120)
        capacity = random.choice([8, 10, 12, 15, 20, 25, 40])
        return {
            "cycle_id": f"cyc_{secrets.token_hex(4)}",
            "machine_number": str(machine_number) if machine_number is not None else f"{random.choice(['W', 'D', 'X'])}{random.randint(1, 30):02d}",
            "machine_type": random.choice(["Washer", "Dryer", "Dry Cleaner", "Ironer", "Tunnel Washer"]),
            "program": program,
            "temperature_c": random.choice([20, 30, 40, 60, 80, 90]),
            "spin_rpm": random.choice([400, 600, 800, 1000, 1200, 1400]),
            "capacity_kg": capacity,
            "load_weight_kg": round(float(load_weight_kg), 1) if load_weight_kg is not None else round(random.uniform(2, capacity), 1),
            "detergent_ml": random.randint(20, 250),
            "water_litres": random.randint(20, 180),
            "power_kwh": round(random.uniform(0.3, 6.5), 2),
            "started_at": self._iso(start),
            "ended_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "operator": f"op_{secrets.token_hex(3)}",
            "status": random.choice(["completed", "running", "queued", "error", "maintenance"]),
            "error_code": random.choice([None, None, None, "E01", "E12", "E45"]) if random.random() < 0.2 else None,
        }

    @keyword("Generate Laundry Subscription")
    def generate_laundry_subscription(self, customer_name=None, plan=None, city=None):
        """Generates a laundry subscription plan record with usage and renewal dates.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``city`` (default ``None``): Optional city name override.

        Returns:
        Dictionary with keys: ``subscription_id``, ``customer_name``, ``plan``, ``city``, ``price``, ``currency``, ``item_limit``, ``items_used``, ``items_remaining``, ``start_date``, ``end_date``, ``auto_renew``, ``pickup_days``, ``status``, ``payment_method``, ``created_at``.

        Example:
        | ${result}= | Generate Laundry Subscription |
        """
        plan = plan or random.choice(self.PLANS)
        limits = {"Pay As You Go": 0, "Monthly Basic": 40, "Monthly Unlimited": 999, "Family Plan": 80, "Corporate Plan": 500}
        prices = {"Pay As You Go": 0, "Monthly Basic": 299, "Monthly Unlimited": 699, "Family Plan": 499, "Corporate Plan": 2499}
        limit = limits.get(plan, 40)
        used = random.randint(0, max(0, limit // 2)) if limit else random.randint(0, 20)
        start = date.today() - timedelta(days=random.randint(1, 25))
        end = start + timedelta(days=30)
        return {
            "subscription_id": f"sub_{secrets.token_hex(4)}",
            "customer_name": customer_name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "plan": plan,
            "city": city or random.choice(self.CITIES),
            "price": float(prices.get(plan, 299)),
            "currency": "SAR",
            "item_limit": limit,
            "items_used": used,
            "items_remaining": max(0, limit - used) if limit else None,
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "auto_renew": random.choice([True, True, False]),
            "pickup_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu"], k=random.randint(1, 3)),
            "status": "active" if end >= date.today() else random.choice(["expired", "cancelled", "active"]),
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Credit Card"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 300))),
        }

    @keyword("Generate Laundry Damage Claim")
    def generate_laundry_damage_claim(self, order=None, item=None, issue=None):
        """Generates a laundry damage/quality claim with compensation and status.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``item`` (default ``None``): Optional item value; the default or a generated value is used when omitted.
        - ``issue`` (default ``None``): Optional issue description override.

        Returns:
        Dictionary with keys: ``claim_id``, ``claim_number``, ``order_id``, ``order_number``, ``item_id``, ``garment_type``, ``customer_name``, ``issue``, ``description``, ``claimed_amount``, ``approved_amount``, ``currency``, ``status``, ``resolution``, ``submitted_at``, ``resolved_at``, ``handled_by``, ``compensation_method``.

        Example:
        | ${result}= | Generate Laundry Damage Claim |
        """
        order = order or self.generate_laundry_order()
        item = item or (order.get("items") or [self.generate_laundry_item(order)])[0]
        issue = issue or random.choice(self.CLAIM_ISSUES)
        claim_amount = round(random.uniform(30, 800), 2)
        return {
            "claim_id": f"clm_{secrets.token_hex(4)}",
            "claim_number": f"DMG-{random.randint(100000, 999999)}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "item_id": item.get("item_id"),
            "garment_type": item.get("garment_type"),
            "customer_name": order.get("customer_name"),
            "issue": issue,
            "description": f"Customer reported {issue.lower()} on {item.get('garment_type', 'item')}",
            "claimed_amount": claim_amount,
            "approved_amount": round(claim_amount * random.uniform(0.3, 1.0), 2) if random.random() < 0.7 else 0.0,
            "currency": "SAR",
            "status": random.choice(["submitted", "reviewing", "approved", "rejected", "compensated", "closed"]),
            "resolution": random.choice(["Refund issued", "Free re-clean", "Partial compensation", "Rejected - normal wear", "Pending review", "Replacement"]),
            "submitted_at": self._iso(self._now() - timedelta(days=random.randint(0, 20))),
            "resolved_at": self._iso(self._now() - timedelta(days=random.randint(0, 5))) if random.random() < 0.6 else None,
            "handled_by": f"agent_{secrets.token_hex(3)}",
            "compensation_method": random.choice(["Cash", "Bank Transfer", "Wallet Credit", "Voucher", None]),
        }
