import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class WeddingDataGenerator:
    """
    Robot Framework library for wedding-planning test data: weddings, guests,
    vendors, budget items, timeline tasks, table plans and RSVPs.

    Examples:
    | ${wedding}= | Generate Wedding Profile | guest_count=250 |
    | ${guest}= | Generate Wedding Guest | wedding=${wedding} |
    | ${vendor}= | Generate Wedding Vendor | wedding=${wedding} | category="Photography" |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    STYLES = ["Classic", "Modern", "Traditional Saudi", "Garden", "Beach", "Luxury Ballroom", "Rustic", "Minimalist", "Royal"]
    VENUE_TYPES = ["Hotel Ballroom", "Wedding Hall", "Outdoor Tent", "Garden Villa", "Beach Resort", "Heritage Venue", "Private Farm"]
    VENDOR_CATEGORIES = ["Venue", "Catering", "Photography", "Videography", "Florist", "DJ & Music", "Wedding Planner", "Bridal Dress", "Groom Attire", "Makeup Artist", "Invitations", "Transportation", "Cake & Desserts", "Lighting & Decor"]
    BUDGET_CATEGORIES = ["Venue", "Catering", "Photography", "Videography", "Attire", "Beauty", "Flowers", "Music & Entertainment", "Invitations", "Rings", "Transportation", "Cake", "Decor", "Planner", "Miscellaneous"]
    RSVP_STATUSES = ["pending", "pending", "attending", "attending", "declined", "maybe"]
    RELATIONS = ["Father", "Mother", "Brother", "Sister", "Cousin", "Friend", "Colleague", "Neighbor", "Uncle", "Aunt"]
    MEALS = ["Traditional Saudi", "Buffet", "Plated", "Vegetarian", "Vegan", "Gluten-Free", "Kids Meal", "Halal"]
    TASK_CATEGORIES = ["Venue", "Attire", "Catering", "Invitations", "Photography", "Beauty", "Transport", "Decor", "Marriage Contract", "Honeymoon"]
    STATUSES = ["planning", "planning", "vendor_booking", "confirmed", "in_progress", "completed", "postponed", "cancelled"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "Abha"]
    FIRST_NAMES = ["Ahmed", "Mohammed", "Khalid", "Faisal", "Saud", "Sara", "Noura", "Reem", "Layla", "Mariam", "Hessa", "Jawaher"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Dosari", "Al-Shammari", "Al-Malki"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(WeddingDataGenerator.FIRST_NAMES)} {random.choice(WeddingDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _wedding_date(wedding=None, days_ahead=None):
        if wedding and wedding.get("wedding_date"):
            return date.fromisoformat(str(wedding["wedding_date"])[:10])
        if days_ahead is not None:
            return date.today() + timedelta(days=int(days_ahead))
        return date.today() + timedelta(days=random.choice([7, 30, 60, 90, 120, 180, 240, 365]))

    @keyword("Get Wedding Styles")
    def get_wedding_styles(self):
        """Returns supported wedding styles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Wedding Styles |
        """
        return list(self.STYLES)

    @keyword("Get Wedding Vendor Categories")
    def get_wedding_vendor_categories(self):
        """Returns supported wedding vendor categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Wedding Vendor Categories |
        """
        return list(self.VENDOR_CATEGORIES)

    @keyword("Generate Wedding Profile")
    def generate_wedding_profile(
        self,
        bride_name=None,
        groom_name=None,
        wedding_date=None,
        guest_count=None,
        budget=None,
        city=None,
        style=None,
    ):
        """Generates a wedding profile with date, venue, guest count and budget status.

        Arguments:
        - ``bride_name`` (default ``None``): Optional bride name override; a realistic value is chosen when omitted.
        - ``groom_name`` (default ``None``): Optional groom name override; a realistic value is chosen when omitted.
        - ``wedding_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``guest_count`` (default ``None``): Optional number of guest items; randomized when omitted.
        - ``budget`` (default ``None``): Optional budget value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``style`` (default ``None``): Optional style override for the artist or design.

        Returns:
        Dictionary with keys: ``wedding_id``, ``wedding_code``, ``bride_name``, ``groom_name``, ``couple_name``, ``wedding_date``, ``wedding_time``, ``day_of_week``, ``days_until``, ``city``, ``venue_name``, ``venue_type``, ``guest_count``, ``confirmed_guests``, ``style``, ``color_palette``, ``budget``, ``amount_spent``, ``amount_remaining``, ``currency``, ``planner_name``, ``planner_phone``, ``marriage_contract_date``, ``rsvp_deadline``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Wedding Profile |
        """
        bride = bride_name or self._person()
        groom = groom_name or self._person()
        if wedding_date:
            day = date.fromisoformat(str(wedding_date)[:10])
        else:
            day = self._wedding_date(days_ahead=random.randint(-10, 300))
        guests = int(guest_count) if guest_count is not None else random.choice([50, 100, 150, 200, 300, 400, 600])
        total_budget = round(float(budget), 2) if budget is not None else round(random.uniform(30000, 350000), 2)
        spent = round(total_budget * random.uniform(0.15, 0.85), 2)
        city = city or random.choice(self.CITIES)
        style = style or random.choice(self.STYLES)
        venue_type = random.choice(self.VENUE_TYPES)
        days_until = (day - date.today()).days
        return {
            "wedding_id": f"wed_{secrets.token_hex(4)}",
            "wedding_code": f"W-{day.year}-{random.randint(1000, 9999)}",
            "bride_name": bride,
            "groom_name": groom,
            "couple_name": f"{bride} & {groom}",
            "wedding_date": day.isoformat(),
            "wedding_time": random.choice(["17:00", "18:00", "19:00", "19:30", "20:00"]),
            "day_of_week": day.strftime("%A"),
            "days_until": days_until,
            "city": city,
            "venue_name": f"{city} {random.choice(['Grand', 'Royal', 'Golden', 'Pearl', 'Oasis', 'Heritage'])} {venue_type}",
            "venue_type": venue_type,
            "guest_count": guests,
            "confirmed_guests": int(guests * random.uniform(0.5, 0.95)),
            "style": style,
            "color_palette": random.sample(["White", "Gold", "Blush", "Sage", "Navy", "Burgundy", "Dusty Rose", "Emerald", "Champagne"], k=3),
            "budget": total_budget,
            "amount_spent": spent,
            "amount_remaining": round(total_budget - spent, 2),
            "currency": "SAR",
            "planner_name": self._person(),
            "planner_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "marriage_contract_date": (day - timedelta(days=random.randint(0, 30))).isoformat(),
            "rsvp_deadline": (day - timedelta(days=random.randint(14, 45))).isoformat(),
            "status": random.choice(self.STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 200))),
        }

    @keyword("Generate Wedding Guest")
    def generate_wedding_guest(self, wedding=None, name=None, relation=None, side=None, rsvp_status=None):
        """Generates a wedding guest with side, RSVP, meal choice, dietary notes and table.

        Arguments:
        - ``wedding`` (default ``None``): Optional wedding value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``relation`` (default ``None``): Optional relation value; the default or a generated value is used when omitted.
        - ``side`` (default ``None``): Optional side value; the default or a generated value is used when omitted.
        - ``rsvp_status`` (default ``None``): Optional rsvp status override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``guest_id``, ``wedding_id``, ``guest_name``, ``relation``, ``side``, ``group``, ``phone``, ``email``, ``rsvp_status``, ``attending``, ``plus_one``, ``plus_one_name``, ``meal_preference``, ``dietary_restrictions``, ``invitation_sent``, ``invitation_channel``, ``table_number``, ``seat_number``, ``needs_transport``, ``is_vip``, ``notes``, ``rsvp_date``.

        Example:
        | ${result}= | Generate Wedding Guest |
        """
        wedding = wedding or self.generate_wedding_profile()
        name = name or self._person()
        relation = relation or random.choice(self.RELATIONS)
        side = side or random.choice(["Bride", "Groom"])
        if rsvp_status:
            rsvp = rsvp_status
        else:
            rsvp = random.choice(self.RSVP_STATUSES)
        attending = rsvp == "attending"
        return {
            "guest_id": f"gst_{secrets.token_hex(4)}",
            "wedding_id": wedding.get("wedding_id"),
            "guest_name": name,
            "relation": relation,
            "side": side,
            "group": random.choice(["Family", "Friends", "Work", "Neighbors", "VIP", "Children"]),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"guest_{secrets.token_hex(3)}@example.sa",
            "rsvp_status": rsvp,
            "attending": attending,
            "plus_one": attending and random.choice([False, False, True]),
            "plus_one_name": self._person() if attending and random.random() < 0.3 else None,
            "meal_preference": random.choice(self.MEALS) if attending else None,
            "dietary_restrictions": random.sample(["Nut allergy", "Dairy-free", "Gluten-free", "No seafood", "Low sodium", "None"], k=1),
            "invitation_sent": random.choice([True, True, True, False]),
            "invitation_channel": random.choice(["WhatsApp", "Printed Card", "Email", "Digital Link"]),
            "table_number": random.randint(1, 30) if attending else None,
            "seat_number": random.randint(1, 10) if attending else None,
            "needs_transport": attending and random.choice([True, False]),
            "is_vip": relation in ("Father", "Mother", "Brother", "Sister") and random.choice([True, False]),
            "notes": random.choice(["", "Bringing children", "Wheelchair access needed", "Arriving late", "Photographer friend"]),
            "rsvp_date": (date.today() - timedelta(days=random.randint(0, 60))).isoformat() if rsvp != "pending" else None,
        }

    @keyword("Generate Wedding Vendor")
    def generate_wedding_vendor(self, wedding=None, category=None, vendor_name=None, status=None):
        """Generates a wedding vendor booking with quote, deposit, contract and rating.

        Arguments:
        - ``wedding`` (default ``None``): Optional wedding value; the default or a generated value is used when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``vendor_name`` (default ``None``): Optional vendor name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``vendor_id``, ``wedding_id``, ``vendor_name``, ``category``, ``contact_name``, ``phone``, ``email``, ``city``, ``quoted_price``, ``package_description``, ``deposit_paid``, ``balance_due``, ``currency``, ``contract_signed``, ``contract_date``, ``deliverables``, ``rating``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Wedding Vendor |
        """
        wedding = wedding or self.generate_wedding_profile()
        category = category or random.choice(self.VENDOR_CATEGORIES)
        if category not in self.VENDOR_CATEGORIES:
            raise ValueError(f"Unsupported vendor category '{category}'")
        quoted = round(random.uniform(1500, 85000), 2)
        deposit = round(quoted * random.choice([0.0, 0.2, 0.3, 0.5]), 2)
        vendor = vendor_name or f"{random.choice(['Al Noor', 'Royal', 'Golden', 'Oasis', 'Pearl', 'Saudi', 'Modern'])} {category} {random.choice(['Studio', 'House', 'Company', 'Collection', 'Events'])}"
        days = int(wedding.get("days_until", 90))
        return {
            "vendor_id": f"vnd_{secrets.token_hex(4)}",
            "wedding_id": wedding.get("wedding_id"),
            "vendor_name": vendor,
            "category": category,
            "contact_name": self._person(),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"vendor_{secrets.token_hex(3)}@example.sa",
            "city": wedding.get("city", random.choice(self.CITIES)),
            "quoted_price": quoted,
            "package_description": random.choice(["Full-day coverage", "Premium package", "Gold package", "Custom package", "Basic package"]),
            "deposit_paid": deposit,
            "balance_due": round(quoted - deposit, 2),
            "currency": "SAR",
            "contract_signed": deposit > 0 or random.choice([True, False]),
            "contract_date": (date.today() - timedelta(days=random.randint(5, 120))).isoformat(),
            "deliverables": random.sample(["Setup and teardown", "Team of 4", "Online gallery", "Highlight video", "Tasting session", "Bridal suite", "Transport", "Late-night snack"], k=random.randint(2, 5)),
            "rating": round(random.uniform(3.5, 5.0), 1),
            "status": status or ("booked" if days > 0 else random.choice(["completed", "booked", "pending", "cancelled"])),
            "notes": random.choice(["", "Discount negotiated", "Backup date required", "Needs final guest count 7 days before", "Contract under review"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 150))),
        }

    @keyword("Generate Wedding Budget Item")
    def generate_wedding_budget_item(self, wedding=None, category=None, item_name=None, estimated_cost=None, actual_cost=None):
        """Generates a wedding budget line with estimated vs actual cost and payments.

        Arguments:
        - ``wedding`` (default ``None``): Optional wedding value; the default or a generated value is used when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``item_name`` (default ``None``): Optional item name override; a realistic value is chosen when omitted.
        - ``estimated_cost`` (default ``None``): Optional estimated cost override; calculated when omitted.
        - ``actual_cost`` (default ``None``): Optional actual cost override; calculated when omitted.

        Returns:
        Dictionary with keys: ``budget_item_id``, ``wedding_id``, ``category``, ``item_name``, ``vendor_name``, ``estimated_cost``, ``actual_cost``, ``variance``, ``amount_paid``, ``balance_due``, ``payment_due_date``, ``payment_terms``, ``currency``, ``status``, ``approved``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Wedding Budget Item |
        """
        wedding = wedding or self.generate_wedding_profile()
        category = category or random.choice(self.BUDGET_CATEGORIES)
        if category not in self.BUDGET_CATEGORIES:
            raise ValueError(f"Unsupported budget category '{category}'")
        estimated = round(float(estimated_cost), 2) if estimated_cost is not None else round(random.uniform(500, 65000), 2)
        actual = round(float(actual_cost), 2) if actual_cost is not None else round(estimated * random.uniform(0.85, 1.25), 2)
        paid = round(actual * random.choice([0.0, 0.0, 0.25, 0.5, 0.75, 1.0]), 2)
        due = date.today() + timedelta(days=random.choice([-15, 0, 7, 14, 30, 60]))
        return {
            "budget_item_id": f"bud_{secrets.token_hex(4)}",
            "wedding_id": wedding.get("wedding_id"),
            "category": category,
            "item_name": item_name or f"{category} {random.choice(['Package', 'Booking', 'Fee', 'Deposit', 'Service', 'Rental'])}",
            "vendor_name": f"{random.choice(['Al Noor', 'Royal', 'Golden', 'Oasis', 'Pearl'])} {category}",
            "estimated_cost": estimated,
            "actual_cost": actual,
            "variance": round(actual - estimated, 2),
            "amount_paid": paid,
            "balance_due": round(actual - paid, 2),
            "payment_due_date": due.isoformat(),
            "payment_terms": random.choice(["50% deposit, 50% before event", "Full payment on booking", "Net 15", "Net 30", "3 installments"]),
            "currency": "SAR",
            "status": "paid" if actual > 0 and paid >= actual else ("partial" if paid > 0 else random.choice(["planned", "quoted", "overdue"])),
            "approved": random.choice([True, True, True, False]),
            "notes": random.choice(["", "Negotiated 10% discount", "Price includes VAT", "Pending vendor confirmation"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 100))),
        }

    @keyword("Generate Wedding Timeline Task")
    def generate_wedding_timeline_task(self, wedding=None, title=None, days_before_wedding=None, category=None):
        """Generates a wedding planning timeline task due relative to the wedding date.

        Arguments:
        - ``wedding`` (default ``None``): Optional wedding value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``days_before_wedding`` (default ``None``): Optional days before wedding value; the default or a generated value is used when omitted.
        - ``category`` (default ``None``): Category value override.

        Returns:
        Dictionary with keys: ``task_id``, ``wedding_id``, ``title``, ``category``, ``due_date``, ``days_before_wedding``, ``assigned_to``, ``priority``, ``status``, ``dependencies``, ``estimated_hours``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Wedding Timeline Task |
        """
        wedding = wedding or self.generate_wedding_profile()
        wedding_day = self._wedding_date(wedding)
        offset = int(days_before_wedding) if days_before_wedding is not None else random.choice([1, 3, 7, 14, 30, 60, 90, 120])
        due = wedding_day - timedelta(days=offset)
        default_titles = [
            "Send invitations", "Confirm final guest count", "Wedding dress fitting", "Book photographer",
            "Final tasting session", "Marriage contract appointment", "Arrange transport", "Confirm vendor arrivals",
            "Create seating plan", "Rehearsal dinner", "Honeymoon booking", "Final payment to venue",
        ]
        category = category or random.choice(self.TASK_CATEGORIES)
        return {
            "task_id": f"tsk_{secrets.token_hex(4)}",
            "wedding_id": wedding.get("wedding_id"),
            "title": title or random.choice(default_titles),
            "category": category,
            "due_date": due.isoformat(),
            "days_before_wedding": offset,
            "assigned_to": self._person(),
            "priority": random.choice(["low", "normal", "normal", "high", "urgent"]),
            "status": random.choice(["not_started", "not_started", "in_progress", "completed", "overdue"]),
            "dependencies": random.sample(["Venue confirmed", "Guest list finalized", "Budget approval", "Vendor contracts"], k=random.randint(0, 2)),
            "estimated_hours": random.choice([1, 2, 4, 8, 16]),
            "notes": random.choice(["", "Confirm with vendor by phone", "Requires bride approval", "Payment due on completion"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 150))),
        }

    @keyword("Generate Wedding Table Plan")
    def generate_wedding_table_plan(self, wedding=None, guests=None, table_count=None):
        """Generates a wedding seating table with assigned guests and capacity.

        Arguments:
        - ``wedding`` (default ``None``): Optional wedding value; the default or a generated value is used when omitted.
        - ``guests`` (default ``None``): Optional guests value; the default or a generated value is used when omitted.
        - ``table_count`` (default ``None``): Optional number of table items; randomized when omitted.

        Returns:
        Dictionary with keys: ``table_id``, ``wedding_id``, ``table_number``, ``table_name``, ``capacity``, ``seats_assigned``, ``seats_available``, ``is_head_table``, ``zone``, ``assigned_guests``, ``decor_theme``, ``centerpiece``, ``status``, ``updated_at``, ``guest_id``, ``name``, ``relation``, ``meal``.

        Example:
        | ${result}= | Generate Wedding Table Plan |
        """
        wedding = wedding or self.generate_wedding_profile()
        if guests:
            guests = list(guests)
        else:
            guests = [self.generate_wedding_guest(wedding, rsvp_status="attending") for _ in range(random.randint(4, 10))]
        capacity = random.choice([6, 8, 10, 12])
        assigned = guests[:capacity]
        table_number = random.randint(1, int(table_count) if table_count else max(1, int(wedding.get("guest_count", 150)) // capacity))
        return {
            "table_id": f"tbl_{secrets.token_hex(4)}",
            "wedding_id": wedding.get("wedding_id"),
            "table_number": table_number,
            "table_name": random.choice(["Family A", "Family B", "Friends", "VIP", "Bride Family", "Groom Family", "Colleagues", "University Friends", "Neighbors"]),
            "capacity": capacity,
            "seats_assigned": len(assigned),
            "seats_available": max(0, capacity - len(assigned)),
            "is_head_table": table_number == 1 or random.choice([False, False, True]),
            "zone": random.choice(["Front", "Center", "Left", "Right", "VIP Area"]),
            "assigned_guests": [
                {"guest_id": guest.get("guest_id"), "name": guest.get("guest_name"), "relation": guest.get("relation"), "meal": guest.get("meal_preference")}
                for guest in assigned
            ],
            "decor_theme": wedding.get("style", random.choice(self.STYLES)),
            "centerpiece": random.choice(["White roses", "Gold candles", "Greenery", "Mixed flowers", "Lanterns", "Orchids"]),
            "status": random.choice(["draft", "ready", "ready", "locked"]),
            "updated_at": self._iso(self._now()),
        }

    @keyword("Generate Wedding RSVP")
    def generate_wedding_rsvp(self, wedding=None, guest=None, attending=None, party_size=None):
        """Generates an RSVP response with attending status, meal and message.

        Arguments:
        - ``wedding`` (default ``None``): Optional wedding value; the default or a generated value is used when omitted.
        - ``guest`` (default ``None``): Optional guest value; the default or a generated value is used when omitted.
        - ``attending`` (default ``None``): Optional attending value; the default or a generated value is used when omitted.
        - ``party_size`` (default ``None``): Optional party size value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``rsvp_id``, ``wedding_id``, ``guest_id``, ``guest_name``, ``side``, ``attending``, ``party_size``, ``meal_preference``, ``dietary_restrictions``, ``needs_transport``, ``needs_accommodation``, ``song_request``, ``message``, ``response_channel``, ``responded_at``, ``responded_before_deadline``, ``status``.

        Example:
        | ${result}= | Generate Wedding RSVP |
        """
        wedding = wedding or self.generate_wedding_profile()
        guest = guest or self.generate_wedding_guest(wedding)
        if attending is None:
            is_attending = random.choice([True, True, True, False])
        else:
            is_attending = bool(attending)
        size = int(party_size) if party_size is not None else (1 + (1 if is_attending and guest.get("plus_one") else 0))
        meal = guest.get("meal_preference") or random.choice(self.MEALS)
        responded = self._now() - timedelta(days=random.randint(0, 30))
        return {
            "rsvp_id": f"rsvp_{secrets.token_hex(4)}",
            "wedding_id": wedding.get("wedding_id"),
            "guest_id": guest.get("guest_id"),
            "guest_name": guest.get("guest_name"),
            "side": guest.get("side"),
            "attending": is_attending,
            "party_size": size if is_attending else 0,
            "meal_preference": meal if is_attending else None,
            "dietary_restrictions": guest.get("dietary_restrictions", []),
            "needs_transport": bool(guest.get("needs_transport")) and is_attending,
            "needs_accommodation": random.choice([False, False, True]) and is_attending,
            "song_request": random.choice([None, None, "Traditional Wedding March", "Fairuz - Habbaytak", "Classic Arabic Mix"]),
            "message": random.choice(["", "Congratulations!", "Can't wait to celebrate", "Wishing you a lifetime of happiness", "Sorry we cannot make it", "Best wishes from the family"]),
            "response_channel": random.choice(["Digital Link", "WhatsApp", "Phone Call", "Email", "Card"]),
            "responded_at": self._iso(responded),
            "responded_before_deadline": responded.date() <= date.fromisoformat(str(wedding.get("rsvp_deadline", date.today().isoformat()))[:10]),
            "status": "attending" if is_attending else "declined",
        }
