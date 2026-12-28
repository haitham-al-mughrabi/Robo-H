import random
import re
from datetime import date, datetime, time, timedelta, timezone

from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SaudiDateTimeDataGenerator:
    """
    Robot Framework library for dynamic Saudi date/time test data. Uses the
    Saudi Arabia timezone (UTC+3), Arabic Gregorian/Hijri formatting, Arabic
    work-week rules (Friday/Saturday weekend) and relative dates.

    Examples:
    | ${now}= | Generate Current Saudi DateTime |
    | ${hijri}= | Convert Gregorian To Hijri | 2026-06-18 |
    | ${work}= | Add Saudi Business Days | 2026-06-18 | 5 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SAUDI_TZ = timezone(timedelta(hours=3), name="AST")
    SAUDI_WEEKEND = (4, 5)  # Friday, Saturday (Monday=0)
    GREGORIAN_MONTHS_AR = [
        "يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو",
        "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر",
    ]
    HIJRI_MONTHS_AR = [
        "محرم", "صفر", "ربيع الأول", "ربيع الآخر", "جمادى الأولى", "جمادى الآخرة",
        "رجب", "شعبان", "رمضان", "شوال", "ذو القعدة", "ذو الحجة",
    ]
    WEEKDAYS_AR = ["الاثنين", "الثلاثاء", "الأربعاء", "الخميس", "الجمعة", "السبت", "الأحد"]
    WEEKDAYS_EN = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    ARABIC_DIGITS = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")

    @classmethod
    def _now_saudi(cls):
        return datetime.now(cls.SAUDI_TZ).replace(microsecond=0)

    @staticmethod
    def _parse_date(value):
        if value is None:
            return date.today()
        if isinstance(value, datetime):
            return value.date()
        if isinstance(value, date):
            return value
        return datetime.strptime(str(value).strip()[:10], "%Y-%m-%d").date()

    @staticmethod
    def _parse_time(value):
        if value is None:
            return time(hour=random.randint(8, 18), minute=random.choice([0, 15, 30, 45]))
        if isinstance(value, time):
            return value
        return datetime.strptime(str(value).strip(), "%H:%M").time()

    @staticmethod
    def gregorian_to_hijri(gregorian):
        """Converts a Gregorian date to a tabular (arithmetic) Hijri date."""
        gy = gregorian.year
        gm = gregorian.month
        gd = gregorian.day
        if gy < 623:
            raise ValueError("Year must be 623 or later")
        # Julian day number
        a = (14 - gm) // 12
        y = gy + 4800 - a
        m = gm + 12 * a - 3
        jdn = gd + (153 * m + 2) // 5 + 365 * y + y // 4 - y // 100 + y // 400 - 32045
        # Tabular Islamic calendar (epoch 1948439.5)
        l0 = jdn - 1948440 + 10632
        n = (l0 - 1) // 10631
        l = l0 - 10631 * n + 354
        j = (10985 - l) // 5316 * 50 // 177 + (l // 5670) * 3 + l // 100
        # Standard tabular conversion
        days = jdn - 1948439
        hy = (30 * days + 10646) // 10631
        first_day = (hy - 1) * 354 + ((3 + 11 * hy) // 30)
        hmonth = (2 * (days - first_day) + 59) // 1770 + 1
        hday = days - first_day + 1 - (1770 * (hmonth - 1)) // 60
        hmonth = min(max(hmonth, 1), 12)
        hday = min(max(hday, 1), 30)
        return {"year": hy, "month": hmonth, "day": hday}

    @staticmethod
    def hijri_to_gregorian(hy, hm, hd):
        """Converts a tabular Hijri date back to a Gregorian date."""
        hy, hm, hd = int(hy), int(hm), int(hd)
        if not 1 <= hm <= 12:
            raise ValueError(f"Invalid Hijri month '{hm}'")
        days = (hy - 1) * 354 + (3 + 11 * hy) // 30 + (1770 * (hm - 1)) // 60 + hd - 1
        jdn = days + 1948440
        # JDN to Gregorian
        a = jdn + 32044
        b = (4 * a + 3) // 146097
        c = a - 146097 * b // 4
        d = (4 * c + 3) // 1461
        e = c - 1461 * d // 4
        m = (5 * e + 2) // 153
        day = e - (153 * m + 2) // 5 + 1
        month = m + 3 - 12 * (m // 10)
        year = 100 * b + d - 4800 + m // 10
        return date(year, month, day)

    @classmethod
    def _is_weekend(cls, d):
        return d.weekday() in cls.SAUDI_WEEKEND

    @keyword("Get Saudi Timezone Name")
    def get_saudi_timezone_name(self):
        """Returns the Saudi timezone identifier."""
        return "Asia/Riyadh"

    @keyword("Generate Current Saudi DateTime")
    def generate_current_saudi_datetime(self, offset_days=0, offset_hours=0, offset_minutes=0, iso=True):
        """Returns the current Saudi datetime with optional offsets, dynamic per call."""
        value = self._now_saudi() + timedelta(
            days=int(offset_days), hours=int(offset_hours), minutes=int(offset_minutes)
        )
        if iso:
            return value.isoformat()
        return value.strftime("%Y-%m-%d %H:%M:%S")

    @keyword("Generate Current Saudi Date")
    def generate_current_saudi_date(self, offset_days=0, format="iso"):
        """Returns today's date in Saudi (UTC+3) with optional offset and format."""
        value = (self._now_saudi() + timedelta(days=int(offset_days))).date()
        return self.format_saudi_date(value, locale="ar" if format == "arabic" else "en", style=format if format != "arabic" else "long")

    @keyword("Generate Saudi Timestamp")
    def generate_saudi_timestamp(self, offset_days=0, offset_hours=0, offset_minutes=0):
        """Returns an ISO-8601 Saudi timestamp with +03:00 offset."""
        value = self._now_saudi() + timedelta(
            days=int(offset_days), hours=int(offset_hours), minutes=int(offset_minutes)
        )
        return value.isoformat(timespec="seconds")

    @keyword("Generate Relative Saudi Date")
    def generate_relative_saudi_date(
        self,
        days=0,
        weeks=0,
        months=0,
        years=0,
        base_date=None,
        format="iso",
    ):
        """Adds/subtracts dynamic days, weeks, months and years from a base date."""
        base = self._parse_date(base_date)
        total_days = int(days) + int(weeks) * 7
        month_index = base.year * 12 + (base.month - 1) + int(months)
        year = month_index // 12
        month = month_index % 12 + 1
        # Clamp day to the last day of target month
        import calendar
        day = min(base.day, calendar.monthrange(year, month)[1])
        result = date(year, month, day) + timedelta(days=total_days)
        month_index = result.year * 12 + (result.month - 1) + int(years) * 12
        year = month_index // 12
        month = month_index % 12 + 1
        day = min(result.day, calendar.monthrange(year, month)[1])
        result = date(year, month, day)
        if format == "iso":
            return result.isoformat()
        return self.format_saudi_date(result, locale="ar" if format in ("arabic", "ar") else "en", style=format if format not in ("arabic", "ar") else "long")

    @keyword("Format Saudi Date")
    def format_saudi_date(self, value=None, locale="en", style="long", with_weekday=False, with_digits=False):
        """Formats a date in English or Arabic (long/medium/short/numeric)."""
        d = self._parse_date(value)
        if str(locale).lower().startswith("ar"):
            month = self.GREGORIAN_MONTHS_AR[d.month - 1]
            weekday = self.WEEKDAYS_AR[d.weekday()]
            if style == "numeric":
                text = f"{d.year:04d}/{d.month:02d}/{d.day:02d}"
            elif style == "medium":
                text = f"{d.day} {month} {d.year}"
            else:
                text = f"{d.day} {month} {d.year}م"
            if with_weekday:
                text = f"{weekday}، {text}"
            if with_digits:
                text = text.translate(self.ARABIC_DIGITS)
            return text
        month_en = d.strftime("%B")
        if style == "numeric":
            text = f"{d.year:04d}-{d.month:02d}-{d.day:02d}"
        elif style == "medium":
            text = f"{d.day} {month_en[:3]} {d.year}"
        else:
            text = f"{d.day} {month_en} {d.year}"
        if with_weekday:
            text = f"{self.WEEKDAYS_EN[d.weekday()]}, {text}"
        return text

    @keyword("Convert Gregorian To Hijri")
    def convert_gregorian_to_hijri(self, value=None, format="dict", with_digits=False):
        """Converts a Gregorian date to Hijri (dict, iso, arabic or short)."""
        d = self._parse_date(value)
        hijri = self.gregorian_to_hijri(d)
        if format == "dict":
            return {
                "year": hijri["year"],
                "month": hijri["month"],
                "day": hijri["day"],
                "month_name": self.HIJRI_MONTHS_AR[hijri["month"] - 1],
                "formatted": f"{hijri['day']} {self.HIJRI_MONTHS_AR[hijri['month'] - 1]} {hijri['year']} هـ",
            }
        if format == "iso":
            return f"{hijri['year']:04d}-{hijri['month']:02d}-{hijri['day']:02d}"
        text = f"{hijri['day']} {self.HIJRI_MONTHS_AR[hijri['month'] - 1]} {hijri['year']} هـ"
        if with_digits:
            text = text.translate(self.ARABIC_DIGITS)
        return text

    @keyword("Convert Hijri To Gregorian")
    def convert_hijri_to_gregorian(self, hijri_year, hijri_month, hijri_day, format="iso"):
        """Converts a Hijri date (year, month, day) to Gregorian."""
        value = self.hijri_to_gregorian(hijri_year, hijri_month, hijri_day)
        if format == "iso":
            return value.isoformat()
        return self.format_saudi_date(value, locale="ar" if format in ("arabic", "ar") else "en", style=format if format not in ("arabic", "ar") else "long")

    @keyword("Generate Hijri Date")
    def generate_hijri_date(self, offset_days=0, base_date=None, format="dict", with_digits=False):
        """Generates a dynamic Hijri date relative to today (or base_date)."""
        base = self._parse_date(base_date) + timedelta(days=int(offset_days))
        return self.convert_gregorian_to_hijri(base, format=format, with_digits=with_digits)

    @keyword("Add Saudi Business Days")
    def add_saudi_business_days(self, value=None, business_days=1):
        """Moves a date forward/backward by Saudi business days (skips Fri & Sat)."""
        d = self._parse_date(value)
        remaining = int(business_days)
        step = 1 if remaining >= 0 else -1
        remaining = abs(remaining)
        while remaining > 0:
            d = d + timedelta(days=step)
            if not self._is_weekend(d):
                remaining -= 1
        return d.isoformat()

    @keyword("Count Saudi Business Days Between")
    def count_saudi_business_days_between(self, start_date, end_date):
        """Counts working days (Sun-Thu) between two dates inclusive."""
        start = self._parse_date(start_date)
        end = self._parse_date(end_date)
        if end < start:
            start, end = end, start
        count = 0
        current = start
        while current <= end:
            if not self._is_weekend(current):
                count += 1
            current += timedelta(days=1)
        return count

    @keyword("Generate Saudi Business Date")
    def generate_saudi_business_date(self, offset_business_days=0, base_date=None, format="iso"):
        """Returns a Saudi working date (never Friday/Saturday)."""
        result = self.add_saudi_business_days(base_date or date.today().isoformat(), offset_business_days)
        if format == "iso":
            return result
        return self.format_saudi_date(result, locale="ar" if format in ("arabic", "ar") else "en", style=format if format not in ("arabic", "ar") else "long")

    @keyword("Generate Age From Birth Date")
    def generate_age_from_birth_date(self, birth_date, as_of_date=None):
        """Computes age in years/months/days from a birth date (dynamic as_of)."""
        birth = self._parse_date(birth_date)
        as_of = self._parse_date(as_of_date)
        if as_of < birth:
            raise ValueError("as_of_date must be on or after birth_date")
        years = as_of.year - birth.year
        months = as_of.month - birth.month
        days = as_of.day - birth.day
        if days < 0:
            months -= 1
            # days in previous month of as_of
            import calendar
            prev_month = as_of.month - 1 or 12
            prev_year = as_of.year if as_of.month > 1 else as_of.year - 1
            days += calendar.monthrange(prev_year, prev_month)[1]
        if months < 0:
            years -= 1
            months += 12
        return {"years": years, "months": months, "days": days, "total_days": (as_of - birth).days}

    @keyword("Generate Birth Date For Age")
    def generate_birth_date_for_age(self, age, as_of_date=None, jitter_days=None):
        """Generates a valid birth date for a given age, dynamically relative to as_of."""
        as_of = self._parse_date(as_of_date)
        years = max(0, int(age))
        jitter = int(jitter_days) if jitter_days is not None else random.randint(0, 364)
        target = as_of - timedelta(days=years * 365 + jitter + random.randint(0, 1))
        return target.isoformat()

    @keyword("Generate Saudi Time")
    def generate_saudi_time(self, start_hour=8, end_hour=18, minutes=None):
        """Generates a random time within a working hour range."""
        hour = random.randint(int(start_hour), int(end_hour))
        minute = int(minutes) if minutes is not None else random.choice([0, 15, 30, 45])
        return f"{hour:02d}:{minute:02d}"

    @keyword("Generate Relative Time Phrase")
    def generate_relative_time_phrase(self, locale="ar"):
        """Generates a dynamic Arabic/English relative time expression."""
        amount = random.randint(1, 12)
        unit = random.choice(["minute", "hour", "day", "week", "month"])
        if str(locale).lower().startswith("ar"):
            units = {
                "minute": ("دقيقة", "دقيقتين", "دقائق"),
                "hour": ("ساعة", "ساعتين", "ساعات"),
                "day": ("يوم", "يومين", "أيام"),
                "week": ("أسبوع", "أسبوعين", "أسابيع"),
                "month": ("شهر", "شهرين", "أشهر"),
            }
            one, two, many = units[unit]
            if amount == 1:
                phrase = f"خلال {one} واحدة"
            elif amount == 2:
                phrase = f"خلال {two}"
            elif amount <= 10:
                phrase = f"خلال {amount} {many}"
            else:
                phrase = f"خلال {amount} {one}"
            if random.random() < 0.5:
                phrase = phrase.replace("خلال", "منذ")
            return phrase.translate(self.ARABIC_DIGITS) if random.random() < 0.5 else phrase
        plural = unit if amount == 1 else unit + "s"
        prefix = random.choice(["in", "since", "after"])
        return f"{prefix} {amount} {plural}"

    @keyword("Validate Saudi Business Hours")
    def validate_saudi_business_hours(self, time_value, start="09:00", end="17:00"):
        """Returns True when a time falls inside Saudi business hours."""
        value = self._parse_time(time_value)
        start_time = self._parse_time(start)
        end_time = self._parse_time(end)
        return start_time <= value <= end_time
