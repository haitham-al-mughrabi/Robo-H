import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class FoodBankDataGenerator:
    """
    Robot Framework library for food-bank test data: food banks, donors,
    donations, inventory items, recipient households, distribution events,
    pickups and reports.

    Examples:
    | ${food_bank}= | Generate Food Bank | city=Riyadh |
    | ${donor}= | Generate Food Bank Donor | donor_type=Corporate |
    | ${donation}= | Generate Food Donation | donor=${donor} | food_category=Rice |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    FOOD_CATEGORIES = ["Rice", "Flour", "Pasta", "Cooking Oil", "Sugar", "Legumes & Lentils", "Canned Goods", "Milk Powder", "Bread", "Dates", "Tea", "Coffee", "Bottled Water", "Juice", "Baby Formula", "Baby Food", "Hygiene Items", "Cleaning Supplies", "Fresh Produce", "Frozen Food", "Meat & Poultry", "Ready Meals"]
    DONATION_TYPES = ["Cash", "Food Items", "Bulk Purchase", "Corporate Campaign", "Zakat", "Sadaqah", "Sponsorship", "In-Kind Services", "Transport", "Equipment"]
    DONOR_TYPES = ["Individual", "Corporate", "Foundation", "Government", "School", "Mosque", "Restaurant", "Farm", "Supermarket", "Anonymous"]
    DONATION_STATUSES = ["pledged", "pledged", "received", "received", "inspected", "stored", "distributed", "distributed", "rejected", "expired"]
    UNIT_TYPES = ["kg", "box", "carton", "pack", "bottle", "bag", "can", "case", "pallet", "liter"]
    RECIPIENT_STATUSES = ["active", "active", "active", "pending_verification", "approved", "approved", "suspended", "inactive", "moved_out"]
    PACKAGE_TYPES = ["Standard Food Basket", "Family Basket", "Large Family Basket", "Single Person Basket", "Cooked Meal Parcel", "Baby Care Package", "Ramadan Basket", "Eid Basket", "Emergency Relief Box", "Hygiene Kit"]
    EVENT_TYPES = ["Drive-Through Distribution", "Warehouse Pickup", "Home Delivery", "Community Center Distribution", "Ramadan Iftar Distribution", "Mobile Pantry", "School Distribution", "Emergency Relief"]
    PICKUP_SOURCES = ["Supermarket", "Restaurant", "Bakery", "Farm", "Hotel", "Food Manufacturer", "Event Caterer", "Wholesale Market"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    FOOD_BANK_NAMES = ["Al Noor Food Bank", "Riyadh Food Bank", "Gulf Food Bank", "Bread of Life", "Kingdom Food Bank", "Oasis Food Bank", "Community Food Bank", "Hope Food Bank"]
    ITEM_NAMES = ["Basmati Rice 5kg", "White Rice 10kg", "Wheat Flour 5kg", "Pasta 500g", "Sunflower Oil 1.5L", "Sugar 5kg", "Red Lentils 1kg", "Chickpeas 1kg", "Tomato Paste 400g", "Canned Beans 400g", "Milk Powder 900g", "Dates 1kg", "Black Tea 500g", "Bottled Water 500ml", "Baby Formula 900g", "Baby Diapers", "Shampoo 400ml", "Soap Bars", "Frozen Chicken 1kg", "Fresh Apples 1kg", "Fresh Bread Pack"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(FoodBankDataGenerator.FIRST_NAMES)} {random.choice(FoodBankDataGenerator.LAST_NAMES)}"

    @keyword("Get Food Bank Donation Types")
    def get_food_bank_donation_types(self):
        """Returns supported food-bank donation types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Food Bank Donation Types |
        """
        return list(self.DONATION_TYPES)

    @keyword("Get Food Bank Food Categories")
    def get_food_bank_food_categories(self):
        """Returns supported food-bank food and supply categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Food Bank Food Categories |
        """
        return list(self.FOOD_CATEGORIES)

    @keyword("Generate Food Bank")
    def generate_food_bank(self, name=None, city=None, status=None):
        """Generates a food bank with storage, capacity, programs, fleet, partners and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``food_bank_id``, ``food_bank_code``, ``name``, ``director_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``established_year``, ``warehouse_area_sqm``, ``warehouse_count``, ``cold_storage_units``, ``freezers``, ``storage_capacity_tons``, ``current_stock_tons``, ``food_categories``, ``programs``, ``staff_count``, ``volunteers_count``, ``delivery_vans``, ``forklifts``, ``collections_per_week``, ``donors_count``, ``partner_agencies_count``, ``recipient_households_monthly``, ``meals_distributed_monthly``, ``food_waste_percent``, ``sources``, ``government_partner``, ``licensed``, ``license_number``, ``food_safety_certified``, ``qms_implemented``, ``website``, ``donation_channels``, ``zakat_eligible``, ``volunteer_program``, ``hotline``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Food Bank |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.FOOD_BANK_NAMES)} {city}"
        return {
            "food_bank_id": f"fbk_{secrets.token_hex(4)}",
            "food_bank_code": f"FB-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "director_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['Industrial Road', 'King Fahd Road', 'Olaya Street', 'Al Kharj Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@foodbank.example.sa",
            "established_year": random.randint(2008, 2023),
            "warehouse_area_sqm": round(random.uniform(200, 5000), 1),
            "warehouse_count": random.randint(1, 5),
            "cold_storage_units": random.randint(0, 8),
            "freezers": random.randint(0, 6),
            "storage_capacity_tons": round(random.uniform(20, 800), 1),
            "current_stock_tons": round(random.uniform(5, 500), 1),
            "food_categories": random.sample(self.FOOD_CATEGORIES, k=random.randint(8, 14)),
            "programs": random.sample(["Emergency Food Baskets", "Ramadan Iftar", "Home Delivery", "School Meals", "Mobile Pantry", "Nutrition Education", "Job Training", "Zakat Program", "Food Rescue", "Holiday Food Drives"], k=random.randint(3, 7)),
            "staff_count": random.randint(5, 80),
            "volunteers_count": random.randint(10, 400),
            "delivery_vans": random.randint(1, 15),
            "forklifts": random.randint(1, 10),
            "collections_per_week": random.randint(5, 100),
            "donors_count": random.randint(20, 2000),
            "partner_agencies_count": random.randint(2, 60),
            "recipient_households_monthly": random.randint(100, 12000),
            "meals_distributed_monthly": random.randint(1000, 250000),
            "food_waste_percent": round(random.uniform(1, 8), 1),
            "sources": random.sample(["Supermarkets", "Restaurants", "Farms", "Food Manufacturers", "Hotels", "Individuals", "Government Surplus", "Importers"], k=random.randint(3, 6)),
            "government_partner": random.choice([True, False]),
            "licensed": random.choice([True, True, False]),
            "license_number": f"FB-{random.randint(10000, 99999)}",
            "food_safety_certified": random.choice([True, True, False]),
            "qms_implemented": random.choice([False, False, True]),
            "website": f"https://www.foodbank_{secrets.token_hex(2)}.example.sa",
            "donation_channels": random.sample(["Website", "Bank Transfer", "SADAD", "POS", "Fundraising Event", "Corporate Matching", "Mobile App"], k=random.randint(3, 5)),
            "zakat_eligible": random.choice([True, True, False]),
            "volunteer_program": random.choice([True, True, False]),
            "hotline": f"9{random.randint(1000, 9999)}",
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "expanding", "limited_service", "inactive"]),
            "notes": random.choice(["", "New cold storage", "Ramadan campaign launch", "Expanding delivery fleet", "Food rescue partnership", "Strong volunteer base"]),
        }

    @keyword("Generate Food Bank Donor")
    def generate_food_bank_donor(self, name=None, donor_type=None, city=None, status=None):
        """Generates a food-bank donor with type, contact, giving history, preferences and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``donor_type`` (default ``None``): Optional donor type override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``donor_id``, ``donor_number``, ``name``, ``donor_type``, ``contact_person``, ``gender``, ``phone``, ``email``, ``city``, ``address``, ``commercial_registration``, ``vat_number``, ``preferred_donation_type``, ``preferred_categories``, ``recurring_donor``, ``recurring_frequency``, ``anonymous_preference``, ``zakat_preference``, ``sponsor_recipient``, ``pickup_required``, ``preferred_pickup_day``, ``donations_count``, ``lifetime_value``, ``last_donation_date``, ``receipt_required``, ``receipt_method``, ``acknowledgement_required``, ``assigned_coordinator``, ``referral_source``, ``rating``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Food Bank Donor |
        """
        donor_type = donor_type or random.choice(self.DONOR_TYPES)
        if donor_type not in self.DONOR_TYPES:
            donor_type = "Individual"
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        corporate = donor_type in ("Corporate", "Foundation", "Supermarket", "Restaurant", "Food Manufacturer")
        return {
            "donor_id": f"fbdon_{secrets.token_hex(4)}",
            "donor_number": f"DN-{random.randint(100000, 999999)}",
            "name": name if not corporate else f"{random.choice(['Al Noor', 'Gulf', 'Saudi', 'Riyadh', 'Desert', 'Green'])} {random.choice(['Group', 'Foods', 'Trading', 'Markets', 'Bakery', 'Farms', 'Foundation', 'Company'])}",
            "donor_type": donor_type,
            "contact_person": self._person() if donor_type != "Individual" else name,
            "gender": random.choice(["male", "female"]),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"donor_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Industrial Road'])}, {city}",
            "commercial_registration": f"1010{random.randint(1000, 9999)}" if corporate else None,
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03" if corporate else None,
            "preferred_donation_type": random.choice(self.DONATION_TYPES),
            "preferred_categories": random.sample(self.FOOD_CATEGORIES, k=random.randint(1, 5)),
            "recurring_donor": random.choice([False, False, True]),
            "recurring_frequency": random.choice(["Monthly", "Quarterly", "Annual", "During Ramadan", "None"]) if random.choice([False, True]) else None,
            "anonymous_preference": random.choice([False, False, False, True]),
            "zakat_preference": random.choice([False, False, True]),
            "sponsor_recipient": random.choice([False, False, True]),
            "pickup_required": random.choice([True, True, False]) if donor_type in ("Supermarket", "Restaurant", "Bakery", "Farm") else False,
            "preferred_pickup_day": random.choice(["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Monday & Wednesday"]) if random.choice([True, False]) else None,
            "donations_count": random.randint(1, 200),
            "lifetime_value": round(random.uniform(0, 800000), 2),
            "last_donation_date": (date.today() - timedelta(days=random.randint(0, 180))).isoformat(),
            "receipt_required": random.choice([True, True, False]),
            "receipt_method": random.choice(["Email", "WhatsApp", "SMS", "None"]),
            "acknowledgement_required": random.choice([True, True, False]),
            "assigned_coordinator": self._person(),
            "referral_source": random.choice(["Website", "Friend", "Corporate CSR", "Social Media", "Event", "Community"]),
            "rating": round(random.uniform(3.5, 5.0), 1) if corporate else None,
            "status": status or random.choice(["active", "active", "active", "new", "inactive", "blocked"]),
            "notes": random.choice(["", "Regular monthly donor", "Prefers e-receipts", "Zakat donations only", "Supports Ramadan campaigns", "Needs pickup truck", "Requests anonymity"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 900))),
        }

    @keyword("Generate Food Donation")
    def generate_food_donation(self, donor=None, food_category=None, quantity=None, status=None):
        """Generates a food donation with items, quantities, intake inspection, storage, value and status.

        Arguments:
        - ``donor`` (default ``None``): Optional donor dictionary used to link donation fields.
        - ``food_category`` (default ``None``): Optional food category value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``donation_id``, ``donation_number``, ``donor_id``, ``donor_number``, ``donor_name``, ``donor_type``, ``donor_phone``, ``city``, ``donation_type``, ``food_category``, ``items``, ``items_count``, ``total_packages``, ``estimated_weight_kg``, ``estimated_value``, ``currency``, ``received_at``, ``received_by``, ``delivery_method``, ``vehicle``, ``temperature_at_receipt_c``, ``cold_chain_ok``, ``expiry_date``, ``manufacturing_date``, ``packaging_intact``, ``inspection_status``, ``inspection_notes``, ``accepted_for_distribution``, ``stored_location``, ``storage_pallet``, ``receipt_issued``, ``tax_receipt_sent``, ``cash_amount``, ``campaign_name``, ``photos_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Food Donation |
        """
        donor = donor or self.generate_food_bank_donor()
        food_category = food_category or random.choice(self.FOOD_CATEGORIES)
        if food_category not in self.FOOD_CATEGORIES:
            food_category = "Rice"
        received = self._now() - timedelta(days=random.randint(0, 30), hours=random.randint(0, 23))
        items = []
        total_kg = 0.0
        for _ in range(random.randint(1, 4)):
            cat = random.choice(self.FOOD_CATEGORIES)
            qty = round(random.uniform(1, 200), 1)
            unit = random.choice(self.UNIT_TYPES)
            unit_cost = round(random.uniform(3, 120), 2)
            items.append({"category": cat, "item_name": random.choice(self.ITEM_NAMES), "quantity": qty, "unit": unit, "estimated_unit_value": unit_cost, "estimated_value": round(qty * unit_cost, 2)})
            if unit in ("kg", "liter"):
                total_kg += qty
        total_value = round(sum(i["estimated_value"] for i in items), 2)
        food_safe = random.choice([True, True, True, False])
        return {
            "donation_id": f"fbdn_{secrets.token_hex(5)}",
            "donation_number": f"DON-{received.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "donor_id": donor.get("donor_id"),
            "donor_number": donor.get("donor_number"),
            "donor_name": donor.get("name"),
            "donor_type": donor.get("donor_type"),
            "donor_phone": donor.get("phone"),
            "city": donor.get("city"),
            "donation_type": random.choice(self.DONATION_TYPES),
            "food_category": food_category,
            "items": items,
            "items_count": len(items),
            "total_packages": sum(int(round(i["quantity"])) for i in items),
            "estimated_weight_kg": round(total_kg, 1) or round(random.uniform(5, 300), 1),
            "estimated_value": total_value,
            "currency": "SAR",
            "received_at": self._iso(received),
            "received_by": self._person(),
            "delivery_method": random.choice(["Donor Drop-off", "Food Bank Pickup", "Courier", "Partner Agency Drop-off"]),
            "vehicle": random.choice(["Food Bank Van 1", "Food Bank Van 2", "Truck 1", "Donor Vehicle", "Courier"]) if random.random() < 0.5 else None,
            "temperature_at_receipt_c": round(random.uniform(2, 24), 1) if food_category in ("Fresh Produce", "Frozen Food", "Meat & Poultry", "Milk Powder") else None,
            "cold_chain_ok": random.choice([True, True, False]) if food_category in ("Frozen Food", "Meat & Poultry") else None,
            "expiry_date": (received.date() + timedelta(days=random.randint(15, 500))).isoformat(),
            "manufacturing_date": (received.date() - timedelta(days=random.randint(1, 180))).isoformat(),
            "packaging_intact": random.choice([True, True, True, False]),
            "inspection_status": random.choice(["passed", "passed", "passed", "passed", "conditionally_accepted", "rejected"]),
            "inspection_notes": random.choice(["", "All items sealed", "Some packages near expiry", "Fresh produce good quality", "3 damaged boxes removed", "Temperature acceptable"]),
            "accepted_for_distribution": food_safe,
            "stored_location": random.choice(["Dry Store A", "Dry Store B", "Cold Room 1", "Freezer 2", "Dispatch Area", "Quarantine Area"]),
            "storage_pallet": f"PAL-{random.randint(100, 999)}",
            "receipt_issued": random.choice([True, True, False]),
            "tax_receipt_sent": random.choice([True, False]),
            "cash_amount": round(random.uniform(500, 50000), 2) if random.choice([False, False, True]) and random.choice([False, True]) else 0.0,
            "campaign_name": random.choice([None, None, "Ramadan 2026", "Winter Food Drive", "Emergency Relief", "Back to School", "Zakat Campaign"]),
            "photos_count": random.randint(0, 10),
            "status": status or random.choice(self.DONATION_STATUSES),
            "notes": random.choice(["", "Picked up from supermarket", "Received by volunteer team", "Corporate CSR donation", "Zakat donation", "Requires immediate distribution"]),
        }

    @keyword("Generate Food Bank Inventory Item")
    def generate_food_bank_inventory_item(self, food_bank=None, food_category=None, quantity=None, status=None):
        """Generates a food-bank inventory stock item with batch, location, expiry, reorder and status.

        Arguments:
        - ``food_bank`` (default ``None``): Optional food bank value; the default or a generated value is used when omitted.
        - ``food_category`` (default ``None``): Optional food category value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``inventory_id``, ``item_code``, ``item_name``, ``food_category``, ``food_bank_id``, ``food_bank_name``, ``city``, ``quantity``, ``quantity_available``, ``quantity_reserved``, ``unit``, ``unit_cost``, ``total_value``, ``currency``, ``batch_number``, ``supplier``, ``barcode``, ``received_date``, ``expiry_date``, ``days_to_expiry``, ``shelf_life_days``, ``storage_type``, ``storage_location``, ``temperature_required_c``, ``current_temperature_c``, ``is_perishable``, ``is_baby_item``, ``is_halal``, ``reorder_level``, ``below_reorder``, ``expiry_bucket``, ``damaged_count``, ``donor_name``, ``last_counted_date``, ``batch_notes``, ``status``.

        Example:
        | ${result}= | Generate Food Bank Inventory Item |
        """
        food_bank = food_bank or self.generate_food_bank()
        food_category = food_category or random.choice(self.FOOD_CATEGORIES)
        if food_category not in self.FOOD_CATEGORIES:
            food_category = "Rice"
        qty = float(quantity) if quantity is not None else random.randint(10, 2000)
        received = date.today() - timedelta(days=random.randint(0, 60))
        shelf_days = random.choice([60, 120, 180, 365, 540, 730])
        expiry = received + timedelta(days=shelf_days)
        reorder = max(10, int(qty * random.uniform(0.15, 0.35)))
        return {
            "inventory_id": f"fbinv_{secrets.token_hex(5)}",
            "item_code": f"STK-{random.randint(100000, 999999)}",
            "item_name": random.choice(self.ITEM_NAMES),
            "food_category": food_category,
            "food_bank_id": food_bank.get("food_bank_id"),
            "food_bank_name": food_bank.get("name"),
            "city": food_bank.get("city"),
            "quantity": qty,
            "quantity_available": round(qty * random.uniform(0.6, 1.0), 1),
            "quantity_reserved": round(qty * random.uniform(0.0, 0.2), 1),
            "unit": random.choice(self.UNIT_TYPES),
            "unit_cost": round(random.uniform(2, 120), 2),
            "total_value": round(qty * random.uniform(2, 120), 2),
            "currency": "SAR",
            "batch_number": f"LOT-{random.randint(100000, 999999)}",
            "supplier": random.choice(["Donated", "Local Supplier", "Imported", "Government Surplus", "Bulk Purchase", "Food Rescue"]),
            "barcode": f"FB{random.randint(100000000000, 999999999999)}",
            "received_date": received.isoformat(),
            "expiry_date": expiry.isoformat(),
            "days_to_expiry": (expiry - date.today()).days,
            "shelf_life_days": shelf_days,
            "storage_type": random.choice(["Dry Storage", "Cold Storage", "Freezer", "Ambient", "Temperature Controlled"]),
            "storage_location": random.choice(["Aisle A - Shelf 1", "Aisle A - Shelf 2", "Aisle B - Shelf 1", "Cold Room 1", "Freezer 1", "Pallet Rack 2"]),
            "temperature_required_c": random.choice([None, 4, 8, -18]) if food_category in ("Fresh Produce", "Frozen Food", "Meat & Poultry") else None,
            "current_temperature_c": round(random.uniform(-20, 22), 1),
            "is_perishable": food_category in ("Fresh Produce", "Frozen Food", "Meat & Poultry", "Ready Meals", "Bread"),
            "is_baby_item": food_category in ("Baby Formula", "Baby Food"),
            "is_halal": random.choice([True, True, True, False]) if food_category in ("Meat & Poultry", "Frozen Food") else None,
            "reorder_level": reorder,
            "below_reorder": qty <= reorder,
            "expiry_bucket": "expired" if expiry < date.today() else "expiring_7d" if (expiry - date.today()).days <= 7 else "expiring_30d" if (expiry - date.today()).days <= 30 else "good",
            "damaged_count": random.randint(0, 5) if random.random() < 0.15 else 0,
            "donor_name": self._person() if random.choice([True, False]) else None,
            "last_counted_date": (date.today() - timedelta(days=random.randint(0, 20))).isoformat(),
            "batch_notes": random.choice(["", "Keep dry", "Refrigerate after opening", "Fragile packaging", "Priority for distribution", "Near expiry - distribute first"]),
            "status": status or random.choice(["available", "available", "available", "low_stock", "reserved", "expired", "damaged", "quarantine"]),
        }

    @keyword("Generate Food Bank Recipient Household")
    def generate_food_bank_recipient_household(self, name=None, city=None, status=None):
        """Generates a recipient household with members, income, needs, verification, package and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``household_id``, ``household_number``, ``head_name``, ``head_gender``, ``head_age``, ``phone``, ``email``, ``national_id``, ``city``, ``district``, ``address``, ``neighborhood``, ``household_size``, ``adults``, ``children_under_5``, ``children_6_17``, ``elderly_members``, ``disabled_members``, ``monthly_income_sar``, ``income_source``, ``housing_type``, ``rent_sar``, ``has_cooking_facilities``, ``has_fridge``, ``dietary_needs``, ``food_allergies``, ``monthly_food_need_baskets``, ``preferred_package``, ``delivery_required``, ``access_notes``, ``vulnerability``, ``registered_date``, ``verification_status``, ``verification_date``, ``verified_by``, ``last_distribution_date``, ``distribution_count``, ``assigned_agency``, ``referral_source``, ``case_worker``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Food Bank Recipient Household |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        members = random.randint(1, 9)
        return {
            "household_id": f"fbhh_{secrets.token_hex(5)}",
            "household_number": f"HH-{random.randint(100000, 999999)}",
            "head_name": name,
            "head_gender": random.choice(["male", "female"]),
            "head_age": random.randint(20, 80),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"household_{secrets.token_hex(3)}@example.sa",
            "national_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "neighborhood": random.choice(["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Old Town"]),
            "household_size": members,
            "adults": random.randint(1, max(1, members - 1)),
            "children_under_5": random.randint(0, min(3, members)),
            "children_6_17": random.randint(0, min(4, members)),
            "elderly_members": random.randint(0, 2),
            "disabled_members": random.randint(0, 1) if random.random() < 0.25 else 0,
            "monthly_income_sar": round(random.uniform(0, 9000), 2),
            "income_source": random.choice(["No income", "Social security", "Part-time work", "Daily wage", "Salary", "Retirement", "Charity support", "Disabled assistance"]),
            "housing_type": random.choice(["Rented Apartment", "Rented Villa", "Owned Apartment", "Owned Villa", "Shared Housing", "Temporary Shelter", "Displacement Camp"]),
            "rent_sar": round(random.uniform(0, 4000), 2),
            "has_cooking_facilities": random.choice([True, True, False]),
            "has_fridge": random.choice([True, True, False]),
            "dietary_needs": random.sample(["None", "None", "Diabetic", "Low sodium", "Baby formula needed", "Gluten-free", "Pregnancy"], k=random.randint(1, 2)),
            "food_allergies": random.choice(["None", "None", "Nuts", "Milk", "Gluten", "Eggs"]),
            "monthly_food_need_baskets": random.randint(1, 2) if members <= 4 else 2,
            "preferred_package": random.choice(self.PACKAGE_TYPES),
            "delivery_required": random.choice([True, False]),
            "access_notes": random.choice(["", "No elevator", "Third floor walk-up", "Gate code required", "Call before arrival", "Wheelchair user"]),
            "vulnerability": random.choice(["low", "medium", "medium", "high", "critical"]),
            "registered_date": (date.today() - timedelta(days=random.randint(0, 400))).isoformat(),
            "verification_status": random.choice(["verified", "verified", "verified", "pending", "rejected"]),
            "verification_date": (date.today() - timedelta(days=random.randint(0, 90))).isoformat() if random.choice([True, False]) else None,
            "verified_by": self._person(),
            "last_distribution_date": (date.today() - timedelta(days=random.randint(0, 60))).isoformat(),
            "distribution_count": random.randint(0, 24),
            "assigned_agency": random.choice(["Community Center", "Mosque", "School", "Direct from Food Bank", "Mobile Pantry", "Charity Partner"]),
            "referral_source": random.choice(["Social worker", "Community center", "Neighbor", "Mosque", "School", "Online form", "Government agency"]),
            "case_worker": self._person(),
            "status": status or random.choice(self.RECIPIENT_STATUSES),
            "notes": random.choice(["", "Single mother of three", "Elderly couple", "Needs home delivery", "Large family", "Recently lost job", "Baby due soon"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 500))),
        }

    @keyword("Generate Food Distribution Event")
    def generate_food_distribution_event(self, food_bank=None, city=None, days_from_now=None, status=None):
        """Generates a food distribution event with location, capacity, packages, volunteers, costs and status.

        Arguments:
        - ``food_bank`` (default ``None``): Optional food bank value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``event_id``, ``event_code``, ``event_name``, ``food_bank_id``, ``food_bank_name``, ``city``, ``district``, ``venue``, ``address``, ``event_date``, ``start_time``, ``end_time``, ``event_type``, ``capacity_households``, ``registered_households``, ``packages_prepared``, ``package_type``, ``packages_per_household``, ``volunteers_required``, ``volunteers_registered``, ``staff_assigned``, ``vehicles_used``, ``tables_count``, ``parking_spaces``, ``registration_required``, ``delivery_option``, ``meal_cooked``, ``hot_meals_count``, ``distribution_method``, ``partner_agencies``, ``security_required``, ``traffic_plan``, ``permit_required``, ``permit_number``, ``weather_forecast``, ``estimated_cost``, ``volunteer_hours``, ``photos_count``, ``survey_completed``, ``satisfaction_score``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Food Distribution Event |
        """
        food_bank = food_bank or self.generate_food_bank(city=city)
        city = city or food_bank.get("city")
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-14, -3, 0, 0, 1, 2, 3, 5, 7, 14, 30]))
        capacity = random.randint(50, 1200)
        households = random.randint(0, capacity)
        packages = random.randint(0, min(households * 2, 2000))
        return {
            "event_id": f"fbev_{secrets.token_hex(5)}",
            "event_code": f"EV-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "event_name": random.choice(["Community Food Drive", "Ramadan Food Distribution", "Weekly Food Pickup", "Mobile Pantry Day", "Holiday Food Baskets", "Emergency Relief Distribution", "School Food Distribution", "Neighborhood Food Drive"]),
            "food_bank_id": food_bank.get("food_bank_id"),
            "food_bank_name": food_bank.get("name"),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "venue": random.choice(["Community Center", "Warehouse Parking", "Mosque Hall", "School Yard", "Public Park", "Sports Stadium", "Charity Office"]),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {city}",
            "event_date": day.isoformat(),
            "start_time": random.choice(["08:00", "09:00", "10:00", "14:00", "16:00"]),
            "end_time": random.choice(["12:00", "14:00", "16:00", "18:00", "20:00", "22:00"]),
            "event_type": random.choice(self.EVENT_TYPES),
            "capacity_households": capacity,
            "registered_households": households,
            "packages_prepared": packages,
            "package_type": random.choice(self.PACKAGE_TYPES),
            "packages_per_household": random.choice([1, 1, 1, 2]),
            "volunteers_required": random.randint(5, 80),
            "volunteers_registered": random.randint(3, 80),
            "staff_assigned": random.randint(2, 20),
            "vehicles_used": random.randint(0, 8),
            "tables_count": random.randint(2, 30),
            "parking_spaces": random.randint(0, 300),
            "registration_required": random.choice([True, True, False]),
            "delivery_option": random.choice([True, False]),
            "meal_cooked": random.choice([False, False, True]),
            "hot_meals_count": random.randint(0, 2000) if random.choice([False, True]) else 0,
            "distribution_method": random.choice(["Walk-up", "Drive-through", "Home delivery", "Appointment pickup"]),
            "partner_agencies": random.randint(0, 10),
            "security_required": random.choice([False, False, True]),
            "traffic_plan": random.choice([False, False, True]),
            "permit_required": random.choice([True, True, False]),
            "permit_number": f"PERMIT-{random.randint(10000, 99999)}" if random.choice([True, False]) else None,
            "weather_forecast": random.choice(["Clear", "Hot", "Windy", "Rainy", "Cool"]),
            "estimated_cost": round(random.uniform(1000, 150000), 2),
            "volunteer_hours": random.randint(10, 400),
            "photos_count": random.randint(0, 30),
            "survey_completed": random.choice([False, False, True]),
            "satisfaction_score": random.choice([None, None, 4, 5]) if day <= date.today() else None,
            "status": status or ("completed" if day < date.today() else random.choice(["planned", "planned", "confirmed", "registration_open", "full", "in_progress", "completed", "cancelled"])),
            "notes": random.choice(["", "Large turnout expected", "Need more volunteers", "Partner agency supports", "Traffic plan approved", "Additional packages prepared"]),
        }

    @keyword("Generate Food Bank Pickup")
    def generate_food_bank_pickup(self, food_bank=None, source=None, source_type=None, days_from_now=None, status=None):
        """Generates a food rescue pickup with source, items, vehicle, crew, window, weight and status.

        Arguments:
        - ``food_bank`` (default ``None``): Optional food bank value; the default or a generated value is used when omitted.
        - ``source`` (default ``None``): Optional source value; the default or a generated value is used when omitted.
        - ``source_type`` (default ``None``): Optional source type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``pickup_id``, ``pickup_number``, ``food_bank_id``, ``food_bank_name``, ``city``, ``source_name``, ``source_type``, ``contact_name``, ``contact_phone``, ``pickup_address``, ``pickup_date``, ``window_start``, ``window_end``, ``pickup_type``, ``expected_items``, ``expected_weight_kg``, ``collected_weight_kg``, ``collected_items``, ``temperature_controlled``, ``cold_chain_required``, ``vehicle``, ``driver_name``, ``driver_phone``, ``crew_size``, ``volunteer_names``, ``recurring``, ``recurring_days``, ``access_instructions``, ``loading_time_minutes``, ``distance_km``, ``fuel_cost``, ``estimated_value``, ``currency``, ``photos_count``, ``receipt_signed``, ``cancelled_reason``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Food Bank Pickup |
        """
        food_bank = food_bank or self.generate_food_bank()
        source_type = source_type or random.choice(self.PICKUP_SOURCES)
        if source_type not in self.PICKUP_SOURCES:
            source_type = "Supermarket"
        source = source or f"{random.choice(['Al Noor', 'Riyadh', 'City', 'Gulf', 'Green', 'Family', 'Fresh'])} {source_type}"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-5, 0, 0, 1, 2, 3, 5, 7]))
        window_start = random.choice(["08:00", "09:00", "10:00", "11:00", "13:00", "15:00", "17:00", "20:00"])
        hour = int(window_start.split(":")[0])
        window_end = f"{hour + random.choice([1, 2, 3]) % 24:02d}:{random.choice(['00', '30'])}"
        items_expected = random.sample(self.FOOD_CATEGORIES, k=random.randint(2, 5))
        weight = round(random.uniform(10, 800), 1)
        collected = round(weight * random.uniform(0.75, 1.0), 1)
        return {
            "pickup_id": f"fbpk_{secrets.token_hex(5)}",
            "pickup_number": f"PKP-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "food_bank_id": food_bank.get("food_bank_id"),
            "food_bank_name": food_bank.get("name"),
            "city": food_bank.get("city"),
            "source_name": source,
            "source_type": source_type,
            "contact_name": self._person(),
            "contact_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "pickup_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Industrial Road', 'Tahlia Street'])}, {food_bank.get('city')}",
            "pickup_date": day.isoformat(),
            "window_start": window_start,
            "window_end": window_end,
            "pickup_type": random.choice(["Scheduled", "Recurring", "One-off", "Emergency Rescue", "Surplus Alert"]),
            "expected_items": items_expected,
            "expected_weight_kg": weight,
            "collected_weight_kg": collected if day <= date.today() else None,
            "collected_items": random.sample(items_expected, k=random.randint(1, len(items_expected))) if day <= date.today() else [],
            "temperature_controlled": any(c in items_expected for c in ("Frozen Food", "Meat & Poultry", "Fresh Produce")) or random.choice([False, True]),
            "cold_chain_required": random.choice([False, False, True]),
            "vehicle": random.choice(["Van 1", "Van 2", "Truck 1", "Refrigerated Van", "Volunteer Car"]),
            "driver_name": self._person(),
            "driver_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "crew_size": random.randint(1, 5),
            "volunteer_names": [self._person() for _ in range(random.randint(0, 3))],
            "recurring": random.choice([False, False, False, True]),
            "recurring_days": random.choice(["Mon & Wed", "Tuesday", "Thursday", "Sunday", "Daily"]) if random.choice([False, True]) else None,
            "access_instructions": random.choice(["", "Loading dock at rear", "Ask for manager", "Call on arrival", "Use service elevator", "Bring trolleys"]),
            "loading_time_minutes": random.randint(15, 90),
            "distance_km": round(random.uniform(1, 40), 1),
            "fuel_cost": round(random.uniform(10, 120), 2),
            "estimated_value": round(weight * random.uniform(4, 25), 2),
            "currency": "SAR",
            "photos_count": random.randint(0, 8),
            "receipt_signed": random.choice([True, True, False]),
            "cancelled_reason": random.choice([None, None, None, "No stock available", "Contact unavailable", "Vehicle breakdown", "Weather"]),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "dispatched", "in_transit", "collected", "completed", "completed", "cancelled", "failed"]),
            "notes": random.choice(["", "Store manager contact confirmed", "Park at loading dock", "Bring extra boxes", "Large produce donation expected", "Pickup is recurring"]),
        }

    @keyword("Generate Food Bank Report")
    def generate_food_bank_report(self, food_bank=None, period_days=None, report_date=None):
        """Generates a food-bank performance report with intake, distribution, recipients, costs and status.

        Arguments:
        - ``food_bank`` (default ``None``): Optional food bank value; the default or a generated value is used when omitted.
        - ``period_days`` (default ``None``): Optional number of days covered by the report.
        - ``report_date`` (default ``None``): Optional report date override (ISO date).

        Returns:
        Dictionary with keys: ``report_id``, ``report_number``, ``food_bank_id``, ``food_bank_name``, ``city``, ``period_start``, ``period_end``, ``period_days``, ``report_date``, ``donations_received_count``, ``in_kind_food_kg``, ``in_kind_value``, ``cash_donations``, ``total_donation_value``, ``packages_distributed``, ``households_served``, ``individuals_served``, ``children_served``, ``seniors_served``, ``meals_equivalent``, ``food_rescued_kg``, ``food_waste_kg``, ``waste_percent``, ``top_donated_categories``, ``top_needed_categories``, ``active_donors``, ``new_donors``, ``active_volunteers``, ``volunteer_hours``, ``distribution_events``, ``pickups_completed``, ``partner_agencies``, ``cold_storage_utilization_percent``, ``warehouse_utilization_percent``, ``average_cost_per_meal``, ``zakat_funds_received``, ``food_safety_incidents``, ``complaints_count``, ``complaints_resolved``, ``outcomes_summary``, ``challenges``, ``recommendations``, ``next_period_target_packages``, ``report_published``, ``prepared_by``, ``reviewed_by``, ``approval_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Food Bank Report |
        """
        food_bank = food_bank or self.generate_food_bank()
        days = int(period_days) if period_days is not None else random.choice([7, 30, 90, 180, 365])
        end = date.fromisoformat(str(report_date)[:10]) if report_date else date.today()
        start = end - timedelta(days=days)
        food_kg = round(random.uniform(500, 150000), 1)
        meals = int(food_kg / random.uniform(0.4, 0.7))
        return {
            "report_id": f"fbrp_{secrets.token_hex(5)}",
            "report_number": f"FBR-{end.year}-{random.randint(10000, 99999)}",
            "food_bank_id": food_bank.get("food_bank_id"),
            "food_bank_name": food_bank.get("name"),
            "city": food_bank.get("city"),
            "period_start": start.isoformat(),
            "period_end": end.isoformat(),
            "period_days": days,
            "report_date": end.isoformat(),
            "donations_received_count": random.randint(5, 500),
            "in_kind_food_kg": food_kg,
            "in_kind_value": round(food_kg * random.uniform(3, 18), 2),
            "cash_donations": round(random.uniform(1000, 500000), 2),
            "total_donation_value": round(food_kg * random.uniform(3, 18) + random.uniform(1000, 500000), 2),
            "packages_distributed": random.randint(50, 12000),
            "households_served": random.randint(30, 5000),
            "individuals_served": random.randint(100, 20000),
            "children_served": random.randint(50, 10000),
            "seniors_served": random.randint(10, 2500),
            "meals_equivalent": meals,
            "food_rescued_kg": round(food_kg * random.uniform(0.25, 0.7), 1),
            "food_waste_kg": round(food_kg * random.uniform(0.01, 0.06), 1),
            "waste_percent": round(random.uniform(1, 6), 1),
            "top_donated_categories": random.sample(self.FOOD_CATEGORIES, k=random.randint(3, 5)),
            "top_needed_categories": random.sample(self.FOOD_CATEGORIES, k=random.randint(2, 4)),
            "active_donors": random.randint(10, 800),
            "new_donors": random.randint(0, 100),
            "active_volunteers": random.randint(5, 200),
            "volunteer_hours": random.randint(20, 5000),
            "distribution_events": random.randint(1, 60),
            "pickups_completed": random.randint(5, 300),
            "partner_agencies": random.randint(1, 40),
            "cold_storage_utilization_percent": round(random.uniform(30, 95), 1),
            "warehouse_utilization_percent": round(random.uniform(35, 98), 1),
            "average_cost_per_meal": round(random.uniform(0.6, 2.8), 2),
            "zakat_funds_received": round(random.uniform(0, 200000), 2),
            "food_safety_incidents": random.randint(0, 2),
            "complaints_count": random.randint(0, 12),
            "complaints_resolved": random.randint(0, 12),
            "outcomes_summary": random.choice(["Strong increase in food rescue", "Ramadan campaign exceeded target", "Warehouse capacity stretched", "More households served than last period", "Volunteer hours increased", "Cold chain performance stable"]),
            "challenges": random.sample(["Limited cold storage", "Shortage of volunteers", "Rising food prices", "Transport costs", "High demand in certain districts", "None"], k=random.randint(1, 2)),
            "recommendations": random.sample(["Expand cold storage", "Add one delivery van", "Recruit weekend volunteers", "Strengthen donor partnerships", "Increase fresh produce sourcing", "Improve household verification"], k=random.randint(1, 3)),
            "next_period_target_packages": random.randint(100, 15000),
            "report_published": random.choice([True, True, False]),
            "prepared_by": self._person(),
            "reviewed_by": self._person(),
            "approval_date": (end + timedelta(days=random.randint(0, 10))).isoformat() if random.choice([True, False]) else None,
            "status": random.choice(["draft", "completed", "completed", "submitted", "approved", "approved", "published"]),
            "notes": random.choice(["", "Board report", "Donor impact report", "For zakat committee", "Quarterly review", "Shared with partners"]),
        }
