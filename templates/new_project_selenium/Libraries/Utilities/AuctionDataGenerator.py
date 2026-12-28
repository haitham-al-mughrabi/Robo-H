import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class AuctionDataGenerator:
    """
    Robot Framework library for auction/marketplace test data: auctions, lots,
    bidders, bids, settlements and auction houses.

    Examples:
    | ${auction}= | Generate Auction |
    | ${lot}= | Generate Auction Lot | auction=${auction} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CATEGORIES = ["Art", "Antiques", "Jewelry", "Watches", "Vehicles", "Real Estate", "Collectibles", "Electronics", "Furniture"]
    AUCTION_TYPES = ["Online", "Live", "Timed", "Sealed Bid", "Charity", "Estate"]
    AUCTION_STATUSES = ["draft", "scheduled", "live", "live", "ended", "settled", "cancelled"]
    LOT_STATUSES = ["pending", "active", "active", "sold", "unsold", "withdrawn"]
    BIDDER_TYPES = ["Individual", "Dealer", "Institution", "Guest"]
    BID_STATUSES = ["leading", "outbid", "winning", "won", "lost", "retracted", "rejected"]
    PAYMENT_STATUSES = ["pending", "paid", "paid", "overdue", "refunded", "defaulted"]
    CONDITIONS = ["Excellent", "Very Good", "Good", "Fair", "Poor", "Restored"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Dubai", "London", "New York", "Paris"]
    AUCTION_HOUSES = ["Riyadh Auction House", "Christie's", "Sotheby's", "Bonhams", "Gulf Collectors", "Jeddah Art House"]
    ITEM_NAMES = {
        "Art": ["Desert Landscape", "Calligraphy Study", "Abstract Composition", "Portrait of a Falconer"],
        "Antiques": ["Ottoman Dagger", "Brass Astrolabe", "Wooden Chest", "Silver Incense Burner"],
        "Jewelry": ["Gold Necklace", "Emerald Ring", "Pearl Earrings", "Diamond Bracelet"],
        "Watches": ["Vintage Chronograph", "Dive Watch", "Skeleton Tourbillon", "Gold Dress Watch"],
        "Vehicles": ["Classic Sedan 1970", "Vintage Motorcycle", "Luxury SUV 2022", "Collector Sports Car"],
        "Real Estate": ["Commercial Plot", "Villa in AlUla", "Retail Unit", "Farm Land"],
        "Collectibles": ["Rare Stamp", "Signed Jersey", "First Edition Book", "Vintage Poster"],
        "Electronics": ["Rare Console", "Mechanical Keyboard", "Vintage Radio", "Camera Kit"],
        "Furniture": ["Antique Desk", "Majlis Set", "Carved Cabinet", "Persian Rug"],
    }

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Auction Categories")
    def get_auction_categories(self):
        """Returns supported auction categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Auction Categories |
        """
        return list(self.CATEGORIES)

    @keyword("Get Auction Types")
    def get_auction_types(self):
        """Returns supported auction formats.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Auction Types |
        """
        return list(self.AUCTION_TYPES)

    @keyword("Generate Auction")
    def generate_auction(self, title=None, auction_type=None, city=None, status=None):
        """Generates an auction event.

        Arguments:
        - ``title`` (default ``None``): Optional title override.
        - ``auction_type`` (default ``None``): Optional auction type override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``auction_id``, ``auction_code``, ``title``, ``auction_type``, ``city``, ``venue``, ``auction_house``, ``start_at``, ``end_at``, ``lot_count``, ``status``, ``currency``, ``buyer_premium_percent``, ``registration_required``.

        Example:
        | ${result}= | Generate Auction |
        """
        auction_type = auction_type or random.choice(self.AUCTION_TYPES)
        if auction_type not in self.AUCTION_TYPES:
            raise ValueError(f"Unsupported auction_type '{auction_type}'")
        city = city or random.choice(self.CITIES)
        start = self._now() + timedelta(days=random.randint(-10, 20))
        end = start + timedelta(days=random.randint(1, 10))
        return {
            "auction_id": f"auc_{secrets.token_hex(5)}",
            "auction_code": f"AUC-{random.randint(100000, 999999)}",
            "title": title or f"{city} {auction_type} {random.choice(self.CATEGORIES)} Auction",
            "auction_type": auction_type,
            "city": city,
            "venue": "Online" if auction_type in ("Online", "Timed", "Sealed Bid") else random.choice(["Exhibition Hall", "Auction Gallery", "Hotel Ballroom"]),
            "auction_house": random.choice(self.AUCTION_HOUSES),
            "start_at": self._iso(start),
            "end_at": self._iso(end),
            "lot_count": random.randint(5, 500),
            "status": status or random.choice(self.AUCTION_STATUSES),
            "currency": "SAR",
            "buyer_premium_percent": round(random.choice([10, 12, 15, 18, 20]), 1),
            "registration_required": random.choice([True, False]),
        }

    @keyword("Generate Auction Lot")
    def generate_auction_lot(self, auction=None, category=None, status=None):
        """Generates an auction lot with estimate and condition.

        Arguments:
        - ``auction`` (default ``None``): Optional auction value; the default or a generated value is used when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``lot_id``, ``auction_id``, ``lot_number``, ``title``, ``category``, ``condition``, ``provenance``, ``start_price``, ``estimate_low``, ``estimate_high``, ``reserve_price``, ``currency``, ``status``, ``bid_count``, ``current_bid``, ``images``, ``seller_consignor_id``.

        Example:
        | ${result}= | Generate Auction Lot |
        """
        auction = auction or self.generate_auction()
        category = category or random.choice(self.CATEGORIES)
        if category not in self.CATEGORIES:
            raise ValueError(f"Unsupported category '{category}'")
        start_price = round(random.uniform(500, 500000), 2)
        estimate_low = round(start_price * random.uniform(0.9, 1.1), 2)
        estimate_high = round(estimate_low * random.uniform(1.2, 1.8), 2)
        return {
            "lot_id": f"lot_{secrets.token_hex(5)}",
            "auction_id": auction.get("auction_id"),
            "lot_number": random.randint(1, 500),
            "title": random.choice(self.ITEM_NAMES.get(category, ["Collector Item"])),
            "category": category,
            "condition": random.choice(self.CONDITIONS),
            "provenance": random.choice(["Private collection", "Estate", "Gallery", "Dealer", "Inherited"]),
            "start_price": start_price,
            "estimate_low": estimate_low,
            "estimate_high": estimate_high,
            "reserve_price": round(estimate_low * random.uniform(0.8, 1.0), 2) if random.random() < 0.7 else None,
            "currency": auction.get("currency", "SAR"),
            "status": status or random.choice(self.LOT_STATUSES),
            "bid_count": random.randint(0, 80),
            "current_bid": round(start_price * random.uniform(1.0, 2.5), 2) if random.random() < 0.7 else 0.0,
            "images": [f"https://cdn.auction.example.com/lots/{secrets.token_hex(4)}.jpg" for _ in range(random.randint(1, 4))],
            "seller_consignor_id": f"cns_{secrets.token_hex(3)}",
        }

    @keyword("Generate Bidder")
    def generate_bidder(self, name=None, bidder_type=None):
        """Generates a bidder/consignor participant profile.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``bidder_type`` (default ``None``): Optional bidder type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``bidder_id``, ``bidder_number``, ``name``, ``bidder_type``, ``email``, ``phone``, ``city``, ``deposit_paid``, ``currency``, ``kyc_verified``, ``status``.

        Example:
        | ${result}= | Generate Bidder |
        """
        return {
            "bidder_id": f"bid_{secrets.token_hex(5)}",
            "bidder_number": f"P{random.randint(1000, 9999)}",
            "name": name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi', 'Al-Dosari'])}",
            "bidder_type": bidder_type or random.choice(self.BIDDER_TYPES),
            "email": f"bidder_{secrets.token_hex(3)}@example.com",
            "phone": f"+9665{''.join(random.choices('0123456789', k=8))}",
            "city": random.choice(self.CITIES),
            "deposit_paid": round(random.choice([0, 1000, 5000, 10000, 25000]), 2),
            "currency": "SAR",
            "kyc_verified": random.choice([True, True, False]),
            "status": random.choice(["active", "active", "active", "suspended", "blocked"]),
        }

    @keyword("Generate Bid")
    def generate_bid(self, lot=None, bidder=None, amount=None, status=None):
        """Generates a bid on an auction lot.

        Arguments:
        - ``lot`` (default ``None``): Optional lot value; the default or a generated value is used when omitted.
        - ``bidder`` (default ``None``): Optional bidder value; the default or a generated value is used when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``bid_id``, ``lot_id``, ``auction_id``, ``bidder_id``, ``bidder_number``, ``amount``, ``currency``, ``status``, ``channel``, ``is_auto_bid``, ``placed_at``.

        Example:
        | ${result}= | Generate Bid |
        """
        lot = lot or self.generate_auction_lot()
        bidder = bidder or self.generate_bidder()
        minimum = max(float(lot.get("current_bid", 0.0)), float(lot.get("start_price", 100.0)))
        bid_amount = round(float(amount), 2) if amount is not None else round(minimum * random.uniform(1.01, 1.35), 2)
        placed = self._now() - timedelta(minutes=random.randint(1, 240))
        return {
            "bid_id": f"bid_{secrets.token_hex(5)}",
            "lot_id": lot.get("lot_id"),
            "auction_id": lot.get("auction_id"),
            "bidder_id": bidder.get("bidder_id"),
            "bidder_number": bidder.get("bidder_number"),
            "amount": bid_amount,
            "currency": lot.get("currency", "SAR"),
            "status": status or random.choice(self.BID_STATUSES),
            "channel": random.choice(["online", "in_person", "phone", "absentee", "proxy"]),
            "is_auto_bid": random.choice([True, False]),
            "placed_at": self._iso(placed),
        }

    @keyword("Generate Settlement")
    def generate_settlement(self, lot=None, bid=None, buyer_vat=True):
        """Generates an auction settlement invoice with buyer's premium and VAT.

        Arguments:
        - ``lot`` (default ``None``): Optional lot value; the default or a generated value is used when omitted.
        - ``bid`` (default ``None``): Optional bid value; the default or a generated value is used when omitted.
        - ``buyer_vat`` (default ``True``): Optional buyer vat value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``settlement_id``, ``invoice_number``, ``lot_id``, ``auction_id``, ``bid_id``, ``buyer_id``, ``hammer_price``, ``buyer_premium_percent``, ``buyer_premium``, ``subtotal``, ``vat_rate``, ``vat_amount``, ``total_due``, ``currency``, ``payment_status``, ``issued_date``, ``due_date``, ``shipping_required``.

        Example:
        | ${result}= | Generate Settlement |
        """
        lot = lot or self.generate_auction_lot()
        bid = bid or self.generate_bid(lot=lot)
        hammer = round(float(bid.get("amount", lot.get("current_bid", 1000.0))), 2)
        premium_pct = random.choice([10.0, 12.0, 15.0, 18.0, 20.0])
        premium = round(hammer * premium_pct / 100.0, 2)
        subtotal = round(hammer + premium, 2)
        vat = round(subtotal * 0.15, 2) if buyer_vat else 0.0
        return {
            "settlement_id": f"set_{secrets.token_hex(5)}",
            "invoice_number": f"AINV-{date.today().year}-{random.randint(100000, 999999)}",
            "lot_id": lot.get("lot_id"),
            "auction_id": lot.get("auction_id"),
            "bid_id": bid.get("bid_id"),
            "buyer_id": bid.get("bidder_id"),
            "hammer_price": hammer,
            "buyer_premium_percent": premium_pct,
            "buyer_premium": premium,
            "subtotal": subtotal,
            "vat_rate": 15.0 if buyer_vat else 0.0,
            "vat_amount": vat,
            "total_due": round(subtotal + vat, 2),
            "currency": lot.get("currency", "SAR"),
            "payment_status": random.choice(self.PAYMENT_STATUSES),
            "issued_date": date.today().isoformat(),
            "due_date": (date.today() + timedelta(days=random.choice([3, 7, 14]))).isoformat(),
            "shipping_required": random.choice([True, False]),
        }
