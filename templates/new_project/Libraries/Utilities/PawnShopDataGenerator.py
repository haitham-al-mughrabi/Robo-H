import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PawnShopDataGenerator:
    """
    Robot Framework library for pawn-shop test data: shops, customers, pawn
    items, pawn loans, loan payments, buybacks, forfeited items, appraisals and
    sales.

    Examples:
    | ${shop}= | Generate Pawn Shop | city=Riyadh |
    | ${item}= | Generate Pawn Item | category=Gold |
    | ${loan}= | Generate Pawn Loan | item=${item} | customer=${customer} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    ITEM_CATEGORIES = ["Gold Jewelry", "Watches", "Electronics", "Camera Equipment", "Musical Instruments", "Tools", "Vehicles", "Art & Antiques", "Collectibles", "Silverware", "Diamonds", "Handbags", "Sports Equipment", "Household Items"]
    CONDITIONS = ["Excellent", "Very Good", "Good", "Fair", "Poor"]
    LOAN_STATUSES = ["pending", "approved", "active", "active", "active", "due_soon", "overdue", "defaulted", "redeemed", "redeemed", "renewed", "cancelled"]
    PAYMENT_METHODS = ["Cash", "Card", "Bank Transfer", "Mada", "Apple Pay"]
    CUSTOMER_TIERS = ["New", "Regular", "Gold", "VIP", "Repeat Borrower"]
    GOLD_KARATS = ["18K", "21K", "22K", "24K"]
    WATCH_BRANDS = ["Rolex", "Omega", "Seiko", "Casio", "Tissot", "Tag Heuer", "Citizen", "Longines", "Cartier", "Breitling"]
    ELECTRONICS_BRANDS = ["Apple", "Samsung", "Sony", "Dell", "HP", "Lenovo", "Canon", "Nikon", "JBL", "Bose"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    SHOP_NAMES = ["Al Wafa Pawn Shop", "Golden Opportunity Pawn", "City Pawn & Gold", "Saudi Pawn Exchange", "Al Amin Pawnbrokers", "Cash & Gold Pawn", "Royal Pawn", "Trust Pawn Shop"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(PawnShopDataGenerator.FIRST_NAMES)} {random.choice(PawnShopDataGenerator.LAST_NAMES)}"

    @keyword("Get Pawn Item Categories")
    def get_pawn_item_categories(self):
        """Returns supported pawn item categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Pawn Item Categories |
        """
        return list(self.ITEM_CATEGORIES)

    @keyword("Get Pawn Loan Statuses")
    def get_pawn_loan_statuses(self):
        """Returns supported pawn loan statuses.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Pawn Loan Statuses |
        """
        return list(self.LOAN_STATUSES)

    @keyword("Generate Pawn Shop")
    def generate_pawn_shop(self, name=None, city=None, status=None):
        """Generates a pawn shop with licenses, counters, vaults, services, rates and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``shop_id``, ``shop_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``license_number``, ``license_expiry``, ``founded_year``, ``floor_area_sqm``, ``counters_count``, ``vault_capacity_items``, ``items_in_stock``, ``active_loans``, ``staff_count``, ``appraisers_count``, ``loan_interest_rate_monthly_percent``, ``appraisal_fee``, ``storage_fee_monthly``, ``max_pawn_count_per_customer``, ``loan_term_days``, ``grace_period_days``, ``categories_accepted``, ``accepts_vehicles``, ``accepts_gold``, ``accepts_electronics``, ``buyback_allowed``, ``sell_pre_owned``, ``gold_buying``, ``online_appraisal``, ``sms_reminders``, ``currency``, ``opening_hours``, ``daily_loan_volume_avg``, ``default_rate_percent``, ``redemption_rate_percent``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pawn Shop |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.SHOP_NAMES)} {city}"
        return {
            "shop_id": f"pshp_{secrets.token_hex(4)}",
            "shop_code": f"PS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Batha Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@pawnshop.example.sa",
            "website": f"https://www.pawn_{secrets.token_hex(2)}.example.sa",
            "license_number": f"SAMA-PS-{random.randint(10000, 99999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(30, 900))).isoformat(),
            "founded_year": random.randint(2005, 2023),
            "floor_area_sqm": round(random.uniform(40, 400), 1),
            "counters_count": random.randint(1, 8),
            "vault_capacity_items": random.randint(100, 5000),
            "items_in_stock": random.randint(20, 3000),
            "active_loans": random.randint(5, 800),
            "staff_count": random.randint(2, 20),
            "appraisers_count": random.randint(1, 5),
            "loan_interest_rate_monthly_percent": round(random.uniform(1.0, 4.0), 2),
            "appraisal_fee": round(random.uniform(0, 100), 2),
            "storage_fee_monthly": round(random.uniform(0, 150), 2),
            "max_pawn_count_per_customer": random.choice([1, 2, 3, 5]),
            "loan_term_days": random.choice([30, 60, 90, 180]),
            "grace_period_days": random.choice([5, 7, 10, 14]),
            "categories_accepted": random.sample(self.ITEM_CATEGORIES, k=random.randint(5, 10)),
            "accepts_vehicles": random.choice([False, False, True]),
            "accepts_gold": random.choice([True, True, False]),
            "accepts_electronics": random.choice([True, True, False]),
            "buyback_allowed": True,
            "sell_pre_owned": random.choice([True, True, False]),
            "gold_buying": random.choice([True, True, False]),
            "online_appraisal": random.choice([False, True]),
            "sms_reminders": random.choice([True, True, False]),
            "currency": "SAR",
            "opening_hours": random.choice(["08:00-22:00", "09:00-23:00", "10:00-00:00", "09:00-21:00", "08:00-20:00"]),
            "daily_loan_volume_avg": round(random.uniform(5000, 150000), 2),
            "default_rate_percent": round(random.uniform(2, 18), 1),
            "redemption_rate_percent": round(random.uniform(65, 92), 1),
            "rating": round(random.uniform(3.8, 4.9), 1),
            "reviews_count": random.randint(10, 1500),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "closed", "renovation"]),
            "notes": random.choice(["", "Best gold rates", "Fast appraisals", "Large electronics stock", "Licensed by SAMA", "Private counter available"]),
        }

    @keyword("Generate Pawn Shop Customer")
    def generate_pawn_shop_customer(self, name=None, city=None, status=None):
        """Generates a pawn shop customer with KYC, risk rating, loan history, preferences and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_number``, ``name``, ``gender``, ``age``, ``national_id``, ``nationality``, ``phone``, ``email``, ``city``, ``district``, ``address``, ``employment_status``, ``occupation``, ``monthly_income``, ``kyc_status``, ``id_document_type``, ``id_expiry``, ``amlo_checked``, ``pep_match``, ``sanctions_match``, ``credit_score``, ``risk_rating``, ``tier``, ``loans_count_total``, ``active_loans_count``, ``loans_defaulted``, ``timely_payments_percent``, ``total_borrowed``, ``total_repaid``, ``preferred_contact``, ``sms_reminders_enabled``, ``preferred_branch_city``, ``referred_by``, ``first_visit_date``, ``last_visit_date``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Pawn Shop Customer |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        return {
            "customer_id": f"pcus_{secrets.token_hex(4)}",
            "customer_number": f"PC-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "age": random.randint(20, 75),
            "national_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "nationality": random.choice(["Saudi", "Saudi", "Saudi", "Egyptian", "Pakistani", "Indian", "Syrian", "Yemeni"]),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"customer_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {city}",
            "employment_status": random.choice(["Employed", "Self-employed", "Government", "Retired", "Unemployed"]),
            "occupation": random.choice(["Engineer", "Teacher", "Salesman", "Driver", "Trader", "Contractor", "Student", "Retired"]),
            "monthly_income": round(random.uniform(3000, 35000), 2),
            "kyc_status": random.choice(["verified", "verified", "verified", "pending", "rejected"]),
            "id_document_type": random.choice(["National ID", "Iqama", "Passport"]),
            "id_expiry": (date.today() + timedelta(days=random.randint(30, 900))).isoformat(),
            "amlo_checked": random.choice([True, True, True, False]),
            "pep_match": random.choice([False, False, False, True]),
            "sanctions_match": False,
            "credit_score": random.choice([None, 550, 620, 680, 720, 780]) if random.choice([False, True]) else None,
            "risk_rating": random.choice(["low", "low", "medium", "medium", "high"]),
            "tier": random.choice(self.CUSTOMER_TIERS),
            "loans_count_total": random.randint(0, 30),
            "active_loans_count": random.randint(0, 3),
            "loans_defaulted": random.randint(0, 2),
            "timely_payments_percent": round(random.uniform(60, 100), 1),
            "total_borrowed": round(random.uniform(0, 250000), 2),
            "total_repaid": round(random.uniform(0, 250000), 2),
            "preferred_contact": random.choice(["SMS", "WhatsApp", "Phone", "Email"]),
            "sms_reminders_enabled": random.choice([True, True, False]),
            "preferred_branch_city": city,
            "referred_by": random.choice([None, None, "Friend", "Website", "Google", "Existing customer"]),
            "first_visit_date": (date.today() - timedelta(days=random.randint(1, 1200))).isoformat(),
            "last_visit_date": (date.today() - timedelta(days=random.randint(0, 180))).isoformat(),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "watchlist", "blocked", "inactive"]),
            "notes": random.choice(["", "Pays on time", "Prefers gold loans", "VIP customer", "Requested SMS reminder", "Has pawned watches before"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 1200))),
        }

    @keyword("Generate Pawn Item")
    def generate_pawn_item(self, customer=None, category=None, condition=None, status=None):
        """Generates a pawnable item with description, brand, valuation, identifiers, photos and status.

        Arguments:
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``item_id``, ``item_code``, ``customer_id``, ``customer_name``, ``category``, ``subcategory``, ``brand``, ``model``, ``description``, ``condition``, ``year``, ``serial_number``, ``unique_identifiers``, ``metadata_extra``, ``gold_weight_grams``, ``karat``, ``weight_kg``, ``dimensions``, ``quantity``, ``accessories``, ``market_value``, ``appraised_value``, ``max_loan_amount``, ``loan_to_value_percent``, ``counterfeit_risk``, ``authenticated``, ``appraiser_name``, ``appraisal_date``, ``photos_count``, ``photo_url``, ``stolen_check_passed``, ``ownership_proof``, ``storage_location``, ``insurance_required``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pawn Item |
        """
        customer = customer or self.generate_pawn_shop_customer()
        category = category or random.choice(self.ITEM_CATEGORIES)
        if category not in self.ITEM_CATEGORIES:
            category = "Gold Jewelry"
        condition = condition or random.choice(self.CONDITIONS)
        if condition not in self.CONDITIONS:
            condition = "Good"
        if category == "Gold Jewelry":
            weight = round(random.uniform(3, 150), 2)
            karat = random.choice(self.GOLD_KARATS)
            purity = {"18K": 0.75, "21K": 0.875, "22K": 0.916, "24K": 0.999}.get(karat, 0.875)
            gram_price = random.uniform(220, 290)
            market = round(weight * purity * gram_price, 2)
            brand = random.choice(["Local Gold Souq", "Damiani", "Tiffany & Co.", "Cartier", "Handmade"])
            model = random.choice(["Gold Chain", "Gold Bangle", "Gold Ring Set", "Necklace", "Earrings", "Gold Bar", "Bracelet", "Coin Pendant"])
            identifiers = f"Gold weight {weight}g {karat}"
        elif category == "Watches":
            market = round(random.uniform(800, 80000), 2)
            brand = random.choice(self.WATCH_BRANDS)
            model = random.choice(["Submariner", "Speedmaster", "Datejust", "Navitimer", "Seiko 5", "PRX", "Aquaracer", "Chronograph"])
            weight = None
            karat = None
            identifiers = f"Serial W-{random.randint(100000, 999999)}"
        elif category in ("Electronics", "Camera Equipment", "Musical Instruments"):
            market = round(random.uniform(300, 25000), 2)
            brand = random.choice(self.ELECTRONICS_BRANDS)
            model = random.choice(["MacBook Pro", "iPhone 15 Pro", "Galaxy S24", "PlayStation 5", "Canon EOS R6", "Sony A7 IV", "Fender Stratocaster", "Yamaha Keyboard", "DJI Drone"])
            weight = round(random.uniform(0.2, 15), 2)
            karat = None
            identifiers = f"IMEI {random.randint(100000000000000, 999999999999999)}"
        elif category == "Vehicles":
            market = round(random.uniform(15000, 180000), 2)
            brand = random.choice(["Toyota", "Hyundai", "Nissan", "Chevrolet", "Kia", "Ford", "Honda"])
            model = random.choice(["Camry", "Corolla", "Elantra", "Altima", "Tahoe", "Sportage", "Accord"])
            weight = None
            karat = None
            identifiers = f"VIN JT{random.randint(100000000, 999999999)}"
        else:
            market = round(random.uniform(200, 35000), 2)
            brand = random.choice(["Local", "Handmade", "Antique", "Designer", "Imported", "Vintage"])
            model = random.choice(["Silver Tea Set", "Coffee Table", "Persian Rug", "Camera Lens", "Guitar", "Drill Set", "Luxury Handbag", "Comic Collection", "Watch Box"])
            weight = round(random.uniform(0.1, 40), 2)
            karat = None
            identifiers = f"REF-{secrets.token_hex(3).upper()}"
        loan_to_value = random.uniform(0.45, 0.75)
        appraised = round(market * random.uniform(0.85, 1.0), 2)
        return {
            "item_id": f"pitm_{secrets.token_hex(4)}",
            "item_code": f"ITEM-{random.randint(100000, 999999)}",
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "category": category,
            "subcategory": random.choice(["Ring", "Necklace", "Bracelet", "Chain", "Watch", "Laptop", "Phone", "Camera", "Instrument", "Tool", "Antique", "SUV", "Sedan", "Other"]),
            "brand": brand,
            "model": model,
            "description": f"{brand} {model} in {condition.lower()} condition.",
            "condition": condition,
            "year": random.randint(1990, 2026) if category in ("Vehicles", "Watches", "Cameras") else None,
            "serial_number": identifiers,
            "unique_identifiers": identifiers,
            "metadata_extra": random.choice([None, None, "Original box", "No box", "Receipt available", "Missing link", "Scratches on back"]),
            "gold_weight_grams": weight if category == "Gold Jewelry" else None,
            "karat": karat,
            "weight_kg": weight if category != "Gold Jewelry" else None,
            "dimensions": random.choice(["Small", "Medium", "Large", "Oversized"]),
            "quantity": 1,
            "accessories": random.sample(["Box", "Charger", "Cable", "Manual", "Warranty card", "Case", "Receipt", "Original packaging"], k=random.randint(0, 3)),
            "market_value": market,
            "appraised_value": appraised,
            "max_loan_amount": round(appraised * loan_to_value, 2),
            "loan_to_value_percent": round(loan_to_value * 100, 1),
            "counterfeit_risk": random.choice(["low", "low", "low", "medium", "high"]),
            "authenticated": random.choice([True, True, False]),
            "appraiser_name": self._person(),
            "appraisal_date": (date.today() - timedelta(days=random.randint(0, 30))).isoformat(),
            "photos_count": random.randint(1, 10),
            "photo_url": f"https://cdn.pawnshop.example.sa/items/{secrets.token_hex(4)}.jpg",
            "stolen_check_passed": random.choice([True, True, True, False]),
            "ownership_proof": random.choice(["Receipt", "Original box", "None", "Bank statement", "Warranty card"]),
            "storage_location": random.choice(["Vault A", "Vault B", "Safe 1", "Display Case", "Back Room", "Vehicle Lot"]),
            "insurance_required": market > 10000,
            "currency": "SAR",
            "status": status or random.choice(["appraised", "appraised", "in_loan", "in_loan", "in_stock", "for_sale", "sold", "returned_to_owner", "forfeited", "damaged"]),
            "notes": random.choice(["", "Excellent condition", "Customer wants quick cash", "Rare model", "Needs cleaning", "High value item", "Watch original box"]),
        }

    @keyword("Generate Pawn Loan")
    def generate_pawn_loan(self, item=None, customer=None, shop=None, loan_amount=None, days_from_now=None, status=None):
        """Generates a pawn loan with principal, interest, due date, collateral, LTV, payment and status.

        Arguments:
        - ``item`` (default ``None``): Optional item value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``loan_amount`` (default ``None``): Optional loan amount override; calculated when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``loan_id``, ``loan_number``, ``shop_id``, ``shop_name``, ``city``, ``customer_id``, ``customer_name``, ``customer_phone``, ``item_id``, ``item_code``, ``item_description``, ``item_category``, ``item_condition``, ``collateral_appraised_value``, ``loan_to_value_percent``, ``principal_amount``, ``interest_rate_monthly_percent``, ``term_days``, ``start_date``, ``maturity_date``, ``grace_period_days``, ``final_due_date``, ``interest_amount``, ``storage_fee``, ``appraisal_fee``, ``total_due``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_frequency``, ``num_payments_expected``, ``days_until_due``, ``overdue_days``, ``renewal_allowed``, ``renewed_count``, ``renewal_fee``, ``auto_renew``, ``sms_reminder_sent``, ``redemption_deadline``, ``forfeit_eligible``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Pawn Loan |
        """
        item = item or self.generate_pawn_item()
        customer = customer or self.generate_pawn_shop_customer(name=item.get("customer_name"))
        shop = shop or self.generate_pawn_shop(city=customer.get("city"))
        appraised = float(item.get("appraised_value", 5000))
        principal = round(float(loan_amount) if loan_amount is not None else appraised * float(item.get("loan_to_value_percent", 60)) / 100.0, 2)
        rate = float(shop.get("loan_interest_rate_monthly_percent", 2.5))
        term_days = int(shop.get("loan_term_days", 30))
        start = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-60, -30, -10, 0, 0, 1]))
        due = start + timedelta(days=term_days)
        interest = round(principal * rate / 100.0 * (term_days / 30.0), 2)
        fees = round(float(shop.get("storage_fee_monthly", 0) or 0) * (term_days / 30.0), 2)
        total_due = round(principal + interest + fees, 2)
        paid = round(total_due if random.choice([False, True]) else random.uniform(0, total_due), 2)
        overdue_days = max(0, (date.today() - due).days)
        return {
            "loan_id": f"plo_{secrets.token_hex(5)}",
            "loan_number": f"PL-{start.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "city": shop.get("city"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "item_id": item.get("item_id"),
            "item_code": item.get("item_code"),
            "item_description": item.get("description"),
            "item_category": item.get("category"),
            "item_condition": item.get("condition"),
            "collateral_appraised_value": appraised,
            "loan_to_value_percent": round(principal * 100.0 / max(1, appraised), 1),
            "principal_amount": principal,
            "interest_rate_monthly_percent": rate,
            "term_days": term_days,
            "start_date": start.isoformat(),
            "maturity_date": due.isoformat(),
            "grace_period_days": int(shop.get("grace_period_days", 7) or 7),
            "final_due_date": (due + timedelta(days=int(shop.get("grace_period_days", 7) or 7))).isoformat(),
            "interest_amount": interest,
            "storage_fee": fees,
            "appraisal_fee": float(shop.get("appraisal_fee", 0) or 0),
            "total_due": total_due,
            "amount_paid": min(paid, total_due),
            "balance_due": round(max(0.0, total_due - paid), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Cash", "Bank Transfer", "Mada", "Apple Pay"]),
            "payment_frequency": random.choice(["Bullet", "Monthly", "Biweekly"]),
            "num_payments_expected": 1 if random.choice([True, True, False]) else term_days // 30,
            "days_until_due": (due - date.today()).days,
            "overdue_days": overdue_days,
            "renewal_allowed": True,
            "renewed_count": random.randint(0, 2),
            "renewal_fee": round(principal * 0.02, 2),
            "auto_renew": random.choice([False, False, True]),
            "sms_reminder_sent": random.choice([True, False]),
            "redemption_deadline": (due + timedelta(days=int(shop.get("grace_period_days", 7) or 7) + 15)).isoformat(),
            "forfeit_eligible": overdue_days > int(shop.get("grace_period_days", 7) or 7) + 15,
            "status": status or (random.choice(["overdue", "defaulted"]) if overdue_days > 30 else random.choice(self.LOAN_STATUSES)),
            "notes": random.choice(["", "Customer will redeem before salary", "Gold loan - fast approval", "Watch collateral", "Requested renewal", "VIP customer", "SMS reminder sent"]),
            "created_at": f"{start.isoformat()}T{random.randint(9, 19):02d}:{random.randint(0, 59):02d}:00Z",
        }

    @keyword("Generate Pawn Loan Payment")
    def generate_pawn_loan_payment(self, loan=None, amount=None, payment_type=None, status=None):
        """Generates a pawn loan payment/renewal transaction with principal/interest split, receipt and status.

        Arguments:
        - ``loan`` (default ``None``): Optional loan value; the default or a generated value is used when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``payment_type`` (default ``None``): Optional payment type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``payment_id``, ``receipt_number``, ``loan_id``, ``loan_number``, ``shop_name``, ``customer_id``, ``customer_name``, ``item_id``, ``item_description``, ``payment_date``, ``payment_time``, ``payment_at``, ``payment_type``, ``amount``, ``principal_paid``, ``interest_paid``, ``late_fee_paid``, ``currency``, ``payment_method``, ``reference_number``, ``previous_balance``, ``new_balance``, ``loan_closed``, ``collateral_released``, ``collateral_release_date``, ``extension_days``, ``new_maturity_date``, ``processed_by``, ``branch_counter``, ``receipt_printed``, ``receipt_emailed``, ``sms_confirmation_sent``, ``split_tender``, ``split_tender_method``, ``currency_exchange_fee``, ``reconciled``, ``reconciliation_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pawn Loan Payment |
        """
        loan = loan or self.generate_pawn_loan()
        balance = float(loan.get("balance_due", loan.get("total_due", 1000)) or 0)
        amount = round(float(amount) if amount is not None else (balance if random.choice([True, False]) else random.uniform(100, max(101, balance))), 2)
        payment_type = payment_type or random.choice(["Interest Payment", "Partial Payment", "Full Redemption", "Renewal Fee", "Late Fee", "Extension"])
        if payment_type not in ("Interest Payment", "Partial Payment", "Full Redemption", "Renewal Fee", "Late Fee", "Extension"):
            payment_type = "Partial Payment"
        principal_paid = round(amount, 2) if payment_type == "Full Redemption" else round(amount * random.uniform(0.5, 0.8), 2)
        interest_paid = round(max(0.0, amount - principal_paid), 2)
        remaining = round(max(0.0, balance - amount), 2)
        paid_at = self._now() - timedelta(hours=random.randint(1, 72))
        return {
            "payment_id": f"ppay_{secrets.token_hex(5)}",
            "receipt_number": f"RCP-{random.randint(1000000, 9999999)}",
            "loan_id": loan.get("loan_id"),
            "loan_number": loan.get("loan_number"),
            "shop_name": loan.get("shop_name"),
            "customer_id": loan.get("customer_id"),
            "customer_name": loan.get("customer_name"),
            "item_id": loan.get("item_id"),
            "item_description": loan.get("item_description"),
            "payment_date": paid_at.date().isoformat(),
            "payment_time": paid_at.strftime("%H:%M"),
            "payment_at": self._iso(paid_at),
            "payment_type": payment_type,
            "amount": amount,
            "principal_paid": principal_paid,
            "interest_paid": interest_paid,
            "late_fee_paid": round(random.uniform(0, 100), 2) if payment_type == "Late Fee" or random.choice([False, True]) else 0.0,
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "reference_number": f"TXN-{secrets.token_hex(5).upper()}",
            "previous_balance": round(balance, 2),
            "new_balance": remaining,
            "loan_closed": remaining <= 0.01 and payment_type == "Full Redemption",
            "collateral_released": remaining <= 0.01,
            "collateral_release_date": (paid_at.date() + timedelta(days=random.randint(0, 2))).isoformat() if remaining <= 0.01 else None,
            "extension_days": random.choice([15, 30, 45, 60]) if payment_type == "Extension" else 0,
            "new_maturity_date": (date.today() + timedelta(days=random.choice([15, 30, 45, 60]))).isoformat() if payment_type == "Extension" else None,
            "processed_by": self._person(),
            "branch_counter": f"Counter {random.randint(1, 6)}",
            "receipt_printed": random.choice([True, True, False]),
            "receipt_emailed": random.choice([False, False, True]),
            "sms_confirmation_sent": random.choice([True, False]),
            "split_tender": random.choice([False, False, True]),
            "split_tender_method": random.choice([None, None, "Cash + Card"]),
            "currency_exchange_fee": 0.0,
            "reconciled": random.choice([True, True, True, False]),
            "reconciliation_date": (paid_at.date() + timedelta(days=1)).isoformat() if random.choice([False, True]) else None,
            "status": status or random.choice(["completed", "completed", "completed", "completed", "pending_clearance", "reversed"]),
            "notes": random.choice(["", "Customer paid in cash", "Card payment", "Receipt printed", "Balance settled", "Extension agreed", "VIP customer"]),
        }

    @keyword("Generate Pawn Renewal")
    def generate_pawn_renewal(self, loan=None, extension_days=None, status=None):
        """Generates a pawn loan renewal with extension, fees, accrued interest, new maturity and status.

        Arguments:
        - ``loan`` (default ``None``): Optional loan value; the default or a generated value is used when omitted.
        - ``extension_days`` (default ``None``): Optional day offset/value for extension days; derived from today when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``renewal_id``, ``renewal_number``, ``loan_id``, ``loan_number``, ``shop_name``, ``customer_id``, ``customer_name``, ``item_id``, ``item_description``, ``renewal_date``, ``requested_at``, ``previous_maturity_date``, ``extension_days``, ``new_maturity_date``, ``principal_amount``, ``interest_rate_monthly_percent``, ``interest_accrued``, ``renewal_fee``, ``processing_fee``, ``total_due_at_renewal``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``renewal_count``, ``customer_notified``, ``requires_manager_approval``, ``processed_by``, ``auto_renewal``, ``new_total_due``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pawn Renewal |
        """
        loan = loan or self.generate_pawn_loan()
        extension_days = int(extension_days) if extension_days is not None else random.choice([15, 30, 60])
        renewal_fee = round(float(loan.get("renewal_fee", 50) or 50), 2)
        interest_accrued = round(float(loan.get("principal_amount", 1000)) * float(loan.get("interest_rate_monthly_percent", 2.5)) / 100.0 * (extension_days / 30.0), 2)
        old_maturity = date.fromisoformat(str(loan.get("maturity_date", date.today().isoformat()))[:10])
        new_maturity = date.today() + timedelta(days=extension_days)
        paid = random.choice([True, True, False])
        return {
            "renewal_id": f"pren_{secrets.token_hex(5)}",
            "renewal_number": f"RNW-{date.today().strftime('%y%m%d')}-{random.randint(100, 999)}",
            "loan_id": loan.get("loan_id"),
            "loan_number": loan.get("loan_number"),
            "shop_name": loan.get("shop_name"),
            "customer_id": loan.get("customer_id"),
            "customer_name": loan.get("customer_name"),
            "item_id": loan.get("item_id"),
            "item_description": loan.get("item_description"),
            "renewal_date": date.today().isoformat(),
            "requested_at": self._iso(self._now() - timedelta(hours=random.randint(1, 48))),
            "previous_maturity_date": old_maturity.isoformat(),
            "extension_days": extension_days,
            "new_maturity_date": new_maturity.isoformat(),
            "principal_amount": float(loan.get("principal_amount", 0) or 0),
            "interest_rate_monthly_percent": float(loan.get("interest_rate_monthly_percent", 2.5) or 2.5),
            "interest_accrued": interest_accrued,
            "renewal_fee": renewal_fee,
            "processing_fee": round(random.uniform(0, 30), 2),
            "total_due_at_renewal": round(interest_accrued + renewal_fee, 2),
            "amount_paid": round(interest_accrued + renewal_fee, 2) if paid else 0.0,
            "balance_due": 0.0 if paid else round(interest_accrued + renewal_fee, 2),
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": "paid" if paid else random.choice(["unpaid", "pending"]),
            "renewal_count": random.randint(1, 4),
            "customer_notified": random.choice([True, True, False]),
            "requires_manager_approval": renewal_fee > 80 and random.choice([False, True]),
            "processed_by": self._person(),
            "auto_renewal": random.choice([False, False, True]),
            "new_total_due": round(float(loan.get("principal_amount", 0) or 0) + interest_accrued + renewal_fee, 2),
            "status": status or random.choice(["pending", "approved", "approved", "completed", "completed", "rejected", "cancelled"]),
            "notes": random.choice(["", "Customer paying interest only", "One-time extension", "Approved by manager", "SMS notification sent", "Need updated contact info"]),
        }

    @keyword("Generate Pawn Buyback")
    def generate_pawn_buyback(self, item=None, customer=None, status=None):
        """Generates an item buyback by a pawn shop with offer, payout, margin, resale and status.

        Arguments:
        - ``item`` (default ``None``): Optional item value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``buyback_id``, ``buyback_number``, ``shop_name``, ``customer_id``, ``customer_name``, ``customer_phone``, ``customer_id_number``, ``item_id``, ``item_code``, ``item_description``, ``category``, ``condition``, ``seller_declaration_signed``, ``id_verified``, ``ownership_proof_provided``, ``stolen_check_passed``, ``market_valuation``, ``offer_amount``, ``negotiated_amount``, ``payout_amount``, ``currency``, ``payment_method``, ``payment_status``, ``item_operation_date``, ``expected_resale_price``, ``expected_margin_percent``, ``hold_period_days``, ``police_report_number``, ``buyer_staff``, ``appraiser``, ``receipt_printed``, ``sms_confirmation``, ``resale_channel``, ``estimated_days_to_sell``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pawn Buyback |
        """
        item = item or self.generate_pawn_item()
        customer = customer or self.generate_pawn_shop_customer(name=item.get("customer_name"))
        market = float(item.get("market_value", 5000))
        offer = round(market * random.uniform(0.45, 0.8), 2)
        return {
            "buyback_id": f"pbuy_{secrets.token_hex(5)}",
            "buyback_number": f"BB-{date.today().strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "shop_name": random.choice(["Al Wafa Pawn Shop", "City Pawn & Gold", "Gold & Cash Pawn"]),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "customer_id_number": customer.get("national_id"),
            "item_id": item.get("item_id"),
            "item_code": item.get("item_code"),
            "item_description": item.get("description"),
            "category": item.get("category"),
            "condition": item.get("condition"),
            "seller_declaration_signed": random.choice([True, True, True, False]),
            "id_verified": random.choice([True, True, True, False]),
            "ownership_proof_provided": random.choice([True, True, False]),
            "stolen_check_passed": random.choice([True, True, True, False]),
            "market_valuation": market,
            "offer_amount": offer,
            "negotiated_amount": round(offer * random.uniform(0.95, 1.1), 2),
            "payout_amount": round(offer * random.uniform(0.95, 1.1), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Cash", "Bank Transfer", "Mada"]),
            "payment_status": random.choice(["paid", "paid", "pending"]),
            "item_operation_date": date.today().isoformat(),
            "expected_resale_price": round(market * random.uniform(0.85, 1.15), 2),
            "expected_margin_percent": round(random.uniform(15, 45), 1),
            "hold_period_days": random.choice([14, 21, 30]),
            "police_report_number": f"PR-{random.randint(100000, 999999)}" if random.choice([False, True]) else None,
            "buyer_staff": self._person(),
            "appraiser": self._person(),
            "receipt_printed": random.choice([True, True, False]),
            "sms_confirmation": random.choice([True, False]),
            "resale_channel": random.choice(["Shop Floor", "Online Listing", "Auction", "Wholesale", "Export"]),
            "estimated_days_to_sell": random.randint(3, 90),
            "status": status or random.choice(["pending", "pending", "completed", "completed", "completed", "completed", "rejected", "cancelled"]),
            "notes": random.choice(["", "Gold price favorable", "Customer needed quick cash", "Rare item", "Resale potential high", "Needs authentication"]),
        }

    @keyword("Generate Forfeited Item")
    def generate_forfeited_item(self, loan=None, item=None, status=None):
        """Generates a forfeited pawn item record with notice dates, disposition, valuation and status.

        Arguments:
        - ``loan`` (default ``None``): Optional loan value; the default or a generated value is used when omitted.
        - ``item`` (default ``None``): Optional item value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``forfeiture_id``, ``forfeiture_number``, ``loan_id``, ``loan_number``, ``shop_name``, ``customer_id``, ``customer_name``, ``item_id``, ``item_code``, ``item_description``, ``category``, ``condition``, ``loan_principal``, ``loan_total_due``, ``amount_paid_to_date``, ``default_date``, ``forfeiture_eligible_date``, ``notice_sent_date``, ``notice_method``, ``notice_acknowledged``, ``appraisal_value``, ``disposition_value``, ``surplus_due_customer``, ``surplus_paid``, ``currency``, ``disposition``, ``disposition_date``, ``auction_house``, ``sold_price``, ``inventory_listed``, ``manager_approval``, ``legal_review_required``, ``photos_updated``, ``insurance_claim_filed``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Forfeited Item |
        """
        loan = loan or self.generate_pawn_loan()
        item = item or {"item_id": loan.get("item_id"), "item_code": loan.get("item_code"), "description": loan.get("item_description"), "category": loan.get("item_category"), "appraised_value": loan.get("collateral_appraised_value", 0), "condition": loan.get("item_condition")}
        notice = date.today() - timedelta(days=random.randint(5, 60))
        value = float(item.get("appraised_value", 5000) or 5000)
        return {
            "forfeiture_id": f"pfor_{secrets.token_hex(4)}",
            "forfeiture_number": f"FF-{notice.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "loan_id": loan.get("loan_id"),
            "loan_number": loan.get("loan_number"),
            "shop_name": loan.get("shop_name"),
            "customer_id": loan.get("customer_id"),
            "customer_name": loan.get("customer_name"),
            "item_id": item.get("item_id"),
            "item_code": item.get("item_code"),
            "item_description": item.get("description") or item.get("item_description"),
            "category": item.get("category") or item.get("item_category"),
            "condition": item.get("condition") or item.get("item_condition"),
            "loan_principal": float(loan.get("principal_amount", 0) or 0),
            "loan_total_due": float(loan.get("total_due", 0) or 0),
            "amount_paid_to_date": float(loan.get("amount_paid", 0) or 0),
            "default_date": loan.get("maturity_date"),
            "forfeiture_eligible_date": loan.get("redemption_deadline"),
            "notice_sent_date": notice.isoformat(),
            "notice_method": random.choice(["SMS", "Email", "Registered mail", "Phone call"]),
            "notice_acknowledged": random.choice([False, True]),
            "appraisal_value": value,
            "disposition_value": round(value * random.uniform(0.7, 1.1), 2),
            "surplus_due_customer": round(max(0.0, value * 0.85 - float(loan.get("total_due", 0) or 0)), 2),
            "surplus_paid": random.choice([True, False]),
            "currency": "SAR",
            "disposition": random.choice(["Forfeit to shop", "To auction", "Sell in shop", "Return to customer", "Recycle", "Scrap gold"]),
            "disposition_date": (notice + timedelta(days=random.randint(5, 30))).isoformat(),
            "auction_house": random.choice([None, None, "Riyadh Auction House", "Local Online Auction", "Gold Souq Buyer"]),
            "sold_price": round(value * random.uniform(0.6, 1.0), 2) if random.choice([False, True]) else None,
            "inventory_listed": random.choice([False, True]),
            "manager_approval": self._person(),
            "legal_review_required": value > 50000,
            "photos_updated": random.choice([True, True, False]),
            "insurance_claim_filed": random.choice([False, False, True]),
            "status": status or random.choice(["notice_sent", "notice_sent", "awaiting_surplus", "forfeited", "listed_for_sale", "sold", "returned", "disputed"]),
            "notes": random.choice(["", "Customer unreachable", "Surplus refund pending", "Gold item to scrap", "High value - legal review", "Sold at auction"]),
        }

    @keyword("Generate Pawn Item Sale")
    def generate_pawn_item_sale(self, item=None, shop=None, buyer_name=None, status=None):
        """Generates a pawn item sale with pricing, discount, tax, payment, warranty and status.

        Arguments:
        - ``item`` (default ``None``): Optional item value; the default or a generated value is used when omitted.
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``buyer_name`` (default ``None``): Optional buyer name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``sale_id``, ``invoice_number``, ``shop_id``, ``shop_name``, ``city``, ``item_id``, ``item_code``, ``item_description``, ``category``, ``condition``, ``buyer_name``, ``buyer_phone``, ``buyer_id_verified``, ``sale_date``, ``list_price``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``installment_plan``, ``layaway``, ``warranty_days``, ``return_allowed``, ``return_window_days``, ``sold_by``, ``sales_channel``, ``buyer_rating``, ``vat_invoice``, ``vat_number``, ``cost_basis``, ``gross_profit``, ``margin_percent``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pawn Item Sale |
        """
        item = item or self.generate_pawn_item(status="for_sale")
        shop = shop or self.generate_pawn_shop()
        price = round(float(item.get("market_value", 5000)) * random.uniform(0.85, 1.15), 2)
        discount = round(price * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((price - discount) * 0.15, 2)
        total = round(price - discount + vat, 2)
        buyer = buyer_name or self._person()
        return {
            "sale_id": f"psale_{secrets.token_hex(5)}",
            "invoice_number": f"PS-{date.today().strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "city": shop.get("city"),
            "item_id": item.get("item_id"),
            "item_code": item.get("item_code"),
            "item_description": item.get("description"),
            "category": item.get("category"),
            "condition": item.get("condition"),
            "buyer_name": buyer,
            "buyer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "buyer_id_verified": random.choice([True, True, True, False]),
            "sale_date": date.today().isoformat(),
            "list_price": price,
            "discount": discount,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "installment"]),
            "installment_plan": random.choice([None, None, "3 months", "6 months"]),
            "layaway": random.choice([False, False, True]),
            "warranty_days": random.choice([0, 3, 7, 14, 30]),
            "return_allowed": random.choice([True, True, False]),
            "return_window_days": random.randint(0, 14),
            "sold_by": self._person(),
            "sales_channel": random.choice(["Walk-in", "Online", "Phone", "Repeat customer", "Auction follow-up"]),
            "buyer_rating": random.choice([None, None, 4, 5, 5]),
            "vat_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "cost_basis": round(float(item.get("appraised_value", 0)) * 0.7, 2),
            "gross_profit": round(total - vat - float(item.get("appraised_value", 0)) * 0.7, 2),
            "margin_percent": round(random.uniform(10, 45), 1),
            "status": status or random.choice(["completed", "completed", "completed", "completed", "layaway", "cancelled", "refunded", "returned"]),
            "notes": random.choice(["", "Buyer requested bracelet resize", "Online order", "Layaway plan started", "Grade A item", "Gift purchase"]),
        }
