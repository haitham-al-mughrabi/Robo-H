import random
import secrets
from datetime import date, datetime, timedelta

from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SaudiCitizenDataGenerator:
    """
    Robot Framework library for dynamic Saudi citizen/resident profiles in
    Arabic: names, Luhn-valid National IDs and Iqama numbers, Hijri/Gregorian
    birth dates, addresses, sponsors, dependents, passports and licenses.

    Examples:
    | ${citizen}= | Generate Saudi Citizen Profile |
    | ${resident}= | Generate Saudi Resident Profile | nationality="مصري" |
    | ${family}= | Generate Saudi Household |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    MALE_NAMES = [
        "محمد", "أحمد", "عبدالله", "عبدالعزيز", "خالد", "سعود", "فهد", "سلطان",
        "ناصر", "فيصل", "تركي", "بندر", "سلمان", "إبراهيم", "يوسف", "عمر",
        "علي", "حسن", "ماجد", "مشعل", "طلال", "زياد", "وليد", "راشد", "سعد",
    ]
    MALE_NAMES_EN = [
        "Mohammed", "Ahmed", "Abdullah", "Abdulaziz", "Khalid", "Saud", "Fahad", "Sultan",
        "Nasser", "Faisal", "Turki", "Bandar", "Salman", "Ibrahim", "Yousef", "Omar",
        "Ali", "Hassan", "Majed", "Mishal", "Talal", "Ziyad", "Waleed", "Rashed", "Saad",
    ]
    FEMALE_NAMES = [
        "نورة", "سارة", "منيرة", "العنود", "لمى", "رهف", "شهد", "جواهر", "موضي",
        "حصة", "لطيفة", "مريم", "فاطمة", "عائشة", "هند", "أمل", "أسماء", "دانة",
        "رنا", "ريم", "سلمى", "شيماء", "عبير", "غادة", "لينا", "مها", "نوف", "هيا",
    ]
    FEMALE_NAMES_EN = [
        "Noura", "Sarah", "Munira", "AlAnoud", "Lama", "Rahaf", "Shahad", "Jawaher", "Moudhi",
        "Hessa", "Latifa", "Mariam", "Fatimah", "Aisha", "Hind", "Amal", "Asma", "Dana",
        "Rana", "Reem", "Salma", "Shaima", "Abeer", "Ghada", "Lina", "Maha", "Nouf", "Haya",
    ]
    LAST_NAMES = [
        ("العتيبي", "Al-Otaibi"), ("القحطاني", "Al-Qahtani"), ("الغامدي", "Al-Ghamdi"),
        ("الزهراني", "Al-Zahrani"), ("الحربي", "Al-Harbi"), ("الدوسري", "Al-Dosari"),
        ("الشهري", "Al-Shehri"), ("المطيري", "Al-Mutairi"), ("الشمري", "Al-Shammari"),
        ("العنزي", "Al-Anazi"), ("الخالدي", "Al-Khalidi"), ("السبيعي", "Al-Subaie"),
        ("الرشيدي", "Al-Rashidi"), ("الجهني", "Al-Johani"), ("المالكي", "Al-Malki"),
        ("الحارثي", "Al-Harthi"), ("القرني", "Al-Qarni"), ("الغانم", "Al-Ghanim"),
    ]
    CITIES = [
        ("الرياض", "Riyadh", "منطقة الرياض", "Riyadh Region"),
        ("جدة", "Jeddah", "منطقة مكة المكرمة", "Makkah Region"),
        ("مكة المكرمة", "Makkah", "منطقة مكة المكرمة", "Makkah Region"),
        ("المدينة المنورة", "Madinah", "منطقة المدينة المنورة", "Madinah Region"),
        ("الدمام", "Dammam", "المنطقة الشرقية", "Eastern Region"),
        ("الخبر", "Al Khobar", "المنطقة الشرقية", "Eastern Region"),
        ("أبها", "Abha", "منطقة عسير", "Asir Region"),
        ("تبوك", "Tabuk", "منطقة تبوك", "Tabuk Region"),
        ("بريدة", "Buraidah", "منطقة القصيم", "Qassim Region"),
        ("حائل", "Hail", "منطقة حائل", "Hail Region"),
        ("نجران", "Najran", "منطقة نجران", "Najran Region"),
        ("جازان", "Jazan", "منطقة جازان", "Jazan Region"),
        ("الطائف", "Taif", "منطقة مكة المكرمة", "Makkah Region"),
        ("ينبع", "Yanbu", "منطقة المدينة المنورة", "Madinah Region"),
    ]
    DISTRICTS = [
        "حي العليا", "حي الملقا", "حي النخيل", "حي الياسمين", "حي الروضة",
        "حي السلامة", "حي الصفا", "حي الفيحاء", "حي الحمراء", "حي الشاطئ",
    ]
    STREETS = [
        "طريق الملك فهد", "طريق الملك عبدالعزيز", "شارع التخصصي", "شارع العروبة",
        "شارع الأمير سلطان", "شارع التحلية", "طريق الملك خالد", "شارع الجامعة",
    ]
    NATIONALITIES = [
        ("سعودي", "Saudi"), ("مصري", "Egyptian"), ("هندي", "Indian"), ("باكستاني", "Pakistani"),
        ("يمني", "Yemeni"), ("سوداني", "Sudanese"), ("سوري", "Syrian"), ("أردني", "Jordanian"),
        ("فلبيني", "Filipino"), ("بنغلاديشي", "Bangladeshi"), ("لبناني", "Lebanese"), ("تونسي", "Tunisian"),
    ]
    OCCUPATIONS = [
        ("مهندس برمجيات", "Software Engineer"), ("محاسب", "Accountant"),
        ("مدير مشاريع", "Project Manager"), ("طبيب عام", "General Practitioner"),
        ("معلم", "Teacher"), ("ممرض", "Nurse"), ("مصمم جرافيك", "Graphic Designer"),
        ("محلل بيانات", "Data Analyst"), ("فني كهرباء", "Electrical Technician"),
        ("مندوب مبيعات", "Sales Representative"), ("سائق", "Driver"), ("كيميائي", "Chemist"),
    ]
    EMPLOYERS = [
        "وزارة التعليم", "وزارة الصحة", "أرامكو السعودية", "شركة الاتصالات السعودية",
        "شركة معادن", "البنك الأهلي السعودي", "مؤسسة النقد العربي السعودي",
        "شركة نيوم", "الخطوط الجوية السعودية", "شركة روشن العقارية",
    ]
    MARITAL_STATUS = [
        ("أعزب", "Single"), ("متزوج", "Married"), ("مطلق", "Divorced"), ("أرمل", "Widowed"),
    ]
    BLOOD_TYPES = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
    REGIONS_BY_CITY = {
        "الرياض": "منطقة الرياض", "جدة": "منطقة مكة المكرمة", "مكة المكرمة": "منطقة مكة المكرمة",
        "المدينة المنورة": "منطقة المدينة المنورة", "الدمام": "المنطقة الشرقية", "الخبر": "المنطقة الشرقية",
    }
    HIJRI_MONTHS = [
        "محرم", "صفر", "ربيع الأول", "ربيع الآخر", "جمادى الأولى", "جمادى الآخرة",
        "رجب", "شعبان", "رمضان", "شوال", "ذو القعدة", "ذو الحجة",
    ]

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
    def _build_id(cls, prefix, birth_year=None):
        # Saudi ID/Iqama body: prefix + birth year (YY) + 5 random digits + check digit.
        year_digits = f"{int(birth_year) % 100:02d}" if birth_year else f"{random.randint(0, 99):02d}"
        body = f"{prefix}{year_digits}{''.join(random.choices('0123456789', k=6))}"
        return body + cls._luhn_check_digit(body)

    @classmethod
    def _hijri(cls, value):
        gy = value.year
        gm = value.month
        gd = value.day
        a = (14 - gm) // 12
        y = gy + 4800 - a
        m = gm + 12 * a - 3
        jdn = gd + (153 * m + 2) // 5 + 365 * y + y // 4 - y // 100 + y // 400 - 32045
        days = jdn - 1948439
        hy = (30 * days + 10646) // 10631
        first_day = (hy - 1) * 354 + ((3 + 11 * hy) // 30)
        hmonth = min(max((2 * (days - first_day) + 59) // 1770 + 1, 1), 12)
        hday = min(max(days - first_day + 1 - (1770 * (hmonth - 1)) // 60, 1), 30)
        return hy, hmonth, hday

    @classmethod
    def _hijri_text(cls, value):
        hy, hm, hd = cls._hijri(value)
        return f"{hd} {cls.HIJRI_MONTHS[hm - 1]} {hy} هـ"

    @staticmethod
    def _birth_date(age=None, min_age=18, max_age=70):
        today = date.today()
        years = int(age) if age is not None else random.randint(int(min_age), int(max_age))
        jitter = random.randint(0, 364)
        return today - timedelta(days=years * 365 + jitter + random.randint(0, 1))

    @staticmethod
    def _age(birth, as_of=None):
        as_of = as_of or date.today()
        years = as_of.year - birth.year
        if (as_of.month, as_of.day) < (birth.month, birth.day):
            years -= 1
        return max(0, years)

    @classmethod
    def _person_name(cls, gender):
        if gender == "female":
            idx = random.randint(0, len(cls.FEMALE_NAMES) - 1)
            first_ar, first_en = cls.FEMALE_NAMES[idx], cls.FEMALE_NAMES_EN[idx]
        else:
            idx = random.randint(0, len(cls.MALE_NAMES) - 1)
            first_ar, first_en = cls.MALE_NAMES[idx], cls.MALE_NAMES_EN[idx]
        father_idx = random.randint(0, len(cls.MALE_NAMES) - 1)
        last_ar, last_en = random.choice(cls.LAST_NAMES)
        return {
            "first_name_ar": first_ar,
            "first_name_en": first_en,
            "father_name_ar": cls.MALE_NAMES[father_idx],
            "father_name_en": cls.MALE_NAMES_EN[father_idx],
            "last_name_ar": last_ar,
            "last_name_en": last_en,
            "name_ar": f"{first_ar} {cls.MALE_NAMES[father_idx]} {last_ar}",
            "name_en": f"{first_en} {cls.MALE_NAMES_EN[father_idx]} {last_en}",
        }

    @classmethod
    def _city(cls, city=None):
        if city:
            found = next((c for c in cls.CITIES if city in (c[0], c[1])), None)
            if found:
                return found
            return (city, city, cls.REGIONS_BY_CITY.get(city, city), city)
        return random.choice(cls.CITIES)

    @classmethod
    def _address(cls, city):
        district = random.choice(cls.DISTRICTS)
        street = random.choice(cls.STREETS)
        building = random.randint(1000, 9999)
        return {
            "city": city[0],
            "city_en": city[1],
            "region": city[2],
            "region_en": city[3],
            "district": district,
            "street": street,
            "building_number": str(building),
            "postal_code": str(random.randint(10000, 99999)),
            "short_address": f"{random.choice('ABCD')}{random.randint(1000, 9999)}",
            "address_ar": f"المملكة العربية السعودية، {city[0]}، {district}، {street}، مبنى {building}",
            "address_en": f"Saudi Arabia, {city[1]}, {street}, Building {building}",
        }

    @staticmethod
    def _saudi_iban():
        body = f"80{''.join(random.choices('0123456789', k=18))}"
        # IBAN check digits: move "SA00" to end, SA = 28, 18 -> 2818
        numeric = body + "2810" + "00"
        check = 98 - (int(numeric) % 97)
        return f"SA{check:02d}{body}"

    @staticmethod
    def _phone():
        prefix = random.choice(["050", "053", "054", "055", "056", "058", "059"])
        return f"+966{prefix[1:]}{''.join(random.choices('0123456789', k=7))}"

    @keyword("Generate Valid Saudi Citizen National ID")
    def generate_valid_saudi_citizen_national_id(self, birth_year=None):
        """Generates a Luhn-valid 10-digit Saudi National ID starting with 1.

        Arguments:
        - ``birth_year`` (default ``None``): Optional birth year value; the default or a generated value is used when omitted.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Valid Saudi Citizen National ID |
        """
        return self._build_id("1", birth_year)

    @keyword("Generate Valid Saudi Iqama")
    def generate_valid_saudi_iqama(self, birth_year=None):
        """Generates a Luhn-valid 10-digit Saudi Iqama starting with 2.

        Arguments:
        - ``birth_year`` (default ``None``): Optional birth year value; the default or a generated value is used when omitted.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Valid Saudi Iqama |
        """
        return self._build_id("2", birth_year)

    @keyword("Validate Saudi ID Checksum")
    def validate_saudi_id_checksum(self, id_number):
        """Returns True if a 10-digit Saudi ID/Iqama has a valid Luhn checksum and prefix.

        Arguments:
        - ``id_number`` (required): Id number value.

        Returns:
        Generated scalar value.

        Example:
        | ${result}= | Validate Saudi ID Checksum | ${ID_NUMBER} |
        """
        value = str(id_number).strip()
        if len(value) != 10 or not value.isdigit() or value[0] not in ("1", "2"):
            return False
        return self._luhn_check_digit(value[:9]) == value[9]

    @keyword("Generate Saudi Citizen Profile")
    def generate_saudi_citizen_profile(
        self,
        gender=None,
        age=None,
        city=None,
        marital_status=None,
        occupation=None,
    ):
        """Generates a full Saudi citizen profile with Arabic data, ID, salary and IBAN.

        Arguments:
        - ``gender`` (default ``None``): Optional gender override (``male`` or ``female``).
        - ``age`` (default ``None``): Optional age in years.
        - ``city`` (default ``None``): Optional city name override.
        - ``marital_status`` (default ``None``): Optional marital status override; a realistic value is chosen when omitted.
        - ``occupation`` (default ``None``): Optional occupation value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``person_id``, ``national_id``, ``id_type``, ``id_type_ar``, ``name_ar``, ``name_en``, ``first_name_ar``, ``last_name_ar``, ``gender``, ``gender_ar``, ``birth_date``, ``birth_date_hijri``, ``age``, ``nationality``, ``nationality_en``, ``city``, ``city_en``, ``region``, ``region_en``, ``address``, ``mobile``, ``email``, ``marital_status``, ``marital_status_en``, ``occupation``, ``occupation_en``, ``employer``, ``monthly_salary``, ``currency``, ``iban``, ``blood_type``, ``family_size``, ``dependents_count``, ``status``, ``registered_at``, ``ghost``.

        Example:
        | ${result}= | Generate Saudi Citizen Profile |
        """
        gender = gender or random.choice(["male", "female"])
        gender_key = "female" if str(gender).lower().startswith("f") or "أنثى" in str(gender) or "انثى" in str(gender) else "male"
        name = self._person_name(gender_key)
        birth = self._birth_date(age=age, min_age=18, max_age=78)
        city_info = self._city(city)
        address = self._address(city_info)
        marital_ar, marital_en = random.choice(self.MARITAL_STATUS)
        if marital_status:
            found = next((m for m in self.MARITAL_STATUS if marital_status in m), None)
            if found:
                marital_ar, marital_en = found
        occ_ar, occ_en = random.choice(self.OCCUPATIONS)
        if occupation:
            found = next((o for o in self.OCCUPATIONS if occupation in o), None)
            occ_ar, occ_en = found if found else (occupation, occupation)
        salary = round(random.uniform(4000, 35000), 2)
        return {
            "person_id": f"per_{secrets.token_hex(4)}",
            "national_id": self._build_id("1", birth.year),
            "id_type": "national_id",
            "id_type_ar": "هوية وطنية",
            "name_ar": name["name_ar"],
            "name_en": name["name_en"],
            "first_name_ar": name["first_name_ar"],
            "last_name_ar": name["last_name_ar"],
            "gender": gender_key,
            "gender_ar": "أنثى" if gender_key == "female" else "ذكر",
            "birth_date": birth.isoformat(),
            "birth_date_hijri": self._hijri_text(birth),
            "age": self._age(birth),
            "nationality": "سعودي",
            "nationality_en": "Saudi",
            "city": city_info[0],
            "city_en": city_info[1],
            "region": city_info[2],
            "region_en": city_info[3],
            "address": address,
            "mobile": self._phone(),
            "email": f"user_{secrets.token_hex(3)}@example.sa",
            "marital_status": marital_ar,
            "marital_status_en": marital_en,
            "occupation": occ_ar,
            "occupation_en": occ_en,
            "employer": random.choice(self.EMPLOYERS),
            "monthly_salary": salary,
            "currency": "SAR",
            "iban": self._saudi_iban(),
            "blood_type": random.choice(self.BLOOD_TYPES),
            "family_size": random.randint(1, 8),
            "dependents_count": random.randint(0, 5),
            "status": random.choice(["active", "active", "active", "deceased"]),
            "registered_at": (datetime.now() - timedelta(days=random.randint(1, 3650))).date().isoformat(),
            "ghost": False,
        }

    @keyword("Generate Saudi Resident Profile")
    def generate_saudi_resident_profile(
        self,
        gender=None,
        age=None,
        city=None,
        nationality=None,
        profession=None,
        days_until_expiry=None,
        iqama_status=None,
    ):
        """Generates a resident (Iqama) profile with sponsor, expiry dates and Arabic data.

        Arguments:
        - ``gender`` (default ``None``): Optional gender override (``male`` or ``female``).
        - ``age`` (default ``None``): Optional age in years.
        - ``city`` (default ``None``): Optional city name override.
        - ``nationality`` (default ``None``): Optional nationality value; the default or a generated value is used when omitted.
        - ``profession`` (default ``None``): Optional profession value; the default or a generated value is used when omitted.
        - ``days_until_expiry`` (default ``None``): Optional days until expiry value; the default or a generated value is used when omitted.
        - ``iqama_status`` (default ``None``): Optional iqama status override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``person_id``, ``iqama_number``, ``border_number``, ``id_type``, ``id_type_ar``, ``name_ar``, ``name_en``, ``gender``, ``gender_ar``, ``birth_date``, ``birth_date_hijri``, ``age``, ``nationality``, ``nationality_en``, ``carrier_id``, ``iqama_issue_date``, ``iqama_expiry_date``, ``iqama_expiry_hijri``, ``days_until_expiry``, ``iqama_status``, ``iqama_status_en``, ``visa_type``, ``entry_date``, ``sponsor_name``, ``sponsor_cr``, ``profession``, ``profession_en``, ``city``, ``city_en``, ``region``, ``region_en``, ``address``, ``mobile``, ``email``, ``work_permit_status``, ``health_insurance_status``, ``dependents_count``, ``monthly_salary``, ``currency``, ``iban``.

        Example:
        | ${result}= | Generate Saudi Resident Profile |
        """
        gender = gender or random.choice(["male", "female"])
        gender_key = "female" if str(gender).lower().startswith("f") or "أنثى" in str(gender) or "انثى" in str(gender) else "male"
        name = self._person_name(gender_key)
        birth = self._birth_date(age=age, min_age=21, max_age=65)
        city_info = self._city(city)
        address = self._address(city_info)
        if nationality:
            found = next((n for n in self.NATIONALITIES if nationality in n), None)
            nat_ar, nat_en = found if found else (nationality, nationality)
        else:
            nat_ar, nat_en = random.choice(self.NATIONALITIES[1:])
        prof_ar, prof_en = random.choice(self.OCCUPATIONS)
        if profession:
            found = next((o for o in self.OCCUPATIONS if profession in o), None)
            prof_ar, prof_en = found if found else (profession, profession)
        today = date.today()
        days_left = int(days_until_expiry) if days_until_expiry is not None else random.choice([-45, -5, 10, 25, 60, 180, 365, 730])
        expiry = today + timedelta(days=days_left)
        issued = expiry - timedelta(days=365 * random.randint(1, 3))
        if iqama_status:
            status = iqama_status
        elif days_left < 0:
            status = "منتهية"
        elif days_left <= 30:
            status = "قاربت على الانتهاء"
        else:
            status = "سارية"
        status_en = "expired" if days_left < 0 else ("expiring_soon" if days_left <= 30 else "valid")
        sponsor = f"مؤسسة {random.choice(['النور', 'الخليج', 'الرياض', 'الصحراء'])} {random.choice(['للتجارة', 'للمقاولات', 'للخدمات'])}"
        return {
            "person_id": f"res_{secrets.token_hex(4)}",
            "iqama_number": self._build_id("2", birth.year),
            "border_number": f"{random.randint(1000000000, 9999999999)}",
            "id_type": "iqama",
            "id_type_ar": "إقامة",
            "name_ar": name["name_ar"],
            "name_en": name["name_en"],
            "gender": gender_key,
            "gender_ar": "أنثى" if gender_key == "female" else "ذكر",
            "birth_date": birth.isoformat(),
            "birth_date_hijri": self._hijri_text(birth),
            "age": self._age(birth),
            "nationality": nat_ar,
            "nationality_en": nat_en,
            "carrier_id": f"{secrets.token_hex(4).upper()}",
            "iqama_issue_date": issued.isoformat(),
            "iqama_expiry_date": expiry.isoformat(),
            "iqama_expiry_hijri": self._hijri_text(expiry),
            "days_until_expiry": days_left,
            "iqama_status": status,
            "iqama_status_en": status_en,
            "visa_type": random.choice(["عمل", "زيارة عمل", "إقامة عائلية", "استثمار"]),
            "entry_date": (today - timedelta(days=random.randint(30, 3000))).isoformat(),
            "sponsor_name": sponsor,
            "sponsor_cr": f"{random.choice(['1010', '4030', '2050'])}{random.randint(100000, 999999)}",
            "profession": prof_ar,
            "profession_en": prof_en,
            "city": city_info[0],
            "city_en": city_info[1],
            "region": city_info[2],
            "region_en": city_info[3],
            "address": address,
            "mobile": self._phone(),
            "email": f"resident_{secrets.token_hex(3)}@example.sa",
            "work_permit_status": random.choice(["سارية", "سارية", "قاربت على الانتهاء", "منتهية"]),
            "health_insurance_status": random.choice(["ساري", "ساري", "منتهي"]),
            "dependents_count": random.randint(0, 5),
            "monthly_salary": round(random.uniform(2500, 25000), 2),
            "currency": "SAR",
            "iban": self._saudi_iban(),
        }

    @keyword("Generate Saudi Passport")
    def generate_saudi_passport(self, holder_name=None, expiry_offset_days=None):
        """Generates a Saudi passport record with dynamic issue/expiry dates.

        Arguments:
        - ``holder_name`` (default ``None``): Optional license holder name override.
        - ``expiry_offset_days`` (default ``None``): Optional day offset/value for expiry offset days; derived from today when omitted.

        Returns:
        Dictionary with keys: ``passport_id``, ``passport_number``, ``holder_name``, ``holder_name_en``, ``national_id``, ``nationality``, ``nationality_en``, ``place_of_issue``, ``issue_date``, ``expiry_date``, ``issue_date_hijri``, ``expiry_date_hijri``, ``status``, ``status_en``, ``type``, ``mrz_placeholder``.

        Example:
        | ${result}= | Generate Saudi Passport |
        """
        issued = date.today() - timedelta(days=random.randint(30, 365 * 8))
        offset = int(expiry_offset_days) if expiry_offset_days is not None else random.choice([-60, 30, 180, 365 * 2, 365 * 5])
        expiry = date.today() + timedelta(days=offset)
        holder = holder_name or f"{random.choice(self.MALE_NAMES)} {random.choice(self.MALE_NAMES)} {random.choice(self.LAST_NAMES)[0]}"
        return {
            "passport_id": f"ppt_{secrets.token_hex(4)}",
            "passport_number": f"{random.choice(['A', 'B', 'C', 'D', 'E'])}{random.randint(1000000, 9999999)}",
            "holder_name": holder,
            "holder_name_en": f"{random.choice(self.MALE_NAMES_EN)} {random.choice(self.LAST_NAMES)[1]}",
            "national_id": self._build_id("1"),
            "nationality": "سعودي",
            "nationality_en": "Saudi",
            "place_of_issue": random.choice(["الرياض", "جدة", "الدمام", "أبها", "المدينة المنورة"]),
            "issue_date": issued.isoformat(),
            "expiry_date": expiry.isoformat(),
            "issue_date_hijri": self._hijri_text(issued),
            "expiry_date_hijri": self._hijri_text(expiry),
            "status": "ساري" if expiry >= date.today() else "منتهي",
            "status_en": "valid" if expiry >= date.today() else "expired",
            "type": random.choice(["عادي", "دبلوماسي", "خاص", "خدمة"]),
            "mrz_placeholder": f"P<SA{random.choice(self.LAST_NAMES)[1].upper()}<<{holder.split()[0]}",
        }

    @keyword("Generate Saudi Driving License")
    def generate_saudi_driving_license(self, holder_name=None, expiry_offset_days=None):
        """Generates a Saudi driving license with categories and dynamic expiry.

        Arguments:
        - ``holder_name`` (default ``None``): Optional license holder name override.
        - ``expiry_offset_days`` (default ``None``): Optional day offset/value for expiry offset days; derived from today when omitted.

        Returns:
        Dictionary with keys: ``license_id``, ``license_number``, ``holder_name``, ``national_id``, ``nationality``, ``categories``, ``issue_date``, ``expiry_date``, ``expiry_date_hijri``, ``status``, ``status_en``, ``issuing_authority``, ``traffic_points``, ``restrictions``.

        Example:
        | ${result}= | Generate Saudi Driving License |
        """
        offset = int(expiry_offset_days) if expiry_offset_days is not None else random.choice([-30, 60, 365, 365 * 5, 365 * 10])
        expiry = date.today() + timedelta(days=offset)
        issued = expiry - timedelta(days=365 * 10)
        return {
            "license_id": f"dl_{secrets.token_hex(4)}",
            "license_number": f"{random.randint(1000000000, 9999999999)}",
            "holder_name": holder_name or f"{random.choice(self.MALE_NAMES)} {random.choice(self.LAST_NAMES)[0]}",
            "national_id": self._build_id("1"),
            "nationality": "سعودي",
            "categories": random.sample(["خصوصي", "نقل خاص", "نقل عام", "دراجة نارية", "معدات ثقيلة", "حافلة"], k=random.randint(1, 3)),
            "issue_date": issued.isoformat(),
            "expiry_date": expiry.isoformat(),
            "expiry_date_hijri": self._hijri_text(expiry),
            "status": "سارية" if expiry >= date.today() else "منتهية",
            "status_en": "valid" if expiry >= date.today() else "expired",
            "issuing_authority": "الإدارة العامة للمرور",
            "traffic_points": random.randint(0, 18),
            "restrictions": random.choice(["لا يوجد", "نظارة طبية", "سماعة طبية", "مقعد متحرك"]),
        }

    @keyword("Generate Saudi Dependent")
    def generate_saudi_dependent(self, sponsor=None, relation=None, age=None):
        """Generates a dependent record linked to a citizen/resident sponsor.

        Arguments:
        - ``sponsor`` (default ``None``): Optional sponsor value; the default or a generated value is used when omitted.
        - ``relation`` (default ``None``): Optional relation value; the default or a generated value is used when omitted.
        - ``age`` (default ``None``): Optional age in years.

        Returns:
        Dictionary with keys: ``dependent_id``, ``sponsor_id``, ``sponsor_name``, ``name_ar``, ``gender``, ``gender_ar``, ``relation``, ``relation_en``, ``id_type``, ``id_number``, ``birth_date``, ``birth_date_hijri``, ``age``, ``is_child``, ``school_stage``, ``iqama_expiry_date``, ``sponsor_relation_document``, ``status``.

        Example:
        | ${result}= | Generate Saudi Dependent |
        """
        sponsor = sponsor or {}
        sponsor_name = sponsor.get("name_ar") or f"{random.choice(self.MALE_NAMES)} {random.choice(self.LAST_NAMES)[0]}"
        relations = [("ابن", "son"), ("ابنة", "daughter"), ("زوجة", "wife"), ("زوج", "husband")]
        rel_ar, rel_en = random.choice(relations)
        if relation:
            found = next((r for r in relations if relation in r), None)
            rel_ar, rel_en = found if found else (relation, relation)
        gender = "female" if rel_en in ("daughter", "wife") else "male"
        if rel_en == "son" and random.random() < 0.2:
            gender = "female"
        birth = self._birth_date(age=age, min_age=0, max_age=25 if rel_en in ("son", "daughter") else 55)
        is_child = rel_en in ("son", "daughter")
        id_type = "national_id" if sponsor.get("id_type", "national_id") == "national_id" else "iqama"
        id_number = self._build_id("1" if id_type == "national_id" else "2", birth.year)
        father_name = sponsor.get("last_name_ar") or (sponsor_name.split()[-1] if sponsor_name else random.choice(self.LAST_NAMES)[0])
        first_ar = random.choice(self.FEMALE_NAMES if gender == "female" else self.MALE_NAMES)
        name_ar = f"{first_ar} {sponsor_name.split()[0] if sponsor_name else ''} {father_name}".strip()
        return {
            "dependent_id": f"dep_{secrets.token_hex(4)}",
            "sponsor_id": sponsor.get("person_id"),
            "sponsor_name": sponsor_name,
            "name_ar": name_ar,
            "gender": gender,
            "gender_ar": "أنثى" if gender == "female" else "ذكر",
            "relation": rel_ar,
            "relation_en": rel_en,
            "id_type": id_type,
            "id_number": id_number,
            "birth_date": birth.isoformat(),
            "birth_date_hijri": self._hijri_text(birth),
            "age": self._age(birth),
            "is_child": is_child,
            "school_stage": random.choice(["روضة", "ابتدائي", "متوسط", "ثانوي", "جامعي"]) if is_child else None,
            "iqama_expiry_date": (date.today() + timedelta(days=random.randint(30, 720))).isoformat() if id_type == "iqama" else None,
            "sponsor_relation_document": f"DOC-{secrets.token_hex(4).upper()}",
            "status": random.choice(["active", "active", "active", "pending"]),
        }

    @keyword("Generate Saudi Household")
    def generate_saudi_household(self, head=None, dependents_count=None):
        """Generates a household with a citizen/resident head and dependents.

        Arguments:
        - ``head`` (default ``None``): Optional head value; the default or a generated value is used when omitted.
        - ``dependents_count`` (default ``None``): Optional number of dependents items; randomized when omitted.

        Returns:
        Dictionary with keys: ``household_id``, ``head``, ``head_name``, ``head_id_number``, ``city``, ``address``, ``dependents``, ``dependents_count``, ``total_members``, ``housing_type``, ``monthly_rent``, ``currency``, ``created_at``.

        Example:
        | ${result}= | Generate Saudi Household |
        """
        head = head or self.generate_saudi_citizen_profile(gender="male", age=random.randint(28, 55))
        count = int(dependents_count) if dependents_count is not None else random.randint(0, 5)
        dependents = [self.generate_saudi_dependent(head) for _ in range(count)]
        return {
            "household_id": f"hh_{secrets.token_hex(4)}",
            "head": head,
            "head_name": head.get("name_ar"),
            "head_id_number": head.get("national_id") or head.get("iqama_number"),
            "city": head.get("city"),
            "address": head.get("address"),
            "dependents": dependents,
            "dependents_count": len(dependents),
            "total_members": 1 + len(dependents),
            "housing_type": random.choice(["ملك", "إيجار", "سكن عائلي", "سكن حكومي"]),
            "monthly_rent": round(random.uniform(1500, 12000), 2) if random.random() < 0.5 else 0,
            "currency": "SAR",
            "created_at": (datetime.now() - timedelta(days=random.randint(1, 500))).date().isoformat(),
        }

    @keyword("Generate Saudi Emergency Contact")
    def generate_saudi_emergency_contact(self, name=None, relation=None, city=None):
        """Generates an emergency contact with Arabic name, phone and relation.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``relation`` (default ``None``): Optional relation value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.

        Returns:
        Dictionary with keys: ``contact_id``, ``name``, ``relation``, ``phone``, ``alternate_phone``, ``city``, ``city_en``, ``address``, ``priority``.

        Example:
        | ${result}= | Generate Saudi Emergency Contact |
        """
        relation = relation or random.choice(["الأب", "الأم", "الزوج", "الزوجة", "الأخ", "الأخت", "صديق"])
        city_info = self._city(city)
        return {
            "contact_id": f"emg_{secrets.token_hex(4)}",
            "name": name or f"{random.choice(self.MALE_NAMES)} {random.choice(self.LAST_NAMES)[0]}",
            "relation": relation,
            "phone": self._phone(),
            "alternate_phone": self._phone() if random.random() < 0.4 else None,
            "city": city_info[0],
            "city_en": city_info[1],
            "address": random.choice(self.DISTRICTS),
            "priority": random.choice([1, 2, 3]),
        }

    @keyword("Generate Saudi Person")
    def generate_saudi_person(self, person_type="citizen", **overrides):
        """Generates either a citizen or resident profile based on person_type.

        Arguments:
        - ``person_type`` (default ``'citizen'``): Optional person type override; a realistic value is chosen when omitted.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Saudi Person |
        """
        if str(person_type).strip().lower() in ("resident", "iqama", "مقيم", "إقامة"):
            record = self.generate_saudi_resident_profile(**overrides)
        else:
            record = self.generate_saudi_citizen_profile(**overrides)
        return record
