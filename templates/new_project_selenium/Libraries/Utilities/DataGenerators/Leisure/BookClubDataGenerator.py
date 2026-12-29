import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class BookClubDataGenerator:
    """
    Robot Framework library for book-club test data: clubs, members, books,
    reading plans, meetings, discussions, book loans, author events,
    memberships and invoices.

    Generators are dynamic, derive reading schedules, participation and totals
    from club and book records and accept optional explicit arguments plus an
    ``overrides`` dictionary.

    Examples:
    | ${club}= | Generate Book Club | city=Riyadh |
    | ${book}= | Generate Book Club Book | genre=Mystery |
    | ${meeting}= | Generate Book Club Meeting | book=${book} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    GENRES = ["Fiction", "Non-Fiction", "Mystery", "Science Fiction", "Fantasy", "Biography", "History", "Self-Help", "Poetry", "Business", "Philosophy", "Romance", "Thriller", "Classic"]
    MEETING_MODES = ["In Person", "Online", "Hybrid", "Outdoor", "Library", "Cafe"]
    MEMBERSHIP_TIERS = {"Free": 0.0, "Reader": 240.0, "Bookworm": 480.0, "Patron": 900.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "University District"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLUB_NAMES = ["Riyadh Readers", "Book Nook Club", "Page Turners", "Desert Chapters", "Night Readers", "Novel Society", "Words & Coffee", "Story Circle"]
    BOOK_TITLES = ["The Desert Wind", "Silent Harbor", "Beyond the Dunes", "The Last Chapter", "Midnight Library", "City of Glass", "The Hidden Garden", "River of Stories", "Echoes of Time", "The Golden Road"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(BookClubDataGenerator.FIRST_NAMES)} {random.choice(BookClubDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict):
                raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record

    def _date_from_days(self, days_from_now):
        base = self._now().date()
        return base + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 21)))

    @keyword("Get Book Club Genres")
    def get_book_club_genres(self):
        """Returns supported book club genres.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Book Club Genres |
        """
        return list(self.GENRES)

    @keyword("Get Book Club Meeting Modes")
    def get_book_club_meeting_modes(self):
        """Returns supported book club meeting modes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Book Club Meeting Modes |
        """
        return list(self.MEETING_MODES)

    @keyword("Generate Book Club")
    def generate_book_club(self, name=None, city=None, genre=None, status=None, overrides=None):
        """Generates a book club with genre focus, members, meeting schedule, venue and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``genre`` (default ``None``): Optional movie genre override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``founder_name``, ``moderator_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``primary_genre``, ``genres``, ``members_count``, ``active_members``, ``meeting_mode``, ``meetings_per_month``, ``meeting_day``, ``meeting_time``, ``meeting_duration_minutes``, ``venue``, ``book_swap``, ``library_partnership``, ``author_visits``, ``language``, ``membership_tiers``, ``membership_fee_annual``, ``snacks_included``, ``book_discount_percent``, ``max_members``, ``online_group``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Book Club |
        """
        city = city or random.choice(self.CITIES)
        genre = genre or random.choice(self.GENRES)
        name = name or f"{random.choice(self.CLUB_NAMES)} {city}"
        record = {
            "club_id": f"bkc_{secrets.token_hex(4)}",
            "club_code": f"BKC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "founder_name": self._person(),
            "moderator_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Library Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"club_{secrets.token_hex(3)}@bookclub.example.sa",
            "website": f"https://www.bookclub_{secrets.token_hex(2)}.example.sa",
            "primary_genre": genre,
            "genres": random.sample(self.GENRES, k=random.randint(3, 8)),
            "members_count": random.randint(8, 180),
            "active_members": random.randint(5, 130),
            "meeting_mode": random.choice(self.MEETING_MODES),
            "meetings_per_month": random.randint(1, 4),
            "meeting_day": random.choice(["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]),
            "meeting_time": random.choice(["17:00", "18:00", "19:00", "20:00", "21:00"]),
            "meeting_duration_minutes": random.choice([60, 75, 90, 120]),
            "venue": random.choice(["Public Library", "Cafe", "Community Center", "Online", "Members' Homes", "Cultural Center"]),
            "book_swap": random.choice([True, True, False]),
            "library_partnership": random.choice([True, False]),
            "author_visits": random.choice([True, True, False]),
            "language": random.choice(["Arabic", "English", "Bilingual"]),
            "membership_tiers": list(self.MEMBERSHIP_TIERS.keys()),
            "membership_fee_annual": self.MEMBERSHIP_TIERS["Reader"],
            "snacks_included": random.choice([True, False]),
            "book_discount_percent": random.choice([0, 10, 15, 20]),
            "max_members": random.randint(30, 300),
            "online_group": random.choice([True, False]),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "reviews_count": random.randint(10, 800),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "meeting_today", "recruiting", "paused", "closed"]),
            "notes": random.choice(["", "Arabic and English books", "Monthly author visit", "Snacks provided", "Book swap corner"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Book Club Member")
    def generate_book_club_member(self, club=None, name=None, status=None, overrides=None):
        """Generates a book club member with favorite genres, reading pace, membership and contact details.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``member_id``, ``member_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``favorite_genres``, ``reading_pace_pages_per_week``, ``favorite_format``, ``books_read_this_year``, ``meetings_attended``, ``membership_tier``, ``joined_date``, ``profession``, ``languages``, ``suggested_books_count``, ``loyalty_points``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Book Club Member |
        """
        club = club or self.generate_book_club()
        name = name or self._person()
        record = {
            "member_id": f"bkm_{secrets.token_hex(4)}",
            "member_code": f"MEM-{random.randint(10000, 99999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@member.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "favorite_genres": random.sample(self.GENRES, k=random.randint(1, 4)),
            "reading_pace_pages_per_week": random.randint(50, 500),
            "favorite_format": random.choice(["Paper", "E-book", "Audiobook", "Mixed"]),
            "books_read_this_year": random.randint(0, 60),
            "meetings_attended": random.randint(0, 120),
            "membership_tier": random.choice(list(self.MEMBERSHIP_TIERS.keys())),
            "joined_date": (self._now().date() - timedelta(days=random.randint(10, 1500))).isoformat(),
            "profession": random.choice(["Teacher", "Engineer", "Doctor", "Student", "Writer", "Designer", "Accountant", "Retired", "Marketing"]),
            "languages": random.sample(["Arabic", "English", "French", "German"], k=random.randint(1, 3)),
            "suggested_books_count": random.randint(0, 20),
            "loyalty_points": random.randint(0, 600),
            "club": club,
            "status": status or random.choice(["active", "active", "active", "new", "inactive", "paused"]),
            "notes": random.choice(["", "Loves classics", "Sci-fi fan", "Volunteers to moderate", "Brings snacks"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Book Club Book")
    def generate_book(self, title=None, author=None, genre=None, pages=None, status=None, overrides=None):
        """Generates a book record with author, genre, pages, ISBN, publisher and rating.

        Arguments:
        - ``title`` (default ``None``): Optional title override.
        - ``author`` (default ``None``): Optional author value; the default or a generated value is used when omitted.
        - ``genre`` (default ``None``): Optional movie genre override.
        - ``pages`` (default ``None``): Optional pages value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``book_id``, ``isbn``, ``title``, ``subtitle``, ``author``, ``genre``, ``subgenres``, ``pages``, ``published_year``, ``publisher``, ``language``, ``format``, ``isbn_verified``, ``average_rating``, ``reviews_count``, ``cover_color``, ``copies_in_club``, ``price``, ``award_winner``, ``available``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Book Club Book |
        """
        title = title or random.choice(self.BOOK_TITLES)
        author = author or self._person()
        genre = genre or random.choice(self.GENRES)
        page_count = int(pages) if pages is not None else random.randint(120, 780)
        record = {
            "book_id": f"bkb_{secrets.token_hex(4)}",
            "isbn": f"978-{random.randint(1000000000, 9999999999)}",
            "title": title,
            "subtitle": random.choice(["", "A Novel", "Stories", "A Journey", "The Complete Edition", "Book One"]),
            "author": author,
            "genre": genre,
            "subgenres": random.sample(self.GENRES, k=random.randint(0, 2)),
            "pages": page_count,
            "published_year": random.randint(1950, 2026),
            "publisher": random.choice(["Al Noor Press", "Gulf Books", "Desert House", "North Star Publishing", "Reader's Press", "Independent"]),
            "language": random.choice(["Arabic", "English", "French", "Translated to Arabic"]),
            "format": random.choice(["Paperback", "Hardcover", "E-book", "Audiobook"]),
            "isbn_verified": random.choice([True, True, False]),
            "average_rating": round(random.uniform(3.2, 4.9), 1),
            "reviews_count": random.randint(10, 50000),
            "cover_color": random.choice(["Blue", "Red", "Green", "Black", "White", "Yellow", "Orange", "Purple"]),
            "copies_in_club": random.randint(0, 30),
            "price": round(random.uniform(25, 150), 2),
            "award_winner": random.choice([False, False, False, True]),
            "available": random.choice([True, True, False]),
            "status": status or random.choice(["available", "available", "reading", "borrowed", "discussed", "archived"]),
            "notes": random.choice(["", "Club pick", "Author visit candidate", "Popular with members", "Award winner"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Reading Plan")
    def generate_reading_plan(self, club=None, book=None, start_date=None, weeks=None, status=None, overrides=None):
        """Generates a reading plan with duration, weekly page targets, milestones and status.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``book`` (default ``None``): Optional existing book record to link or reuse.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``club_id``, ``club_name``, ``book_id``, ``book_title``, ``author``, ``start_date``, ``end_date``, ``weeks``, ``total_pages``, ``pages_per_week``, ``pages_per_day``, ``final_discussion_date``, ``milestones``, ``format``, ``moderator_notes``, ``club``, ``book``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Reading Plan |
        """
        club = club or self.generate_book_club()
        book = book or self.generate_book(genre=club.get("primary_genre"))
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(random.randint(1, 20))
        duration = int(weeks) if weeks is not None else random.choice([2, 3, 4, 5, 6, 8])
        pages = int(book.get("pages", 300) or 300)
        pages_per_week = round(pages / max(1, duration), 1)
        milestones = []
        for week in range(1, duration + 1):
            milestones.append({"week": week, "date": (day + timedelta(weeks=week - 1)).isoformat(), "pages_target": int(round(pages_per_week * week))})
        record = {
            "plan_id": f"bkrp_{secrets.token_hex(4)}",
            "plan_code": f"PLAN-{random.randint(1000, 9999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "book_id": book.get("book_id"),
            "book_title": book.get("title"),
            "author": book.get("author"),
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(weeks=duration - 1)).isoformat(),
            "weeks": duration,
            "total_pages": pages,
            "pages_per_week": pages_per_week,
            "pages_per_day": round(pages / max(1, duration * 7), 1),
            "final_discussion_date": (day + timedelta(weeks=duration - 1)).isoformat(),
            "milestones": milestones,
            "format": random.choice(["Paper", "E-book", "Audiobook", "Mixed"]),
            "moderator_notes": random.choice(["Focus on character development", "Weekly check-in", "Prepare discussion questions", "Encourage annotation"]),
            "club": club,
            "book": book,
            "status": status or random.choice(["planned", "active", "active", "completed", "completed", "abandoned"]),
            "notes": random.choice(["", "Short chapters", "Great for discussion", "Members voted for this book"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Book Club Meeting")
    def generate_book_club_meeting(self, club=None, book=None, meeting_date=None, start_time=None, mode=None, status=None, overrides=None):
        """Generates a book club meeting with schedule, venue, mode, attendance, topics and costs.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``book`` (default ``None``): Optional existing book record to link or reuse.
        - ``meeting_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``mode`` (default ``None``): Optional mode value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``meeting_id``, ``meeting_code``, ``club_id``, ``club_name``, ``book_id``, ``book_title``, ``author``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``mode``, ``venue``, ``meeting_room``, ``registered``, ``attended``, ``attendance_percent``, ``discussion_topics``, ``discussion_questions``, ``moderator_name``, ``snacks_provided``, ``books_swapped``, ``venue_cost``, ``recording_available``, ``next_book_selected``, ``club``, ``book``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Book Club Meeting |
        """
        club = club or self.generate_book_club()
        book = book or self.generate_book(genre=club.get("primary_genre"))
        day = date.fromisoformat(str(meeting_date)) if meeting_date else self._date_from_days(None)
        start_time = start_time or club.get("meeting_time", random.choice(["17:00", "18:00", "19:00", "20:00"]))
        hour, minute = (int(x) for x in str(start_time).split(":")[:2])
        starts = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        duration = int(club.get("meeting_duration_minutes", 90) or 90)
        registered = random.randint(5, max(6, int(club.get("members_count", 30) or 30)))
        attended = random.randint(max(1, registered // 2), registered)
        mode = mode or club.get("meeting_mode", random.choice(self.MEETING_MODES))
        venue = club.get("venue") if mode in ("In Person", "Hybrid", "Library", "Cafe") else "Online"
        venue_cost = round(random.uniform(0, 500), 2) if mode != "Online" else 0.0
        record = {
            "meeting_id": f"bkmt_{secrets.token_hex(4)}",
            "meeting_code": f"MEET-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "book_id": book.get("book_id"),
            "book_title": book.get("title"),
            "author": book.get("author"),
            "date": day.isoformat(),
            "start_time": start_time,
            "start_at": self._iso(starts),
            "end_at": self._iso(starts + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "mode": mode,
            "venue": venue,
            "meeting_room": random.choice(["Main Hall", "Meeting Room A", "Cafe Terrace", "Online Room", "Outdoor Patio"]),
            "registered": registered,
            "attended": attended,
            "attendance_percent": round(attended / max(1, registered) * 100.0, 1),
            "discussion_topics": random.sample(["Character arcs", "The ending", "Writing style", "Themes", "Author background", "Favorite quotes", "Plot twists", "Cultural context"], k=random.randint(3, 6)),
            "discussion_questions": random.randint(4, 12),
            "moderator_name": club.get("moderator_name", self._person()),
            "snacks_provided": bool(club.get("snacks_included")),
            "books_swapped": random.randint(0, 25),
            "venue_cost": venue_cost,
            "recording_available": mode in ("Online", "Hybrid") and random.choice([True, False]),
            "next_book_selected": random.choice([True, True, False]),
            "club": club,
            "book": book,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "in_progress", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Great discussion", "Pizza provided", "Author joined briefly", "Next book announced"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Book Discussion")
    def generate_book_discussion(self, club=None, meeting=None, member=None, rating=None, discussion_date=None, status=None, overrides=None):
        """Generates a member's book discussion/feedback with rating, favorite quote, comments and status.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``meeting`` (default ``None``): Optional existing meeting record to link or reuse.
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``rating`` (default ``None``): Optional review/test rating override.
        - ``discussion_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``discussion_id``, ``meeting_id``, ``meeting_code``, ``club_id``, ``book_title``, ``member_id``, ``member_name``, ``date``, ``rating``, ``would_recommend``, ``favorite_quote``, ``favorite_character``, ``themes_discussed``, ``written_review``, ``review_text``, ``pages_read_percent``, ``spoiler_alert``, ``club``, ``meeting``, ``member``, ``status``.

        Example:
        | ${result}= | Generate Book Discussion |
        """
        club = club or self.generate_book_club()
        meeting = meeting or self.generate_book_club_meeting(club=club)
        member = member or self.generate_book_club_member(club=club)
        day = date.fromisoformat(str(discussion_date)) if discussion_date else self._date_from_days(0)
        score = int(rating) if rating is not None else random.randint(1, 5)
        record = {
            "discussion_id": f"bkd_{secrets.token_hex(4)}",
            "meeting_id": meeting.get("meeting_id"),
            "meeting_code": meeting.get("meeting_code"),
            "club_id": club.get("club_id"),
            "book_title": meeting.get("book_title"),
            "member_id": member.get("member_id"),
            "member_name": member.get("name"),
            "date": day.isoformat(),
            "rating": score,
            "would_recommend": score >= 4 or (score == 3 and random.choice([True, False])),
            "favorite_quote": random.choice(["The desert remembers every traveler.", "Stories are maps of the heart.", "We are all unfinished chapters.", "Silence can be a kind of answer.", "Home is wherever the next page begins."]),
            "favorite_character": random.choice(["The narrator", "The traveler", "Mariam", "The old librarian", "Youssef", "The stranger"]),
            "themes_discussed": random.sample(["Identity", "Memory", "Love", "Loss", "Friendship", "Justice", "Family", "Freedom"], k=random.randint(1, 4)),
            "written_review": random.choice([True, True, False]),
            "review_text": random.choice(["Beautifully written and moving.", "A bit slow in the middle but rewarding.", "Loved the characters.", "Great discussion book.", "Not my usual genre but enjoyed it."]),
            "pages_read_percent": random.randint(40, 100),
            "spoiler_alert": random.choice([True, False]),
            "club": club,
            "meeting": meeting,
            "member": member,
            "status": status or random.choice(["submitted", "submitted", "published", "published", "flagged", "hidden"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Book Loan")
    def generate_book_loan(self, club=None, book=None, member=None, loan_date=None, status=None, overrides=None):
        """Generates a book loan with loan/due dates, condition, renewal and return status.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``book`` (default ``None``): Optional existing book record to link or reuse.
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``loan_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``loan_id``, ``loan_code``, ``club_id``, ``book_id``, ``book_title``, ``isbn``, ``member_id``, ``member_name``, ``loan_date``, ``due_date``, ``loan_days``, ``renewed``, ``renewal_count``, ``returned``, ``return_date``, ``condition_out``, ``condition_in``, ``deposit``, ``late_fee_per_day``, ``club``, ``book``, ``member``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Book Loan |
        """
        club = club or self.generate_book_club()
        book = book or self.generate_book()
        member = member or self.generate_book_club_member(club=club)
        day = date.fromisoformat(str(loan_date)) if loan_date else self._date_from_days(0)
        loan_days = random.choice([14, 21, 30, 45])
        renewed = random.choice([False, False, True])
        returned = random.choice([False, False, True])
        record = {
            "loan_id": f"bkl_{secrets.token_hex(4)}",
            "loan_code": f"LOAN-{random.randint(10000, 99999)}",
            "club_id": club.get("club_id"),
            "book_id": book.get("book_id"),
            "book_title": book.get("title"),
            "isbn": book.get("isbn"),
            "member_id": member.get("member_id"),
            "member_name": member.get("name"),
            "loan_date": day.isoformat(),
            "due_date": (day + timedelta(days=loan_days)).isoformat(),
            "loan_days": loan_days,
            "renewed": renewed,
            "renewal_count": 1 if renewed else 0,
            "returned": returned,
            "return_date": (day + timedelta(days=random.randint(2, loan_days + 5))).isoformat() if returned else None,
            "condition_out": random.choice(["New", "Excellent", "Good", "Good", "Fair"]),
            "condition_in": random.choice(["New", "Excellent", "Good", "Good", "Fair", "Damaged"]) if returned else None,
            "deposit": round(float(book.get("price", 80.0)), 2),
            "late_fee_per_day": 2.0,
            "club": club,
            "book": book,
            "member": member,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "renewed", "overdue", "returned", "returned", "lost"]),
            "notes": random.choice(["", "Member requested renewal", "Returned on time", "Slight cover wear", "Reminder sent"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Author Event")
    def generate_author_event(self, club=None, book=None, author=None, event_date=None, capacity=None, status=None, overrides=None):
        """Generates an author event with author, book, schedule, capacity, ticket price, registration and status.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``book`` (default ``None``): Optional existing book record to link or reuse.
        - ``author`` (default ``None``): Optional author value; the default or a generated value is used when omitted.
        - ``event_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``event_id``, ``event_code``, ``club_id``, ``club_name``, ``author``, ``book_id``, ``book_title``, ``title``, ``date``, ``start_time``, ``duration_minutes``, ``venue``, ``capacity``, ``registered``, ``seats_available``, ``ticket_price``, ``gross_revenue``, ``includes_book_copy``, ``includes_signing``, ``includes_refreshments``, ``moderator_name``, ``livestream``, ``press_coverage``, ``club``, ``book``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Author Event |
        """
        club = club or self.generate_book_club()
        book = book or self.generate_book(genre=club.get("primary_genre"))
        author = author or book.get("author", self._person())
        day = date.fromisoformat(str(event_date)) if event_date else self._date_from_days(None)
        cap = int(capacity) if capacity is not None else random.choice([30, 50, 80, 120, 200])
        ticket = round(random.uniform(0, 180), 2)
        registered = random.randint(min(5, cap), cap)
        record = {
            "event_id": f"bkae_{secrets.token_hex(4)}",
            "event_code": f"AUTH-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "author": author,
            "book_id": book.get("book_id"),
            "book_title": book.get("title"),
            "title": f"An Evening with {author}",
            "date": day.isoformat(),
            "start_time": random.choice(["17:00", "18:00", "19:00", "20:00"]),
            "duration_minutes": random.choice([60, 75, 90, 120]),
            "venue": random.choice(["Public Library", "Cultural Center", "Bookstore", "Hotel Ballroom", "Online"]),
            "capacity": cap,
            "registered": registered,
            "seats_available": cap - registered,
            "ticket_price": ticket,
            "gross_revenue": round(registered * ticket, 2),
            "includes_book_copy": random.choice([True, False]),
            "includes_signing": random.choice([True, True, False]),
            "includes_refreshments": random.choice([True, False]),
            "moderator_name": self._person(),
            "livestream": random.choice([True, False]),
            "press_coverage": random.choice([True, False]),
            "club": club,
            "book": book,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["planned", "announced", "registration_open", "registration_open", "sold_out", "completed", "cancelled"]),
            "notes": random.choice(["", "Book signing after talk", "Q&A session", "Media invited", "Limited seats"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Book Club Membership")
    def generate_book_club_membership(self, club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a book club membership with tier, fee, benefits, validity and status.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``subtotal``, ``vat_amount``, ``total``, ``free_books_monthly``, ``event_discount_percent``, ``author_event_priority``, ``book_loan_days``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Book Club Membership |
        """
        club = club or self.generate_book_club()
        member_name = member_name or self._person()
        tier = tier if tier in self.MEMBERSHIP_TIERS else random.choice(list(self.MEMBERSHIP_TIERS.keys()))
        duration = int(months) if months is not None else random.choice([3, 6, 12])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        annual = self.MEMBERSHIP_TIERS[tier]
        subtotal = round(annual * duration / 12.0, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "membership_id": f"bkmem_{secrets.token_hex(4)}",
            "membership_number": f"BKM-{random.randint(100000, 999999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "member_name": member_name,
            "tier": tier,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration * 30)).isoformat(),
            "months": duration,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "free_books_monthly": {"Free": 0, "Reader": 1, "Bookworm": 2, "Patron": 4}.get(tier, 0),
            "event_discount_percent": {"Free": 0, "Reader": 10, "Bookworm": 15, "Patron": 25}.get(tier, 0),
            "author_event_priority": tier in ("Bookworm", "Patron"),
            "book_loan_days": {"Free": 14, "Reader": 21, "Bookworm": 30, "Patron": 45}.get(tier, 14),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Member benefits active", "Priority event booking", "Free book included", "Renewal reminder set"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Book Club Invoice")
    def generate_book_club_invoice(self, club=None, membership=None, author_event=None, book_sale_fee=None, workshop_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled book-club invoice from memberships, author events and fees.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``author_event`` (default ``None``): Optional author event value; the default or a generated value is used when omitted.
        - ``book_sale_fee`` (default ``None``): Optional book sale fee value; the default or a generated value is used when omitted.
        - ``workshop_fee`` (default ``None``): Optional workshop fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``club_id``, ``club_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Book Club Invoice |
        """
        club = club or self.generate_book_club()
        items = []
        if membership:
            items.append({"description": f"{membership.get('tier', '')} membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("subtotal", 0.0))})
        if author_event:
            items.append({"description": f"Author event tickets x {author_event.get('registered', 1)}", "quantity": 1, "unit_price": float(author_event.get("gross_revenue", 0.0))})
        if book_sale_fee is not None:
            items.append({"description": "Book sales", "quantity": 1, "unit_price": float(book_sale_fee)})
        if workshop_fee is not None:
            items.append({"description": "Writing workshop", "quantity": 1, "unit_price": float(workshop_fee)})
        if not items:
            items.append({"description": "Book club membership", "quantity": 1, "unit_price": self.MEMBERSHIP_TIERS["Reader"]})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"bki_{secrets.token_hex(4)}",
            "invoice_number": f"INV-BKC-{random.randint(100000, 999999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": club.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "club": club,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Member discount applied", "Author event included", "Book sales included"]),
        }
        return self._merge_overrides(record, overrides)
