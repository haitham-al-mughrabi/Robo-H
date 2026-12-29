import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class LibraryDataGenerator:
    """
    Robot Framework library for library-management test data: books, patrons,
    loans, reservations, returns and fines.

    Examples:
    | ${book}= | Generate Book |
    | ${loan}= | Generate Library Loan | book=${book} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CATEGORIES = ["Fiction", "Non-Fiction", "Science", "History", "Children", "Business", "Technology", "Reference", "Arabic Literature"]
    AUTHORS = ["Naguib Mahfouz", "Ghazi Al-Gosaibi", "Abdulrahman Munif", "Jane Austen", "Yuval Noah Harari", "Malcolm Gladwell", "Ahmed Khaled Towfik"]
    PATRON_TYPES = ["Student", "Faculty", "Public", "Child", "Senior", "Researcher"]
    PATRON_STATUSES = ["active", "active", "active", "suspended", "expired"]
    COPY_CONDITIONS = ["new", "good", "good", "fair", "damaged", "lost"]
    LOAN_STATUSES = ["active", "active", "returned", "returned", "overdue", "lost"]
    RESERVATION_STATUSES = ["pending", "ready", "fulfilled", "cancelled", "expired"]
    BRANCHES = ["Main Library", "North Branch", "University Library", "Children's Library", "Digital Library"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Book Categories")
    def get_book_categories(self):
        """Returns supported book categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Book Categories |
        """
        return list(self.CATEGORIES)

    @keyword("Get Patron Types")
    def get_patron_types(self):
        """Returns supported patron types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Patron Types |
        """
        return list(self.PATRON_TYPES)

    @keyword("Generate Book")
    def generate_book(self, title=None, category=None, isbn=None):
        """Generates a book/catalog record.

        Arguments:
        - ``title`` (default ``None``): Optional title override.
        - ``category`` (default ``None``): Category value override.
        - ``isbn`` (default ``None``): Optional isbn value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``book_id``, ``isbn``, ``title``, ``author``, ``category``, ``publisher``, ``publication_year``, ``language``, ``pages``, ``edition``, ``total_copies``, ``available_copies``, ``shelf_location``, ``tags``.

        Example:
        | ${result}= | Generate Book |
        """
        category = category or random.choice(self.CATEGORIES)
        return {
            "book_id": f"bk_{secrets.token_hex(5)}",
            "isbn": isbn or f"978-{random.randint(1000000000, 9999999999)}",
            "title": title or f"{random.choice(['The', 'A', 'Beyond', 'Inside', 'Echoes of', 'Road to'])} {random.choice(['Desert', 'Future', 'Silence', 'Knowledge', 'Riyadh', 'Code', 'Garden'])}",
            "author": random.choice(self.AUTHORS),
            "category": category,
            "publisher": random.choice(["Dar Al-Shorouk", "Penguin Random House", "Obeikan", "King Fahd Library", "HarperCollins"]),
            "publication_year": random.randint(1985, 2026),
            "language": random.choice(["Arabic", "English", "French"]),
            "pages": random.randint(80, 900),
            "edition": random.choice(["1st", "2nd", "3rd", "Revised"]),
            "total_copies": random.randint(1, 20),
            "available_copies": random.randint(0, 15),
            "shelf_location": f"{random.choice(['A', 'B', 'C', 'D'])}-{random.randint(1, 99):02d}",
            "tags": random.sample(["bestseller", "new", "classic", "reference", "award-winning"], k=random.randint(0, 2)),
        }

    @keyword("Generate Book Copy")
    def generate_book_copy(self, book=None, branch=None):
        """Generates a physical copy/barcode record for a book.

        Arguments:
        - ``book`` (default ``None``): Optional book value; the default or a generated value is used when omitted.
        - ``branch`` (default ``None``): Optional branch value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``copy_id``, ``book_id``, ``barcode``, ``branch``, ``condition``, ``status``, ``acquired_date``, ``price``, ``currency``.

        Example:
        | ${result}= | Generate Book Copy |
        """
        book = book or self.generate_book()
        return {
            "copy_id": f"cpy_{secrets.token_hex(5)}",
            "book_id": book.get("book_id"),
            "barcode": f"LIB-{random.randint(10000000, 99999999)}",
            "branch": branch or random.choice(self.BRANCHES),
            "condition": random.choice(self.COPY_CONDITIONS),
            "status": random.choice(["available", "available", "on_loan", "reserved", "repair", "withdrawn"]),
            "acquired_date": (date.today() - timedelta(days=random.randint(30, 3000))).isoformat(),
            "price": round(random.uniform(15, 350), 2),
            "currency": "SAR",
        }

    @keyword("Generate Library Patron")
    def generate_library_patron(self, name=None, patron_type=None, status=None):
        """Generates a library patron/member profile.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``patron_type`` (default ``None``): Optional patron type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``patron_id``, ``card_number``, ``name``, ``patron_type``, ``email``, ``phone``, ``status``, ``branch``, ``joined_at``, ``unpaid_fines``, ``currency``.

        Example:
        | ${result}= | Generate Library Patron |
        """
        return {
            "patron_id": f"pt_{secrets.token_hex(5)}",
            "card_number": f"LIB-{random.randint(100000000, 999999999)}",
            "name": name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi', 'Al-Dosari'])}",
            "patron_type": patron_type or random.choice(self.PATRON_TYPES),
            "email": f"patron_{secrets.token_hex(3)}@example.com",
            "phone": f"+9665{''.join(random.choices('0123456789', k=8))}",
            "status": status or random.choice(self.PATRON_STATUSES),
            "branch": random.choice(self.BRANCHES),
            "joined_at": (date.today() - timedelta(days=random.randint(1, 1500))).isoformat(),
            "unpaid_fines": round(random.choice([0, 0, 0, 10, 25, 50, 120]), 2),
            "currency": "SAR",
        }

    @keyword("Generate Library Loan")
    def generate_library_loan(self, book=None, copy=None, patron=None, status=None):
        """Generates a book loan with due dates and overdue calculation.

        Arguments:
        - ``book`` (default ``None``): Optional book value; the default or a generated value is used when omitted.
        - ``copy`` (default ``None``): Optional copy value; the default or a generated value is used when omitted.
        - ``patron`` (default ``None``): Optional patron value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``loan_id``, ``book_id``, ``copy_id``, ``patron_id``, ``branch``, ``loan_date``, ``due_date``, ``return_date``, ``status``, ``renewals``, ``overdue_days``, ``fine_amount``, ``currency``.

        Example:
        | ${result}= | Generate Library Loan |
        """
        book = book or self.generate_book()
        copy = copy or self.generate_book_copy(book)
        patron = patron or self.generate_library_patron()
        loan_date = date.today() - timedelta(days=random.randint(0, 35))
        loan_days = random.choice([7, 14, 21, 30])
        due_date = loan_date + timedelta(days=loan_days)
        status = status or random.choice(self.LOAN_STATUSES)
        returned = loan_date + timedelta(days=random.randint(1, loan_days + 10))
        overdue_days = max(0, (date.today() - due_date).days) if status in ("overdue",) else 0
        fine = round(overdue_days * 1.0, 2)
        return {
            "loan_id": f"lon_{secrets.token_hex(5)}",
            "book_id": book.get("book_id"),
            "copy_id": copy.get("copy_id"),
            "patron_id": patron.get("patron_id"),
            "branch": copy.get("branch"),
            "loan_date": loan_date.isoformat(),
            "due_date": due_date.isoformat(),
            "return_date": returned.isoformat() if status == "returned" else None,
            "status": status,
            "renewals": random.randint(0, 2),
            "overdue_days": overdue_days,
            "fine_amount": fine,
            "currency": "SAR",
        }

    @keyword("Generate Reservation")
    def generate_reservation(self, book=None, patron=None, status=None):
        """Generates a book reservation/hold record.

        Arguments:
        - ``book`` (default ``None``): Optional book value; the default or a generated value is used when omitted.
        - ``patron`` (default ``None``): Optional patron value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``reservation_id``, ``book_id``, ``patron_id``, ``branch``, ``status``, ``created_at``, ``expires_at``, ``queue_position``, ``notification_channel``.

        Example:
        | ${result}= | Generate Reservation |
        """
        book = book or self.generate_book()
        patron = patron or self.generate_library_patron()
        created = self._now() - timedelta(days=random.randint(0, 10))
        return {
            "reservation_id": f"rsv_{secrets.token_hex(5)}",
            "book_id": book.get("book_id"),
            "patron_id": patron.get("patron_id"),
            "branch": random.choice(self.BRANCHES),
            "status": status or random.choice(self.RESERVATION_STATUSES),
            "created_at": self._iso(created),
            "expires_at": self._iso(created + timedelta(days=3)),
            "queue_position": random.randint(1, 15),
            "notification_channel": random.choice(["email", "sms", "app"]),
        }

    @keyword("Generate Library Fine")
    def generate_library_fine(self, loan=None, reason=None):
        """Generates a library fine/payment record.

        Arguments:
        - ``loan`` (default ``None``): Optional loan value; the default or a generated value is used when omitted.
        - ``reason`` (default ``None``): Optional reason value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``fine_id``, ``loan_id``, ``patron_id``, ``reason``, ``amount``, ``currency``, ``status``, ``issued_at``, ``paid_at``.

        Example:
        | ${result}= | Generate Library Fine |
        """
        loan = loan or self.generate_library_loan(status="overdue")
        return {
            "fine_id": f"fin_{secrets.token_hex(4)}",
            "loan_id": loan.get("loan_id"),
            "patron_id": loan.get("patron_id"),
            "reason": reason or random.choice(["Overdue", "Lost Book", "Damaged Book", "Replacement Card"]),
            "amount": round(float(loan.get("fine_amount", 0)) or random.choice([10, 25, 50, 100]), 2),
            "currency": loan.get("currency", "SAR"),
            "status": random.choice(["unpaid", "unpaid", "paid", "waived"]),
            "issued_at": (date.today() - timedelta(days=random.randint(0, 20))).isoformat(),
            "paid_at": (date.today() - timedelta(days=random.randint(0, 5))).isoformat() if random.random() < 0.4 else None,
        }
