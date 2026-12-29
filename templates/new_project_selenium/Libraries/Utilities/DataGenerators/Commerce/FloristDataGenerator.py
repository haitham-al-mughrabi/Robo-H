import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class FloristDataGenerator:
    """
    Robot Framework library for florist/flower-shop test data: flowers,
    arrangements, orders, deliveries, subscriptions and event floral setups.

    Examples:
    | ${arrangement}= | Generate Flower Arrangement | occasion="Wedding" |
    | ${order}= | Generate Florist Order | arrangement=${arrangement} |
    | ${delivery}= | Generate Flower Delivery | order=${order} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    FLOWERS = [
        ("Rose", "Red", "وردة"), ("Tulip", "Pink", "توليب"), ("Lily", "White", "زنبق"),
        ("Orchid", "Purple", "أوركيد"), ("Carnation", "Peach", "قرنفل"), ("Sunflower", "Yellow", "عباد الشمس"),
        ("Hydrangea", "Blue", "هيدرانجيا"), ("Peony", "Pink", "بيوني"), ("Jasmine", "White", "ياسمين"),
        ("Lavender", "Purple", "لافندر"), ("Gerbera", "Orange", "جيربيرا"), ("Baby's Breath", "White", "زهرة الجنة"),
    ]
    ARRANGEMENT_TYPES = ["Bouquet", "Vase Arrangement", "Flower Box", "Basket", "Centerpiece", "Standing Wreath", "Boutonniere", "Hanging Installation"]
    OCCASIONS = ["Birthday", "Wedding", "Anniversary", "Graduation", "Congratulations", "Sympathy", "Get Well Soon", "New Baby", "Ramadan", "Eid", "Valentine's Day", "Corporate Event"]
    COLORS = ["Red", "White", "Pink", "Yellow", "Purple", "Orange", "Blue", "Mixed", "Peach", "Burgundy"]
    WRAPPINGS = ["Kraft paper", "White paper", "Luxury black wrap", "Box with satin ribbon", "Glass vase", "Ceramic pot", "Basket with ribbon"]
    STATUSES = ["new", "confirmed", "preparing", "ready", "out_for_delivery", "delivered", "cancelled"]
    DELIVERY_TYPES = ["Standard Delivery", "Same Day", "Express 2-Hour", "Pickup", "Scheduled Delivery"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Flower Types")
    def get_flower_types(self):
        """Returns flower types with English/Arabic names and common colors.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``name_en``, ``color``, ``name_ar``.

        Example:
        | ${values}= | Get Flower Types |
        """
        return [{"name_en": en, "color": color, "name_ar": ar} for en, color, ar in self.FLOWERS]

    @keyword("Get Florist Occasions")
    def get_florist_occasions(self):
        """Returns supported flower-gifting occasions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Florist Occasions |
        """
        return list(self.OCCASIONS)

    @keyword("Generate Flower Bouquet")
    def generate_flower_bouquet(self, name=None, occasion=None, stem_count=None, color_scheme=None):
        """Generates a flower bouquet with stems, wrapping and care instructions.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``occasion`` (default ``None``): Optional occasion value; the default or a generated value is used when omitted.
        - ``stem_count`` (default ``None``): Optional number of stem items; randomized when omitted.
        - ``color_scheme`` (default ``None``): Optional color scheme value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``bouquet_id``, ``name``, ``occasion``, ``stem_count``, ``flowers``, ``color_scheme``, ``wrapping``, ``wrapping_cost``, ``filler``, ``addons``, ``card_message``, ``cost``, ``price``, ``currency``, ``freshness_days``, ``care_instructions``, ``available``.

        Example:
        | ${result}= | Generate Flower Bouquet |
        """
        occasion = occasion or random.choice(self.OCCASIONS)
        if occasion not in self.OCCASIONS:
            raise ValueError(f"Unsupported occasion '{occasion}'")
        stems = int(stem_count) if stem_count is not None else random.choice([5, 7, 11, 15, 21, 33, 51, 101])
        flowers = []
        remaining = stems
        categories = random.sample(self.FLOWERS, k=min(random.randint(1, 3), stems))
        for index, flower in enumerate(categories):
            count = remaining if index == len(categories) - 1 else random.randint(1, max(1, remaining - (len(categories) - index - 1)))
            flowers.append({
                "name_en": flower[0],
                "name_ar": flower[2],
                "color": flower[1],
                "stems": count,
                "stem_price": round(random.uniform(3, 18), 2),
            })
            remaining -= count
        cost = round(sum(item["stems"] * item["stem_price"] for item in flowers), 2)
        wrapping = random.choice(self.WRAPPINGS)
        wrapping_cost = round(random.uniform(8, 60), 2)
        card = random.choice(["", "Happy Birthday!", "Congratulations!", "With love", "Best wishes", "Feel better soon", "بمناسبة النجاح", "تهانينا", "ألف مبروك"])
        price = round((cost + wrapping_cost) * random.uniform(1.8, 2.8), 2)
        return {
            "bouquet_id": f"bqt_{secrets.token_hex(4)}",
            "name": name or f"{occasion} {random.choice(self.COLORS)} Bouquet",
            "occasion": occasion,
            "stem_count": stems,
            "flowers": flowers,
            "color_scheme": color_scheme or random.choice(self.COLORS),
            "wrapping": wrapping,
            "wrapping_cost": wrapping_cost,
            "filler": random.choice(["Baby's Breath", "Eucalyptus", "Ruscus", "Fern", "None"]),
            "addons": random.sample(["Chocolate Box", "Teddy Bear", "Balloon", "Greeting Card", "Scented Candle", "Vase"], k=random.randint(0, 3)),
            "card_message": card,
            "cost": cost,
            "price": price,
            "currency": "SAR",
            "freshness_days": random.choice([3, 5, 7, 10]),
            "care_instructions": "Trim stems at an angle, change water every 2 days and keep away from direct sunlight.",
            "available": random.choice([True, True, True, False]),
        }

    @keyword("Generate Flower Arrangement")
    def generate_flower_arrangement(self, name=None, arrangement_type=None, occasion=None, size=None):
        """Generates a flower arrangement/centerpiece with dimensions and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``arrangement_type`` (default ``None``): Optional arrangement type override; a realistic value is chosen when omitted.
        - ``occasion`` (default ``None``): Optional occasion value; the default or a generated value is used when omitted.
        - ``size`` (default ``None``): Optional size override or crew size depending on the keyword.

        Returns:
        Dictionary with keys: ``arrangement_id``, ``name``, ``arrangement_type``, ``occasion``, ``size``, ``stems_total``, ``flowers``, ``container``, ``dimensions_cm``, ``color_scheme``, ``greenery``, ``price``, ``currency``, ``setup_required``, ``preparation_hours``, ``freshness_days``, ``status``, ``created_at``, ``height``, ``width``.

        Example:
        | ${result}= | Generate Flower Arrangement |
        """
        arrangement_type = arrangement_type or random.choice(self.ARRANGEMENT_TYPES)
        if arrangement_type not in self.ARRANGEMENT_TYPES:
            raise ValueError(f"Unsupported arrangement_type '{arrangement_type}'")
        occasion = occasion or random.choice(self.OCCASIONS)
        tier = size or random.choice(["Small", "Medium", "Large", "Luxury", "Extra Large"])
        tier_multiplier = {"Small": 1.0, "Medium": 1.4, "Large": 1.9, "Luxury": 2.6, "Extra Large": 3.5}.get(tier, 1.0)
        stems = int(random.choice([15, 25, 40, 60, 100, 150]) * tier_multiplier)
        flowers = []
        remaining = stems
        chosen = random.sample(self.FLOWERS, k=random.randint(2, 4))
        for index, flower in enumerate(chosen):
            count = remaining if index == len(chosen) - 1 else random.randint(1, max(1, remaining // 2))
            flowers.append({"name_en": flower[0], "color": flower[1], "stems": count, "name_ar": flower[2]})
            remaining -= count
        base_price = round(random.uniform(120, 350) * tier_multiplier, 2)
        return {
            "arrangement_id": f"arr_{secrets.token_hex(4)}",
            "name": name or f"{tier} {arrangement_type} - {occasion}",
            "arrangement_type": arrangement_type,
            "occasion": occasion,
            "size": tier,
            "stems_total": sum(item["stems"] for item in flowers),
            "flowers": flowers,
            "container": random.choice(["Glass Vase", "Ceramic Pot", "Wooden Box", "Woven Basket", "Metal Stand", "Acrylic Box"]),
            "dimensions_cm": {"height": random.randint(20, 120), "width": random.randint(18, 90)},
            "color_scheme": random.choice(self.COLORS),
            "greenery": random.sample(["Eucalyptus", "Ruscus", "Palm Leaves", "Fern", "Olive Branches"], k=random.randint(0, 2)),
            "price": base_price,
            "currency": "SAR",
            "setup_required": arrangement_type in ("Standing Wreath", "Hanging Installation", "Centerpiece"),
            "preparation_hours": random.choice([1, 2, 3, 4, 6, 12, 24]),
            "freshness_days": random.choice([3, 5, 7]),
            "status": random.choice(["active", "active", "active", "seasonal", "unavailable"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 200))),
        }

    @keyword("Generate Florist Order")
    def generate_florist_order(self, customer_name=None, bouquet=None, arrangement=None, occasion=None, city=None, status=None):
        """Generates a florist order with recipient, delivery slot, card and totals.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``bouquet`` (default ``None``): Optional bouquet value; the default or a generated value is used when omitted.
        - ``arrangement`` (default ``None``): Optional arrangement value; the default or a generated value is used when omitted.
        - ``occasion`` (default ``None``): Optional occasion value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``customer_name``, ``customer_phone``, ``recipient_name``, ``recipient_phone``, ``city``, ``delivery_address``, ``occasion``, ``bouquet``, ``arrangement``, ``card_message``, ``gift_wrap``, ``delivery_date``, ``delivery_slot``, ``same_day``, ``subtotal``, ``delivery_fee``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``status``, ``florist``, ``created_at``, ``notes``.

        Example:
        | ${result}= | Generate Florist Order |
        """
        bouquet = bouquet or (None if arrangement else self.generate_flower_bouquet(occasion=occasion))
        arrangement = arrangement or None
        subtotal = float((bouquet or {}).get("price") or (arrangement or {}).get("price") or self.generate_flower_bouquet().get("price", 200))
        occasion = occasion or (bouquet or {}).get("occasion") or (arrangement or {}).get("occasion") or random.choice(self.OCCASIONS)
        city = city or random.choice(self.CITIES)
        delivery_fee = random.choice([0.0, 0.0, 15.0, 25.0, 40.0])
        vat = round((subtotal + delivery_fee) * 0.15, 2)
        now = self._now()
        delivery_day = now.date() + timedelta(days=random.choice([0, 0, 1, 2, 3]))
        slot = random.choice(["09:00-12:00", "12:00-15:00", "15:00-18:00", "18:00-21:00"])
        return {
            "order_id": f"flo_{secrets.token_hex(5)}",
            "order_number": f"FL-{now.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "recipient_name": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "recipient_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "city": city,
            "delivery_address": f"{random.choice(['Olaya Street', 'King Fahd Road', 'Tahlia Street', 'Corniche Road'])}, Building {random.randint(1000, 9999)}",
            "occasion": occasion,
            "bouquet": bouquet,
            "arrangement": arrangement,
            "card_message": random.choice(["Happy Birthday!", "Congratulations!", "With love", "Best wishes", "ألف مبروك", "تهانينا"]),
            "gift_wrap": random.choice([True, True, False]),
            "delivery_date": delivery_day.isoformat(),
            "delivery_slot": slot,
            "same_day": delivery_day == now.date(),
            "subtotal": round(subtotal, 2),
            "delivery_fee": delivery_fee,
            "vat": vat,
            "total": round(subtotal + delivery_fee + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Cash", "Credit Card"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending"]),
            "status": status or random.choice(self.STATUSES),
            "florist": f"flo_{secrets.token_hex(3)}",
            "created_at": self._iso(now),
            "notes": random.choice(["", "Call recipient before delivery", "Leave at reception", "No card message", "Handle with care"]),
        }

    @keyword("Generate Flower Delivery")
    def generate_flower_delivery(self, order=None, city=None, delivery_type=None, driver_name=None, status=None):
        """Generates a flower delivery record with driver, time window and status.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``delivery_type`` (default ``None``): Optional delivery type override; a realistic value is chosen when omitted.
        - ``driver_name`` (default ``None``): Optional driver name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``delivery_id``, ``delivery_number``, ``order_id``, ``order_number``, ``recipient_name``, ``recipient_phone``, ``city``, ``address``, ``delivery_type``, ``delivery_date``, ``delivery_slot``, ``driver_name``, ``driver_phone``, ``vehicle``, ``dispatch_at``, ``eta_at``, ``temperature_c``, ``water_pack_included``, ``status``, ``proof_of_delivery``, ``recipient_signature``, ``delivery_fee``, ``currency``, ``notes``.

        Example:
        | ${result}= | Generate Flower Delivery |
        """
        order = order or self.generate_florist_order()
        city = city or order.get("city") or random.choice(self.CITIES)
        delivery_type = delivery_type or random.choice(self.DELIVERY_TYPES)
        dispatched = self._now() + timedelta(hours=random.randint(1, 36))
        return {
            "delivery_id": f"fdl_{secrets.token_hex(4)}",
            "delivery_number": f"FD-{random.randint(100000, 999999)}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "recipient_name": order.get("recipient_name"),
            "recipient_phone": order.get("recipient_phone"),
            "city": city,
            "address": order.get("delivery_address"),
            "delivery_type": delivery_type,
            "delivery_date": order.get("delivery_date"),
            "delivery_slot": order.get("delivery_slot"),
            "driver_name": driver_name or f"{random.choice(['Ahmed', 'Khalid', 'Omar', 'Faisal'])} {random.choice(['Al-Harbi', 'Al-Qahtani'])}",
            "driver_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "vehicle": random.choice(["Refrigerated Van 1", "Refrigerated Van 2", "Motorbike 1", "Pickup 1"]),
            "dispatch_at": self._iso(dispatched),
            "eta_at": self._iso(dispatched + timedelta(minutes=random.randint(20, 180))),
            "temperature_c": round(random.uniform(4, 12), 1),
            "water_pack_included": random.choice([True, True, False]),
            "status": status or random.choice(["scheduled", "scheduled", "dispatched", "in_transit", "delivered", "delivered", "failed"]),
            "proof_of_delivery": random.choice([True, True, False]),
            "recipient_signature": random.choice([True, False]),
            "delivery_fee": float(order.get("delivery_fee", 0)),
            "currency": "SAR",
            "notes": random.choice(["", "Call on arrival", "Deliver to security desk", "Fragile arrangement"]),
        }

    @keyword("Generate Flower Subscription")
    def generate_flower_subscription(self, customer_name=None, plan=None, city=None, frequency=None):
        """Generates a recurring flower subscription with frequency and renewal data.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``frequency`` (default ``None``): Optional frequency value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``customer_name``, ``plan``, ``frequency``, ``deliveries_per_month``, ``city``, ``delivery_address``, ``price_per_month``, ``currency``, ``start_date``, ``end_date``, ``next_delivery_date``, ``preferred_day``, ``preferred_time``, ``flower_preferences``, ``color_preference``, ``auto_renew``, ``deliveries_completed``, ``status``, ``payment_method``, ``created_at``.

        Example:
        | ${result}= | Generate Flower Subscription |
        """
        plan = plan or random.choice(["Weekly Fresh", "Bi-Weekly", "Monthly Blooms", "Office Plan", "Luxury Weekly", "Seasonal Box"])
        frequency = frequency or random.choice(["weekly", "biweekly", "monthly"])
        arrivals = {"weekly": 4, "biweekly": 2, "monthly": 1}.get(frequency, 1)
        price_map = {"Weekly Fresh": 450, "Bi-Weekly": 280, "Monthly Blooms": 180, "Office Plan": 1200, "Luxury Weekly": 1500, "Seasonal Box": 350}
        monthly = float(price_map.get(plan, 300))
        start = date.today() - timedelta(days=random.randint(1, 20))
        end = start + timedelta(days=365)
        return {
            "subscription_id": f"fsub_{secrets.token_hex(4)}",
            "customer_name": customer_name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "plan": plan,
            "frequency": frequency,
            "deliveries_per_month": arrivals,
            "city": city or random.choice(self.CITIES),
            "delivery_address": f"{random.choice(['Olaya Street', 'King Fahd Road', 'Tahlia Street'])}, {random.choice(self.CITIES)}",
            "price_per_month": monthly,
            "currency": "SAR",
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "next_delivery_date": (date.today() + timedelta(days=random.randint(1, 14))).isoformat(),
            "preferred_day": random.choice(["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"]),
            "preferred_time": random.choice(["09:00-12:00", "12:00-15:00", "15:00-18:00"]),
            "flower_preferences": random.sample([f[0] for f in self.FLOWERS], k=min(len([f[0] for f in self.FLOWERS]), random.randint(1, 3))),
            "color_preference": random.choice(self.COLORS),
            "auto_renew": random.choice([True, True, False]),
            "deliveries_completed": random.randint(0, 40),
            "status": random.choice(["active", "active", "active", "paused", "cancelled", "expired"]),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 300))),
        }

    @keyword("Generate Floral Event Setup")
    def generate_floral_event_setup(self, event_name=None, event_type=None, guest_count=None, venue=None):
        """Generates an event floral design setup with arrangements, setup crew and total.

        Arguments:
        - ``event_name`` (default ``None``): JavaScript event name to dispatch (for example ``click``).
        - ``event_type`` (default ``None``): Optional event type override; a realistic value is chosen when omitted.
        - ``guest_count`` (default ``None``): Optional number of guest items; randomized when omitted.
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``setup_id``, ``event_name``, ``event_type``, ``event_date``, ``venue``, ``city``, ``guest_count``, ``tables_count``, ``centerpiece``, ``centerpiece_quantity``, ``centerpiece_total``, ``stage_arrangement``, ``entrance_arrangement``, ``color_palette``, ``flowers``, ``setup_crew``, ``setup_hours``, ``teardown_included``, ``subtotal``, ``setup_fee``, ``vat``, ``total``, ``deposit``, ``currency``, ``status``, ``planner``, ``notes``.

        Example:
        | ${result}= | Generate Floral Event Setup |
        """
        event_type = event_type or random.choice(["Wedding", "Corporate Gala", "Engagement", "Conference", "Birthday", "Product Launch", "Ramadan Iftar"])
        guests = int(guest_count) if guest_count is not None else random.choice([30, 50, 100, 200, 350, 500])
        tables = max(1, guests // random.randint(8, 12))
        centerpieces = [self.generate_flower_arrangement(arrangement_type="Centerpiece", occasion="Wedding" if event_type == "Wedding" else "Corporate Event") for _ in range(min(5, tables))]
        centerpiece_total = round(sum(item["price"] for item in centerpieces) * tables / max(1, len(centerpieces)), 2)
        stage_flower = self.generate_flower_arrangement(arrangement_type="Hanging Installation", size="Luxury", occasion="Wedding" if event_type == "Wedding" else "Corporate Event")
        entrance_flower = self.generate_flower_arrangement(arrangement_type="Standing Wreath", size="Large", occasion="Wedding" if event_type == "Wedding" else "Corporate Event")
        subtotal = round(centerpiece_total + stage_flower["price"] + entrance_flower["price"], 2)
        setup_fee = round(random.uniform(300, 2500), 2)
        vat = round((subtotal + setup_fee) * 0.15, 2)
        event_day = date.today() + timedelta(days=random.randint(3, 90))
        return {
            "setup_id": f"fevt_{secrets.token_hex(4)}",
            "event_name": event_name or f"{event_type} Floral Design",
            "event_type": event_type,
            "event_date": event_day.isoformat(),
            "venue": venue or random.choice(["Riyadh Marriott Ballroom", "King Fahd Conference Center", "AlUla Events Tent", "Jeddah Hilton Hall", "Private Villa"]),
            "city": random.choice(self.CITIES),
            "guest_count": guests,
            "tables_count": tables,
            "centerpiece": centerpieces[0],
            "centerpiece_quantity": tables,
            "centerpiece_total": centerpiece_total,
            "stage_arrangement": stage_flower,
            "entrance_arrangement": entrance_flower,
            "color_palette": random.sample(self.COLORS, k=min(3, len(self.COLORS))),
            "flowers": random.sample([f[0] for f in self.FLOWERS], k=min(len([f[0] for f in self.FLOWERS]), random.randint(3, 6))),
            "setup_crew": random.randint(2, 10),
            "setup_hours": random.choice([2, 3, 4, 6, 8]),
            "teardown_included": random.choice([True, True, False]),
            "subtotal": subtotal,
            "setup_fee": setup_fee,
            "vat": vat,
            "total": round(subtotal + setup_fee + vat, 2),
            "deposit": round((subtotal + setup_fee + vat) * 0.3, 2),
            "currency": "SAR",
            "status": random.choice(["proposal", "confirmed", "confirmed", "in_progress", "completed", "cancelled"]),
            "planner": f"planner_{secrets.token_hex(3)}",
            "notes": random.choice(["", "Client requested white roses", "Setup after 4 PM", "Reuse vases from previous event"]),
        }
