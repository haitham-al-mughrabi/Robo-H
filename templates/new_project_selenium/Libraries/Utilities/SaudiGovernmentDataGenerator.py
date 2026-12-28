import random
import secrets
from datetime import date, datetime, time, timedelta, timezone

from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SaudiGovernmentDataGenerator:
    """
    Robot Framework library for Saudi government/e-service test data in Arabic:
    Absher, Muqeem, Qiwa, GOSI, traffic violations, Etimad tenders, ministry
    appointments and fee receipts with dynamic dates and SAR fees.

    Examples:
    | ${absher}= | Generate Absher Transaction |
    | ${muqeem}= | Generate Muqeem Transaction | transaction_type="تجديد إقامة" |
    | ${violation}= | Generate Traffic Violation | city="الرياض" |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    ENTITIES = [
        {"name_ar": "وزارة الداخلية", "name_en": "Ministry of Interior", "platform": "أبشر"},
        {"name_ar": "وزارة الموارد البشرية والتنمية الاجتماعية", "name_en": "Ministry of Human Resources", "platform": "قوى"},
        {"name_ar": "المديرية العامة للجوازات", "name_en": "General Directorate of Passports", "platform": "مقيم"},
        {"name_ar": "المؤسسة العامة للتأمينات الاجتماعية", "name_en": "General Organization for Social Insurance", "platform": "تأميناتي"},
        {"name_ar": "الهيئة العامة للزكاة والدخل", "name_en": "Zakat, Tax and Customs Authority", "platform": "فاتورة"},
        {"name_ar": "وزارة التجارة", "name_en": "Ministry of Commerce", "platform": "المركز السعودي للأعمال"},
        {"name_ar": "وزارة البلديات والإسكان", "name_en": "Ministry of Municipalities and Housing", "platform": "بلدي"},
        {"name_ar": "وزارة العدل", "name_en": "Ministry of Justice", "platform": "ناجز"},
        {"name_ar": "الإدارة العامة للمرور", "name_en": "General Department of Traffic", "platform": "أبشر"},
        {"name_ar": "الهيئة العامة للعقار", "name_en": "Real Estate General Authority", "platform": "إيجار"},
        {"name_ar": "وزارة الحج والعمرة", "name_en": "Ministry of Hajj and Umrah", "platform": "نسك"},
        {"name_ar": "مكتب تحقيق الرؤية", "name_en": "Vision Realization Office", "platform": "إتمام"},
    ]
    CITIES = ["الرياض", "جدة", "الدمام", "مكة المكرمة", "المدينة المنورة", "الخبر", "أبها", "تبوك", "بريدة", "حائل"]
    MALE_NAMES = ["محمد", "أحمد", "عبدالله", "خالد", "فهد", "سلطان", "ناصر", "تركي", "سعود", "عبدالعزيز"]
    FEMALE_NAMES = ["نورة", "سارة", "منيرة", "لمى", "شهد", "مريم", "فاطمة", "هند", "أمل", "ريم"]
    LAST_NAMES = ["العتيبي", "القحطاني", "الغامدي", "الزهراني", "الحربي", "الدوسري", "الشهري", "المطيري", "الشمري", "الخالدي"]
    HIJRI_MONTHS = [
        "محرم", "صفر", "ربيع الأول", "ربيع الآخر", "جمادى الأولى", "جمادى الآخرة",
        "رجب", "شعبان", "رمضان", "شوال", "ذو القعدة", "ذو الحجة",
    ]
    ABSHER_SERVICES = [
        ("تجديد الهوية الوطنية", "National ID Renewal"),
        ("إصدار جواز سفر", "Passport Issuance"),
        ("تأشيرة زيارة عائلية", "Family Visit Visa"),
        ("تجديد رخصة قيادة", "Driving License Renewal"),
        ("نقل خدمات", "Services Transfer"),
        ("تسجيل مولود", "Newborn Registration"),
        ("طلب تصريح عمرة", "Umrah Permit Request"),
        ("تحديث بيانات العنوان", "Address Data Update"),
    ]
    MUQEEM_TYPES = [
        ("تجديد إقامة", "Iqama Renewal", [90, 180, 365]),
        ("تأشيرة خروج وعودة", "Exit Re-entry Visa", [30, 60, 90, 180]),
        ("تأشيرة خروج نهائي", "Final Exit Visa", [0]),
        ("نقل كفالة", "Sponsorship Transfer", [0]),
        ("إصدار إقامة", "Iqama Issuance", [365]),
        ("تمديد زيارة عائلية", "Family Visit Extension", [30, 90, 180]),
        ("تجديد رخصة عمل", "Work Permit Renewal", [365]),
    ]
    VIOLATIONS = [
        ("تجاوز السرعة المحددة", "Speeding", (150, 900)),
        ("قطع الإشارة الحمراء", "Running a red light", (500, 1500)),
        ("استخدام الجوال أثناء القيادة", "Using mobile while driving", (150, 300)),
        ("عدم ربط حزام الأمان", "Not wearing seatbelt", (150, 300)),
        ("الوقوف في مكان ممنوع", "Illegal parking", (100, 500)),
        ("عدم حمل رخصة القيادة", "Driving without license", (100, 300)),
        ("التجاوز الخاطئ", "Wrong overtaking", (300, 900)),
        ("عدم ترك مسافة آمنة", "Not keeping safe distance", (150, 450)),
    ]
    TENDER_TYPES = [
        ("منافسة عامة", "Public Tender"), ("منافسة محدودة", "Limited Tender"),
        ("أمر مباشر", "Direct Purchase Order"), ("ممارسة", "Practice"),
        ("اتفاقية إطارية", "Framework Agreement"),
    ]
    APPOINTMENT_SERVICES = [
        ("تجديد الهوية الوطنية", "National ID Renewal"),
        ("إصدار رخصة قيادة", "Driving License Issuance"),
        ("تجديد جواز السفر", "Passport Renewal"),
        ("نقل ملكية مركبة", "Vehicle Ownership Transfer"),
        ("إصدار شهادة ميلاد", "Birth Certificate Issuance"),
        ("توثيق عقد إيجار", "Lease Contract Authentication"),
        ("تجديد سجل تجاري", "Commercial Registration Renewal"),
    ]

    @staticmethod
    def _now():
        return datetime.now(timezone(timedelta(hours=3))).replace(microsecond=0)

    @classmethod
    def _today(cls):
        return cls._now().date()

    @staticmethod
    def _luhn_check_digit(number_without_check):
        total = 0
        for i, digit in enumerate(reversed(str(number_without_check))):
            value = int(digit)
            if i % 2 == 0:
                value *= 2
                if value > 9:
                    value -= 9
            total += value
        return str((10 - (total % 10)) % 10)

    @classmethod
    def _saudi_id(cls, prefix="1"):
        body = f"{prefix}{random.randint(20, 99)}{''.join(random.choices('0123456789', k=6))}"
        return body + cls._luhn_check_digit(body)

    @classmethod
    def _hijri_text(cls, value):
        gy, gm, gd = value.year, value.month, value.day
        a = (14 - gm) // 12
        y = gy + 4800 - a
        m = gm + 12 * a - 3
        jdn = gd + (153 * m + 2) // 5 + 365 * y + y // 4 - y // 100 + y // 400 - 32045
        days = jdn - 1948439
        hy = (30 * days + 10646) // 10631
        first_day = (hy - 1) * 354 + ((3 + 11 * hy) // 30)
        hmonth = min(max((2 * (days - first_day) + 59) // 1770 + 1, 1), 12)
        hday = min(max(days - first_day + 1 - (1770 * (hmonth - 1)) // 60, 1), 30)
        return f"{hday} {cls.HIJRI_MONTHS[hmonth - 1]} {hy} هـ"

    @classmethod
    def _person(cls, gender=None, with_iqama=False):
        gender = gender or random.choice(["male", "female"])
        first = random.choice(cls.FEMALE_NAMES if gender == "female" else cls.MALE_NAMES)
        father = random.choice(cls.MALE_NAMES)
        last = random.choice(cls.LAST_NAMES)
        return {
            "name_ar": f"{first} {father} {last}",
            "gender": "أنثى" if gender == "female" else "ذكر",
            "national_id": None if with_iqama else cls._saudi_id("1"),
            "iqama_number": cls._saudi_id("2") if with_iqama else None,
            "mobile": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"user_{secrets.token_hex(3)}@example.sa",
            "city": random.choice(cls.CITIES),
        }

    @classmethod
    def _entity(cls, name=None):
        if name:
            found = next((e for e in cls.ENTITIES if name in (e["name_ar"], e["name_en"], e["platform"])), None)
            if found:
                return dict(found)
            return {"name_ar": name, "name_en": name, "platform": "منصة حكومية"}
        return dict(random.choice(cls.ENTITIES))

    @keyword("Get Saudi Government Entities")
    def get_saudi_government_entities(self):
        """Returns Saudi government entities/platforms with Arabic and English names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Saudi Government Entities |
        """
        return [dict(entity) for entity in self.ENTITIES]

    @keyword("Generate Absher Transaction")
    def generate_absher_transaction(
        self,
        service=None,
        status=None,
        applicant=None,
        fees=None,
        city=None,
        days_ago=None,
    ):
        """Generates an Absher transaction with Arabic service name, fee and dynamic SLA.

        Arguments:
        - ``service`` (default ``None``): Optional service value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``applicant`` (default ``None``): Optional applicant value; the default or a generated value is used when omitted.
        - ``fees`` (default ``None``): Optional fees value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``days_ago`` (default ``None``): Optional days ago value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``transaction_id``, ``reference_number``, ``platform``, ``platform_en``, ``entity``, ``entity_en``, ``service_name``, ``service_name_en``, ``status``, ``status_en``, ``applicant``, ``city``, ``fees``, ``currency``, ``fees_formatted``, ``created_at``, ``sla_due_at``, ``completed_at``, ``payment_status``, ``notes``.

        Example:
        | ${result}= | Generate Absher Transaction |
        """
        services = self.ABSHER_SERVICES
        if service:
            found = next((s for s in services if service in s), None)
            service_ar, service_en = found if found else (service, service)
        else:
            service_ar, service_en = random.choice(services)
        applicant = applicant or self._person()
        created = self._now() - timedelta(days=int(days_ago) if days_ago is not None else random.randint(0, 30))
        possible_fees = [0, 50, 100, 150, 200, 300, 500, 1000]
        fee = round(float(fees), 2) if fees is not None else float(random.choice(possible_fees))
        statuses = [
            ("مكتملة", "completed"), ("قيد المعالجة", "processing"),
            ("بانتظار السداد", "pending_payment"), ("مرفوضة", "rejected"),
            ("ملغية", "cancelled"),
        ]
        if status:
            found = next((s for s in statuses if status in s), None)
            status_ar, status_en = found if found else (status, status)
        else:
            status_ar, status_en = random.choice(statuses)
        sla_days = random.choice([1, 2, 3, 5, 10])
        entity = self._entity("أبشر" if service_ar else None)
        return {
            "transaction_id": f"abs_{secrets.token_hex(5)}",
            "reference_number": f"ABSHER-{created.year}-{random.randint(100000, 999999)}",
            "platform": "أبشر",
            "platform_en": "Absher",
            "entity": entity["name_ar"],
            "entity_en": entity["name_en"],
            "service_name": service_ar,
            "service_name_en": service_en,
            "status": status_ar,
            "status_en": status_en,
            "applicant": applicant,
            "city": city or applicant.get("city") or random.choice(self.CITIES),
            "fees": fee,
            "currency": "SAR",
            "fees_formatted": f"{fee:,.2f} ر.س",
            "created_at": created.isoformat(),
            "sla_due_at": (created + timedelta(days=sla_days)).isoformat(),
            "completed_at": (created + timedelta(hours=random.randint(1, 72))).isoformat() if status_en == "completed" else None,
            "payment_status": random.choice(["مدفوع", "غير مطلوب", "بانتظار الدفع"]) if fee else "غير مطلوب",
            "notes": random.choice(["", "تم تقديم الطلب إلكترونياً", "يرجى مراجعة البيانات", "مطلوب تحديث الهوية"]),
        }

    @keyword("Generate Muqeem Transaction")
    def generate_muqeem_transaction(
        self,
        transaction_type=None,
        iqama=None,
        sponsor=None,
        resident=None,
        fee=None,
        duration_days=None,
        status=None,
        city=None,
    ):
        """Generates a Muqeem residency transaction (renewal, exit/re-entry, transfer).

        Arguments:
        - ``transaction_type`` (default ``None``): Optional transaction type override; a realistic value is chosen when omitted.
        - ``iqama`` (default ``None``): Optional iqama value; the default or a generated value is used when omitted.
        - ``sponsor`` (default ``None``): Optional sponsor value; the default or a generated value is used when omitted.
        - ``resident`` (default ``None``): Optional resident value; the default or a generated value is used when omitted.
        - ``fee`` (default ``None``): Optional fee value; the default or a generated value is used when omitted.
        - ``duration_days`` (default ``None``): Optional trip or billing duration in days.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.

        Returns:
        Dictionary with keys: ``transaction_id``, ``reference_number``, ``platform``, ``platform_en``, ``transaction_type``, ``transaction_type_en``, ``iqama_number``, ``border_number``, ``resident_name``, ``nationality``, ``sponsor_name``, ``sponsor_cr``, ``city``, ``duration_days``, ``issue_date``, ``issue_date_hijri``, ``expiry_date``, ``expiry_date_hijri``, ``fees``, ``currency``, ``fees_formatted``, ``status``, ``status_en``, ``created_at``, ``completed_at``, ``payment_reference``.

        Example:
        | ${result}= | Generate Muqeem Transaction |
        """
        types = self.MUQEEM_TYPES
        if transaction_type:
            found = next((t for t in types if transaction_type in t), None)
            type_ar, type_en, durations = found if found else (transaction_type, transaction_type, [30, 90, 180, 365])
        else:
            type_ar, type_en, durations = random.choice(types)
        resident = resident or self._person(with_iqama=True)
        iqama = str(iqama) if iqama else resident["iqama_number"]
        duration = int(duration_days) if duration_days is not None else random.choice(durations)
        today = self._today()
        created = self._now() - timedelta(days=random.randint(0, 20))
        expiry = today + timedelta(days=duration) if duration else None
        fee_map = {
            "تجديد إقامة": 650, "تأشيرة خروج وعودة": 200,
            "تأشيرة خروج نهائي": 0, "نقل كفالة": 2000,
            "إصدار إقامة": 650, "تمديد زيارة عائلية": 100, "تجديد رخصة عمل": 9800,
        }
        default_fee = fee_map.get(type_ar, random.choice([0, 100, 200, 650, 2000]))
        fee = round(float(fee), 2) if fee is not None else float(default_fee)
        statuses = [("مكتملة", "completed"), ("قيد المعالجة", "processing"), ("معلقة", "pending"), ("مرفوضة", "rejected")]
        if status:
            found = next((s for s in statuses if status in s), None)
            status_ar, status_en = found if found else (status, status)
        else:
            status_ar, status_en = random.choice(statuses)
        sponsor_name = sponsor or f"مؤسسة {random.choice(['النور', 'الخليج', 'الرياض', 'الصحراء'])} {random.choice(['للتجارة', 'للمقاولات', 'للخدمات'])}"
        return {
            "transaction_id": f"muq_{secrets.token_hex(5)}",
            "reference_number": f"MUQEEM-{created.year}-{random.randint(100000, 999999)}",
            "platform": "مقيم",
            "platform_en": "Muqeem",
            "transaction_type": type_ar,
            "transaction_type_en": type_en,
            "iqama_number": iqama,
            "border_number": f"{random.randint(1000000000, 9999999999)}",
            "resident_name": resident["name_ar"],
            "nationality": random.choice(["مصري", "هندي", "باكستاني", "يمني", "سوداني", "سوري", "فلبيني"]),
            "sponsor_name": sponsor_name,
            "sponsor_cr": f"{random.choice(['1010', '4030', '2050'])}{random.randint(100000, 999999)}",
            "city": city or resident.get("city") or random.choice(self.CITIES),
            "duration_days": duration if duration else None,
            "issue_date": today.isoformat(),
            "issue_date_hijri": self._hijri_text(today),
            "expiry_date": expiry.isoformat() if expiry else None,
            "expiry_date_hijri": self._hijri_text(expiry) if expiry else None,
            "fees": fee,
            "currency": "SAR",
            "fees_formatted": f"{fee:,.2f} ر.س",
            "status": status_ar,
            "status_en": status_en,
            "created_at": created.isoformat(),
            "completed_at": created.isoformat() if status_en == "completed" else None,
            "payment_reference": f"SD-{random.randint(100000000, 999999999)}",
        }

    @keyword("Generate GOSI Contribution")
    def generate_gosi_contribution(
        self,
        basic_salary=None,
        housing_allowance=None,
        nationality="سعودي",
        month=None,
        employer_name=None,
    ):
        """Generates a monthly GOSI contribution with Saudi/non-Saudi rates.

        Arguments:
        - ``basic_salary`` (default ``None``): Optional basic salary value; the default or a generated value is used when omitted.
        - ``housing_allowance`` (default ``None``): Optional housing allowance value; the default or a generated value is used when omitted.
        - ``nationality`` (default ``'سعودي'``): Optional nationality value; the default or a generated value is used when omitted.
        - ``month`` (default ``None``): Optional month value; the default or a generated value is used when omitted.
        - ``employer_name`` (default ``None``): Optional employer name override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``contribution_id``, ``month``, ``employee_name``, ``national_id_or_iqama``, ``nationality``, ``nationality_en``, ``employer_name``, ``employer_cr``, ``basic_salary``, ``housing_allowance``, ``contributory_wage``, ``employee_rate``, ``employer_rate``, ``employee_contribution``, ``employer_contribution``, ``total_contribution``, ``currency``, ``status``, ``status_en``, ``due_date``, ``generated_at``.

        Example:
        | ${result}= | Generate GOSI Contribution |
        """
        basic = round(float(basic_salary), 2) if basic_salary is not None else round(random.uniform(3000, 40000), 2)
        housing = round(float(housing_allowance), 2) if housing_allowance is not None else round(basic * 0.25, 2)
        subject = min(round(basic + housing, 2), 45000.0)
        is_saudi = str(nationality).strip() in ("سعودي", "Saudi", "saudi", "sa")
        if is_saudi:
            employee_rate = 0.0975
            employer_rate = 0.1175
        else:
            employee_rate = 0.0
            employer_rate = 0.02
        employee = round(subject * employee_rate, 2)
        employer = round(subject * employer_rate, 2)
        now = self._now()
        month_value = str(month) if month else f"{now.year}-{now.month:02d}"
        return {
            "contribution_id": f"gosi_{secrets.token_hex(4)}",
            "month": month_value,
            "employee_name": f"{random.choice(self.MALE_NAMES)} {random.choice(self.MALE_NAMES)} {random.choice(self.LAST_NAMES)}",
            "national_id_or_iqama": self._saudi_id("1" if is_saudi else "2"),
            "nationality": "سعودي" if is_saudi else "غير سعودي",
            "nationality_en": "Saudi" if is_saudi else "Non-Saudi",
            "employer_name": employer_name or random.choice(["شركة النور للتقنية", "مؤسسة الرياض للتجارة", "شركة الخليج للاستشارات"]),
            "employer_cr": f"{random.choice(['1010', '4030', '2050'])}{random.randint(100000, 999999)}",
            "basic_salary": basic,
            "housing_allowance": housing,
            "contributory_wage": subject,
            "employee_rate": round(employee_rate, 4),
            "employer_rate": round(employer_rate, 4),
            "employee_contribution": employee,
            "employer_contribution": employer,
            "total_contribution": round(employee + employer, 2),
            "currency": "SAR",
            "status": random.choice(["مسددة", "مسددة", "مستحقة", "متأخرة"]),
            "status_en": random.choice(["paid", "paid", "due", "overdue"]),
            "due_date": (now.date().replace(day=1) + timedelta(days=14)).isoformat(),
            "generated_at": now.isoformat(),
        }

    @keyword("Generate Traffic Violation")
    def generate_traffic_violation(
        self,
        violation=None,
        amount=None,
        vehicle_plate=None,
        city=None,
        days_ago=None,
        paid=None,
    ):
        """Generates a Saudi traffic violation with discount window and due date.

        Arguments:
        - ``violation`` (default ``None``): Optional violation value; the default or a generated value is used when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``vehicle_plate`` (default ``None``): Optional vehicle plate value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``days_ago`` (default ``None``): Optional days ago value; the default or a generated value is used when omitted.
        - ``paid`` (default ``None``): Optional paid value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``violation_id``, ``reference_number``, ``violation_name``, ``violation_name_en``, ``amount``, ``discount_amount``, ``currency``, ``amount_formatted``, ``plate_number``, ``plate_type``, ``vehicle_make``, ``owner_name``, ``national_id``, ``city``, ``location``, ``issued_date``, ``issued_date_hijri``, ``payment_deadline``, ``discount_eligible``, ``discount_expires_in_days``, ``paid``, ``status``, ``status_en``, ``generated_at``.

        Example:
        | ${result}= | Generate Traffic Violation |
        """
        if violation:
            found = next((v for v in self.VIOLATIONS if violation in v), None)
            name_ar, name_en, (low, high) = found if found else (violation, violation, (100, 900))
        else:
            name_ar, name_en, (low, high) = random.choice(self.VIOLATIONS)
        fine = round(float(amount), 2) if amount is not None else float(random.randint(low, high))
        issued = self._today() - timedelta(days=int(days_ago) if days_ago is not None else random.randint(0, 90))
        within_discount = (date.today() - issued).days <= 30
        is_paid = bool(paid) if paid is not None else random.choice([False, False, True])
        plate_letters = "".join(random.choices("أبتثجحخدذرزسشصضطظعغفقكلمنهوي", k=3))
        plate_numbers = f"{random.randint(1000, 9999)}"
        return {
            "violation_id": f"vio_{secrets.token_hex(5)}",
            "reference_number": f"VIO-{random.randint(100000000, 999999999)}",
            "violation_name": name_ar,
            "violation_name_en": name_en,
            "amount": fine,
            "discount_amount": round(fine * 0.5, 2) if within_discount and not is_paid else fine,
            "currency": "SAR",
            "amount_formatted": f"{fine:,.2f} ر.س",
            "plate_number": vehicle_plate or f"{plate_numbers} {plate_letters} {random.choice(['أ', 'ب', 'ج', 'د', 'ر', 'س', 'ص', 'ط', 'ع', 'م'])}",
            "plate_type": random.choice(["خصوصي", "نقل خاص", "نقل عام", "دراجة نارية", "أجرة"]),
            "vehicle_make": random.choice(["تويوتا", "هيونداي", "نيسان", "كيا", "مرسيدس", "لكزس", "شيفروليه"]),
            "owner_name": f"{random.choice(self.MALE_NAMES)} {random.choice(self.LAST_NAMES)}",
            "national_id": self._saudi_id("1"),
            "city": city or random.choice(self.CITIES),
            "location": f"طريق {random.choice(['الملك فهد', 'الملك عبدالعزيز', 'الدائري الشمالي', 'الملك خالد', 'الستين'])}",
            "issued_date": issued.isoformat(),
            "issued_date_hijri": self._hijri_text(issued),
            "payment_deadline": (issued + timedelta(days=30)).isoformat(),
            "discount_eligible": within_discount and not is_paid,
            "discount_expires_in_days": max(0, 30 - (date.today() - issued).days),
            "paid": is_paid,
            "status": "مسددة" if is_paid else random.choice(["غير مسددة", "قاربت على الانتهاء", "مستحقة"]),
            "status_en": "paid" if is_paid else "unpaid",
            "generated_at": self._now().isoformat(),
        }

    @keyword("Generate Etimad Tender")
    def generate_etimad_tender(
        self,
        title=None,
        entity=None,
        tender_type=None,
        value=None,
        closing_days=None,
        city=None,
    ):
        """Generates an Etimad government tender with Arabic title, bond and deadlines.

        Arguments:
        - ``title`` (default ``None``): Optional title override.
        - ``entity`` (default ``None``): Optional entity value; the default or a generated value is used when omitted.
        - ``tender_type`` (default ``None``): Optional tender type override; a realistic value is chosen when omitted.
        - ``value`` (default ``None``): Value to use or validate.
        - ``closing_days`` (default ``None``): Optional day offset/value for closing days; derived from today when omitted.
        - ``city`` (default ``None``): Optional city name override.

        Returns:
        Dictionary with keys: ``tender_id``, ``tender_reference``, ``title``, ``title_en``, ``entity_name``, ``tender_type``, ``tender_type_en``, ``city``, ``estimated_value``, ``currency``, ``estimated_value_formatted``, ``initial_bond_percent``, ``initial_bond_amount``, ``published_at``, ``closing_date``, ``closing_date_hijri``, ``closing_at``, ``opening_date``, ``days_until_closing``, ``status``, ``status_en``, ``published``, ``documents_fee``.

        Example:
        | ${result}= | Generate Etimad Tender |
        """
        entities = [
            "وزارة الصحة", "وزارة التعليم", "وزارة النقل والخدمات اللوجستية",
            "أمانة منطقة الرياض", "الهيئة الملكية للجبيل وينبع", "شركة المياه الوطنية",
            "وزارة الشؤون البلدية والقروية والإسكان", "جامعة الملك سعود",
        ]
        selected_entity = entity or random.choice(entities)
        if tender_type:
            found = next((t for t in self.TENDER_TYPES if tender_type in t), None)
            type_ar, type_en = found if found else (tender_type, tender_type)
        else:
            type_ar, type_en = random.choice(self.TENDER_TYPES)
        projects = [
            "توريد وتركيب أجهزة حاسوب", "إنشاء وصيانة الطرق", "تشغيل وصيانة المرافق",
            "تقديم خدمات استشارية", "توريد معدات طبية", "تطوير الأنظمة الإلكترونية",
            "تنفيذ أعمال التشجير", "توفير خدمات النظافة", "إنشاء مبنى إداري",
        ]
        project = random.choice(projects)
        tender_title = title or f"{project} - {selected_entity}"
        expected_value = round(float(value), 2) if value is not None else round(random.uniform(50000, 25000000), 2)
        closing_in = int(closing_days) if closing_days is not None else random.choice([5, 10, 15, 21, 30, -3])
        now = self._now()
        closing = now + timedelta(days=closing_in)
        bond_percent = random.choice([1.0, 1.5, 2.0])
        return {
            "tender_id": f"etm_{secrets.token_hex(5)}",
            "tender_reference": f"ETIMAD-{now.year}-{random.randint(100000, 999999)}",
            "title": tender_title,
            "title_en": f"{project} - {selected_entity}",
            "entity_name": selected_entity,
            "tender_type": type_ar,
            "tender_type_en": type_en,
            "city": city or random.choice(self.CITIES),
            "estimated_value": expected_value,
            "currency": "SAR",
            "estimated_value_formatted": f"{expected_value:,.2f} ر.س",
            "initial_bond_percent": bond_percent,
            "initial_bond_amount": round(expected_value * bond_percent / 100.0, 2),
            "published_at": (now - timedelta(days=random.randint(1, 15))).isoformat(),
            "closing_date": closing.date().isoformat(),
            "closing_date_hijri": self._hijri_text(closing.date()),
            "closing_at": closing.isoformat(),
            "opening_date": (closing + timedelta(days=1)).date().isoformat(),
            "days_until_closing": closing_in,
            "status": "مفتوحة" if closing_in > 0 else random.choice(["مغلقة", "تم الترسية", "ملغاة"]),
            "status_en": "open" if closing_in > 0 else random.choice(["closed", "awarded", "cancelled"]),
            "published": True,
            "documents_fee": random.choice([0, 0, 300, 500, 1000]),
        }

    @keyword("Generate Qiwa Work Permit")
    def generate_qiwa_work_permit(
        self,
        profession=None,
        establishment=None,
        expiry_days=None,
        permit_number=None,
    ):
        """Generates a Qiwa work permit with Arabic profession and expiry dates.

        Arguments:
        - ``profession`` (default ``None``): Optional profession value; the default or a generated value is used when omitted.
        - ``establishment`` (default ``None``): Optional establishment value; the default or a generated value is used when omitted.
        - ``expiry_days`` (default ``None``): Optional day offset/value for expiry days; derived from today when omitted.
        - ``permit_number`` (default ``None``): Optional permit number value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``permit_id``, ``permit_number``, ``establishment_name``, ``establishment_cr``, ``employee_name``, ``iqama_number``, ``profession``, ``profession_en``, ``issue_date``, ``expiry_date``, ``expiry_date_hijri``, ``days_until_expiry``, ``fees``, ``currency``, ``status``, ``status_en``, ``qiwa_score``, ``generated_at``.

        Example:
        | ${result}= | Generate Qiwa Work Permit |
        """
        professions = [
            ("مهندس مدني", "Civil Engineer"), ("محاسب", "Accountant"), ("فني كهرباء", "Electrical Technician"),
            ("طبيب عام", "General Practitioner"), ("ممرض", "Nurse"), ("سائق", "Driver"),
            ("مندوب مبيعات", "Sales Representative"), ("عامل بناء", "Construction Worker"),
            ("مصمم جرافيك", "Graphic Designer"), ("محلل بيانات", "Data Analyst"),
        ]
        if profession:
            found = next((p for p in professions if profession in p), None)
            prof_ar, prof_en = found if found else (profession, profession)
        else:
            prof_ar, prof_en = random.choice(professions)
        days = int(expiry_days) if expiry_days is not None else random.choice([-20, 15, 60, 180, 365])
        expiry = self._today() + timedelta(days=days)
        issued = expiry - timedelta(days=365)
        fees = random.choice([9800, 9800, 4900, 0])
        return {
            "permit_id": f"qiw_{secrets.token_hex(4)}",
            "permit_number": permit_number or f"WP-{random.randint(1000000000, 9999999999)}",
            "establishment_name": establishment or f"مؤسسة {random.choice(['النور', 'الخليج', 'الرياض', 'الصحراء'])} {random.choice(['للتجارة', 'للمقاولات', 'للخدمات'])}",
            "establishment_cr": f"{random.choice(['1010', '4030', '2050'])}{random.randint(100000, 999999)}",
            "employee_name": f"{random.choice(self.MALE_NAMES)} {random.choice(self.MALE_NAMES)} {random.choice(self.LAST_NAMES)}",
            "iqama_number": self._saudi_id("2"),
            "profession": prof_ar,
            "profession_en": prof_en,
            "issue_date": issued.isoformat(),
            "expiry_date": expiry.isoformat(),
            "expiry_date_hijri": self._hijri_text(expiry),
            "days_until_expiry": days,
            "fees": float(fees),
            "currency": "SAR",
            "status": "سارية" if days > 30 else ("قاربت على الانتهاء" if days >= 0 else "منتهية"),
            "status_en": "valid" if days > 30 else ("expiring_soon" if days >= 0 else "expired"),
            "qiwa_score": random.choice(["أحمر", "أصفر", "أخضر منخفض", "أخضر متوسط", "أخضر مرتفع", "بلاتيني"]),
            "generated_at": self._now().isoformat(),
        }

    @keyword("Generate Saudi Government Appointment")
    def generate_saudi_government_appointment(
        self,
        service=None,
        entity=None,
        city=None,
        days_from_today=None,
        appointment_time=None,
    ):
        """Generates a ministry/service appointment with Arabic branch, queue number and dynamic date.

        Arguments:
        - ``service`` (default ``None``): Optional service value; the default or a generated value is used when omitted.
        - ``entity`` (default ``None``): Optional entity value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``days_from_today`` (default ``None``): Optional days from today value; the default or a generated value is used when omitted.
        - ``appointment_time`` (default ``None``): Optional time override (``HH:MM``); derived when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``booking_reference``, ``service_name``, ``service_name_en``, ``entity_name``, ``entity_name_en``, ``branch_name``, ``city``, ``address``, ``appointment_date``, ``appointment_date_hijri``, ``appointment_time``, ``queue_number``, ``duration_minutes``, ``status``, ``status_en``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Saudi Government Appointment |
        """
        services = self.APPOINTMENT_SERVICES
        if service:
            found = next((s for s in services if service in s), None)
            service_ar, service_en = found if found else (service, service)
        else:
            service_ar, service_en = random.choice(services)
        city = city or random.choice(self.CITIES)
        days = int(days_from_today) if days_from_today is not None else random.choice([-2, 1, 2, 3, 5, 7, 14])
        appt_date = self._today() + timedelta(days=days)
        hour = random.randint(8, 15)
        minute = random.choice([0, 15, 30, 45])
        when = appointment_time or f"{hour:02d}:{minute:02d}"
        entity_record = self._entity(entity)
        return {
            "appointment_id": f"apt_{secrets.token_hex(5)}",
            "booking_reference": f"APT-{random.randint(10000000, 99999999)}",
            "service_name": service_ar,
            "service_name_en": service_en,
            "entity_name": entity_record["name_ar"],
            "entity_name_en": entity_record["name_en"],
            "branch_name": f"فرع {city} - {random.choice(['المركز الرئيسي', 'فرع الشمال', 'فرع الجنوب', 'فرع الشرق', 'فرع الغرب'])}",
            "city": city,
            "address": f"{city}، {random.choice(['حي العليا', 'حي الملز', 'حي الروضة', 'حي الصفا', 'حي الفيصلية'])}، {random.choice(['طريق الملك فهد', 'شارع التخصصي', 'طريق الملك عبدالعزيز'])}",
            "appointment_date": appt_date.isoformat(),
            "appointment_date_hijri": self._hijri_text(appt_date),
            "appointment_time": when,
            "queue_number": f"{random.choice(['A', 'B', 'C', 'D'])}-{random.randint(100, 999)}",
            "duration_minutes": random.choice([10, 15, 20, 30]),
            "status": random.choice(["محجوز", "محجوز", "مكتمل", "ملغي", "لم يحضر"]),
            "status_en": random.choice(["booked", "booked", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "يرجى إحضار الهوية الأصلية", "الحضور قبل الموعد بـ 15 دقيقة", "إحضار المستندات المطلوبة"]),
            "created_at": self._now().isoformat(),
        }

    @keyword("Generate Saudi Government Fee Receipt")
    def generate_saudi_government_fee_receipt(self, service=None, amount=None, entity=None, paid=None):
        """Generates an Arabic government fee receipt with SADAD reference and dates.

        Arguments:
        - ``service`` (default ``None``): Optional service value; the default or a generated value is used when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``entity`` (default ``None``): Optional entity value; the default or a generated value is used when omitted.
        - ``paid`` (default ``None``): Optional paid value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``receipt_id``, ``receipt_number``, ``service_name``, ``entity_name``, ``entity_name_en``, ``payer_name``, ``payer_id_number``, ``amount``, ``currency``, ``amount_arabic``, ``sadad_code``, ``sadad_reference``, ``issue_date``, ``issue_date_hijri``, ``paid_at``, ``paid``, ``status``, ``status_en``, ``channel``.

        Example:
        | ${result}= | Generate Saudi Government Fee Receipt |
        """
        service = service or random.choice(["تجديد إقامة", "إصدار جواز سفر", "نقل ملكية مركبة", "تجديد رخصة تجارية", "رسوم بلدية", "غرامة تأخير"])
        entity_record = self._entity(entity)
        fee = round(float(amount), 2) if amount is not None else round(random.uniform(20, 5000), 2)
        is_paid = bool(paid) if paid is not None else random.choice([True, True, False])
        now = self._now()
        return {
            "receipt_id": f"rcpt_{secrets.token_hex(5)}",
            "receipt_number": f"RCP-{now.year}-{random.randint(1000000, 9999999)}",
            "service_name": service,
            "entity_name": entity_record["name_ar"],
            "entity_name_en": entity_record["name_en"],
            "payer_name": f"{random.choice(self.MALE_NAMES)} {random.choice(self.LAST_NAMES)}",
            "payer_id_number": self._saudi_id(random.choice(["1", "2"])),
            "amount": fee,
            "currency": "SAR",
            "amount_arabic": f"{fee:,.2f} ر.س",
            "sadad_code": f"{random.randint(1, 999):03d}",
            "sadad_reference": f"{random.randint(100000000000, 999999999999)}",
            "issue_date": now.date().isoformat(),
            "issue_date_hijri": self._hijri_text(now.date()),
            "paid_at": now.isoformat() if is_paid else None,
            "paid": is_paid,
            "status": "مدفوع" if is_paid else "غير مدفوع",
            "status_en": "paid" if is_paid else "unpaid",
            "channel": random.choice(["أبشر", "سداد", "البنك الإلكتروني", "مركز الخدمة"]),
        }
