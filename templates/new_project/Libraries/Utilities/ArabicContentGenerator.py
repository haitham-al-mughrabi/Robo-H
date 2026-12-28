import random
import re
from datetime import date, datetime, timedelta

from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ArabicContentGenerator:
    """
    Robot Framework library for dynamic Arabic content: names, company names,
    addresses, sentences, paragraphs, dates and Arabic-Indic numerals.

    Examples:
    | ${name}= | Generate Arabic Full Name |
    | ${company}= | Generate Arabic Company Name |
    | ${text}= | Generate Arabic Paragraph | sentence_count=2 |
    | ${arabic_digits}= | Convert Digits To Arabic | 2026 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    MALE_NAMES = [
        "محمد", "أحمد", "عبدالله", "عبدالعزيز", "خالد", "سعود", "فهد", "سلطان",
        "ناصر", "فيصل", "تركي", "بندر", "سلمان", "إبراهيم", "يوسف", "عمر",
        "علي", "حسن", "حسين", "ماجد", "مشعل", "طلال", "زياد", "وليد", "راشد",
        "سعد", "منصور", "مصطفى", "طارق", "ياسر", "عادل", "رياض", "حمد", "نايف",
    ]
    FEMALE_NAMES = [
        "نورة", "سارة", "منيرة", "العنود", "لمى", "رهف", "شهد", "جواهر",
        "موضي", "حصة", "لطيفة", "مريم", "فاطمة", "عائشة", "هند", "أمل",
        "أسماء", "دانة", "رنا", "ريم", "سلمى", "شيماء", "عبير", "غادة",
        "لينا", "مها", "نوف", "هيا", "وفاء", "يارا", "زينب", "بشاير",
    ]
    LAST_NAMES = [
        "العتيبي", "القحطاني", "الغامدي", "الزهراني", "الحربي", "الدوسري",
        "الشهري", "المطيري", "الشمري", "العنزي", "الخالدي", "السبيعي",
        "الرشيدي", "الجهني", "البلوي", "المالكي", "السهلي", "الحارثي",
        "القرني", "الأحمدي", "الغانم", "الفهد", "السعود", "الراجحي",
        "الشثري", "التميمي", "الخريجي", "العبيد", "المنصور", "الصالح",
    ]
    COMPANY_PREFIXES = ["شركة", "مؤسسة", "مجموعة", "مصنع", "مكتب"]
    COMPANY_CORES = [
        "النور", "الخليج", "الصحراء", "الرياض", "الوطن", "الرؤية", "الأفق",
        "التميز", "الإتقان", "النخبة", "الريادة", "البركة", "الأصالة", "المستقبل",
        "الطموح", "الازدهار", "الابتكار", "الجودة", "الأمانة", "الوفاء",
    ]
    COMPANY_SECTORS = [
        "للتجارة", "للمقاولات", "للصناعة", "للخدمات اللوجستية", "للتقنية",
        "للاستثمار", "للعقارات", "للمقاولات العامة", "للمواد الغذائية",
        "للنقل", "للاستشارات الهندسية", "للتسويق الرقمي", "للبناء والتعمير",
        "للطاقة المتجددة", "للرعاية الصحية",
    ]
    CITIES = [
        ("الرياض", "Riyadh"), ("جدة", "Jeddah"), ("مكة المكرمة", "Makkah"),
        ("المدينة المنورة", "Madinah"), ("الدمام", "Dammam"), ("الخبر", "Al Khobar"),
        ("الظهران", "Dhahran"), ("أبها", "Abha"), ("تبوك", "Tabuk"),
        ("بريدة", "Buraidah"), ("حائل", "Hail"), ("نجران", "Najran"),
        ("جازان", "Jazan"), ("الطائف", "Taif"), ("ينبع", "Yanbu"),
        ("الأحساء", "Al Ahsa"), ("الجبيل", "Jubail"), ("عرعر", "Arar"),
    ]
    DISTRICTS = [
        "حي العليا", "حي الملقا", "حي النخيل", "حي الياسمين", "حي الروضة",
        "حي السلامة", "حي الصفا", "حي الفيصلية", "حي الشاطئ", "حي الحمراء",
        "حي المنار", "حي الورود", "حي المروج", "حي الصحافة", "حي الربيع",
    ]
    STREETS = [
        "طريق الملك فهد", "طريق الملك عبدالعزيز", "شارع التخصصي", "شارع العروبة",
        "شارع الأمير سلطان", "شارع الستين", "شارع التحلية", "طريق الملك خالد",
        "شارع الملك سعود", "شارع ابن سينا", "طريق الدائري الشمالي", "شارع الجامعة",
    ]
    GREGORIAN_MONTHS_AR = [
        "يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو",
        "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر",
    ]
    HIJRI_MONTHS_AR = [
        "محرم", "صفر", "ربيع الأول", "ربيع الآخر", "جمادى الأولى", "جمادى الآخرة",
        "رجب", "شعبان", "رمضان", "شوال", "ذو القعدة", "ذو الحجة",
    ]
    WEEKDAYS_AR = [
        "الاثنين", "الثلاثاء", "الأربعاء", "الخميس", "الجمعة", "السبت", "الأحد",
    ]
    GREETINGS = [
        "السلام عليكم ورحمة الله وبركاته",
        "صباح الخير",
        "مساء الخير",
        "أهلاً وسهلاً بكم",
        "حياكم الله",
        "بارك الله فيكم",
        "شكراً جزيلاً",
        "يعطيك العافية",
    ]
    SENTENCES = [
        "تسعى المملكة العربية السعودية إلى تحقيق رؤية 2030 من خلال تمكين القطاع الخاص وتحفيز الابتكار.",
        "تم إطلاق منصة رقمية جديدة لتسهيل تقديم الخدمات الحكومية للمواطنين والمقيمين.",
        "يرجى التأكد من صحة البيانات المدخلة قبل إرسال الطلب.",
        "يمكن للمستخدم متابعة حالة الطلب من خلال لوحة التحكم الإلكترونية.",
        "يعد الأمن السيبراني من الأولويات الوطنية لحماية البيانات والأنظمة الحيوية.",
        "تشهد مدينة الرياض توسعاً عمرانياً كبيراً ومشاريع تطويرية متعددة.",
        "تقدم الجهات الحكومية خدماتها على مدار الساعة عبر القنوات الرقمية.",
        "يتم احتساب ضريبة القيمة المضافة بنسبة خمسة عشر بالمائة على السلع والخدمات.",
        "تساهم التقنية الحديثة في رفع كفاءة الأداء وتقليل الوقت والجهد.",
        "نحرص على تقديم تجربة مستخدم سلسة تدعم اللغة العربية بشكل كامل.",
        "تم تحديث بيانات الحساب بنجاح، ويمكنك الاطلاع على التفاصيل في أي وقت.",
        "يرجى التواصل مع خدمة العملاء في حال وجود أي استفسار أو ملاحظة.",
        "تتطلب بعض الخدمات رفع المستندات المطلوبة بصيغة واضحة ومقروءة.",
        "يعتمد التخطيط المالي السليم على متابعة الإيرادات والمصروفات بشكل دوري.",
        "يشمل المشروع تطوير البنية التحتية وتحسين الخدمات المقدمة للمستفيدين.",
        "تحظى اللغة العربية بدعم متكامل في جميع واجهات التطبيق والموقع الإلكتروني.",
    ]

    ARABIC_DIGITS = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")
    WESTERN_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")

    @staticmethod
    def _as_date(value):
        if value is None:
            return date.today()
        if isinstance(value, datetime):
            return value.date()
        if isinstance(value, date):
            return value
        return datetime.strptime(str(value)[:10], "%Y-%m-%d").date()

    @keyword("Get Arabic First Names")
    def get_arabic_first_names(self, gender=None):
        """Returns Arabic first names filtered by gender (male/female/None).

        Arguments:
        - ``gender`` (default ``None``): Optional gender override (``male`` or ``female``).

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Arabic First Names |
        """
        if gender is None:
            return list(self.MALE_NAMES + self.FEMALE_NAMES)
        choice = str(gender).strip().lower()
        if choice in ("male", "m", "ذكر", "رجل"):
            return list(self.MALE_NAMES)
        if choice in ("female", "f", "أنثى", "انثى", "امرأة"):
            return list(self.FEMALE_NAMES)
        return list(self.MALE_NAMES + self.FEMALE_NAMES)

    @keyword("Generate Arabic First Name")
    def generate_arabic_first_name(self, gender=None):
        """Returns a random Arabic first name.

        Arguments:
        - ``gender`` (default ``None``): Optional gender override (``male`` or ``female``).

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Arabic First Name |
        """
        if gender is None:
            gender = random.choice(["male", "female"])
        return random.choice(self.get_arabic_first_names(gender))

    @keyword("Generate Arabic Last Name")
    def generate_arabic_last_name(self):
        """Returns a random Saudi/Arabic family name.

        Arguments:
        No arguments.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Arabic Last Name |
        """
        return random.choice(self.LAST_NAMES)

    @keyword("Generate Arabic Full Name")
    def generate_arabic_full_name(self, gender=None, with_prefix=False, parts=3):
        """Generates a full Arabic name; parts=3 adds father/grandfather names.

        Arguments:
        - ``gender`` (default ``None``): Optional gender override (``male`` or ``female``).
        - ``with_prefix`` (default ``False``): Boolean flag controlling with prefix.
        - ``parts`` (default ``3``): Optional parts value; the default or a generated value is used when omitted.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Arabic Full Name |
        """
        gender = gender or random.choice(["male", "female"])
        if str(gender).strip().lower() in ("female", "f", "أنثى", "انثى"):
            gender = "female"
        else:
            gender = "male"
        count = max(2, int(parts))
        names = [self.generate_arabic_first_name(gender)]
        for _ in range(count - 2):
            names.append(self.generate_arabic_first_name("male"))
        names.append(self.generate_arabic_last_name())
        name = " ".join(names)
        if with_prefix:
            prefix = "الأستاذة" if gender == "female" else "الأستاذ"
            name = f"{prefix} {name}"
        return name

    @keyword("Generate Arabic Company Name")
    def generate_arabic_company_name(self, sector=None, prefix=None, include_sector=True):
        """Generates an Arabic company/establishment name.

        Arguments:
        - ``sector`` (default ``None``): Optional sector value; the default or a generated value is used when omitted.
        - ``prefix`` (default ``None``): Optional prefix for the generated value.
        - ``include_sector`` (default ``True``): Boolean flag controlling include sector.

        Returns:
        Generated string value.

        Example:
        | ${result}= | Generate Arabic Company Name |
        """
        prefix = prefix or random.choice(self.COMPANY_PREFIXES)
        core = random.choice(self.COMPANY_CORES)
        if not include_sector:
            return f"{prefix} {core}"
        sector = sector or random.choice(self.COMPANY_SECTORS)
        return f"{prefix} {core} {sector}"

    @keyword("Generate Arabic Address")
    def generate_arabic_address(self, city=None):
        """Generates a full Saudi address with Arabic city, district and street.

        Arguments:
        - ``city`` (default ``None``): Optional city name override.

        Returns:
        Dictionary with keys: ``country``, ``country_en``, ``city``, ``city_en``, ``district``, ``street``, ``building_number``, ``additional_number``, ``postal_code``, ``short_address``, ``full_address``, ``full_address_en``.

        Example:
        | ${result}= | Generate Arabic Address |
        """
        if city:
            city_pair = next((c for c in self.CITIES if city in c), (city, city))
        else:
            city_pair = random.choice(self.CITIES)
        return {
            "country": "المملكة العربية السعودية",
            "country_en": "Saudi Arabia",
            "city": city_pair[0],
            "city_en": city_pair[1],
            "district": random.choice(self.DISTRICTS),
            "street": random.choice(self.STREETS),
            "building_number": str(random.randint(1000, 9999)),
            "additional_number": str(random.randint(1000, 9999)),
            "postal_code": str(random.randint(10000, 99999)),
            "short_address": f"{random.choice('ABCD')}{random.randint(1000, 9999)}",
            "full_address": (
                f"المملكة العربية السعودية، {city_pair[0]}، {random.choice(self.DISTRICTS)}، "
                f"{random.choice(self.STREETS)}، مبنى {random.randint(1000, 9999)}"
            ),
            "full_address_en": (
                f"Saudi Arabia, {city_pair[1]}, {random.choice(self.DISTRICTS)}, "
                f"{random.choice(self.STREETS)}, Building {random.randint(1000, 9999)}"
            ),
        }

    @keyword("Generate Arabic Sentence")
    def generate_arabic_sentence(self, end_with_period=True):
        """Returns one random Arabic sentence.

        Arguments:
        - ``end_with_period`` (default ``True``): Optional end with period value; the default or a generated value is used when omitted.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Arabic Sentence |
        """
        sentence = random.choice(self.SENTENCES)
        if not end_with_period:
            sentence = sentence.rstrip(".")
        return sentence

    @keyword("Generate Arabic Paragraph")
    def generate_arabic_paragraph(self, sentence_count=4, unique=True):
        """Generates an Arabic paragraph from a number of sentences.

        Arguments:
        - ``sentence_count`` (default ``4``): Optional number of sentence items; randomized when omitted.
        - ``unique`` (default ``True``): Optional unique value; the default or a generated value is used when omitted.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Arabic Paragraph |
        """
        count = max(1, int(sentence_count))
        if unique and count <= len(self.SENTENCES):
            sentences = random.sample(self.SENTENCES, k=count)
        else:
            sentences = [random.choice(self.SENTENCES) for _ in range(count)]
        return " ".join(sentences)

    @keyword("Generate Arabic Lorem")
    def generate_arabic_lorem(self, word_count=12):
        """Generates a short Arabic lorem-style text with the requested word count.

        Arguments:
        - ``word_count`` (default ``12``): Optional number of word items; randomized when omitted.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Arabic Lorem |
        """
        count = max(1, int(word_count))
        words = []
        for candidate in self.SENTENCES:
            for word in re.split(r"\s+", candidate.strip()):
                cleaned = word.strip("،.؛:")
                if cleaned:
                    words.append(cleaned)
        return " ".join(random.choice(words) for _ in range(count))

    @keyword("Convert Digits To Arabic")
    def convert_digits_to_arabic(self, value):
        """Converts Western digits in a value to Arabic-Indic digits (٠١٢٣٤٥٦٧٨٩).

        Arguments:
        - ``value`` (required): Value to use or validate.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Convert Digits To Arabic | 42 |
        """
        return str(value).translate(self.ARABIC_DIGITS)

    @keyword("Convert Arabic Digits To Western")
    def convert_arabic_digits_to_western(self, value):
        """Converts Arabic-Indic/Eastern Arabic digits back to Western digits.

        Arguments:
        - ``value`` (required): Value to use or validate.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Convert Arabic Digits To Western | 42 |
        """
        return str(value).translate(self.WESTERN_DIGITS)

    @keyword("Format Arabic Date")
    def format_arabic_date(self, value=None, style="long", with_digits=False):
        """Formats a date in Arabic: long (١٨ يونيو ٢٠٢٦), medium, or numeric.

        Arguments:
        - ``value`` (default ``None``): Value to use or validate.
        - ``style`` (default ``'long'``): Optional style override for the artist or design.
        - ``with_digits`` (default ``False``): Boolean flag controlling with digits.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Format Arabic Date |
        """
        d = self._as_date(value)
        month = self.GREGORIAN_MONTHS_AR[d.month - 1]
        weekday = self.WEEKDAYS_AR[d.weekday()]
        if style == "numeric":
            text = f"{d.year:04d}/{d.month:02d}/{d.day:02d}"
        elif style == "medium":
            text = f"{d.day} {month} {d.year}"
        elif style == "full":
            text = f"{weekday}، {d.day} {month} {d.year}م"
        else:
            text = f"{d.day} {month} {d.year}"
        return self.convert_digits_to_arabic(text) if with_digits else text

    @keyword("Format Hijri Date Arabic")
    def format_hijri_date_arabic(self, year, month, day, with_digits=False, with_suffix=True):
        """Formats a Hijri date in Arabic using the Hijri month names.

        Arguments:
        - ``year`` (required): Optional vehicle model year.
        - ``month`` (required): Month value.
        - ``day`` (required): Day value.
        - ``with_digits`` (default ``False``): Boolean flag controlling with digits.
        - ``with_suffix`` (default ``True``): Boolean flag controlling with suffix.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Format Hijri Date Arabic | ${YEAR} | ${MONTH} | ${DAY} |
        """
        year, month, day = int(year), int(month), int(day)
        if not 1 <= month <= 12:
            raise ValueError(f"Invalid Hijri month '{month}'")
        text = f"{day} {self.HIJRI_MONTHS_AR[month - 1]} {year}"
        if with_suffix:
            text += " هـ"
        return self.convert_digits_to_arabic(text) if with_digits else text

    @keyword("Generate Arabic Greeting")
    def generate_arabic_greeting(self, time_of_day=None):
        """Returns an Arabic greeting, optionally by time of day.

        Arguments:
        - ``time_of_day`` (default ``None``): Optional time of day value; the default or a generated value is used when omitted.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Arabic Greeting |
        """
        if time_of_day is None:
            return random.choice(self.GREETINGS)
        key = str(time_of_day).strip().lower()
        mapping = {
            "morning": "صباح الخير",
            "evening": "مساء الخير",
            "welcome": "أهلاً وسهلاً بكم",
            "thanks": "شكراً جزيلاً",
        }
        if key in mapping:
            return mapping[key]
        return random.choice(self.GREETINGS)
