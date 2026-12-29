import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CollectiblesDataGenerator:
    """
    Robot Framework library for collectibles test data: collectible items,
    grading submissions, sales, insurance policies, authentication records,
    inventory and trades.

    Examples:
    | ${item}= | Generate Collectible Item | category="Trading Cards" |
    | ${submission}= | Generate Grading Submission | item=${item} |
    | ${sale}= | Generate Collectible Sale | item=${item} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CATEGORIES = ["Trading Cards", "Coins & Currency", "Stamps", "Comics", "Vinyl Records", "Sports Memorabilia", "Vintage Toys", "Autographs", "Movie Props", "Model Kits", "Posters", "Coins & Bullion"]
    RARITIES = ["Common", "Uncommon", "Rare", "Very Rare", "Ultra Rare", "Grail", "Limited Edition", "Promo"]
    CONDITIONS = ["Gem Mint", "Mint", "Near Mint", "Excellent", "Very Good", "Good", "Fair", "Poor", "SGC 10", "PSA 10", "PSA 9", "BGS 9.5", "CGC 9.8", "Raw"]
    GRADING_COMPANIES = ["PSA", "BGS", "CGC", "NGC", "PCGS", "SGC", "WATA", "CGC Cards", "Unaccredited"]
    GRADING_TIERS = ["Economy", "Value", "Standard", "Express", "Super Express", "Walkthrough", "Bulk", "Concierge"]
    GRADING_FEES = {"Economy": 90, "Value": 150, "Standard": 250, "Express": 450, "Super Express": 800, "Walkthrough": 1500, "Bulk": 60, "Concierge": 3000}
    PLATFORMS = ["Auction House", "Online Marketplace", "Private Sale", "Gallery", "Convention", "Dealer", "Social Media"]
    STATUSES = ["in_collection", "in_collection", "listed", "reserved", "sold", "at_grading", "on_loan", "archived"]
    THEMES = ["Sports", "Pokemon", "Marvel", "DC", "Star Wars", "Disney", "One Piece", "Yu-Gi-Oh", "Magic: The Gathering", "Arabic Cinema", "Saudi Football", "World Cup", "Vintage Cars", "Space", "History"]
    ITEM_NAMES = [
        "1999 Holo Rare Card", "Gold Sovereign Coin", "First Edition Comic", "Vintage Vinyl LP", "Signed Match Jersey",
        "Limited Edition Figure", "Rookie Trading Card", "Commemorative Stamp Sheet", "Original Movie Poster", "Signed Official Ball",
        "Rare Silver Coin", "Graded Booster Pack", "Collector's Model Kit", "Anniversary Watch Box", "Autographed Photo",
    ]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(CollectiblesDataGenerator.FIRST_NAMES)} {random.choice(CollectiblesDataGenerator.LAST_NAMES)}"

    @keyword("Get Collectible Categories")
    def get_collectible_categories(self):
        """Returns supported collectible categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Collectible Categories |
        """
        return list(self.CATEGORIES)

    @keyword("Get Grading Companies")
    def get_grading_companies(self):
        """Returns supported collectible grading companies.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Grading Companies |
        """
        return list(self.GRADING_COMPANIES)

    @keyword("Generate Collectible Item")
    def generate_collectible_item(self, name=None, category=None, rarity=None, condition=None, year=None):
        """Generates a collectible item with rarity, grade, cert, market value and storage.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``rarity`` (default ``None``): Optional rarity value; the default or a generated value is used when omitted.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``year`` (default ``None``): Optional vehicle model year.

        Returns:
        Dictionary with keys: ``item_id``, ``sku``, ``name``, ``category``, ``theme``, ``year``, ``manufacturer``, ``edition``, ``rarity``, ``condition``, ``graded``, ``grading_company``, ``grade``, ``grade_label``, ``certification_number``, ``authenticated``, ``serial_number``, ``purchase_price``, ``purchase_date``, ``market_value``, ``insurance_value``, ``currency``, ``quantity``, ``storage_location``, ``packaging``, ``provenance``, ``for_sale``, ``asking_price``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Collectible Item |
        """
        category = category or random.choice(self.CATEGORIES)
        if category not in self.CATEGORIES:
            raise ValueError(f"Unsupported category '{category}'")
        name = name or random.choice(self.ITEM_NAMES)
        rarity = rarity or random.choice(self.RARITIES)
        condition = condition or random.choice(self.CONDITIONS)
        year = int(year) if year is not None else random.randint(1900, 2026)
        graded = condition not in ("Raw", "Poor") and random.choice([True, True, False])
        grading_company = random.choice(self.GRADING_COMPANIES[:-1]) if graded else None
        grade_value = round(random.uniform(7.0, 10.0), 1) if graded else None
        purchase = round(random.uniform(50, 25000), 2)
        market = round(purchase * random.uniform(0.8, 2.2), 2)
        quantity = random.randint(1, 6)
        return {
            "item_id": f"col_{secrets.token_hex(4)}",
            "sku": f"CL-{category[:3].upper()}-{random.randint(10000, 99999)}",
            "name": name,
            "category": category,
            "theme": random.choice(self.THEMES),
            "year": year,
            "manufacturer": random.choice(["Topps", "Panini", "Upper Deck", "Wizards of the Coast", "Marvel", "Royal Mint", "US Mint", "Lego", "Hasbro", "Local Mint", "Unknown"]),
            "edition": random.choice(["1st Edition", "2nd Edition", "Limited", "Anniversary", "Base", "Chrome", "Refractor", "Foil", "Special"]) if category in ("Trading Cards", "Comics") else random.choice(["Standard", "Limited", "Special", "Collector", "Anniversary"]),
            "rarity": rarity,
            "condition": condition,
            "graded": graded,
            "grading_company": grading_company,
            "grade": grade_value,
            "grade_label": f"{grading_company} {grade_value}" if graded else "Raw",
            "certification_number": f"CERT-{random.randint(10000000, 99999999)}" if graded else None,
            "authenticated": random.choice([True, True, False]) if not graded else True,
            "serial_number": f"{random.randint(1, 500)}/{random.randint(500, 5000)}" if rarity in ("Limited Edition", "Ultra Rare") else None,
            "purchase_price": purchase,
            "purchase_date": (date.today() - timedelta(days=random.randint(30, 2500))).isoformat(),
            "market_value": market,
            "insurance_value": round(market * 1.15, 2),
            "currency": "SAR",
            "quantity": quantity,
            "storage_location": random.choice(["Safe Box 1", "Display Cabinet A", "Climate Box B", "Graded Slab Case", "Vault", "Home Shelf"]),
            "packaging": random.choice(["Graded slab", "Top loader", "Card saver", "Coin capsule", "Mylar sleeve", "Original box", "Display case"]),
            "provenance": random.choice(["Personal collection", "Purchased at convention", "Online auction", "Inherited", "Dealer purchase", "Pack pull"]),
            "for_sale": random.choice([True, True, False]),
            "asking_price": round(market * random.uniform(1.05, 1.4), 2),
            "status": random.choice(self.STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 500))),
        }

    @keyword("Generate Grading Submission")
    def generate_grading_submission(self, item=None, grading_company=None, service_tier=None, submitted_days_ago=None, status=None):
        """Generates a grading submission with service tier, declared value, fees and result.

        Arguments:
        - ``item`` (default ``None``): Optional item value; the default or a generated value is used when omitted.
        - ``grading_company`` (default ``None``): Optional grading company value; the default or a generated value is used when omitted.
        - ``service_tier`` (default ``None``): Optional service tier value; the default or a generated value is used when omitted.
        - ``submitted_days_ago`` (default ``None``): Optional day offset/value for submitted days ago; derived from today when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``submission_id``, ``order_number``, ``item_id``, ``item_name``, ``category``, ``grading_company``, ``service_tier``, ``submitted_date``, ``due_date``, ``days_until_due``, ``items_count``, ``declared_value_per_item``, ``total_declared_value``, ``grading_fee``, ``return_shipping``, ``insurance_fee``, ``total_cost``, ``currency``, ``completed``, ``completed_date``, ``grade_result``, ``grade_description``, ``certification_number``, ``authentic``, ``encapsulated``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Grading Submission |
        """
        item = item or self.generate_collectible_item()
        grading_company = grading_company or random.choice(self.GRADING_COMPANIES[:-1])
        if grading_company not in self.GRADING_COMPANIES:
            grading_company = "PSA"
        service_tier = service_tier or random.choice(self.GRADING_TIERS)
        if service_tier not in self.GRADING_FEES:
            service_tier = "Standard"
        submitted = date.today() - timedelta(days=int(submitted_days_ago) if submitted_days_ago is not None else random.randint(5, 120))
        tier_days = {"Economy": 60, "Value": 45, "Standard": 30, "Express": 15, "Super Express": 7, "Walkthrough": 2, "Bulk": 90, "Concierge": 5}.get(service_tier, 30)
        due = submitted + timedelta(days=tier_days)
        fee = float(self.GRADING_FEES.get(service_tier, 250)) * random.randint(1, 5)
        declared = float(item.get("market_value", 1000))
        completed = random.choice([True, True, False])
        result_grade = round(random.uniform(6.0, 10.0), 1) if completed else None
        return {
            "submission_id": f"gsub_{secrets.token_hex(5)}",
            "order_number": f"{grading_company[:3].upper()}-{random.randint(1000000, 9999999)}",
            "item_id": item.get("item_id"),
            "item_name": item.get("name"),
            "category": item.get("category"),
            "grading_company": grading_company,
            "service_tier": service_tier,
            "submitted_date": submitted.isoformat(),
            "due_date": due.isoformat(),
            "days_until_due": (due - date.today()).days,
            "items_count": random.randint(1, 20),
            "declared_value_per_item": declared,
            "total_declared_value": round(declared * random.randint(1, 5), 2),
            "grading_fee": round(fee, 2),
            "return_shipping": round(random.uniform(35, 250), 2),
            "insurance_fee": round(fee * random.uniform(0.01, 0.03), 2),
            "total_cost": round(fee * 1.0 + random.uniform(50, 300), 2),
            "currency": "SAR",
            "completed": completed,
            "completed_date": (due - timedelta(days=random.randint(0, 5))).isoformat() if completed else None,
            "grade_result": result_grade,
            "grade_description": f"{grading_company} {result_grade}" if result_grade else None,
            "certification_number": f"CERT-{random.randint(10000000, 99999999)}" if completed else None,
            "authentic": random.choice([True, True, True, False]) if completed else None,
            "encapsulated": completed,
            "status": status or ("completed" if completed else random.choice(["submitted", "received", "processing", "encapsulating", "shipped", "on_hold"])),
            "notes": random.choice(["", "Declared value underinsured", "Rush service requested", "Include grader notes", "Return signature required"]),
        }

    @keyword("Generate Collectible Sale")
    def generate_collectible_sale(self, item=None, buyer_name=None, platform=None, status=None, quantity=None):
        """Generates a collectible sale with sale price, fees, net proceeds and delivery.

        Arguments:
        - ``item`` (default ``None``): Optional item value; the default or a generated value is used when omitted.
        - ``buyer_name`` (default ``None``): Optional buyer name override; a realistic value is chosen when omitted.
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.

        Returns:
        Dictionary with keys: ``sale_id``, ``sale_number``, ``item_id``, ``sku``, ``item_name``, ``category``, ``rarity``, ``buyer_name``, ``buyer_phone``, ``platform``, ``quantity``, ``unit_price``, ``sale_price``, ``platform_fee_percent``, ``platform_fee``, ``payment_processing_fee``, ``shipping_cost``, ``net_proceeds``, ``cost_basis``, ``realized_profit``, ``currency``, ``payment_method``, ``payment_status``, ``sale_date``, ``shipping_method``, ``tracking_number``, ``escrow_used``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Collectible Sale |
        """
        item = item or self.generate_collectible_item()
        platform = platform or random.choice(self.PLATFORMS)
        if platform not in self.PLATFORMS:
            platform = random.choice(self.PLATFORMS)
        qty = int(quantity) if quantity is not None else 1
        unit = round(float(item.get("market_value", 1000)) * random.uniform(0.9, 1.25), 2)
        sale_price = round(unit * qty, 2)
        fee_percent = {"Auction House": random.uniform(10, 20), "Online Marketplace": random.uniform(5, 15), "Gallery": random.uniform(25, 40), "Dealer": random.uniform(10, 25), "Convention": random.uniform(0, 10), "Private Sale": 0, "Social Media": random.uniform(0, 5)}.get(platform, 0)
        platform_fee = round(sale_price * fee_percent / 100.0, 2)
        payment_fee = round(sale_price * random.uniform(0, 0.03), 2)
        shipping = round(random.uniform(0, 80), 2)
        net = round(sale_price - platform_fee - payment_fee - shipping, 2)
        sold = date.today() - timedelta(days=random.randint(0, 45))
        return {
            "sale_id": f"csale_{secrets.token_hex(5)}",
            "sale_number": f"CS-{sold.year}-{random.randint(10000, 99999)}",
            "item_id": item.get("item_id"),
            "sku": item.get("sku"),
            "item_name": item.get("name"),
            "category": item.get("category"),
            "rarity": item.get("rarity"),
            "buyer_name": buyer_name or self._person(),
            "buyer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "platform": platform,
            "quantity": qty,
            "unit_price": unit,
            "sale_price": sale_price,
            "platform_fee_percent": round(fee_percent, 2),
            "platform_fee": platform_fee,
            "payment_processing_fee": payment_fee,
            "shipping_cost": shipping,
            "net_proceeds": net,
            "cost_basis": round(float(item.get("purchase_price", 500)) * qty, 2),
            "realized_profit": round(net - float(item.get("purchase_price", 500)) * qty, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Bank Transfer", "Mada", "PayPal", "Wise", "Cash", "Escrow"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "sale_date": sold.isoformat(),
            "shipping_method": random.choice(["Insured courier", "Registered mail", "FedEx", "DHL", "Local delivery", "In-person pickup"]),
            "tracking_number": f"TRK{random.randint(1000000000, 9999999999)}",
            "escrow_used": platform in ("Online Marketplace", "Private Sale") and random.choice([True, False]),
            "status": status or random.choice(["listed", "sold", "sold", "shipped", "delivered", "cancelled", "returned"]),
            "notes": random.choice(["", "Buyer requested extra insurance", "Include certificate", "Firm price", "Payment received in full"]),
        }

    @keyword("Generate Collection Insurance Policy")
    def generate_collection_insurance_policy(self, holder_name=None, items=None, insurer=None, status=None):
        """Generates a collectibles insurance policy with covered items, premium and deductible.

        Arguments:
        - ``holder_name`` (default ``None``): Optional license holder name override.
        - ``items`` (default ``None``): List of item texts/values to process.
        - ``insurer`` (default ``None``): Optional insurer value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``policy_id``, ``policy_number``, ``insurer``, ``holder_name``, ``holder_phone``, ``items``, ``items_count``, ``total_insured_value``, ``annual_premium``, ``premium_rate_percent``, ``deductible``, ``coverage_type``, ``transit_coverage``, ``theft_coverage``, ``display_coverage``, ``start_date``, ``end_date``, ``days_until_renewal``, ``payment_frequency``, ``currency``, ``status``, ``notes``, ``item_id``, ``name``, ``category``, ``grade``, ``insured_value``.

        Example:
        | ${result}= | Generate Collection Insurance Policy |
        """
        holder_name = holder_name or self._person()
        if items:
            covered_items = list(items)
        else:
            covered_items = [self.generate_collectible_item() for _ in range(random.randint(2, 6))]
        insurer = insurer or random.choice(["Tawuniya", "Bupa", "Walaa", "Gulf Union", "AXA", "Lloyd's Syndicate", "Collectors Shield"])
        total_value = round(sum(float(item.get("insurance_value", item.get("market_value", 1000))) for item in covered_items), 2)
        premium_rate = random.uniform(0.005, 0.02)
        annual_premium = round(total_value * premium_rate, 2)
        start = date.today() - timedelta(days=random.randint(0, 200))
        end = start + timedelta(days=365)
        return {
            "policy_id": f"cpol_{secrets.token_hex(4)}",
            "policy_number": f"COL-{insurer[:3].upper()}-{random.randint(100000, 999999)}",
            "insurer": insurer,
            "holder_name": holder_name,
            "holder_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "items": [{"item_id": i.get("item_id"), "name": i.get("name"), "category": i.get("category"), "grade": i.get("grade_label"), "insured_value": i.get("insurance_value", i.get("market_value"))} for i in covered_items],
            "items_count": len(covered_items),
            "total_insured_value": total_value,
            "annual_premium": annual_premium,
            "premium_rate_percent": round(premium_rate * 100, 2),
            "deductible": round(random.uniform(250, 5000), 2),
            "coverage_type": random.choice(["All Risk", "Scheduled Items", "Worldwide", "Fire & Theft", "Transit Included", "Display Coverage"]),
            "transit_coverage": random.choice([True, True, False]),
            "theft_coverage": True,
            "display_coverage": random.choice([True, False]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_until_renewal": (end - date.today()).days,
            "payment_frequency": random.choice(["Monthly", "Quarterly", "Annual"]),
            "currency": "SAR",
            "status": status or ("active" if end >= date.today() else random.choice(["expired", "pending_renewal", "cancelled"])),
            "notes": random.choice(["", "Appraisal required for items over 50k", "Store in approved safe", "Notify insurer before travel"]),
        }

    @keyword("Generate Collectible Authentication")
    def generate_collectible_authentication(self, item=None, authenticator=None, status=None):
        """Generates an authentication record with result, method, certificate and notes.

        Arguments:
        - ``item`` (default ``None``): Optional item value; the default or a generated value is used when omitted.
        - ``authenticator`` (default ``None``): Optional authenticator value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``authentication_id``, ``certificate_number``, ``item_id``, ``item_name``, ``category``, ``result``, ``authenticator_name``, ``authenticator_company``, ``method``, ``confidence_percent``, ``examined_date``, ``authentication_fee``, ``currency``, ``certificate_issued``, ``autograph_authenticated``, ``serial_verified``, ``tamper_detected``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Collectible Authentication |
        """
        item = item or self.generate_collectible_item()
        authenticator = authenticator or self._person()
        result = random.choice(["authentic", "authentic", "authentic", "authentic", "altered", "replica", "inconclusive"])
        examined = date.today() - timedelta(days=random.randint(0, 60))
        return {
            "authentication_id": f"caut_{secrets.token_hex(4)}",
            "certificate_number": f"AUTH-{random.randint(100000, 999999)}",
            "item_id": item.get("item_id"),
            "item_name": item.get("name"),
            "category": item.get("category"),
            "result": result,
            "authenticator_name": authenticator,
            "authenticator_company": random.choice(["PSA/DNA", "Beckett Authentication", "JSA", "CGC", "Independent Expert", "Auction House Specialist"]),
            "method": random.sample(["Visual inspection", "UV light", "Microscopy", "Ink analysis", "Serial lookup", "Database comparison", "Signature comparison", "XRF metal test"], k=random.randint(1, 3)),
            "confidence_percent": random.randint(70, 100) if result != "inconclusive" else random.randint(30, 60),
            "examined_date": examined.isoformat(),
            "authentication_fee": round(random.uniform(25, 400), 2),
            "currency": "SAR",
            "certificate_issued": result == "authentic",
            "autograph_authenticated": "Autographs" in str(item.get("category", "")) or "Signed" in str(item.get("name", "")),
            "serial_verified": random.choice([True, True, False]),
            "tamper_detected": result == "altered",
            "notes": random.choice(["", "Signature matches known exemplars", "Item shows signs of trimming", "Serial number verified with manufacturer", "Requires lab testing"]),
            "status": status or random.choice(["completed", "completed", "pending", "inconclusive", "disputed"]),
        }

    @keyword("Generate Collection Inventory Record")
    def generate_collection_inventory_record(self, item=None, location=None, counted_by=None, status=None):
        """Generates a collectibles inventory count record with location, condition and valuation.

        Arguments:
        - ``item`` (default ``None``): Optional item value; the default or a generated value is used when omitted.
        - ``location`` (default ``None``): Optional location value; the default or a generated value is used when omitted.
        - ``counted_by`` (default ``None``): Optional counted by value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``inventory_id``, ``count_number``, ``item_id``, ``sku``, ``item_name``, ``category``, ``location``, ``shelf``, ``box_number``, ``quantity_expected``, ``quantity_actual``, ``difference``, ``discrepancy``, ``condition_checked``, ``condition_matches``, ``grade_verified``, ``cert_verified``, ``market_value``, ``total_value``, ``currency``, ``counted_date``, ``counted_by``, ``witnessed_by``, ``photos_taken``, ``recount_required``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Collection Inventory Record |
        """
        item = item or self.generate_collectible_item()
        counted = date.today() - timedelta(days=random.randint(0, 60))
        qty_expected = int(item.get("quantity", 1))
        qty_actual = max(0, qty_expected + random.choice([0, 0, 0, -1, 1]))
        return {
            "inventory_id": f"cinv_{secrets.token_hex(4)}",
            "count_number": f"IC-{counted.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "item_id": item.get("item_id"),
            "sku": item.get("sku"),
            "item_name": item.get("name"),
            "category": item.get("category"),
            "location": location or item.get("storage_location", "Vault"),
            "shelf": random.choice(["Shelf A", "Shelf B", "Drawer 1", "Drawer 2", "Safe 1", "Case 3"]),
            "box_number": f"BOX-{random.randint(1, 50):02d}",
            "quantity_expected": qty_expected,
            "quantity_actual": qty_actual,
            "difference": qty_actual - qty_expected,
            "discrepancy": qty_actual != qty_expected,
            "condition_checked": item.get("condition"),
            "condition_matches": random.choice([True, True, False]),
            "grade_verified": random.choice([True, True, False]),
            "cert_verified": random.choice([True, True, False]),
            "market_value": item.get("market_value", 1000),
            "total_value": round(float(item.get("market_value", 1000)) * qty_actual, 2),
            "currency": "SAR",
            "counted_date": counted.isoformat(),
            "counted_by": counted_by or self._person(),
            "witnessed_by": self._person(),
            "photos_taken": random.randint(0, 10),
            "recount_required": qty_actual != qty_expected or random.choice([False, False, True]),
            "status": status or random.choice(["planned", "in_progress", "completed", "completed", "discrepancy", "approved"]),
            "notes": random.choice(["", "Item moved to new location", "Cert missing - locate", "Safe seal intact", "Condition unchanged"]),
        }

    @keyword("Generate Collectible Trade")
    def generate_collectible_trade(self, offered_item=None, wanted_item=None, partner_name=None, status=None):
        """Generates a collectible trade with values, cash adjustment, condition and status.

        Arguments:
        - ``offered_item`` (default ``None``): Optional offered item value; the default or a generated value is used when omitted.
        - ``wanted_item`` (default ``None``): Optional wanted item value; the default or a generated value is used when omitted.
        - ``partner_name`` (default ``None``): Optional partner name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``trade_id``, ``trade_number``, ``offered_item``, ``wanted_item``, ``partner_name``, ``partner_phone``, ``offered_value``, ``wanted_value``, ``value_difference``, ``cash_from_me``, ``cash_to_me``, ``shipping_responsibility``, ``meetup_required``, ``inspection_period_days``, ``escrow_used``, ``both_parties_agreed``, ``trade_date``, ``currency``, ``status``, ``notes``, ``item_id``, ``name``, ``grade``, ``value``.

        Example:
        | ${result}= | Generate Collectible Trade |
        """
        offered_item = offered_item or self.generate_collectible_item()
        wanted_item = wanted_item or self.generate_collectible_item()
        partner_name = partner_name or self._person()
        offered_value = float(offered_item.get("market_value", 1000))
        wanted_value = float(wanted_item.get("market_value", 1000))
        difference = round(wanted_value - offered_value, 2)
        today = date.today()
        return {
            "trade_id": f"ctrd_{secrets.token_hex(4)}",
            "trade_number": f"TRD-{today.year}-{random.randint(10000, 99999)}",
            "offered_item": {"item_id": offered_item.get("item_id"), "name": offered_item.get("name"), "grade": offered_item.get("grade_label"), "value": offered_value},
            "wanted_item": {"item_id": wanted_item.get("item_id"), "name": wanted_item.get("name"), "grade": wanted_item.get("grade_label"), "value": wanted_value},
            "partner_name": partner_name,
            "partner_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "offered_value": offered_value,
            "wanted_value": wanted_value,
            "value_difference": difference,
            "cash_from_me": abs(difference) if difference > 0 else 0.0,
            "cash_to_me": abs(difference) if difference < 0 else 0.0,
            "shipping_responsibility": random.choice(["Each pays own", "I pay both", "Partner pays both"]),
            "meetup_required": random.choice([True, False]),
            "inspection_period_days": random.choice([0, 2, 3, 7]),
            "escrow_used": random.choice([True, False]),
            "both_parties_agreed": random.choice([True, False]),
            "trade_date": today.isoformat() if random.random() < 0.5 else (today + timedelta(days=random.randint(1, 14))).isoformat(),
            "currency": "SAR",
            "status": status or random.choice(["proposed", "negotiating", "agreed", "shipped", "completed", "completed", "cancelled", "declined"]),
            "notes": random.choice(["", "Condition swap photos requested", "Prefer local meetup", "Trade in favor of partner", "Include original cases"]),
        }
