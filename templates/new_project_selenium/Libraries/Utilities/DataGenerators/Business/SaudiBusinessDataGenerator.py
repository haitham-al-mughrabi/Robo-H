import random
import re
import secrets
from datetime import date, datetime, timedelta, timezone

from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SaudiBusinessDataGenerator:
    """
    Robot Framework library for Saudi business test data in Arabic: commercial
    registrations (CR), VAT numbers, chambers of commerce, business profiles,
    purchase orders, freelance documents and Nitaqat/Saudization records.

    Examples:
    | ${cr}= | Generate Commercial Registration |
    | ${profile}= | Generate Saudi Business Profile |
    | ${nitaqat}= | Generate Nitaqat Record |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CITIES = [
        ("الرياض", "Riyadh", "1010"), ("جدة", "Jeddah", "4030"), ("الدمام", "Dammam", "2050"),
        ("مكة المكرمة", "Makkah", "4030"), ("المدينة المنورة", "Madinah", "4650"),
        ("الخبر", "Al Khobar", "2050"), ("أبها", "Abha", "5850"), ("تبوك", "Tabuk", "3550"),
        ("بريدة", "Buraidah", "1150"), ("حائل", "Hail", "3350"),
    ]
    PREFIXES = ["شركة", "مؤسسة", "مجموعة", "مصنع"]
    CORES = [
        "النور", "الخليج", "الصحراء", "الرياض", "الوطن", "الرؤية", "الأفق", "التميز",
        "الإتقان", "النخبة", "الريادة", "البركة", "الأصالة", "المستقبل", "الطموح", "الابتكار",
    ]
    ACTIVITIES = [
        ("تجارة التجزئة", "Retail Trade"), ("المقاولات العامة", "General Contracting"),
        ("تكنولوجيا المعلومات", "Information Technology"), ("الخدمات اللوجستية", "Logistics Services"),
        ("الصناعة والتصنيع", "Manufacturing"), ("الاستشارات الهندسية", "Engineering Consultancy"),
        ("المطاعم والمقاهي", "Restaurants and Cafes"), ("العقارات والاستثمار", "Real Estate and Investment"),
        ("التسويق الرقمي", "Digital Marketing"), ("الرعاية الصحية", "Healthcare"),
        ("التعليم والتدريب", "Education and Training"), ("الطاقة المتجددة", "Renewable Energy"),
        ("التجارة الإلكترونية", "E-commerce"), ("النقل البري", "Land Transport"),
    ]
    CHAMBERS = [
        "غرفة الرياض", "غرفة جدة", "غرفة الشرقية", "غرفة مكة المكرمة",
        "غرفة المدينة المنورة", "غرفة أبها", "غرفة تبوك", "غرفة القصيم",
    ]
    LEGAL_FORMS = [
        ("شركة ذات مسؤولية محدودة", "LLC"), ("مؤسسة فردية", "Sole Proprietorship"),
        ("شركة مساهمة مقفلة", "Closed Joint Stock Company"), ("شركة تضامن", "General Partnership"),
        ("فرع لشركة أجنبية", "Foreign Company Branch"),
    ]
    NITAQAT_BANDS = [
        ("بلاتيني", "Platinum", 91, 100), ("أخضر مرتفع", "High Green", 81, 90),
        ("أخضر متوسط", "Medium Green", 66, 80), ("أخضر منخفض", "Low Green", 51, 65),
        ("أصفر", "Yellow", 31, 50), ("أحمر", "Red", 0, 30),
    ]
    FREELANCE_PROFESSIONS = [
        "تصميم جرافيك", "برمجة وتطوير", "كتابة المحتوى", "التسويق الإلكتروني",
        "التصوير الفوتوغرافي", "الترجمة", "الاستشارات الإدارية", "التصميم الداخلي",
        "تحليل البيانات", "التدريب والتعليم",
    ]
    UNIFIED_PREFIX = "7"

    @staticmethod
    def _now():
        return datetime.now(timezone(timedelta(hours=3))).replace(microsecond=0)

    @classmethod
    def _today(cls):
        return cls._now().date()

    @classmethod
    def _city(cls, city=None):
        if city:
            found = next((c for c in cls.CITIES if city in (c[0], c[1])), None)
            return found or (city, city, str(random.choice([1010, 4030, 2050])))
        return random.choice(cls.CITIES)

    @classmethod
    def _company_name(cls, activity_ar=None, prefix=None):
        prefix = prefix or random.choice(cls.PREFIXES)
        core = random.choice(cls.CORES)
        activity = activity_ar or random.choice(cls.ACTIVITIES)[0]
        return f"{prefix} {core} {activity}"

    @staticmethod
    def _luhn_check_digit(body):
        total = 0
        for i, digit in enumerate(reversed(str(body))):
            value = int(digit)
            if i % 2 == 0:
                value *= 2
                if value > 9:
                    value -= 9
            total += value
        return str((10 - (total % 10)) % 10)

    @classmethod
    def _owner(cls):
        first = random.choice(["محمد", "أحمد", "عبدالله", "خالد", "فهد", "سلطان", "سعود", "عبدالعزيز"])
        father = random.choice(["محمد", "أحمد", "عبدالله", "عبدالرحمن", "إبراهيم", "سعد"])
        last = random.choice(["العتيبي", "القحطاني", "الغامدي", "الزهراني", "الحربي", "الدوسري", "الشهري"])
        body = f"1{random.randint(20, 99)}{''.join(random.choices('0123456789', k=6))}"
        return {
            "name": f"{first} {father} {last}",
            "national_id": body + cls._luhn_check_digit(body),
            "mobile": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"owner_{secrets.token_hex(3)}@example.sa",
        }

    @keyword("Get Saudi Business Activities")
    def get_saudi_business_activities(self):
        """Returns Saudi business activities with Arabic and English names.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``name_ar``, ``name_en``.

        Example:
        | ${values}= | Get Saudi Business Activities |
        """
        return [{"name_ar": ar, "name_en": en} for ar, en in self.ACTIVITIES]

    @keyword("Get Chamber Of Commerce Names")
    def get_chamber_of_commerce_names(self):
        """Returns Saudi chamber of commerce names in Arabic.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Chamber Of Commerce Names |
        """
        return list(self.CHAMBERS)

    @keyword("Generate Commercial Registration")
    def generate_commercial_registration(
        self,
        cr_number=None,
        company_name=None,
        city=None,
        activity=None,
        status=None,
        issue_days_ago=None,
        expiry_days_from_today=None,
    ):
        """Generates a Saudi Commercial Registration (CR) with dynamic dates.

        Arguments:
        - ``cr_number`` (default ``None``): Optional cr number value; the default or a generated value is used when omitted.
        - ``company_name`` (default ``None``): Optional company name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``activity`` (default ``None``): Optional activity value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``issue_days_ago`` (default ``None``): Optional day offset/value for issue days ago; derived from today when omitted.
        - ``expiry_days_from_today`` (default ``None``): Optional expiry days from today value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``cr_id``, ``cr_number``, ``unified_number``, ``company_name``, ``company_name_en``, ``legal_form``, ``legal_form_en``, ``activity``, ``activity_en``, ``city``, ``city_en``, ``region``, ``status``, ``status_en``, ``owner``, ``capital``, ``currency``, ``capital_formatted``, ``issue_date``, ``expiry_date``, ``days_until_expiry``, ``chamber``, ``phone``, ``email``, ``website``, ``address``, ``employees_count``, ``created_at``.

        Example:
        | ${result}= | Generate Commercial Registration |
        """
        city_info = self._city(city)
        activity_default = random.choice(self.ACTIVITIES)
        if activity:
            found = next((a for a in self.ACTIVITIES if activity in a), None)
            act_ar, act_en = found if found else (activity, activity)
        else:
            act_ar, act_en = activity_default
        prefix = city_info[2]
        number = str(cr_number) if cr_number else f"{prefix}{random.randint(100000, 999999)}"
        number = re.sub(r"\D", "", number)[:10].ljust(10, "0")
        issued = self._today() - timedelta(days=int(issue_days_ago) if issue_days_ago is not None else random.randint(30, 3650))
        if expiry_days_from_today is not None:
            expiry = self._today() + timedelta(days=int(expiry_days_from_today))
        else:
            expiry = issued + timedelta(days=365 * random.randint(1, 5))
        legal_ar, legal_en = random.choice(self.LEGAL_FORMS)
        name = company_name or self._company_name(act_ar)
        owner = self._owner()
        days_left = (expiry - self._today()).days
        if status:
            status_ar, status_en = status, status
        elif days_left < 0:
            status_ar, status_en = "منتهي", "expired"
        elif days_left <= 30:
            status_ar, status_en = "قارب على الانتهاء", "expiring_soon"
        else:
            status_ar, status_en = "نشط", "active"
        capital = round(random.uniform(10000, 10000000), 2)
        return {
            "cr_id": f"cr_{secrets.token_hex(4)}",
            "cr_number": number,
            "unified_number": f"{self.UNIFIED_PREFIX}{random.randint(1000000000, 9999999999)}",
            "company_name": name,
            "company_name_en": f"{random.choice(self.CORES)} {act_en} {random.choice(['Co.', 'Ltd.', 'Group', 'Est.'])}",
            "legal_form": legal_ar,
            "legal_form_en": legal_en,
            "activity": act_ar,
            "activity_en": act_en,
            "city": city_info[0],
            "city_en": city_info[1],
            "region": random.choice(["منطقة الرياض", "منطقة مكة المكرمة", "المنطقة الشرقية", "منطقة عسير", "منطقة تبوك", "منطقة القصيم"]) if not city else city_info[0],
            "status": status_ar,
            "status_en": status_en,
            "owner": owner,
            "capital": capital,
            "currency": "SAR",
            "capital_formatted": f"{capital:,.2f} ر.س",
            "issue_date": issued.isoformat(),
            "expiry_date": expiry.isoformat(),
            "days_until_expiry": days_left,
            "chamber": random.choice(self.CHAMBERS),
            "phone": f"+9661{random.randint(10000000, 99999999)}",
            "email": f"info_{secrets.token_hex(3)}@example.sa",
            "website": f"https://{secrets.token_hex(3)}.example.sa",
            "address": f"{city_info[0]}، {random.choice(['حي العليا', 'حي الملقا', 'حي الروضة', 'حي الصفا'])}, {random.choice(['طريق الملك فهد', 'شارع التخصصي', 'طريق الملك عبدالعزيز'])}",
            "employees_count": random.randint(1, 500),
            "created_at": self._now().isoformat(),
        }

    @keyword("Generate Saudi VAT Number")
    def generate_saudi_vat_number(self):
        """Generates a 15-digit Saudi VAT registration number starting with 3 and ending with 03.

        Arguments:
        No arguments.

        Returns:
        Generated string value.

        Example:
        | ${result}= | Generate Saudi VAT Number |
        """
        return f"3{''.join(random.choices('0123456789', k=12))}03"

    @keyword("Validate Saudi VAT Number")
    def validate_saudi_vat_number(self, vat_number):
        """Returns True when a Saudi VAT number is 15 digits, starts with 3 and ends with 03.

        Arguments:
        - ``vat_number`` (required): Vat number value.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Validate Saudi VAT Number | ${VAT_NUMBER} |
        """
        value = str(vat_number).strip()
        return bool(re.fullmatch(r"3\d{12}03", value))

    @keyword("Generate Saudi Business Profile")
    def generate_saudi_business_profile(
        self,
        company_name=None,
        city=None,
        activity=None,
        include_cr=True,
        include_vat=True,
    ):
        """Generates a complete Saudi business profile combining CR, VAT, owner and contact data.

        Arguments:
        - ``company_name`` (default ``None``): Optional company name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``activity`` (default ``None``): Optional activity value; the default or a generated value is used when omitted.
        - ``include_cr`` (default ``True``): Boolean flag controlling include cr.
        - ``include_vat`` (default ``True``): Boolean flag controlling include vat.

        Returns:
        Dictionary with keys: ``business_id``, ``company_name``, ``company_name_en``, ``legal_form``, ``activity``, ``activity_en``, ``city``, ``city_en``, ``region``, ``address``, ``short_address``, ``postal_code``, ``commercial_registration``, ``cr_number``, ``unified_number``, ``vat_number``, ``vat_registered``, ``chamber``, ``chamber_membership_number``, ``owner``, ``owner_name``, ``owner_national_id``, ``phone``, ``mobile``, ``email``, ``website``, ``capital``, ``currency``, ``employees_count``, ``nitaqat_band``, ``status``, ``status_en``, ``established_at``, ``created_at``.

        Example:
        | ${result}= | Generate Saudi Business Profile |
        """
        cr = self.generate_commercial_registration(company_name=company_name, city=city, activity=activity)
        vat_number = self.generate_saudi_vat_number() if include_vat else None
        city_info = self._city(cr["city"])
        owner = cr["owner"]
        return {
            "business_id": f"biz_{secrets.token_hex(4)}",
            "company_name": cr["company_name"],
            "company_name_en": cr["company_name_en"],
            "legal_form": cr["legal_form"],
            "activity": cr["activity"],
            "activity_en": cr["activity_en"],
            "city": cr["city"],
            "city_en": city_info[1],
            "region": random.choice(["منطقة الرياض", "منطقة مكة المكرمة", "المنطقة الشرقية", "منطقة عسير", "منطقة تبوك"]),
            "address": cr["address"],
            "short_address": f"{random.choice('ABCD')}{random.randint(1000, 9999)}",
            "postal_code": str(random.randint(10000, 99999)),
            "commercial_registration": cr if include_cr else None,
            "cr_number": cr["cr_number"],
            "unified_number": cr["unified_number"],
            "vat_number": vat_number,
            "vat_registered": include_vat,
            "chamber": cr["chamber"],
            "chamber_membership_number": f"CH-{random.randint(100000, 999999)}",
            "owner": owner,
            "owner_name": owner["name"],
            "owner_national_id": owner["national_id"],
            "phone": cr["phone"],
            "mobile": owner["mobile"],
            "email": cr["email"],
            "website": cr["website"],
            "capital": cr["capital"],
            "currency": "SAR",
            "employees_count": cr["employees_count"],
            "nitaqat_band": random.choice(self.NITAQAT_BANDS)[0],
            "status": cr["status"],
            "status_en": cr["status_en"],
            "established_at": cr["issue_date"],
            "created_at": self._now().isoformat(),
        }

    @keyword("Generate Chamber Of Commerce Certificate")
    def generate_chamber_of_commerce_certificate(self, company=None, chamber=None):
        """Generates a chamber of commerce membership certificate with dynamic validity.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``chamber`` (default ``None``): Optional chamber value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``certificate_id``, ``certificate_number``, ``membership_number``, ``chamber``, ``company_name``, ``cr_number``, ``activity``, ``certificate_type``, ``issue_date``, ``expiry_date``, ``days_until_expiry``, ``fees``, ``currency``, ``status``, ``status_en``, ``signed_by``, ``generated_at``.

        Example:
        | ${result}= | Generate Chamber Of Commerce Certificate |
        """
        company = company or self.generate_commercial_registration()
        chamber_name = chamber or company.get("chamber") or random.choice(self.CHAMBERS)
        issued = self._today() - timedelta(days=random.randint(1, 300))
        expiry = issued + timedelta(days=365)
        days_left = (expiry - self._today()).days
        return {
            "certificate_id": f"chm_{secrets.token_hex(4)}",
            "certificate_number": f"{random.randint(100000, 999999)}",
            "membership_number": f"CH-{random.randint(100000, 999999)}",
            "chamber": chamber_name,
            "company_name": company.get("company_name"),
            "cr_number": company.get("cr_number"),
            "activity": company.get("activity"),
            "certificate_type": random.choice(["شهادة عضوية", "شهادة انتساب", "شهادة تسجيل"]),
            "issue_date": issued.isoformat(),
            "expiry_date": expiry.isoformat(),
            "days_until_expiry": days_left,
            "fees": float(random.choice([500, 1000, 1500, 2000])),
            "currency": "SAR",
            "status": "سارية" if days_left >= 0 else "منتهية",
            "status_en": "valid" if days_left >= 0 else "expired",
            "signed_by": f"أمين عام {chamber_name}",
            "generated_at": self._now().isoformat(),
        }

    @keyword("Generate Saudi Purchase Order")
    def generate_saudi_purchase_order(
        self,
        supplier_name=None,
        buyer_name=None,
        items_count=None,
        city=None,
        vat_rate=0.15,
        status=None,
    ):
        """Generates an Arabic purchase order with SAR line items, VAT and totals.

        Arguments:
        - ``supplier_name`` (default ``None``): Optional supplier name override; a realistic value is chosen when omitted.
        - ``buyer_name`` (default ``None``): Optional buyer name override; a realistic value is chosen when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``city`` (default ``None``): Optional city name override.
        - ``vat_rate`` (default ``0.15``): Optional vat rate value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``po_id``, ``po_number``, ``supplier_name``, ``supplier_vat``, ``supplier_cr``, ``buyer_name``, ``buyer_vat``, ``city``, ``order_date``, ``delivery_date``, ``items``, ``items_count``, ``subtotal``, ``vat_rate``, ``vat_amount``, ``total``, ``total_arabic_words``, ``currency``, ``payment_terms``, ``delivery_terms``, ``status``, ``status_en``, ``requested_by``, ``created_at``.

        Example:
        | ${result}= | Generate Saudi Purchase Order |
        """
        activity = random.choice(self.ACTIVITIES)[0]
        supplier = supplier_name or self._company_name(activity)
        buyer = buyer_name or self._company_name(random.choice(self.ACTIVITIES)[0])
        items_pool = [
            ("أجهزة حاسوب محمولة", "Laptop Computers"), ("طابعات ليزر", "Laser Printers"),
            ("خدمات صيانة سنوية", "Annual Maintenance Services"), ("أثاث مكتبي", "Office Furniture"),
            ("مواد تغليف", "Packaging Materials"), ("خدمات تسويقية", "Marketing Services"),
            ("تراخيص برمجيات", "Software Licenses"), ("مستلزمات طبية", "Medical Supplies"),
        ]
        count = int(items_count) if items_count is not None else random.randint(1, 6)
        items = []
        subtotal = 0.0
        for _ in range(count):
            name_ar, name_en = random.choice(items_pool)
            qty = random.randint(1, 20)
            unit = round(random.uniform(50, 3500), 2)
            line = round(qty * unit, 2)
            subtotal += line
            items.append({
                "item_ar": name_ar,
                "item_en": name_en,
                "quantity": qty,
                "unit_price": unit,
                "line_total": line,
                "currency": "SAR",
            })
        subtotal = round(subtotal, 2)
        vat = round(subtotal * float(vat_rate), 2)
        total = round(subtotal + vat, 2)
        now = self._now()
        po_date = now.date()
        status_ar, status_en = status if status else random.choice([("مسودة", "draft"), ("معتمد", "approved"), ("مرسل", "sent"), ("مستلم", "received"), ("ملغي", "cancelled")])
        return {
            "po_id": f"po_{secrets.token_hex(5)}",
            "po_number": f"PO-{po_date.year}-{random.randint(10000, 99999)}",
            "supplier_name": supplier,
            "supplier_vat": self.generate_saudi_vat_number(),
            "supplier_cr": f"{random.choice(['1010', '4030', '2050'])}{random.randint(100000, 999999)}",
            "buyer_name": buyer,
            "buyer_vat": self.generate_saudi_vat_number(),
            "city": city or random.choice([c[0] for c in self.CITIES]),
            "order_date": po_date.isoformat(),
            "delivery_date": (po_date + timedelta(days=random.choice([3, 7, 14, 30]))).isoformat(),
            "items": items,
            "items_count": len(items),
            "subtotal": subtotal,
            "vat_rate": float(vat_rate),
            "vat_amount": vat,
            "total": total,
            "total_arabic_words": self._amount_words(total),
            "currency": "SAR",
            "payment_terms": random.choice(["الدفع عند الاستلام", "صافي 15 يوم", "صافي 30 يوم", "صافي 45 يوم", "50% مقدم و50% عند التسليم"]),
            "delivery_terms": random.choice(["تسليم في الموقع", "تسليم في المستودع", "شحن مؤمن", "استلام من الفرع"]),
            "status": status_ar,
            "status_en": status_en,
            "requested_by": f"{random.choice(['محمد', 'أحمد', 'خالد', 'فهد'])} {random.choice(['العتيبي', 'القحطاني', 'الحربي'])}",
            "created_at": now.isoformat(),
        }

    @keyword("Generate Saudi Freelance Document")
    def generate_saudi_freelance_document(self, profession=None, holder_name=None, status=None):
        """Generates a Saudi freelance work document (وثيقة عمل حر) with dynamic dates.

        Arguments:
        - ``profession`` (default ``None``): Optional profession value; the default or a generated value is used when omitted.
        - ``holder_name`` (default ``None``): Optional license holder name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``document_id``, ``document_number``, ``holder_name``, ``national_id``, ``profession``, ``activity``, ``city``, ``issue_date``, ``expiry_date``, ``days_until_expiry``, ``fees``, ``currency``, ``status``, ``status_en``, ``portal``, ``generated_at``.

        Example:
        | ${result}= | Generate Saudi Freelance Document |
        """
        profession = profession or random.choice(self.FREELANCE_PROFESSIONS)
        if profession not in self.FREELANCE_PROFESSIONS:
            found = next((p for p in self.FREELANCE_PROFESSIONS if profession in p), None)
            profession = found or profession
        issued = self._today() - timedelta(days=random.randint(1, 400))
        validity = random.choice([365, 730, 1095])
        expiry = issued + timedelta(days=validity)
        days_left = (expiry - self._today()).days
        body = f"1{random.randint(20, 99)}{''.join(random.choices('0123456789', k=6))}"
        name = holder_name or f"{random.choice(['محمد', 'أحمد', 'عبدالله', 'خالد', 'نورة', 'سارة'])} {random.choice(['العتيبي', 'القحطاني', 'الغامدي', 'الحربي'])}"
        status_ar = status or ("سارية" if days_left > 30 else ("قاربت على الانتهاء" if days_left >= 0 else "منتهية"))
        return {
            "document_id": f"frl_{secrets.token_hex(4)}",
            "document_number": f"FL-{random.randint(1000000000, 9999999999)}",
            "holder_name": name,
            "national_id": body + self._luhn_check_digit(body),
            "profession": profession,
            "activity": random.choice(["خدمات تقنية", "تصميم وإبداع", "استشارات", "تعليم وتدريب", "تجارة إلكترونية"]),
            "city": random.choice([c[0] for c in self.CITIES]),
            "issue_date": issued.isoformat(),
            "expiry_date": expiry.isoformat(),
            "days_until_expiry": days_left,
            "fees": float(random.choice([0, 100, 200, 500])),
            "currency": "SAR",
            "status": status_ar,
            "status_en": "valid" if days_left > 30 else ("expiring_soon" if days_left >= 0 else "expired"),
            "portal": "منصة العمل الحر",
            "generated_at": self._now().isoformat(),
        }

    @keyword("Generate Nitaqat Record")
    def generate_nitaqat_record(
        self,
        establishment_name=None,
        activity=None,
        saudi_employees=None,
        non_saudi_employees=None,
        band=None,
    ):
        """Generates a Nitaqat/Saudization record with Saudization percentage and band.

        Arguments:
        - ``establishment_name`` (default ``None``): Optional establishment name override; a realistic value is chosen when omitted.
        - ``activity`` (default ``None``): Optional activity value; the default or a generated value is used when omitted.
        - ``saudi_employees`` (default ``None``): Optional saudi employees value; the default or a generated value is used when omitted.
        - ``non_saudi_employees`` (default ``None``): Optional non saudi employees value; the default or a generated value is used when omitted.
        - ``band`` (default ``None``): Optional band value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``nitaqat_id``, ``establishment_name``, ``cr_number``, ``activity``, ``activity_en``, ``city``, ``saudi_employees``, ``non_saudi_employees``, ``total_employees``, ``saudization_percent``, ``band``, ``band_en``, ``band_color``, ``band_range``, ``compliance_status``, ``compliance_status_en``, ``required_saudi_count``, ``gap_to_green``, ``services_available``, ``evaluation_period``, ``evaluated_at``.

        Example:
        | ${result}= | Generate Nitaqat Record |
        """
        activity_ar, activity_en = random.choice(self.ACTIVITIES)
        if activity:
            found = next((a for a in self.ACTIVITIES if activity in a), None)
            activity_ar, activity_en = found if found else (activity, activity)
        saudi = int(saudi_employees) if saudi_employees is not None else random.randint(1, 300)
        non_saudi = int(non_saudi_employees) if non_saudi_employees is not None else random.randint(0, 300)
        total = saudi + non_saudi
        percent = round(saudi * 100.0 / total, 2) if total else 0.0
        selected_band = next((b for b in self.NITAQAT_BANDS if b[2] <= percent <= b[3]), self.NITAQAT_BANDS[-1])
        if band:
            found = next((b for b in self.NITAQAT_BANDS if band in b), None)
            if found:
                selected_band = found
        cr = self.generate_commercial_registration(company_name=establishment_name, activity=activity_ar)
        return {
            "nitaqat_id": f"ntq_{secrets.token_hex(4)}",
            "establishment_name": cr["company_name"],
            "cr_number": cr["cr_number"],
            "activity": activity_ar,
            "activity_en": activity_en,
            "city": cr["city"],
            "saudi_employees": saudi,
            "non_saudi_employees": non_saudi,
            "total_employees": total,
            "saudization_percent": percent,
            "band": selected_band[0],
            "band_en": selected_band[1],
            "band_color": selected_band[0],
            "band_range": f"{selected_band[2]}-{selected_band[3]}%",
            "compliance_status": "ملتزم" if selected_band[2] >= 51 else "غير ملتزم",
            "compliance_status_en": "compliant" if selected_band[2] >= 51 else "non_compliant",
            "required_saudi_count": int(round(total * 0.51)),
            "gap_to_green": max(0, int(round(total * 0.51)) - saudi),
            "services_available": selected_band[2] >= 51,
            "evaluation_period": f"{self._today().year}-{self._today().month:02d}",
            "evaluated_at": self._now().isoformat(),
        }

    @keyword("Generate Saudi Quotation")
    def generate_saudi_quotation(self, customer_name=None, company_name=None, items_count=None, validity_days=None):
        """Generates a Saudi business quotation in Arabic with VAT and validity dates.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``company_name`` (default ``None``): Optional company name override.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``validity_days`` (default ``None``): Optional day offset/value for validity days; derived from today when omitted.

        Returns:
        Dictionary with keys: ``quotation_id``, ``quotation_number``, ``company_name``, ``company_vat``, ``customer_name``, ``customer_vat``, ``issue_date``, ``valid_until``, ``validity_days``, ``items``, ``subtotal``, ``vat_amount``, ``total``, ``total_arabic_words``, ``currency``, ``payment_terms``, ``delivery_period_days``, ``status``, ``prepared_by``, ``created_at``.

        Example:
        | ${result}= | Generate Saudi Quotation |
        """
        company = company_name or self._company_name(random.choice(self.ACTIVITIES)[0])
        customer = customer_name or f"{random.choice(['شركة', 'مؤسسة'])} {random.choice(self.CORES)} {random.choice(['للتجارة', 'للمقاولات', 'للخدمات'])}"
        count = int(items_count) if items_count is not None else random.randint(1, 5)
        items = []
        subtotal = 0.0
        for _ in range(count):
            activity_ar, activity_en = random.choice(self.ACTIVITIES)
            qty = random.randint(1, 10)
            unit = round(random.uniform(100, 5000), 2)
            line = round(qty * unit, 2)
            subtotal += line
            items.append({
                "description": f"{activity_ar} - بند {random.randint(1, 99)}",
                "description_en": f"{activity_en} - Item {random.randint(1, 99)}",
                "quantity": qty,
                "unit_price": unit,
                "line_total": line,
            })
        subtotal = round(subtotal, 2)
        vat = round(subtotal * 0.15, 2)
        total = round(subtotal + vat, 2)
        validity = int(validity_days) if validity_days is not None else random.choice([7, 14, 30])
        now = self._now()
        return {
            "quotation_id": f"quo_{secrets.token_hex(5)}",
            "quotation_number": f"QT-{now.year}-{random.randint(10000, 99999)}",
            "company_name": company,
            "company_vat": self.generate_saudi_vat_number(),
            "customer_name": customer,
            "customer_vat": self.generate_saudi_vat_number(),
            "issue_date": now.date().isoformat(),
            "valid_until": (now.date() + timedelta(days=validity)).isoformat(),
            "validity_days": validity,
            "items": items,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": total,
            "total_arabic_words": self._amount_words(total),
            "currency": "SAR",
            "payment_terms": random.choice(["50% مقدم و50% عند التسليم", "صافي 30 يوم", "الدفع عند الاستلام"]),
            "delivery_period_days": random.choice([3, 7, 14, 30]),
            "status": random.choice(["مسودة", "مرسل", "مقبول", "مرفوض", "منتهي"]),
            "prepared_by": f"{random.choice(['أحمد', 'خالد', 'سارة', 'نورة'])} {random.choice(['العتيبي', 'القحطاني', 'الحربي'])}",
            "created_at": now.isoformat(),
        }

    @classmethod
    def _amount_words(cls, number):
        """Lightweight Arabic integer words helper for SAR totals."""
        ones = ["", "واحد", "اثنان", "ثلاثة", "أربعة", "خمسة", "ستة", "سبعة", "ثمانية", "تسعة",
                "عشرة", "أحد عشر", "اثنا عشر", "ثلاثة عشر", "أربعة عشر", "خمسة عشر",
                "ستة عشر", "سبعة عشر", "ثمانية عشر", "تسعة عشر"]
        tens = ["", "", "عشرون", "ثلاثون", "أربعون", "خمسون", "ستون", "سبعون", "ثمانون", "تسعون"]
        hundreds = ["", "مائة", "مائتان", "ثلاثمائة", "أربعمائة", "خمسمائة", "ستمائة", "سبعمائة", "ثمانمائة", "تسعمائة"]

        def under_thousand(value):
            value = int(value)
            parts = []
            h, rest = value // 100, value % 100
            if h:
                parts.append(hundreds[h])
            if rest:
                if rest < 20:
                    parts.append(ones[rest])
                else:
                    t, o = rest // 10, rest % 10
                    parts.append((ones[o] + " و" if o else "") + tens[t])
            return " و".join(parts)

        value = abs(float(number))
        riyals = int(value)
        halalas = int(round((value - riyals) * 100))
        if riyals == 0:
            words = "صفر ريال سعودي"
        else:
            groups = []
            billions, riyals = divmod(riyals, 1000000000)
            millions, riyals = divmod(riyals, 1000000)
            thousands, rest = divmod(riyals, 1000)
            for count, singular, dual, plural in [
                (billions, "مليار", "ملياران", "مليارات"),
                (millions, "مليون", "مليونان", "ملايين"),
                (thousands, "ألف", "ألفان", "آلاف"),
            ]:
                if count == 1:
                    groups.append(singular)
                elif count == 2:
                    groups.append(dual)
                elif 3 <= count <= 10:
                    groups.append(f"{under_thousand(count)} {plural}")
                elif count:
                    groups.append(f"{under_thousand(count)} {singular}")
            if rest:
                groups.append(under_thousand(rest))
            words = " و".join(groups) + " ريال سعودي"
        if halalas:
            words += f" و{under_thousand(halalas)} هللة"
        return words
