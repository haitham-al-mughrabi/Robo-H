import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CoworkingDataGenerator:
    """
    Robot Framework library for coworking/flexible-workspace test data: locations,
    desks, private offices, meeting rooms, members, plans, bookings and invoices.

    Examples:
    | ${location}= | Generate Coworking Space | city="Riyadh" |
    | ${desk}= | Generate Desk | space=${location} |
    | ${member}= | Generate Coworking Member | plan="Hot Desk" |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PLAN_TYPES = [("Day Pass", 90, 1, 0, "Day Pass"), ("Hot Desk Monthly", 950, 30, 1, "Hot Desk"), ("Dedicated Desk Monthly", 1500, 30, 1, "Dedicated Desk"), ("Private Office Small", 4500, 30, 4, "Private Office"), ("Private Office Team", 8500, 30, 8, "Private Office"), ("Enterprise Suite", 18000, 30, 25, "Private Office"), ("Virtual Office", 350, 30, 0, "Virtual"), ("Student Monthly", 450, 30, 1, "Hot Desk"), ("Corporate Flex", 12000, 30, 15, "Flex") ]
    AMENITIES = ["High-speed WiFi", "Standing desks", "Phone booths", "Meeting rooms", "Printing", "Coffee bar", "Kitchen", "Lounge", "Event space", "Lockers", "24/7 access", "Shower", "Parking", "Bike storage", "Outdoor terrace", "Game room", "Wellness room", "Podcast room"]
    DESK_TYPES = ["Hot Desk", "Dedicated Desk", "Standing Desk", "Executive Desk", "Window Desk", "Quiet Zone Desk", "Creative Zone Desk", "Flex Desk"]
    OFFICE_TYPES = ["Private Office", "Team Suite", "Executive Office", "Meeting Room", "Board Room", "Training Room", "Phone Booth", "Event Space"]
    BOOKING_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "in_use", "completed", "completed", "cancelled", "no_show"]
    MEMBER_STATUSES = ["active", "active", "active", "trial", "paused", "past_due", "cancelled", "churned"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]
    COMPANY_NAMES = ["Al Noor Tech", "Startup Lab", "Desert Digital", "Gulf Ventures", "Creative House", "Nova Consulting", "Independent", "Riyadh Fintech"]
    SPACE_NAMES = ["The Hive Riyadh", "WorkSpace Olaya", "Desk Republic", "Nexus Coworking", "The Loft Jeddah", "Harbor Works", "Oasis Offices", "Pulse Workspace"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(CoworkingDataGenerator.FIRST_NAMES)} {random.choice(CoworkingDataGenerator.LAST_NAMES)}"

    @keyword("Get Coworking Plans")
    def get_coworking_plans(self):
        """Returns supported membership plans with pricing and inclusions.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Coworking Plans |
        """
        return [{"plan": name, "price": price, "duration_days": days, "seats": seats, "category": cat, "currency": "SAR"} for name, price, days, seats, cat in self.PLAN_TYPES]

    @keyword("Get Coworking Amenities")
    def get_coworking_amenities(self):
        """Returns supported workspace amenities.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Coworking Amenities |
        """
        return list(self.AMENITIES)

    @keyword("Generate Coworking Space")
    def generate_coworking_space(self, name=None, location_name=None, city=None, area_sqm=None, status=None):
        """Generates a coworking location with floors, desks, offices, rooms, amenities and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``location_name`` (default ``None``): Optional location name suffix override.
        - ``city`` (default ``None``): Optional city name override.
        - ``area_sqm`` (default ``None``): Optional area in square metres.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``space_id``, ``space_code``, ``name``, ``brand``, ``city``, ``district``, ``address``, ``building``, ``floor``, ``floors_count``, ``area_sqm``, ``hot_desks``, ``dedicated_desks``, ``private_offices``, ``meeting_rooms``, ``event_space``, ``phone_booths``, ``total_desks``, ``current_occupancy_percent``, ``members_count``, ``amenities``, ``wifi_speed_mbps``, ``wifi_ssid``, ``printing_included_pages``, ``coffee_included``, ``snacks_available``, ``access_hours``, ``access_system``, ``security_24h``, ``parking_spaces``, ``bike_parking``, ``accessible``, ``pet_friendly``, ``opening_hours``, ``day_pass_price``, ``hot_desk_price``, ``dedicated_desk_price``, ``private_office_price``, ``meeting_room_hourly``, ``currency``, ``rating``, ``reviews_count``, ``opened_year``, ``status``.

        Example:
        | ${result}= | Generate Coworking Space |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.SPACE_NAMES)} {location_name or city}"
        area = float(area_sqm) if area_sqm is not None else round(random.uniform(300, 8000), 1)
        desks = int(area / random.uniform(4, 8))
        private_offices = max(1, int(desks / random.uniform(22, 45)))
        return {
            "space_id": f"cws_{secrets.token_hex(4)}",
            "space_code": f"CWS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "brand": random.choice(["The Hive", "WorkSpace", "Nexus", "Desk Republic", "Local Operator", "Independent"]),
            "city": city,
            "district": random.choice(["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Faisaliyah"]),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Corniche Road'])}, {city}",
            "building": random.choice(["Tower A", "Tower B", "Business Center", "Innovation Hub", "Mixed-use Building", "Villa Compound"]),
            "floor": random.choice(["Ground Floor", "1st Floor", "2nd Floor", "3rd Floor", "4th Floor", "5th Floor", "Multiple Floors"]),
            "floors_count": random.randint(1, 6),
            "area_sqm": area,
            "hot_desks": int(desks * random.uniform(0.35, 0.6)),
            "dedicated_desks": int(desks * random.uniform(0.2, 0.4)),
            "private_offices": private_offices,
            "meeting_rooms": random.randint(1, 12),
            "event_space": random.choice([True, True, False]),
            "phone_booths": random.randint(0, 8),
            "total_desks": desks,
            "current_occupancy_percent": round(random.uniform(35, 95), 1),
            "members_count": int(desks * random.uniform(0.6, 1.2)),
            "amenities": random.sample(self.AMENITIES, k=random.randint(6, 12)),
            "wifi_speed_mbps": random.choice([100, 200, 500, 1000]),
            "wifi_ssid": f"Guest_{city[:3].upper()}{random.randint(100, 999)}",
            "printing_included_pages": random.choice([0, 20, 50, 100, 200]),
            "coffee_included": random.choice([True, True, True, False]),
            "snacks_available": random.choice([True, False]),
            "access_hours": random.choice(["24/7", "07:00-22:00", "08:00-20:00", "24/7 Members"]),
            "access_system": random.choice(["Keycard", "Mobile app QR", "Fingerprint", "Face recognition", "Reception"]),
            "security_24h": random.choice([True, True, False]),
            "parking_spaces": random.randint(0, 100),
            "bike_parking": random.choice([True, False]),
            "accessible": random.choice([True, True, False]),
            "pet_friendly": random.choice([True, False]),
            "opening_hours": random.choice(["07:00-22:00", "08:00-20:00", "24/7"]),
            "day_pass_price": round(random.uniform(70, 150), 2),
            "hot_desk_price": round(random.uniform(700, 1400), 2),
            "dedicated_desk_price": round(random.uniform(1200, 2200), 2),
            "private_office_price": round(random.uniform(3500, 12000), 2),
            "meeting_room_hourly": round(random.uniform(80, 400), 2),
            "currency": "SAR",
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(10, 900),
            "opened_year": random.randint(2018, 2025),
            "status": status or random.choice(["open", "open", "open", "expanding", "renovation", "closed"]),
        }

    @keyword("Generate Coworking Member")
    def generate_coworking_member(self, name=None, company_name=None, plan=None, start_days_ago=None, city=None, status=None):
        """Generates a coworking member with plan, seats, price, billing, dates and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``company_name`` (default ``None``): Optional company name override.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``start_days_ago`` (default ``None``): Optional number of days before today when the record started.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``member_id``, ``member_number``, ``name``, ``company_name``, ``job_title``, ``email``, ``phone``, ``city``, ``plan``, ``plan_category``, ``seats_included``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``renewal_date``, ``auto_renew``, ``discount_percent``, ``promo_code``, ``payment_method``, ``payment_status``, ``meeting_room_hours_included``, ``printing_pages_included``, ``day_passes_remaining``, ``guest_passes``, ``locker_assigned``, ``mail_handling``, ``company_registration_discount``, ``referral_source``, ``loyalty_points``, ``created_at``, ``status``.

        Example:
        | ${result}= | Generate Coworking Member |
        """
        if plan:
            found = next((p for p in self.PLAN_TYPES if str(plan).lower() in p[0].lower() or str(plan).lower() == p[4].lower()), None)
            plan_name, price, duration_days, seats, category = found or (str(plan), random.uniform(300, 5000), 30, 1, "Hot Desk")
        else:
            plan_name, price, duration_days, seats, category = random.choice(self.PLAN_TYPES)
        name = name or self._person()
        company = company_name or random.choice(self.COMPANY_NAMES)
        start = date.today() - timedelta(days=int(start_days_ago) if start_days_ago is not None else random.randint(0, 400))
        end = start + timedelta(days=duration_days) if duration_days else start
        return {
            "member_id": f"cwm_{secrets.token_hex(4)}",
            "member_number": f"CW-{random.randint(100000, 999999)}",
            "name": name,
            "company_name": company,
            "job_title": random.choice(["Founder", "CEO", "Freelancer", "Developer", "Designer", "Consultant", "Marketing Manager", "Accountant", "Student"]),
            "email": f"member_{secrets.token_hex(3)}@example.sa",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "city": city or random.choice(self.CITIES),
            "plan": plan_name,
            "plan_category": category,
            "seats_included": seats,
            "price": float(price),
            "currency": "SAR",
            "billing_cycle": "Monthly" if duration_days >= 28 else random.choice(["Day Pass", "One-time"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat() if end != start else None,
            "renewal_date": (date.today() + timedelta(days=random.choice([1, 5, 10, 15, 25]))).isoformat() if category != "Virtual" else (date.today() + timedelta(days=random.choice([5, 15, 30]))).isoformat(),
            "auto_renew": random.choice([True, True, False]),
            "discount_percent": random.choice([0, 0, 0, 5, 10, 15]),
            "promo_code": random.choice([None, None, "WELCOME10", "STARTUP15", "FRIEND20"]),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "meeting_room_hours_included": random.choice([0, 2, 4, 8, 12]),
            "printing_pages_included": random.choice([0, 20, 50, 100]),
            "day_passes_remaining": random.randint(0, 10) if category in ("Hot Desk", "Flex") else 0,
            "guest_passes": random.choice([0, 0, 1, 2, 4]),
            "locker_assigned": random.choice([True, False]) if category != "Virtual" else False,
            "mail_handling": category in ("Virtual", "Private Office", "Flex") or random.choice([False, True]),
            "company_registration_discount": category == "Virtual",
            "referral_source": random.choice(["Friend", "Google", "Instagram", "Walk-in", "Company", "Event", "Partner"]),
            "loyalty_points": random.randint(0, 1500),
            "created_at": self._iso(self._now() - timedelta(days=(date.today() - start).days)),
            "status": status or random.choice(self.MEMBER_STATUSES),
        }

    @keyword("Generate Desk")
    def generate_desk(self, space=None, desk_type=None, zone=None, number=None, status=None):
        """Generates a desk workspace with location, type, equipment, availability and assignment.

        Arguments:
        - ``space`` (default ``None``): Optional coworking space dictionary used to link fields.
        - ``desk_type`` (default ``None``): Optional desk type override.
        - ``zone`` (default ``None``): Optional desk zone override.
        - ``number`` (default ``None``): Optional desk/screen number override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``desk_id``, ``desk_code``, ``desk_number``, ``space_id``, ``space_name``, ``city``, ``floor``, ``zone``, ``desk_type``, ``near_window``, ``standing_capable``, ``monitor_available``, ``monitor_arm``, ``docking_station``, ``chair_type``, ``power_outlets``, ``usb_ports``, ``ethernet_port``, ``locker_included``, ``width_cm``, ``seats``, ``price_per_day``, ``price_per_month_hot``, ``price_per_month_dedicated``, ``currency``, ``assigned_member_id``, ``assignment_start_date``, ``current_user``, ``out_of_service``, ``status``.

        Example:
        | ${result}= | Generate Desk |
        """
        space = space or self.generate_coworking_space()
        desk_type = desk_type or random.choice(self.DESK_TYPES)
        if desk_type not in self.DESK_TYPES:
            desk_type = random.choice(self.DESK_TYPES)
        zone = zone or random.choice(["Quiet Zone", "Creative Zone", "Collaboration Zone", "Window Area", "Open Area", "Team Area", "Executive Area"])
        number = str(number) if number is not None else f"{zone[:1].upper()}{random.randint(1, 99):02d}"
        assigned = desk_type in ("Dedicated Desk", "Executive Desk") and random.choice([True, False])
        return {
            "desk_id": f"dsk_{secrets.token_hex(4)}",
            "desk_code": f"{space.get('space_code', 'CWS')}-D{number}",
            "desk_number": number,
            "space_id": space.get("space_id"),
            "space_name": space.get("name"),
            "city": space.get("city"),
            "floor": random.choice(["Ground Floor", "1st Floor", "2nd Floor", "3rd Floor", "4th Floor", "5th Floor"]),
            "zone": zone,
            "desk_type": desk_type,
            "near_window": "Window" in desk_type or random.choice([False, False, True]),
            "standing_capable": desk_type == "Standing Desk" or random.choice([False, False, True]),
            "monitor_available": random.choice([True, False]),
            "monitor_arm": random.choice([True, False]),
            "docking_station": random.choice([True, False]),
            "chair_type": random.choice(["Ergonomic", "Standard", "Executive", "Standing Stool"]),
            "power_outlets": random.randint(2, 8),
            "usb_ports": random.choice([0, 2, 4, 6]),
            "ethernet_port": random.choice([True, True, False]),
            "locker_included": random.choice([True, False]),
            "width_cm": random.choice([120, 140, 160, 180]),
            "seats": 1 if desk_type != "Executive Desk" else 2,
            "price_per_day": round(random.uniform(60, 140), 2),
            "price_per_month_hot": round(random.uniform(700, 1300), 2),
            "price_per_month_dedicated": round(random.uniform(1200, 2200), 2),
            "currency": "SAR",
            "assigned_member_id": f"cwm_{secrets.token_hex(3)}" if assigned else None,
            "assignment_start_date": (date.today() - timedelta(days=random.randint(0, 90))).isoformat() if assigned else None,
            "current_user": self._person() if assigned else None,
            "out_of_service": random.choice([False, False, False, True]),
            "status": status or ("assigned" if assigned else random.choice(["available", "available", "available", "reserved", "occupied", "out_of_service"])),
        }

    @keyword("Generate Private Office")
    def generate_private_office(self, space=None, office_type=None, capacity=None, monthly_price=None, status=None):
        """Generates a private office/suite with capacity, rooms, equipment and pricing.

        Arguments:
        - ``space`` (default ``None``): Optional coworking space dictionary used to link fields.
        - ``office_type`` (default ``None``): Optional office type override.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``monthly_price`` (default ``None``): Optional monthly price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``office_id``, ``office_code``, ``name``, ``space_id``, ``space_name``, ``city``, ``floor``, ``office_type``, ``capacity_people``, ``area_sqm``, ``private_bathroom``, ``balcony``, ``window_view``, ``furnished``, ``desks_count``, ``chairs_count``, ``meeting_table``, ``sofa``, ``whiteboard``, ``tv_screen``, ``lockable``, ``kitchenette``, ``phone_line``, ``printer_credit_pages``, ``meeting_room_hours_included``, ``monthly_price``, ``annual_discount_percent``, ``deposit_months``, ``minimum_term_months``, ``currency``, ``assigned_company``, ``assigned_member_id``, ``contract_end_date``, ``occupancy_percent``, ``status``.

        Example:
        | ${result}= | Generate Private Office |
        """
        space = space or self.generate_coworking_space()
        office_type = office_type or random.choice(self.OFFICE_TYPES)
        if office_type not in self.OFFICE_TYPES:
            office_type = "Private Office"
        cap = int(capacity) if capacity is not None else random.choice([2, 3, 4, 6, 8, 10, 12, 20, 30])
        price = round(float(monthly_price), 2) if monthly_price is not None else round(cap * random.uniform(700, 1800), 2)
        assigned = office_type in ("Private Office", "Team Suite", "Executive Office") and random.choice([True, False])
        return {
            "office_id": f"off_{secrets.token_hex(4)}",
            "office_code": f"{space.get('space_code', 'CWS')}-O{random.randint(100, 999)}",
            "name": f"{random.choice(['Suite', 'Office', 'Studio', 'Room'])} {random.randint(1, 99)}",
            "space_id": space.get("space_id"),
            "space_name": space.get("name"),
            "city": space.get("city"),
            "floor": random.choice(["Ground Floor", "1st Floor", "2nd Floor", "3rd Floor", "4th Floor", "5th Floor"]),
            "office_type": office_type,
            "capacity_people": cap,
            "area_sqm": round(random.uniform(max(6, cap * 2.5), cap * 6.0), 1),
            "private_bathroom": office_type == "Executive Office" and random.choice([True, False]) or random.choice([False, False, True]),
            "balcony": random.choice([False, False, True]),
            "window_view": random.choice([True, True, False]),
            "furnished": True,
            "desks_count": cap,
            "chairs_count": cap + random.randint(0, 4),
            "meeting_table": random.choice([True, False]),
            "sofa": random.choice([True, False]),
            "whiteboard": random.choice([True, True, False]),
            "tv_screen": random.choice([True, True, False]),
            "lockable": True,
            "kitchenette": random.choice([True, False]),
            "phone_line": random.choice([True, False]),
            "printer_credit_pages": random.choice([0, 100, 200, 500]),
            "meeting_room_hours_included": random.choice([0, 4, 8, 12, 20]),
            "monthly_price": price,
            "annual_discount_percent": random.choice([0, 5, 10, 15]),
            "deposit_months": random.choice([1, 1, 2]),
            "minimum_term_months": random.choice([1, 3, 6, 12]),
            "currency": "SAR",
            "assigned_company": random.choice(self.COMPANY_NAMES) if assigned else None,
            "assigned_member_id": f"cwm_{secrets.token_hex(3)}" if assigned else None,
            "contract_end_date": (date.today() + timedelta(days=random.randint(1, 300))).isoformat() if assigned else None,
            "occupancy_percent": round(random.uniform(0, 100), 1) if assigned else 0.0,
            "status": status or ("occupied" if assigned else random.choice(["available", "available", "reserved", "occupied", "maintenance"])),
        }

    @keyword("Generate Meeting Room Booking")
    def generate_meeting_room_booking(self, member=None, space=None, room=None, days_from_now=None, start_time=None, duration_hours=None, status=None):
        """Generates a meeting room booking with date, time, attendees, AV, cost and status.

        Arguments:
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``space`` (default ``None``): Optional coworking space dictionary used to link fields.
        - ``room`` (default ``None``): Optional room/space name override.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``duration_hours`` (default ``None``): Optional duration in hours.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``member_id``, ``member_name``, ``company_name``, ``space_id``, ``space_name``, ``city``, ``room_id``, ``room_name``, ``room_type``, ``room_capacity``, ``booking_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_hours``, ``attendees_count``, ``title``, ``AV_equipment``, ``catering_requested``, ``catering_budget``, ``room_setup``, ``hourly_rate``, ``base_cost``, ``included_in_plan``, ``total``, ``vat``, ``payable``, ``currency``, ``payment_method``, ``payment_status``, ``recurring``, ``checked_in``, ``check_in_at``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Meeting Room Booking |
        """
        member = member or self.generate_coworking_member()
        space = space or self.generate_coworking_space(city=member.get("city"))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7]))
        slot = start_time or random.choice(["08:00", "09:00", "10:00", "11:00", "12:00", "13:00", "14:00", "15:00", "16:00", "17:00", "18:00"])
        hour, minute = [int(part) for part in slot.split(":")[:2]]
        hours = float(duration_hours) if duration_hours is not None else random.choice([1, 1, 1.5, 2, 2.5, 3, 4, 6, 8])
        hourly_rate = round(random.uniform(80, 400), 2)
        base = round(hourly_rate * hours, 2)
        if member.get("meeting_room_hours_included", 0) >= hours:
            total = 0.0
            included = True
        else:
            total = base
            included = False
        vat = round(total * 0.15, 2)
        start_dt = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        return {
            "booking_id": f"mrb_{secrets.token_hex(5)}",
            "booking_reference": f"MR-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "member_id": member.get("member_id"),
            "member_name": member.get("name"),
            "company_name": member.get("company_name"),
            "space_id": space.get("space_id"),
            "space_name": space.get("name"),
            "city": space.get("city"),
            "room_id": f"off_{secrets.token_hex(3)}",
            "room_name": room or f"{random.choice(['Meeting Room', 'Board Room', 'Training Room', 'Phone Booth', 'Event Space'])} {random.randint(1, 12)}",
            "room_type": random.choice(["Meeting Room", "Board Room", "Training Room", "Phone Booth", "Event Space", "Podcast Room"]),
            "room_capacity": random.choice([4, 6, 8, 10, 12, 16, 20, 30, 50]),
            "booking_date": day.isoformat(),
            "start_time": f"{hour:02d}:{minute:02d}",
            "start_at": self._iso(start_dt),
            "end_at": self._iso(start_dt + timedelta(hours=hours)),
            "duration_hours": hours,
            "attendees_count": random.randint(2, 20),
            "title": random.choice(["Team Weekly", "Client Pitch", "Board Meeting", "Interview", "Training Workshop", "Product Demo", "Interview Series", "Budget Review"]),
            "AV_equipment": random.sample(["TV screen", "Projector", "Video conferencing", "Whiteboard", "Flipchart", "Microphone", "Speaker system"], k=random.randint(2, 4)),
            "catering_requested": random.choice([True, False]),
            "catering_budget": round(random.uniform(0, 500), 2) if random.random() < 0.3 else 0.0,
            "room_setup": random.choice(["Boardroom", "Theatre", "U-shape", "Classroom", "Standing", "Cabaret"]),
            "hourly_rate": hourly_rate,
            "base_cost": base,
            "included_in_plan": included,
            "total": total,
            "vat": vat,
            "payable": round(total + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Plan Credit", "Mada", "Apple Pay", "Credit Card", "Bank Transfer"]) if not included else "Plan Credit",
            "payment_status": "included" if included else random.choice(["paid", "paid", "pending"]),
            "recurring": random.choice([False, False, False, True]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "check_in_at": self._iso(start_dt + timedelta(minutes=random.randint(0, 15))) if random.random() < 0.5 else None,
            "status": status or random.choice(self.BOOKING_STATUSES),
            "notes": random.choice(["", "Need extra chairs", "Video call with international team", "Quiet room requested", "Catering for 10"]),
        }

    @keyword("Generate Coworking Day Pass")
    def generate_coworking_day_pass(self, visitor_name=None, space=None, visit_date=None, addons_count=None, status=None):
        """Generates a day pass with date, desk, add-ons, total, QR and status.

        Arguments:
        - ``visitor_name`` (default ``None``): Optional visitor name override.
        - ``space`` (default ``None``): Optional coworking space dictionary used to link fields.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``addons_count`` (default ``None``): Optional number of day-pass add-ons.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``day_pass_id``, ``pass_number``, ``visitor_name``, ``visitor_phone``, ``company_name``, ``space_id``, ``space_name``, ``city``, ``visit_date``, ``valid_from``, ``valid_until``, ``access_area``, ``addons``, ``addons_total``, ``subtotal``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``qr_code``, ``checked_in``, ``checked_in_at``, ``wifi_code``, ``orientation_given``, ``converted_to_membership``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Coworking Day Pass |
        """
        visitor_name = visitor_name or self._person()
        space = space or self.generate_coworking_space()
        day = date.fromisoformat(str(visit_date)[:10]) if visit_date else date.today() + timedelta(days=random.choice([0, 0, 1, 2, 3]))
        price = float(space.get("day_pass_price", 90))
        addons = []
        addon_total = 0.0
        for addon, cost in random.sample([("Meeting room 1 hour", 100), ("Printing 20 pages", 20), ("Locker", 15), ("Guest lunch voucher", 45), ("Parking", 25), ("Phone booth 30 min", 30)], k=min(int(addons_count) if addons_count is not None else random.randint(0, 3), 6)):
            addons.append({"addon": addon, "price": float(cost)})
            addon_total += cost
        subtotal = round(price + addon_total, 2)
        vat = round(subtotal * 0.15, 2)
        return {
            "day_pass_id": f"cdp_{secrets.token_hex(4)}",
            "pass_number": f"DP-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "visitor_name": visitor_name,
            "visitor_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "company_name": random.choice(self.COMPANY_NAMES + ["Visitor"]),
            "space_id": space.get("space_id"),
            "space_name": space.get("name"),
            "city": space.get("city"),
            "visit_date": day.isoformat(),
            "valid_from": f"{day.isoformat()}T08:00:00+03:00",
            "valid_until": f"{day.isoformat()}T22:00:00+03:00",
            "access_area": random.choice(["Hot Desk Area", "Open Area", "Quiet Zone", "Creative Zone", "Any Desk"]),
            "addons": addons,
            "addons_total": addon_total,
            "subtotal": subtotal,
            "vat": vat,
            "total": round(subtotal + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Cash", "Credit Card"]),
            "payment_status": random.choice(["paid", "paid", "pending"]),
            "qr_code": f"CWQR-{secrets.token_hex(5).upper()}",
            "checked_in": day <= date.today() and random.choice([True, False]),
            "checked_in_at": self._iso(self._now() - timedelta(hours=random.randint(1, 8))) if day <= date.today() and random.random() < 0.6 else None,
            "wifi_code": f"GUEST{random.randint(1000, 9999)}",
            "orientation_given": random.choice([True, False]),
            "converted_to_membership": False,
            "status": status or random.choice(["issued", "issued", "active", "checked_in", "used", "expired", "cancelled", "no_show"]),
            "notes": random.choice(["", "First visit", "Referred by member", "Needs quiet area", "Visitor needs monitor"]),
        }

    @keyword("Generate Coworking Invoice")
    def generate_coworking_invoice(self, member=None, plan=None, period_start=None, plan_days="monthly", discount_percent=None, status=None):
        """Generates a coworking invoice with plan fee, add-ons, discounts, VAT and payment.

        Arguments:
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``period_start`` (default ``None``): Optional start date of the billing/report period (ISO date).
        - ``plan_days`` (default ``'monthly'``): Optional billing period label for the invoice.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``member_id``, ``member_name``, ``company_name``, ``plan``, ``period_start``, ``period_end``, ``lines``, ``subtotal``, ``discount_percent``, ``discount``, ``vat``, ``total``, ``currency``, ``issue_date``, ``due_date``, ``payment_method``, ``payment_status``, ``auto_charged``, ``late_fee``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Coworking Invoice |
        """
        member = member or self.generate_coworking_member(plan=plan)
        plan_fee = float(member.get("price", 950))
        start = date.fromisoformat(str(period_start)[:10]) if period_start else date.today().replace(day=1)
        end = start + timedelta(days=29)
        lines = [{"description": f"{member.get('plan')} - {start.strftime('%b %Y')}", "quantity": 1, "unit_price": plan_fee, "line_total": plan_fee}]
        addon_total = 0.0
        for desc, cost in random.sample([("Extra meeting room hours", 200), ("Additional printing pages", 40), ("Guest day passes (2)", 150), ("Extra locker", 100), ("Private phone booth", 60), ("Parking monthly", 300)], k=random.randint(0, 3)):
            addon_total += cost
            lines.append({"description": desc, "quantity": 1, "unit_price": float(cost), "line_total": float(cost)})
        subtotal = round(plan_fee + addon_total, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else float(member.get("discount_percent", 0) or 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        return {
            "invoice_id": f"cwinv_{secrets.token_hex(5)}",
            "invoice_number": f"CWI-{start.year}-{random.randint(10000, 99999)}",
            "member_id": member.get("member_id"),
            "member_name": member.get("name"),
            "company_name": member.get("company_name"),
            "plan": member.get("plan"),
            "period_start": start.isoformat(),
            "period_end": end.isoformat(),
            "lines": lines,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "issue_date": date.today().isoformat(),
            "due_date": (date.today() + timedelta(days=random.choice([3, 7, 14, 30]))).isoformat(),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Direct Debit"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "auto_charged": random.choice([True, False]),
            "late_fee": round(total * 0.05, 2) if random.random() < 0.1 else 0.0,
            "status": status or random.choice(["draft", "issued", "sent", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Thank you for being a member", "Auto-pay enabled", "PO number required", "Includes 4 meeting room hours"]),
        }

    @keyword("Generate Coworking Tour Booking")
    def generate_tour_booking(self, visitor_name=None, space=None, tour_days_from_now=None, tour_type=None, status=None):
        """Generates a workspace tour booking with date/time, host, attendees and follow-up.

        Arguments:
        - ``visitor_name`` (default ``None``): Optional visitor name override.
        - ``space`` (default ``None``): Optional coworking space dictionary used to link fields.
        - ``tour_days_from_now`` (default ``None``): Optional day offset from today for the tour date.
        - ``tour_type`` (default ``None``): Optional tour type value used to override the generated default; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tour_id``, ``tour_number``, ``visitor_name``, ``visitor_phone``, ``company_name``, ``space_id``, ``space_name``, ``city``, ``tour_date``, ``tour_time``, ``duration_minutes``, ``tour_type``, ``party_size``, ``interest``, ``budget_per_month``, ``host_name``, ``amenities_shown``, ``converted_to_member``, ``follow_up_sent``, ``next_follow_up_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Coworking Tour Booking |
        """
        visitor_name = visitor_name or self._person()
        space = space or self.generate_coworking_space()
        day = date.today() + timedelta(days=int(tour_days_from_now) if tour_days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7]))
        hour = random.choice([9, 10, 11, 12, 14, 15, 16, 17])
        return {
            "tour_id": f"ctour_{secrets.token_hex(4)}",
            "tour_number": f"TOUR-{random.randint(100000, 999999)}",
            "visitor_name": visitor_name,
            "visitor_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "company_name": random.choice(self.COMPANY_NAMES + ["Startup", "Freelancer", "Enterprise"]),
            "space_id": space.get("space_id"),
            "space_name": space.get("name"),
            "city": space.get("city"),
            "tour_date": day.isoformat(),
            "tour_time": f"{hour:02d}:{random.choice(['00', '30'])}",
            "duration_minutes": random.choice([20, 30, 45, 60]),
            "tour_type": tour_type or random.choice(["In-person", "Virtual Tour", "Group Tour", "Walk-in", "Broker Tour"]),
            "party_size": random.randint(1, 8),
            "interest": random.choice(["Hot Desk", "Dedicated Desk", "Private Office", "Meeting Rooms", "Virtual Office", "Event Space", "Enterprise Suite"]),
            "budget_per_month": random.choice(["Under 1000", "1000-2500", "2500-5000", "5000-10000", "10000+"]),
            "host_name": self._person(),
            "amenities_shown": random.sample(self.AMENITIES, k=random.randint(4, 8)),
            "converted_to_member": random.choice([False, False, False, True]),
            "follow_up_sent": random.choice([True, True, False]),
            "next_follow_up_date": (day + timedelta(days=random.choice([1, 2, 3, 7]))).isoformat(),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "completed", "completed", "no_show", "cancelled", "rescheduled"]),
            "notes": random.choice(["", "Interested in private office", "Needs 24/7 access", "Comparing with competitor", "Wants team of 6", "Asked about parking"]),
        }
