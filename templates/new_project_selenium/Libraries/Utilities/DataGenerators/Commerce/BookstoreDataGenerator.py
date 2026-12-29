import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class BookstoreDataGenerator:
    """
    Robot Framework library for bookstore test data: bookstores, books,
    customers, orders, memberships, book signing events, reviews and invoices.

    Examples:
    | ${store}= | Generate Bookstore | city=Riyadh |
    | ${book}= | Generate Bookstore Book | genre=Business |
    | ${order}= | Generate Bookstore Order | store=${store} | customer=${customer} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    GENRES = ["Fiction", "Literary Fiction", "Mystery", "Thriller", "Science Fiction", "Fantasy", "Romance", "Historical Fiction", "Business", "Self-Help", "Biography", "Memoir", "History", "Science", "Poetry", "Children", "Young Adult", "Cooking", "Travel", "Religion", "Education", "Art & Design", "Technology", "Health & Wellness"]
    FORMATS = ["Hardcover", "Paperback", "Mass Market Paperback", "Trade Paperback", "E-book", "Audiobook", "Board Book", "Spiral-bound", "Large Print", "Collector's Edition"]
    LANGUAGES = ["Arabic", "English", "Arabic", "English", "French", "Bilingual"]
    AGE_GROUPS = ["Children 3-5", "Children 6-8", "Children 9-12", "Young Adult 13-17", "Adult", "All Ages"]
    BOOK_SIGNS = ["Signed by Author", "Personalized", "Signed First Edition", "Not Signed"]
    ORDER_STATUSES = ["pending", "confirmed", "ready_for_pickup", "shipped", "delivered", "completed", "completed", "cancelled", "returned"]
    MEMBERSHIP_TIERS = ["Reader", "Book Lover", "Gold Reader", "Family", "Student", "Teacher", "Collector", "VIP"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    STORE_NAMES = ["Knowledge House Bookstore", "Paper & Ink", "The Book Corner", "Chapter One", "Oasis Books", "Readers Paradise", "Noble Pages", "City Bookshop"]
    AUTHORS = ["Layla Al Mutairi", "Ahmed Al Saeed", "Nora Al Harbi", "Khaled Al Otaibi", "Sara Al Qahtani", "John Smith", "Emily Carter", "James Wilson", "Mona Al Ghamdi", "Yousef Al Shehri"]
    BOOK_TITLES = ["The Desert Garden", "Silent Riyadh", "Across the Dunes", "The Last Chapter", "Modern Leadership", "Mindful Mornings", "The Science of Habit", "City of Stories", "Blue Horizon", "The Hidden Library", "Little Star's Journey", "Coffee and Clarity", "The Art of Focus", "Echoes of Time", "The Startup Mindset", "A Thousand Mornings"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(BookstoreDataGenerator.FIRST_NAMES)} {random.choice(BookstoreDataGenerator.LAST_NAMES)}"

    @keyword("Get Bookstore Genres")
    def get_bookstore_genres(self):
        """Returns supported bookstore genres.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Bookstore Genres |
        """
        return list(self.GENRES)

    @keyword("Get Bookstore Formats")
    def get_bookstore_formats(self):
        """Returns supported book formats.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Bookstore Formats |
        """
        return list(self.FORMATS)

    @keyword("Generate Bookstore")
    def generate_bookstore(self, name=None, city=None, status=None):
        """Generates a bookstore with inventory, sections, events, services, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``store_id``, ``store_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``opened_year``, ``floor_area_sqm``, ``floors_count``, ``titles_count``, ``copies_count``, ``genres``, ``languages``, ``children_section``, ``stationery_section``, ``cafe``, ``reading_area``, ``events_space``, ``book_club``, ``author_events``, ``online_store``, ``home_delivery``, ``click_and_collect``, ``used_books``, ``rare_books``, ``gift_wrapping``, ``special_orders``, ``membership_program``, ``audiobooks``, ``ebooks``, ``staff_count``, ``staff_picks_count``, ``average_book_price``, ``hardcover_premium_percent``, ``membership_discount_percent``, ``currency``, ``events_per_month``, ``loyalty_points_enabled``, ``card_accepted``, ``wheelchair_accessible``, ``parking_spaces``, ``rating``, ``reviews_count``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bookstore |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.STORE_NAMES)} {city}"
        return {
            "store_id": f"bkst_{secrets.token_hex(4)}",
            "store_code": f"BS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"hello_{secrets.token_hex(3)}@bookstore.example.sa",
            "website": f"https://www.bookstore_{secrets.token_hex(2)}.example.sa",
            "opened_year": random.randint(2005, 2024),
            "floor_area_sqm": round(random.uniform(80, 1200), 1),
            "floors_count": random.randint(1, 3),
            "titles_count": random.randint(1000, 35000),
            "copies_count": random.randint(5000, 90000),
            "genres": random.sample(self.GENRES, k=random.randint(10, 18)),
            "languages": random.sample(["Arabic", "English", "French", "Children's Arabic", "Bilingual"], k=random.randint(2, 4)),
            "children_section": random.choice([True, True, False]),
            "stationery_section": random.choice([True, True, False]),
            "cafe": random.choice([True, True, False]),
            "reading_area": random.choice([True, True, False]),
            "events_space": random.choice([True, True, False]),
            "book_club": random.choice([True, True, False]),
            "author_events": random.choice([True, True, False]),
            "online_store": random.choice([True, True, False]),
            "home_delivery": random.choice([True, True, False]),
            "click_and_collect": random.choice([True, True, False]),
            "used_books": random.choice([False, False, True]),
            "rare_books": random.choice([False, False, True]),
            "gift_wrapping": random.choice([True, True, False]),
            "special_orders": random.choice([True, True, False]),
            "membership_program": random.choice([True, True, False]),
            "audiobooks": random.choice([True, False]),
            "ebooks": random.choice([True, False]),
            "staff_count": random.randint(3, 50),
            "staff_picks_count": random.randint(5, 60),
            "average_book_price": round(random.uniform(35, 110), 2),
            "hardcover_premium_percent": random.choice([20, 30, 40, 50]),
            "membership_discount_percent": random.choice([10, 15, 20]),
            "currency": "SAR",
            "events_per_month": random.randint(0, 8),
            "loyalty_points_enabled": random.choice([True, True, False]),
            "card_accepted": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([True, True, False]),
            "parking_spaces": random.randint(0, 150),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(10, 2500),
            "opening_hours": random.choice(["09:00-23:00", "10:00-22:00", "09:00-22:00", "10:00-00:00", "08:00-23:00"]),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Great children's section", "Frequent author events", "Cozy reading cafe", "Strong Arabic collection", "Special orders available", "Largest business section"]),
        }

    @keyword("Generate Bookstore Book")
    def generate_bookstore_book(self, store=None, genre=None, format=None, status=None):
        """Generates a bookstore book with ISBN, metadata, price, stock, rating and status.

        Arguments:
        - ``store`` (default ``None``): Optional store value; the default or a generated value is used when omitted.
        - ``genre`` (default ``None``): Optional movie genre override.
        - ``format`` (default ``None``): Optional screening format override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``book_id``, ``sku``, ``isbn``, ``title``, ``subtitle``, ``author``, ``translator``, ``genre``, ``subgenre``, ``format``, ``language``, ``age_group``, ``pages``, ``publication_year``, ``edition``, ``publisher``, ``dimensions_cm``, ``weight_grams``, ``cover_color``, ``cover_image_url``, ``description``, ``author_bio``, ``list_price``, ``member_price``, ``cost_price``, ``discount_percent``, ``currency``, ``stock_quantity``, ``reserved_quantity``, ``reorder_level``, ``shelf_location``, ``section``, ``signed_copies_available``, ``signed_by``, ``award_winner``, ``bestseller``, ``new_arrival``, ``staff_pick``, ``average_rating``, ``ratings_count``, ``reviews_count``, ``sales_count``, ``ebook_available``, ``audiobook_available``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bookstore Book |
        """
        store = store or self.generate_bookstore()
        genre = genre or random.choice(store.get("genres", self.GENRES))
        if genre not in self.GENRES:
            genre = "Fiction"
        format = format or random.choice(self.FORMATS)
        if format not in self.FORMATS:
            format = "Paperback"
        title = random.choice(self.BOOK_TITLES)
        author = random.choice(self.AUTHORS)
        pages = random.randint(24, 900)
        list_price = round(random.uniform(25, 160), 2)
        if format in ("Hardcover", "Collector's Edition"):
            list_price = round(list_price * 1.4, 2)
        elif format == "E-book":
            list_price = round(list_price * 0.7, 2)
        stock = random.randint(0, 80)
        return {
            "book_id": f"bkbk_{secrets.token_hex(4)}",
            "sku": f"BK-{random.randint(1000000, 9999999)}",
            "isbn": f"978{random.randint(1000000000, 9999999999)}",
            "title": title,
            "subtitle": random.choice(["", "", "A Novel", "A Guide to Modern Life", "Stories from the Gulf", "An Illustrated Journey"]),
            "author": author,
            "translator": self._person() if random.choice([False, False, True]) else None,
            "genre": genre,
            "subgenre": random.choice(["Classic", "Contemporary", "Literary", "Commercial", "Inspirational", "Practical Guide", "Anthology", "Graphic"]),
            "format": format,
            "language": random.choice(self.LANGUAGES),
            "age_group": random.choice(self.AGE_GROUPS),
            "pages": pages,
            "publication_year": random.randint(1995, 2026),
            "edition": f"{random.randint(1, 8)}th Edition" if random.choice([False, False, True]) else "First Edition",
            "publisher": random.choice(["Oasis Publishing", "Desert House", "Riyadh Books", "Gulf Press", "Penguin Random House", "HarperCollins", "Local Publisher"]),
            "dimensions_cm": f"{random.randint(12, 22)}x{random.randint(14, 28)}x{random.choice(['1.5', '2', '2.5', '3', '4'])}",
            "weight_grams": random.randint(120, 1400),
            "cover_color": random.choice(["Blue", "Red", "Green", "Cream", "Black", "White", "Yellow", "Navy", "Teal"]),
            "cover_image_url": f"https://cdn.bookstore.example.sa/covers/{secrets.token_hex(4)}.jpg",
            "description": f"{title} is a {genre.lower()} book by {author}.",
            "author_bio": f"{author} is an acclaimed writer.",
            "list_price": list_price,
            "member_price": round(list_price * (1 - float(store.get("membership_discount_percent", 15)) / 100.0), 2),
            "cost_price": round(list_price * random.uniform(0.45, 0.65), 2),
            "discount_percent": random.choice([0, 0, 0, 10, 15, 20]),
            "currency": "SAR",
            "stock_quantity": stock,
            "reserved_quantity": random.randint(0, stock),
            "reorder_level": random.randint(2, 12),
            "shelf_location": f"A-{random.randint(1, 30):02d}-{random.randint(1, 5)}",
            "section": random.choice(["New Arrivals", "Best Sellers", "Staff Picks", "Award Winners", "Sale", "General", "Children's Corner"]),
            "signed_copies_available": random.choice([False, False, True]),
            "signed_by": author if random.choice([False, False, True]) else None,
            "award_winner": random.choice([False, False, False, True]),
            "bestseller": random.choice([False, False, True]),
            "new_arrival": random.choice([False, False, True]),
            "staff_pick": random.choice([False, False, True]),
            "average_rating": round(random.uniform(3.2, 5.0), 1),
            "ratings_count": random.randint(0, 5000),
            "reviews_count": random.randint(0, 800),
            "sales_count": random.randint(0, 3000),
            "ebook_available": format == "E-book" or random.choice([False, True]),
            "audiobook_available": format == "Audiobook" or random.choice([False, False, True]),
            "status": status or random.choice(["in_stock", "in_stock", "in_stock", "in_stock", "low_stock", "out_of_stock", "special_order", "discontinued"]),
            "notes": random.choice(["", "Best seller", "Staff favorite", "Great gift", "Book club selection", "Signed copies available", "New arrival"]),
        }

    @keyword("Generate Bookstore Customer")
    def generate_bookstore_customer(self, name=None, city=None, status=None):
        """Generates a bookstore customer with reading preferences, history, membership, loyalty and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``phone``, ``email``, ``city``, ``district``, ``favorite_genres``, ``favorite_author``, ``favorite_format``, ``preferred_language``, ``reading_frequency``, ``books_per_month``, ``member``, ``membership_tier``, ``loyalty_points``, ``store_credit``, ``preferred_contact``, ``newsletter_subscribed``, ``event_invites``, ``special_order_customer``, ``gift_buyer``, ``child_reader``, ``book_club_member``, ``visits_count``, ``orders_count``, ``last_purchase_date``, ``total_spent``, ``average_order_value``, ``reviewer``, ``reviews_count``, ``referral_source``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Bookstore Customer |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        return {
            "customer_id": f"bkcus_{secrets.token_hex(4)}",
            "customer_number": f"BC-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female", "female"]),
            "age": random.randint(10, 75),
            "date_of_birth": (date.today() - timedelta(days=random.randint(10 * 365, 75 * 365))).isoformat(),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"customer_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "favorite_genres": random.sample(self.GENRES, k=random.randint(1, 4)),
            "favorite_author": random.choice(self.AUTHORS),
            "favorite_format": random.choice(self.FORMATS),
            "preferred_language": random.choice(["Arabic", "English", "Bilingual"]),
            "reading_frequency": random.choice(["Daily", "Weekly", "Monthly", "Occasionally"]),
            "books_per_month": random.randint(1, 10),
            "member": random.choice([True, True, False]),
            "membership_tier": random.choice(self.MEMBERSHIP_TIERS) if random.choice([False, True]) else None,
            "loyalty_points": random.randint(0, 6000),
            "store_credit": round(random.uniform(0, 300), 2),
            "preferred_contact": random.choice(["WhatsApp", "SMS", "Email", "Phone"]),
            "newsletter_subscribed": random.choice([True, True, False]),
            "event_invites": random.choice([True, True, False]),
            "special_order_customer": random.choice([False, False, True]),
            "gift_buyer": random.choice([False, False, True]),
            "child_reader": random.choice([False, False, True]),
            "book_club_member": random.choice([False, False, True]),
            "visits_count": random.randint(1, 120),
            "orders_count": random.randint(0, 80),
            "last_purchase_date": (date.today() - timedelta(days=random.randint(0, 180))).isoformat(),
            "total_spent": round(random.uniform(0, 18000), 2),
            "average_order_value": round(random.uniform(40, 350), 2),
            "reviewer": random.choice([False, False, True]),
            "reviews_count": random.randint(0, 30),
            "referral_source": random.choice(["Walk-in", "Friend", "Instagram", "Google", "Book fair", "School", "Author event"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "new", "vip", "inactive"]),
            "notes": random.choice(["", "Loves mystery novels", "Buys children's books", "Special orders rare books", "Book club member", "Regular weekend visitor", "Gift buyer"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 1000))),
        }

    @keyword("Generate Bookstore Order")
    def generate_bookstore_order(self, store=None, customer=None, books_count=None, days_from_now=None, status=None):
        """Generates a bookstore order with items, pricing, discount, VAT, fulfillment, payment and status.

        Arguments:
        - ``store`` (default ``None``): Optional store value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``books_count`` (default ``None``): Optional number of books items; randomized when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``store_id``, ``store_name``, ``city``, ``customer_id``, ``customer_name``, ``customer_phone``, ``customer_email``, ``order_date``, ``items``, ``items_count``, ``titles_count``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``currency``, ``fulfillment_method``, ``delivery_address``, ``delivery_city``, ``delivery_fee``, ``estimated_delivery_date``, ``gift_wrap``, ``gift_wrap_fee``, ``gift_message``, ``book_signing``, ``signed_by_author``, ``payment_method``, ``payment_status``, ``order_channel``, ``invoiced``, ``loyalty_points_earned``, ``loyalty_points_redeemed``, ``coupon_applied``, ``staff_name``, ``special_order``, ``special_order_eta_days``, ``returned``, ``return_reason``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Bookstore Order |
        """
        store = store or self.generate_bookstore()
        customer = customer or self.generate_bookstore_customer(city=store.get("city"))
        count = int(books_count) if books_count is not None else random.randint(1, 5)
        items = []
        for _ in range(count):
            book = self.generate_bookstore_book(store=store)
            qty = random.randint(1, 2)
            price = book["list_price"]
            if customer.get("member"):
                price = book["member_price"]
            items.append({"title": book["title"], "author": book["author"], "isbn": book["isbn"], "format": book["format"], "sku": book["sku"], "quantity": qty, "unit_price": price, "line_total": round(qty * price, 2)})
        subtotal = round(sum(i["line_total"] for i in items), 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-7, -2, 0, 0, 1, 2, 3, 5]))
        fulfillment = random.choice(["In-store pickup", "Home delivery", "Click & Collect", "Gift delivery", "Special order pickup"])
        return {
            "order_id": f"bkord_{secrets.token_hex(5)}",
            "order_number": f"BO-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "store_id": store.get("store_id"),
            "store_name": store.get("name"),
            "city": store.get("city"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "customer_email": customer.get("email"),
            "order_date": day.isoformat(),
            "items": items,
            "items_count": sum(i["quantity"] for i in items),
            "titles_count": len(items),
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "READ10", "MEMBER15", "BOOKFAIR20"]),
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "fulfillment_method": fulfillment,
            "delivery_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {store.get('city')}" if fulfillment in ("Home delivery", "Gift delivery") else None,
            "delivery_city": store.get("city") if fulfillment in ("Home delivery", "Gift delivery") else None,
            "delivery_fee": round(random.uniform(15, 35), 2) if fulfillment in ("Home delivery", "Gift delivery") else 0.0,
            "estimated_delivery_date": (day + timedelta(days=random.randint(1, 5))).isoformat() if fulfillment in ("Home delivery", "Gift delivery") else None,
            "gift_wrap": random.choice([False, False, True]),
            "gift_wrap_fee": round(random.uniform(5, 20), 2) if random.choice([False, True]) else 0.0,
            "gift_message": random.choice([None, None, "Happy birthday!", "Enjoy this book.", "Congratulations!", "With love"]) if random.choice([False, True]) else None,
            "book_signing": random.choice([False, False, True]),
            "signed_by_author": random.choice([None, None, random.choice(self.AUTHORS)]) if random.choice([False, True]) else None,
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Gift Card", "STC Pay", "Store Credit"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "refunded"]),
            "order_channel": random.choice(["Walk-in", "Website", "App", "Phone", "WhatsApp", "Instagram"]),
            "invoiced": random.choice([True, True, False]),
            "loyalty_points_earned": int(total),
            "loyalty_points_redeemed": random.choice([0, 0, 0, 100, 200]),
            "coupon_applied": bool(discount > 0),
            "staff_name": self._person(),
            "special_order": fulfillment == "Special order pickup",
            "special_order_eta_days": random.randint(3, 21) if random.choice([False, True]) else None,
            "returned": random.choice([False, False, False, True]),
            "return_reason": random.choice([None, None, None, "Duplicate copy", "Damaged cover", "Changed mind"]),
            "status": status or random.choice(self.ORDER_STATUSES),
            "notes": random.choice(["", "Gift order", "Customer requested signed copy", "Book club order", "School order", "Collect from branch", "Wrap separately"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Bookstore Membership")
    def generate_bookstore_membership(self, store=None, customer=None, tier=None, status=None):
        """Generates a bookstore membership with tier, price, benefits, usage, dates and status.

        Arguments:
        - ``store`` (default ``None``): Optional store value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``store_id``, ``store_name``, ``city``, ``customer_id``, ``customer_name``, ``customer_phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``discount_percent``, ``free_books_included``, ``free_books_claimed``, ``free_shipping``, ``priority_event_access``, ``free_gift_wrapping``, ``early_access_sales``, ``book_club_access``, ``birthday_book_gift``, ``birthday_month``, ``audio_ebook_discount_percent``, ``family_members_count``, ``guest_passes``, ``loyalty_points``, ``total_saved``, ``payment_method``, ``payment_status``, ``status``, ``notes``, ``created_at``, ``Reader``, ``Book Lover``, ``Gold Reader``, ``Family``, ``Student``, ``Teacher``, ``Collector``, ``VIP``.

        Example:
        | ${result}= | Generate Bookstore Membership |
        """
        store = store or self.generate_bookstore()
        customer = customer or self.generate_bookstore_customer(city=store.get("city"))
        tier = tier or random.choice(self.MEMBERSHIP_TIERS)
        if tier not in self.MEMBERSHIP_TIERS:
            tier = "Reader"
        price_map = {"Reader": 99, "Book Lover": 199, "Gold Reader": 399, "Family": 499, "Student": 79, "Teacher": 79, "Collector": 599, "VIP": 999}
        price = round(float(price_map.get(tier, 199)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([30, 90, 180, 365]))
        return {
            "membership_id": f"bkms_{secrets.token_hex(5)}",
            "membership_number": f"BKM-{random.randint(100000, 999999)}",
            "store_id": store.get("store_id"),
            "store_name": store.get("name"),
            "city": store.get("city"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Monthly", "Monthly", "Quarterly", "Annual"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "discount_percent": {"Reader": 5, "Book Lover": 10, "Gold Reader": 15, "Family": 15, "Student": 10, "Teacher": 10, "Collector": 20, "VIP": 25}.get(tier, 10),
            "free_books_included": {"Reader": 1, "Book Lover": 2, "Gold Reader": 4, "Family": 6, "Student": 2, "Teacher": 2, "Collector": 4, "VIP": 8}.get(tier, 2),
            "free_books_claimed": random.randint(0, 3),
            "free_shipping": tier in ("Gold Reader", "Family", "Collector", "VIP") or random.choice([False, True]),
            "priority_event_access": tier in ("Gold Reader", "Collector", "VIP"),
            "free_gift_wrapping": random.choice([True, True, False]),
            "early_access_sales": tier in ("Gold Reader", "Collector", "VIP") or random.choice([False, True]),
            "book_club_access": random.choice([True, True, False]),
            "birthday_book_gift": random.choice([True, True, False]),
            "birthday_month": random.choice(["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]),
            "audio_ebook_discount_percent": random.choice([0, 10, 20]),
            "family_members_count": random.randint(2, 5) if tier == "Family" else 1,
            "guest_passes": random.randint(0, 3),
            "loyalty_points": random.randint(0, 5000),
            "total_saved": round(random.uniform(0, 1200), 2),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "STC Pay"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Avid reader", "Book club member", "Loves signed editions", "Monthly book buyer", "Collector tier", "Family membership"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }

    @keyword("Generate Book Signing Event")
    def generate_book_signing_event(self, store=None, book=None, author=None, days_from_now=None, status=None):
        """Generates a book signing event with author, schedule, capacity, tickets, sales and status.

        Arguments:
        - ``store`` (default ``None``): Optional store value; the default or a generated value is used when omitted.
        - ``book`` (default ``None``): Optional book value; the default or a generated value is used when omitted.
        - ``author`` (default ``None``): Optional author value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``event_id``, ``event_code``, ``title``, ``store_id``, ``store_name``, ``city``, ``book_title``, ``book_isbn``, ``author_name``, ``author_bio``, ``event_type``, ``event_date``, ``start_time``, ``end_time``, ``start_at``, ``duration_minutes``, ``doors_open_time``, ``venue``, ``capacity``, ``registered_count``, ``attended_count``, ``waitlist_count``, ``ticket_required``, ``ticket_price``, ``currency``, ``ticket_includes_book``, ``books_available``, ``copy_limit_per_person``, ``personalization_allowed``, ``photo_allowed``, ``signing_language``, ``qna_session``, ``reading_session``, ``refreshments``, ``live_stream``, ``pre_order_available``, ``community_partner``, ``organizer_name``, ``organizer_phone``, ``tickets_sold``, ``revenue``, ``rating``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Book Signing Event |
        """
        store = store or self.generate_bookstore()
        book = book or self.generate_bookstore_book(store=store)
        author = author or book.get("author", random.choice(self.AUTHORS))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 1, 2, 5, 7, 14, 21]))
        hour = random.choice([16, 17, 18, 19, 20])
        capacity = random.randint(30, 250)
        registered = random.randint(10, capacity)
        fee = round(random.choice([0, 0, 0, 25, 50, 75]), 2)
        duration = random.choice([60, 90, 120, 150])
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "event_id": f"bkev_{secrets.token_hex(5)}",
            "event_code": f"BSE-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "title": f"Book Signing: {book.get('title')} with {author}",
            "store_id": store.get("store_id"),
            "store_name": store.get("name"),
            "city": store.get("city"),
            "book_title": book.get("title"),
            "book_isbn": book.get("isbn"),
            "author_name": author,
            "author_bio": f"{author} is the author of {book.get('title')}.",
            "event_type": random.choice(["Book Signing", "Author Talk", "Book Launch", "Reading & Signing", "Meet the Author", "Panel Discussion", "Book Club Q&A"]),
            "event_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "end_time": (start + timedelta(minutes=duration)).strftime("%H:%M"),
            "start_at": self._iso(start),
            "duration_minutes": duration,
            "doors_open_time": f"{hour - 1:02d}:00",
            "venue": random.choice(["Main Event Space", "Cafe Area", "Children's Section", "2nd Floor Hall", "Outdoor Courtyard"]),
            "capacity": capacity,
            "registered_count": registered,
            "attended_count": None if day >= date.today() else random.randint(0, registered),
            "waitlist_count": random.randint(0, 40),
            "ticket_required": fee > 0,
            "ticket_price": fee,
            "currency": "SAR",
            "ticket_includes_book": fee > 0 and random.choice([True, True, False]),
            "books_available": random.randint(0, 300),
            "copy_limit_per_person": random.choice([1, 1, 2, 3]),
            "personalization_allowed": random.choice([True, True, False]),
            "photo_allowed": random.choice([True, True, False]),
            "signing_language": random.choice(["Arabic", "English", "Bilingual"]),
            "qna_session": random.choice([True, True, False]),
            "reading_session": random.choice([True, False]),
            "refreshments": random.choice([True, False]),
            "live_stream": random.choice([False, False, True]),
            "pre_order_available": random.choice([True, True, False]),
            "community_partner": random.choice([None, None, "Riyadh Book Club", "Local School", "Literary Festival", "Publisher"]),
            "organizer_name": self._person(),
            "organizer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "tickets_sold": random.randint(0, capacity),
            "revenue": round(fee * random.randint(0, capacity), 2),
            "rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "status": status or ("completed" if day < date.today() else random.choice(["announced", "registration_open", "registration_open", "sold_out", "scheduled", "in_progress", "completed", "cancelled"])),
            "notes": random.choice(["", "Pre-orders available", "Signed copies left over", "Great Q&A", "Book club attending", "Author requested projector", "Live stream available"]),
        }

    @keyword("Generate Bookstore Review")
    def generate_bookstore_review(self, store=None, book=None, customer=None, rating=None):
        """Generates a bookstore book review with ratings, comment, recommendation, response and status.

        Arguments:
        - ``store`` (default ``None``): Optional store value; the default or a generated value is used when omitted.
        - ``book`` (default ``None``): Optional book value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``rating`` (default ``None``): Optional review/test rating override.

        Returns:
        Dictionary with keys: ``review_id``, ``store_id``, ``store_name``, ``city``, ``book_id``, ``book_title``, ``author_name``, ``customer_id``, ``reviewer_name``, ``rating``, ``writing_rating``, ``story_rating``, ``print_quality_rating``, ``store_service_rating``, ``value_rating``, ``comment``, ``format_purchased``, ``would_recommend``, ``would_read_again``, ``favorite_quote``, ``spoiler``, ``helpful_count``, ``verified_purchase``, ``store_response``, ``created_at``, ``status``.

        Example:
        | ${result}= | Generate Bookstore Review |
        """
        store = store or self.generate_bookstore()
        book = book or self.generate_bookstore_book(store=store)
        customer = customer or self.generate_bookstore_customer(name=self._person(), city=store.get("city"))
        rating = int(rating) if rating is not None else random.choice([2, 3, 3, 4, 4, 5, 5, 5])
        comments = {
            1: ["Book arrived damaged and print quality poor.", "Not what I expected, very disappointing."],
            2: ["Story was okay but slow in the middle.", "Print is small and pages are thin."],
            3: ["Interesting read but not my favorite.", "Good book, shipping took longer than expected."],
            4: ["Loved the characters and writing style!", "Great read, would recommend to friends.", "Nice edition and fast delivery."],
            5: ["Absolutely amazing book! Couldn't put it down.", "One of my favorite reads this year!", "Beautiful edition and excellent service."],
        }
        return {
            "review_id": f"bkr_{secrets.token_hex(4)}",
            "store_id": store.get("store_id"),
            "store_name": store.get("name"),
            "city": store.get("city"),
            "book_id": book.get("book_id"),
            "book_title": book.get("title"),
            "author_name": book.get("author"),
            "customer_id": customer.get("customer_id"),
            "reviewer_name": customer.get("name"),
            "rating": rating,
            "writing_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "story_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "print_quality_rating": min(5, max(1, rating + random.choice([-1, 0, 1]))),
            "store_service_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "value_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "comment": random.choice(comments.get(rating, comments[4])),
            "format_purchased": book.get("format"),
            "would_recommend": rating >= 4,
            "would_read_again": rating >= 3,
            "favorite_quote": random.choice([None, None, "The desert remembers every step.", "Stories are maps of the heart.", "A quiet mind sees clearly."]),
            "spoiler": random.choice([False, False, False, True]),
            "helpful_count": random.randint(0, 180),
            "verified_purchase": random.choice([True, True, False]),
            "store_response": random.choice([None, None, "Thank you for reading with us!", "We are glad you enjoyed the book!", "We are sorry to hear this - please contact us."]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 120))),
            "status": random.choice(["published", "published", "published", "pending_moderation", "hidden"]),
        }

    @keyword("Generate Bookstore Invoice")
    def generate_bookstore_invoice(self, store=None, order=None, customer=None, discount_percent=None, status=None):
        """Generates a bookstore invoice with book lines, shipping, gift wrap, discount, VAT, payment and status.

        Arguments:
        - ``store`` (default ``None``): Optional store value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``store_id``, ``store_name``, ``city``, ``order_id``, ``order_number``, ``customer_id``, ``customer_name``, ``customer_phone``, ``billing_email``, ``billing_address``, ``invoice_date``, ``due_date``, ``lines``, ``lines_count``, ``subtotal``, ``discount_percent``, ``discount``, ``promo_code``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``order_channel``, ``tax_invoice``, ``vat_number``, ``gift_receipt``, ``loyalty_points_earned``, ``loyalty_points_redeemed``, ``prepared_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bookstore Invoice |
        """
        store = store or self.generate_bookstore()
        order = order or self.generate_bookstore_order(store=store)
        customer = customer or {"customer_id": order.get("customer_id"), "name": order.get("customer_name"), "phone": order.get("customer_phone")}
        lines = []
        for item in order.get("items", []) or [{"title": "Book", "quantity": 1, "unit_price": 50.0}]:
            lines.append({"description": f"{item.get('title', 'Book')} ({item.get('format', 'Paperback')})", "quantity": int(item.get("quantity", 1)), "unit_price": float(item.get("unit_price", 0)), "line_total": float(item.get("line_total", 0))})
        delivery_fee = float(order.get("delivery_fee", 0) or 0)
        if delivery_fee > 0:
            lines.append({"description": "Delivery fee", "quantity": 1, "unit_price": delivery_fee, "line_total": delivery_fee})
        gift_fee = float(order.get("gift_wrap_fee", 0) or 0)
        if gift_fee > 0:
            lines.append({"description": "Gift wrapping", "quantity": 1, "unit_price": gift_fee, "line_total": gift_fee})
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0, 15.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = round(total if random.choice([True, True, False]) else 0.0, 2)
        today = date.today()
        return {
            "invoice_id": f"bkinv_{secrets.token_hex(5)}",
            "invoice_number": f"BKI-{today.year}-{random.randint(100000, 999999)}",
            "store_id": store.get("store_id"),
            "store_name": store.get("name"),
            "city": store.get("city"),
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "billing_email": f"billing_{secrets.token_hex(3)}@example.sa",
            "billing_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {store.get('city')}",
            "invoice_date": today.isoformat(),
            "due_date": today.isoformat(),
            "lines": lines,
            "lines_count": len(lines),
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "promo_code": order.get("promo_code"),
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(max(0.0, total - paid), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Gift Card", "STC Pay", "Store Credit"]),
            "payment_status": "paid" if paid >= total else random.choice(["unpaid", "pending", "partial", "refunded"]),
            "order_channel": order.get("order_channel"),
            "tax_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "gift_receipt": bool(order.get("gift_wrap", False)),
            "loyalty_points_earned": order.get("loyalty_points_earned", 0),
            "loyalty_points_redeemed": order.get("loyalty_points_redeemed", 0),
            "prepared_by": self._person(),
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "paid", "overdue", "refunded", "void"]),
            "notes": random.choice(["", "Thank you for shopping with us", "Gift receipt included", "Book club discount applied", "Member pricing applied", "Special order deposit received"]),
        }
