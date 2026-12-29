import random
import secrets
from datetime import date, datetime, timedelta, timezone

from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SaudiMoneyDataGenerator:
    """
    Robot Framework library for Saudi money/currency test data: SAR amounts,
    Arabic/English formatting, Arabic number-to-words, valid Saudi IBANs,
    banks, Mada/STC Pay payments, VAT invoices, salaries and SADAD bills.

    Examples:
    | ${amount}= | Generate SAR Amount | min_amount=10 | max_amount=5000 |
    | ${text}= | Convert SAR Amount To Arabic Words | 1250.75 |
    | ${iban}= | Generate Saudi IBAN | bank="الراجحي" |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    BANKS = [
        {"code": "80", "name_ar": "مصرف الراجحي", "name_en": "Al Rajhi Bank", "swift": "RJHISARI"},
        {"code": "10", "name_ar": "البنك الأهلي السعودي", "name_en": "Saudi National Bank", "swift": "NCBKSAJE"},
        {"code": "05", "name_ar": "مصرف الإنماء", "name_en": "Alinma Bank", "swift": "INMASARI"},
        {"code": "15", "name_ar": "بنك البلاد", "name_en": "Bank Albilad", "swift": "ALBISARI"},
        {"code": "45", "name_ar": "البنك السعودي للاستثمار", "name_en": "Saudi Investment Bank", "swift": "SIBCSARI"},
        {"code": "55", "name_ar": "البنك السعودي الفرنسي", "name_en": "Banque Saudi Fransi", "swift": "BSFRSARI"},
        {"code": "20", "name_ar": "البنك العربي الوطني", "name_en": "Arab National Bank", "swift": "ARNBSARI"},
        {"code": "90", "name_ar": "بنك الجزيرة", "name_en": "Bank AlJazira", "swift": "BJAZSAJE"},
        {"code": "65", "name_ar": "بنك ساب", "name_en": "SAB", "swift": "SABBSARI"},
    ]
    PAYMENT_METHODS = [
        ("مدى", "Mada"), ("Apple Pay", "Apple Pay"), ("STC Pay", "STC Pay"),
        ("سداد", "SADAD"), ("تحويل بنكي", "Bank Transfer"), ("نقداً", "Cash"),
        ("تابي", "Tabby"), ("تمارا", "Tamara"),
    ]
    PAYMENT_STATUSES = [
        ("ناجحة", "completed"), ("ناجحة", "completed"), ("قيد المعالجة", "processing"),
        ("معلقة", "pending"), ("فاشلة", "failed"), ("مستردة", "refunded"),
    ]
    CURRENCIES = {
        "USD": 0.2667, "EUR": 0.2450, "GBP": 0.2100, "AED": 0.9795,
        "KWD": 0.0819, "QAR": 0.9705, "BHD": 0.1005, "OMR": 0.1025,
        "JOD": 0.1890, "EGP": 12.95, "TRY": 8.65, "INR": 22.15,
        "PKR": 74.10, "CNY": 1.9300, "JPY": 39.80,
    }
    CITIES = ["الرياض", "جدة", "الدمام", "مكة المكرمة", "المدينة المنورة", "الخبر", "أبها", "تبوك"]
    ARABIC_DIGITS = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")

    ONES = [
        "", "واحد", "اثنان", "ثلاثة", "أربعة", "خمسة", "ستة", "سبعة", "ثمانية", "تسعة",
        "عشرة", "أحد عشر", "اثنا عشر", "ثلاثة عشر", "أربعة عشر", "خمسة عشر",
        "ستة عشر", "سبعة عشر", "ثمانية عشر", "تسعة عشر",
    ]
    TENS = ["", "", "عشرون", "ثلاثون", "أربعون", "خمسون", "ستون", "سبعون", "ثمانون", "تسعون"]
    HUNDREDS = [
        "", "مائة", "مائتان", "ثلاثمائة", "أربعمائة", "خمسمائة", "ستمائة", "سبعمائة", "ثمانمائة", "تسعمائة",
    ]

    @staticmethod
    def _now():
        return datetime.now(timezone(timedelta(hours=3))).replace(microsecond=0)

    @staticmethod
    def _iban_check(iban):
        value = str(iban).replace(" ", "").upper()
        if len(value) < 5:
            return False
        rearranged = value[4:] + value[:4]
        numeric = ""
        for char in rearranged:
            numeric += str(ord(char) - 55) if char.isalpha() else char
        return int(numeric) % 97 == 1

    @classmethod
    def _under_thousand(cls, number, feminine=False):
        number = int(number)
        if number == 0:
            return ""
        parts = []
        hundreds = number // 100
        rest = number % 100
        if hundreds:
            parts.append(cls.HUNDREDS[hundreds])
        if rest:
            if rest < 20:
                word = cls.ONES[rest]
                if feminine:
                    word = (
                        word.replace("واحد", "واحدة").replace("اثنان", "اثنتان")
                        .replace("ثلاثة", "ثلاث").replace("أربعة", "أربع")
                        .replace("خمسة", "خمس").replace("ستة", "ست")
                        .replace("سبعة", "سبع").replace("ثمانية", "ثمان")
                        .replace("تسعة", "تسع").replace("عشرة", "عشر")
                        .replace("أحد عشر", "إحدى عشرة").replace("اثنا عشر", "اثنتا عشرة")
                        .replace("ثلاثة عشر", "ثلاث عشرة").replace("أربعة عشر", "أربع عشرة")
                        .replace("خمسة عشر", "خمس عشرة").replace("ستة عشر", "ست عشرة")
                        .replace("سبعة عشر", "سبع عشرة").replace("ثمانية عشر", "ثماني عشرة")
                        .replace("تسعة عشر", "تسع عشرة")
                    )
                parts.append(word)
            else:
                tens = rest // 10
                ones = rest % 10
                if ones:
                    one_word = cls.ONES[ones]
                    if feminine:
                        one_word = (
                            one_word.replace("واحد", "واحدة").replace("اثنان", "اثنتان")
                            .replace("ثلاثة", "ثلاث").replace("أربعة", "أربع")
                            .replace("خمسة", "خمس").replace("ستة", "ست")
                            .replace("سبعة", "سبع").replace("ثمانية", "ثمان")
                            .replace("تسعة", "تسع")
                        )
                    parts.append(one_word + " و" + cls.TENS[tens])
                else:
                    parts.append(cls.TENS[tens])
        return " و".join(parts)

    @classmethod
    def _integer_to_arabic(cls, number):
        number = int(number)
        if number == 0:
            return "صفر"
        if number < 0:
            return "سالب " + cls._integer_to_arabic(abs(number))
        groups = []
        values = [
            (1000000000, "مليار", "ملياران", "مليارات", "ملياراً", False),
            (1000000, "مليون", "مليونان", "ملايين", "مليوناً", False),
            (1000, "ألف", "ألفان", "آلاف", "ألفاً", False),
        ]
        remainder = number
        for value, singular, dual, plural, accusative, feminine in values:
            if remainder >= value:
                count = remainder // value
                remainder %= value
                if count == 1:
                    groups.append(singular)
                elif count == 2:
                    groups.append(dual)
                elif 3 <= count <= 10:
                    groups.append(f"{cls._under_thousand(count, feminine)} {plural}")
                else:
                    groups.append(f"{cls._under_thousand(count, feminine)} {singular}")
        if remainder:
            groups.append(cls._under_thousand(remainder))
        return " و".join(group for group in groups if group)

    @keyword("Get Saudi Banks")
    def get_saudi_banks(self):
        """Returns the supported Saudi bank list with codes and SWIFT details.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Saudi Banks |
        """
        return [dict(bank) for bank in self.BANKS]

    @keyword("Get Supported Saudi Payment Methods")
    def get_supported_saudi_payment_methods(self):
        """Returns Arabic/English payment method names.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``name_ar``, ``name_en``.

        Example:
        | ${values}= | Get Supported Saudi Payment Methods |
        """
        return [{"name_ar": ar, "name_en": en} for ar, en in self.PAYMENT_METHODS]

    @keyword("Generate SAR Amount")
    def generate_sar_amount(self, min_amount=1, max_amount=10000, decimals=2):
        """Generates a random SAR amount and returns numeric and formatted forms.

        Arguments:
        - ``min_amount`` (default ``1``): Optional min amount override; calculated when omitted.
        - ``max_amount`` (default ``10000``): Optional max amount override; calculated when omitted.
        - ``decimals`` (default ``2``): Optional decimals value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``amount``, ``currency``, ``currency_ar``, ``formatted_en``, ``formatted_ar``, ``amount_halalas``, ``generated_at``.

        Example:
        | ${result}= | Generate SAR Amount |
        """
        low = float(min_amount)
        high = float(max_amount)
        if high < low:
            low, high = high, low
        amount = round(random.uniform(low, high), int(decimals))
        return {
            "amount": amount,
            "currency": "SAR",
            "currency_ar": "ريال سعودي",
            "formatted_en": f"{amount:,.2f} SAR",
            "formatted_ar": f"{self.convert_digits_to_arabic(f'{amount:,.2f}')} ر.س",
            "amount_halalas": int(round(amount * 100)),
            "generated_at": self._now().isoformat(),
        }

    @keyword("Format SAR Amount")
    def format_sar_amount(self, amount, locale="en", with_currency=True, use_arabic_digits=False):
        """Formats an amount in Saudi Riyal style for English or Arabic locales.

        Arguments:
        - ``amount`` (required): Optional claimed or transaction amount (SAR).
        - ``locale`` (default ``'en'``): Optional locale value; the default or a generated value is used when omitted.
        - ``with_currency`` (default ``True``): Boolean flag controlling with currency.
        - ``use_arabic_digits`` (default ``False``): Optional use arabic digits value; the default or a generated value is used when omitted.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Format SAR Amount | 100 |
        """
        value = float(amount)
        formatted = f"{value:,.2f}"
        if str(locale).strip().lower().startswith("ar"):
            text = self.convert_digits_to_arabic(formatted) if use_arabic_digits else formatted
            return f"{text} ر.س" if with_currency else text
        text = formatted.translate(self.ARABIC_DIGITS) if use_arabic_digits else formatted
        return f"{text} SAR" if with_currency else text

    @keyword("Convert Digits To Arabic")
    def convert_digits_to_arabic(self, value):
        """Converts Western digits to Arabic-Indic digits.

        Arguments:
        - ``value`` (required): Value to use or validate.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Convert Digits To Arabic | 42 |
        """
        return str(value).translate(self.ARABIC_DIGITS)

    @keyword("Convert SAR Amount To Arabic Words")
    def convert_sar_amount_to_arabic_words(self, amount, currency_name="ريال سعودي", subunit_name="هللة"):
        """Converts a SAR amount into formal Arabic words (riyals and halalas).

        Arguments:
        - ``amount`` (required): Optional claimed or transaction amount (SAR).
        - ``currency_name`` (default ``'ريال سعودي'``): Optional currency name override; a realistic value is chosen when omitted.
        - ``subunit_name`` (default ``'هللة'``): Optional subunit name override; a realistic value is chosen when omitted.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Convert SAR Amount To Arabic Words | 100 |
        """
        value = float(str(amount).replace(",", "").replace("ر.س", "").strip())
        sign = "سالب " if value < 0 else ""
        value = abs(value)
        riyals = int(value + 1e-9)
        halalas = int(round((value - riyals) * 100))
        if halalas == 100:
            riyals += 1
            halalas = 0
        words = f"{sign}{self._integer_to_arabic(riyals)} {currency_name}"
        if halalas:
            words += f" و{self._integer_to_arabic(halalas)} {subunit_name}"
        return words

    @keyword("Generate Saudi IBAN")
    def generate_saudi_iban(self, bank=None, account_number=None):
        """Generates a valid Saudi IBAN (SA + check digits + 2-digit bank code + 18 digits).

        Arguments:
        - ``bank`` (default ``None``): Optional bank value; the default or a generated value is used when omitted.
        - ``account_number`` (default ``None``): Optional account number value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``iban``, ``formatted``, ``bank_code``, ``bank_name_ar``, ``bank_name_en``, ``swift``, ``account_number``, ``country``, ``currency``, ``valid``.

        Example:
        | ${result}= | Generate Saudi IBAN |
        """
        if isinstance(bank, dict):
            bank_info = bank
        elif bank:
            found = next(
                (b for b in self.BANKS if bank in (b["code"], b["name_ar"], b["name_en"]) or str(bank) in b["name_ar"] or str(bank).lower() in b["name_en"].lower()),
                None,
            )
            bank_info = found or random.choice(self.BANKS)
        else:
            bank_info = random.choice(self.BANKS)
        account = str(account_number).strip() if account_number else "".join(random.choices("0123456789", k=18))
        account = "".join(ch for ch in account if ch.isdigit())[:18].zfill(18)
        bban = f"{bank_info['code']}{account}"
        numeric = bban + "2810" + "00"
        check = 98 - (int(numeric) % 97)
        iban = f"SA{check:02d}{bban}"
        return {
            "iban": iban,
            "formatted": " ".join(iban[i:i + 4] for i in range(0, len(iban), 4)),
            "bank_code": bank_info["code"],
            "bank_name_ar": bank_info["name_ar"],
            "bank_name_en": bank_info["name_en"],
            "swift": bank_info["swift"],
            "account_number": account,
            "country": "SA",
            "currency": "SAR",
            "valid": self._iban_check(iban),
        }

    @keyword("Validate Saudi IBAN")
    def validate_saudi_iban(self, iban):
        """Returns True when an IBAN is a structurally valid Saudi IBAN.

        Arguments:
        - ``iban`` (required): Iban value.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Validate Saudi IBAN | ${IBAN} |
        """
        value = str(iban).replace(" ", "").upper()
        return value.startswith("SA") and len(value) == 24 and value.isalnum() and self._iban_check(value)

    @keyword("Format Saudi IBAN")
    def format_saudi_iban(self, iban, group_size=4):
        """Formats an IBAN into groups separated by spaces.

        Arguments:
        - ``iban`` (required): Iban value.
        - ``group_size`` (default ``4``): Optional group size value; the default or a generated value is used when omitted.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Format Saudi IBAN | ${IBAN} |
        """
        value = str(iban).replace(" ", "").upper()
        size = max(1, int(group_size))
        return " ".join(value[i:i + size] for i in range(0, len(value), size))

    @keyword("Generate Saudi VAT Invoice")
    def generate_saudi_vat_invoice(self, items_count=None, seller_name=None, buyer_name=None, vat_rate=0.15):
        """Generates an Arabic/English ZATCA-style VAT invoice with 15% VAT.

        Arguments:
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``seller_name`` (default ``None``): Optional seller name override; a realistic value is chosen when omitted.
        - ``buyer_name`` (default ``None``): Optional buyer name override; a realistic value is chosen when omitted.
        - ``vat_rate`` (default ``0.15``): Optional vat rate value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``uuid``, ``seller_name``, ``seller_vat_number``, ``seller_cr``, ``buyer_name``, ``buyer_vat_number``, ``issue_date``, ``issue_datetime``, ``supply_date``, ``due_date``, ``items``, ``subtotal``, ``vat_rate``, ``vat_amount``, ``total``, ``total_arabic_words``, ``currency``, ``payment_method``, ``status``, ``qr_code_payload``.

        Example:
        | ${result}= | Generate Saudi VAT Invoice |
        """
        item_pool = [
            ("خدمات استشارية", "Consulting Services"), ("اشتراك برمجي سنوي", "Annual Software Subscription"),
            ("تطوير موقع إلكتروني", "Website Development"), ("أجهزة حاسوب محمولة", "Laptop Computers"),
            ("خدمة دعم فني", "Technical Support"), ("تدريب احترافي", "Professional Training"),
            ("ترخيص نظام إدارة", "Management System License"), ("دعم سحابي شهري", "Monthly Cloud Hosting"),
        ]
        count = int(items_count) if items_count is not None else random.randint(1, 5)
        items = []
        subtotal = 0.0
        for _ in range(count):
            name_ar, name_en = random.choice(item_pool)
            qty = random.randint(1, 5)
            unit_price = round(random.uniform(100, 5000), 2)
            line_total = round(qty * unit_price, 2)
            subtotal += line_total
            items.append({
                "description_ar": name_ar,
                "description_en": name_en,
                "quantity": qty,
                "unit_price": unit_price,
                "line_total": line_total,
                "currency": "SAR",
            })
        subtotal = round(subtotal, 2)
        vat = round(subtotal * float(vat_rate), 2)
        total = round(subtotal + vat, 2)
        now = self._now()
        return {
            "invoice_id": f"inv_{secrets.token_hex(4)}",
            "invoice_number": f"INV-{now.year}-{random.randint(10000, 99999)}",
            "uuid": f"{secrets.token_hex(4)}-{secrets.token_hex(2)}-{secrets.token_hex(2)}-{secrets.token_hex(2)}-{secrets.token_hex(6)}",
            "seller_name": seller_name or random.choice(["شركة النور للتقنية", "مؤسسة الرياض للتجارة", "شركة الخليج للاستشارات"]),
            "seller_vat_number": f"3{''.join(random.choices('0123456789', k=12))}03",
            "seller_cr": f"{random.choice(['1010', '4030', '2050'])}{random.randint(100000, 999999)}",
            "buyer_name": buyer_name or random.choice(["شركة الأفق للاستثمار", "مؤسسة الصحراء للمقاولات", "شركة المستقبل الرقمي"]),
            "buyer_vat_number": f"3{''.join(random.choices('0123456789', k=12))}03",
            "issue_date": now.date().isoformat(),
            "issue_datetime": now.isoformat(),
            "supply_date": now.date().isoformat(),
            "due_date": (now.date() + timedelta(days=random.choice([7, 14, 30]))).isoformat(),
            "items": items,
            "subtotal": subtotal,
            "vat_rate": float(vat_rate),
            "vat_amount": vat,
            "total": total,
            "total_arabic_words": self.convert_sar_amount_to_arabic_words(total),
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS)[0],
            "status": random.choice(["مسدودة", "غير مسدودة", "جزئية", "متأخرة"]),
            "qr_code_payload": f"ZATCA-PHASE2|{random.randint(100000, 999999)}",
        }

    @keyword("Generate Saudi Payment Transaction")
    def generate_saudi_payment_transaction(
        self,
        amount=None,
        method=None,
        status=None,
        currency="SAR",
        bank=None,
    ):
        """Generates a Saudi payment transaction with auth code, fees and Arabic labels.

        Arguments:
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``method`` (default ``None``): Optional method value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``currency`` (default ``'SAR'``): ISO currency code override (for example ``SAR``).
        - ``bank`` (default ``None``): Optional bank value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``transaction_id``, ``reference_number``, ``amount``, ``currency``, ``amount_formatted``, ``payment_method``, ``payment_method_en``, ``status``, ``status_en``, ``authorization_code``, ``fee``, ``net_amount``, ``merchant``, ``city``, ``iban``, ``bank_name``, ``card_last4``, ``created_at``, ``days_until_settlement``.

        Example:
        | ${result}= | Generate Saudi Payment Transaction |
        """
        amount_value = round(float(amount), 2) if amount is not None else round(random.uniform(5, 8000), 2)
        if method:
            found = next((m for m in self.PAYMENT_METHODS if method in m or str(method).lower() in m[1].lower()), None)
            method_ar, method_en = found if found else (method, method)
        else:
            method_ar, method_en = random.choice(self.PAYMENT_METHODS)
        if status:
            found = next((s for s in self.PAYMENT_STATUSES if status in s or str(status).lower() == s[1]), None)
            status_ar, status_en = found if found else (status, status)
        else:
            status_ar, status_en = random.choice(self.PAYMENT_STATUSES)
        iban_info = self.generate_saudi_iban(bank) if method_en in ("Mada", "Bank Transfer") else None
        fee = 0.0 if method_en in ("Mada", "Apple Pay", "STC Pay", "Cash", "SADAD") else round(amount_value * 0.01, 2)
        return {
            "transaction_id": f"txn_{secrets.token_hex(6)}",
            "reference_number": f"PAY-{secrets.token_hex(5).upper()}",
            "amount": amount_value,
            "currency": currency,
            "amount_formatted": self.format_sar_amount(amount_value, locale="ar" if currency == "SAR" else "en", use_arabic_digits=currency == "SAR"),
            "payment_method": method_ar,
            "payment_method_en": method_en,
            "status": status_ar,
            "status_en": status_en,
            "authorization_code": f"{secrets.token_hex(3).upper()}" if status_en == "completed" else None,
            "fee": fee,
            "net_amount": round(amount_value - fee, 2),
            "merchant": random.choice(["متجر الرياض الإلكتروني", "شركة الخليج للخدمات", "منصة سلة", "أساس للتجارة"]),
            "city": random.choice(self.CITIES),
            "iban": iban_info["iban"] if iban_info else None,
            "bank_name": iban_info["bank_name_ar"] if iban_info else None,
            "card_last4": f"{random.randint(1000, 9999)}",
            "created_at": self._now().isoformat(),
            "days_until_settlement": random.choice([0, 1, 2, 3, 7]),
        }

    @keyword("Generate Saudi Salary Breakdown")
    def generate_saudi_salary_breakdown(
        self,
        basic_salary=None,
        housing_allowance_percent=25,
        transport_allowance=None,
        other_allowances=None,
        deductions=None,
    ):
        """Generates a Saudi salary slip with housing, transport, GOSI and net pay in SAR.

        Arguments:
        - ``basic_salary`` (default ``None``): Optional basic salary value; the default or a generated value is used when omitted.
        - ``housing_allowance_percent`` (default ``25``): Optional housing allowance percent value; the default or a generated value is used when omitted.
        - ``transport_allowance`` (default ``None``): Optional transport allowance value; the default or a generated value is used when omitted.
        - ``other_allowances`` (default ``None``): Optional other allowances value; the default or a generated value is used when omitted.
        - ``deductions`` (default ``None``): Optional deductions value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``salary_slip_id``, ``period``, ``period_start``, ``period_end``, ``basic_salary``, ``housing_allowance``, ``transport_allowance``, ``other_allowances``, ``gross_salary``, ``gross_arabic_words``, ``gosi_base``, ``employee_gosi``, ``other_deductions``, ``total_deductions``, ``net_salary``, ``net_arabic_words``, ``currency``, ``payment_method``, ``city``.

        Example:
        | ${result}= | Generate Saudi Salary Breakdown |
        """
        basic = round(float(basic_salary), 2) if basic_salary is not None else round(random.uniform(4000, 40000), 2)
        housing = round(basic * float(housing_allowance_percent) / 100.0, 2)
        transport = round(float(transport_allowance), 2) if transport_allowance is not None else round(random.choice([0, 300, 500, 800, basic * 0.1]), 2)
        other = round(float(other_allowances), 2) if other_allowances is not None else round(random.choice([0, 0, 500, 1000, 1500]), 2)
        gross = round(basic + housing + transport + other, 2)
        # GOSI: Saudi employee share 9.75% (9% pension + 0.75% SANED) on basic+housing.
        gosi_base = min(basic + housing, 45000.0)
        gosi = round(gosi_base * 0.0975, 2)
        other_deductions = round(float(deductions), 2) if deductions is not None else round(random.choice([0, 0, 100, 250, 500]), 2)
        total_deductions = round(gosi + other_deductions, 2)
        net = round(gross - total_deductions, 2)
        today = date.today()
        return {
            "salary_slip_id": f"sal_{secrets.token_hex(4)}",
            "period": f"{today.year}-{today.month:02d}",
            "period_start": today.replace(day=1).isoformat(),
            "period_end": ((today.replace(day=28) + timedelta(days=4)).replace(day=1) - timedelta(days=1)).isoformat(),
            "basic_salary": basic,
            "housing_allowance": housing,
            "transport_allowance": transport,
            "other_allowances": other,
            "gross_salary": gross,
            "gross_arabic_words": self.convert_sar_amount_to_arabic_words(gross),
            "gosi_base": gosi_base,
            "employee_gosi": gosi,
            "other_deductions": other_deductions,
            "total_deductions": total_deductions,
            "net_salary": net,
            "net_arabic_words": self.convert_sar_amount_to_arabic_words(net),
            "currency": "SAR",
            "payment_method": random.choice(["تحويل بنكي", "تحويل بنكي", "شيك"]),
            "city": random.choice(self.CITIES),
        }

    @keyword("Generate SADAD Bill")
    def generate_sadad_bill(self, biller_code=None, amount=None, customer_number=None, due_days=None, biller=None):
        """Generates a SADAD bill with biller code, due date and Arabic labels.

        Arguments:
        - ``biller_code`` (default ``None``): Optional biller code value; the default or a generated value is used when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``customer_number`` (default ``None``): Optional customer number value; the default or a generated value is used when omitted.
        - ``due_days`` (default ``None``): Optional day offset/value for due days; derived from today when omitted.
        - ``biller`` (default ``None``): Optional biller value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``bill_id``, ``biller_name``, ``biller_name_en``, ``biller_code``, ``service_number``, ``invoice_number``, ``amount``, ``amount_arabic_words``, ``currency``, ``issue_date``, ``due_date``, ``days_until_due``, ``status``, ``payment_reference``, ``late_fee``, ``created_at``.

        Example:
        | ${result}= | Generate SADAD Bill |
        """
        billers = [
            ("الشركة السعودية للكهرباء", "01", "Electricity"),
            ("شركة المياه الوطنية", "02", "Water"),
            ("الاتصالات السعودية", "03", "Telecom"),
            ("وزارة الداخلية - المخالفات", "04", "Traffic Fines"),
            ("الجامعة السعودية الإلكترونية", "05", "Education"),
            ("مستشفى الملك فيصل التخصصي", "06", "Healthcare"),
        ]
        selected = random.choice(billers) if not biller else next((b for b in billers if biller in b[0] or str(biller).lower() in b[2].lower()), (biller, biller_code or "99", "Other"))
        code = str(biller_code) if biller_code else selected[1]
        amount_value = round(float(amount), 2) if amount is not None else round(random.uniform(20, 5000), 2)
        days = int(due_days) if due_days is not None else random.choice([3, 7, 14, 30])
        due = date.today() + timedelta(days=days)
        return {
            "bill_id": f"bill_{secrets.token_hex(5)}",
            "biller_name": selected[0],
            "biller_name_en": selected[2],
            "biller_code": code,
            "service_number": customer_number or f"{''.join(random.choices('0123456789', k=10))}",
            "invoice_number": f"{random.randint(100000000, 999999999)}",
            "amount": amount_value,
            "amount_arabic_words": self.convert_sar_amount_to_arabic_words(amount_value),
            "currency": "SAR",
            "issue_date": date.today().isoformat(),
            "due_date": due.isoformat(),
            "days_until_due": days,
            "status": "مدفوع" if days < 0 else random.choice(["غير مدفوع", "غير مدفوع", "مدفوع", "جزئي"]),
            "payment_reference": f"SADAD-{secrets.token_hex(4).upper()}",
            "late_fee": round(amount_value * 0.02, 2) if days < 0 else 0.0,
            "created_at": self._now().isoformat(),
        }

    @keyword("Generate Currency Exchange Rate")
    def generate_currency_exchange_rate(self, target_currency="USD", base_currency="SAR", variation_percent=2.0):
        """Generates a dynamic SAR exchange rate with buy/sell spread.

        Arguments:
        - ``target_currency`` (default ``'USD'``): Optional target currency value; the default or a generated value is used when omitted.
        - ``base_currency`` (default ``'SAR'``): Optional base currency value; the default or a generated value is used when omitted.
        - ``variation_percent`` (default ``2.0``): Optional variation percent value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``base_currency``, ``target_currency``, ``rate``, ``buy_rate``, ``sell_rate``, ``spread``, ``updated_at``, ``source``.

        Example:
        | ${result}= | Generate Currency Exchange Rate |
        """
        target = str(target_currency).strip().upper()
        base = str(base_currency).strip().upper()
        if target == "SAR" and base == "SAR":
            rate = 1.0
        elif base == "SAR" and target in self.CURRENCIES:
            rate = self.CURRENCIES[target]
        elif target == "SAR" and base in self.CURRENCIES:
            rate = 1.0 / self.CURRENCIES[base]
        else:
            base_rate = self.CURRENCIES.get(base, 1.0)
            target_rate = self.CURRENCIES.get(target, 1.0)
            rate = target_rate / base_rate
        variation = max(0.0, float(variation_percent)) / 100.0
        rate = round(rate * (1 + random.uniform(-variation, variation)), 6)
        buy = round(rate * 0.995, 6)
        sell = round(rate * 1.005, 6)
        return {
            "base_currency": base,
            "target_currency": target,
            "rate": rate,
            "buy_rate": buy,
            "sell_rate": sell,
            "spread": round(sell - buy, 6),
            "updated_at": self._now().isoformat(),
            "source": "Saudi Central Bank (SAMA) - simulated",
        }
