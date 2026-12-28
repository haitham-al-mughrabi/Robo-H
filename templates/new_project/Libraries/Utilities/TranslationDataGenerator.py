import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class TranslationDataGenerator:
    """
    Robot Framework library for translation/localization test data: projects,
    jobs, localization strings, glossary terms, translator profiles, QA reviews
    and translation memory matches.

    Examples:
    | ${project}= | Generate Translation Project | source_language="ar" | target_language="en" |
    | ${job}= | Generate Translation Job | project=${project} |
    | ${string}= | Generate Localization String | locale="ar-SA" |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    LANGUAGES = [
        ("ar", "Arabic", "العربية", "rtl"), ("en", "English", "English", "ltr"),
        ("fr", "French", "Français", "ltr"), ("es", "Spanish", "Español", "ltr"),
        ("de", "German", "Deutsch", "ltr"), ("tr", "Turkish", "Türkçe", "ltr"),
        ("ur", "Urdu", "اردو", "rtl"), ("fa", "Persian", "فارسی", "rtl"),
        ("zh", "Chinese", "中文", "ltr"), ("ja", "Japanese", "日本語", "ltr"),
    ]
    DOMAINS = ["E-commerce", "Government", "Healthcare", "Finance", "Legal", "Technical", "Marketing", "Gaming", "Education", "Travel"]
    CONTENT_TYPES = ["UI String", "Website Page", "Mobile App", "Legal Document", "Marketing Copy", "Help Article", "Email Template", "Subtitle", "User Manual"]
    JOB_STATUSES = ["new", "assigned", "in_progress", "translated", "reviewed", "approved", "rejected", "delivered"]
    PART_OF_SPEECH = ["noun", "verb", "adjective", "adverb", "phrase", "acronym", "proper noun"]
    CERTIFICATIONS = ["ATA Certified", "CIOL Member", "ProZ Verified", "ISO 17100", "Legal Translation Certified", "Medical Translation Certified", "Saudi Ministry of Justice Approved"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Cairo", "Amman", "Dubai", "London", "Paris", "Berlin", "Istanbul", "Karachi", "Manila"]

    SAMPLE_TEXTS = [
        ("Welcome to our platform", "مرحباً بكم في منصتنا", "Bienvenue sur notre plateforme"),
        ("Please enter your email address", "يرجى إدخال بريدك الإلكتروني", "Veuillez saisir votre adresse e-mail"),
        ("Payment completed successfully", "تمت عملية الدفع بنجاح", "Paiement effectué avec succès"),
        ("Your order has been shipped", "تم شحن طلبك", "Votre commande a été expédiée"),
        ("Reset your password", "إعادة تعيين كلمة المرور", "Réinitialiser votre mot de passe"),
        ("Terms and Conditions", "الشروط والأحكام", "Conditions générales"),
        ("Save changes", "حفظ التغييرات", "Enregistrer les modifications"),
        ("Are you sure you want to continue?", "هل أنت متأكد أنك تريد المتابعة؟", "Êtes-vous sûr de vouloir continuer ?"),
        ("Customer support", "خدمة العملاء", "Service client"),
        ("Download invoice", "تنزيل الفاتورة", "Télécharger la facture"),
    ]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _language(code_or_name=None):
        if code_or_name:
            key = str(code_or_name).strip().lower()
            found = next((lang for lang in TranslationDataGenerator.LANGUAGES if key in (lang[0], lang[1].lower(), lang[2].lower())), None)
            if found:
                return found
            return (key, key, key, "rtl" if key in ("ar", "he", "ur", "fa") else "ltr")
        return random.choice(TranslationDataGenerator.LANGUAGES)

    @keyword("Get Supported Languages")
    def get_supported_languages(self):
        """Returns supported languages with code, English/Arabic names and direction.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``code``, ``name_en``, ``name_native``, ``direction``.

        Example:
        | ${values}= | Get Supported Languages |
        """
        return [
            {"code": code, "name_en": en, "name_native": native, "direction": direction}
            for code, en, native, direction in self.LANGUAGES
        ]

    @keyword("Get Translation Content Types")
    def get_translation_content_types(self):
        """Returns supported translation content types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Translation Content Types |
        """
        return list(self.CONTENT_TYPES)

    @keyword("Generate Translation Project")
    def generate_translation_project(
        self,
        client_name=None,
        source_language=None,
        target_language=None,
        word_count=None,
        domain=None,
        status=None,
    ):
        """Generates a translation project with language pair, budget, deadline and team.

        Arguments:
        - ``client_name`` (default ``None``): Optional client name override; a realistic value is chosen when omitted.
        - ``source_language`` (default ``None``): Optional source language value; the default or a generated value is used when omitted.
        - ``target_language`` (default ``None``): Optional target language value; the default or a generated value is used when omitted.
        - ``word_count`` (default ``None``): Optional number of word items; randomized when omitted.
        - ``domain`` (default ``None``): Optional domain value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``project_id``, ``project_number``, ``name``, ``client_name``, ``source_language``, ``source_language_name``, ``target_language``, ``target_language_name``, ``direction``, ``domain``, ``content_type``, ``word_count``, ``rate_per_word``, ``total_cost``, ``currency``, ``rush``, ``machine_translation_allowed``, ``start_date``, ``deadline``, ``days_remaining``, ``progress_percent``, ``project_manager``, ``translator_count``, ``reviewer_count``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Translation Project |
        """
        source = self._language(source_language)
        target = self._language(target_language)
        if target[0] == source[0]:
            target = next(lang for lang in self.LANGUAGES if lang[0] != source[0])
        words = int(word_count) if word_count is not None else random.choice([500, 1500, 5000, 12000, 35000, 80000, 150000])
        rate = round(random.uniform(0.08, 0.45), 2)
        total = round(words * rate, 2)
        domain = domain or random.choice(self.DOMAINS)
        start = date.today() - timedelta(days=random.randint(0, 20))
        deadline = date.today() + timedelta(days=random.choice([2, 5, 7, 14, 30, 60]))
        return {
            "project_id": f"tp_{secrets.token_hex(5)}",
            "project_number": f"TR-{date.today().year}-{random.randint(10000, 99999)}",
            "name": f"{domain} Localization - {source[1]} to {target[1]}",
            "client_name": client_name or random.choice(["Al Noor Tech", "Saudi Digital Services", "Gulf Commerce", "Global Health Corp", "Riyadh Media Group"]),
            "source_language": source[0],
            "source_language_name": source[1],
            "target_language": target[0],
            "target_language_name": target[1],
            "direction": target[3],
            "domain": domain,
            "content_type": random.choice(self.CONTENT_TYPES),
            "word_count": words,
            "rate_per_word": rate,
            "total_cost": total,
            "currency": random.choice(["SAR", "USD", "EUR"]),
            "rush": random.choice([False, False, True]),
            "machine_translation_allowed": random.choice([True, False]),
            "start_date": start.isoformat(),
            "deadline": deadline.isoformat(),
            "days_remaining": (deadline - date.today()).days,
            "progress_percent": random.choice([0, 0, 15, 40, 65, 85, 100]),
            "project_manager": f"pm_{secrets.token_hex(3)}",
            "translator_count": random.randint(1, 8),
            "reviewer_count": random.randint(1, 3),
            "status": status or random.choice(["new", "in_progress", "in_progress", "review", "completed", "completed", "on_hold"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 30))),
        }

    @keyword("Generate Translation Job")
    def generate_translation_job(self, project=None, source_text=None, target_text=None, target_language=None, status=None):
        """Generates a translation job/segment with source and target text.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``source_text`` (default ``None``): Optional source text override; generated when omitted.
        - ``target_text`` (default ``None``): Optional target text override; generated when omitted.
        - ``target_language`` (default ``None``): Optional target language value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``job_id``, ``job_number``, ``project_id``, ``project_number``, ``segment_id``, ``source_language``, ``target_language``, ``source_text``, ``target_text``, ``word_count``, ``character_count``, ``content_type``, ``domain``, ``translator``, ``reviewer``, ``match_percent``, ``status``, ``qa_score``, ``created_at``, ``due_at``, ``notes``.

        Example:
        | ${result}= | Generate Translation Job |
        """
        project = project or self.generate_translation_project()
        source = project.get("source_language", "en")
        target = target_language or project.get("target_language", "ar")
        if source_text:
            source_text_value = source_text
            target_text_value = target_text or f"[{target}] {source_text}"
        elif target_text:
            source_text_value = random.choice(self.SAMPLE_TEXTS)[0]
            target_text_value = target_text
        else:
            if target == "ar":
                sample = random.choice(self.SAMPLE_TEXTS)
                source_text_value, target_text_value = sample[0], sample[1]
            elif target == "fr":
                sample = random.choice(self.SAMPLE_TEXTS)
                source_text_value, target_text_value = sample[0], sample[2]
            else:
                sample = random.choice(self.SAMPLE_TEXTS)
                source_text_value = sample[0]
                target_text_value = f"[{target}] {sample[0]}"
        if target_language and target_language == "ar" and not target_text:
            target_text_value = random.choice(self.SAMPLE_TEXTS)[1]
        while len(source_text_value) > 300:
            source_text_value = source_text_value[:300]
        words = len(source_text_value.split())
        return {
            "job_id": f"tj_{secrets.token_hex(5)}",
            "job_number": f"JOB-{random.randint(100000, 999999)}",
            "project_id": project.get("project_id"),
            "project_number": project.get("project_number"),
            "segment_id": f"seg_{secrets.token_hex(4)}",
            "source_language": source,
            "target_language": target,
            "source_text": source_text_value,
            "target_text": target_text_value,
            "word_count": words,
            "character_count": len(source_text_value),
            "content_type": project.get("content_type", random.choice(self.CONTENT_TYPES)),
            "domain": project.get("domain", random.choice(self.DOMAINS)),
            "translator": f"trl_{secrets.token_hex(3)}" if random.random() < 0.8 else None,
            "reviewer": f"rev_{secrets.token_hex(3)}" if random.random() < 0.5 else None,
            "match_percent": random.choice([0, 0, 55, 75, 85, 95, 100]),
            "status": status or random.choice(self.JOB_STATUSES),
            "qa_score": round(random.uniform(70, 100), 1) if random.random() < 0.6 else None,
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 15))),
            "due_at": self._iso(self._now() + timedelta(days=random.randint(1, 14))),
            "notes": random.choice(["", "Use formal tone", "Keep brand name untranslated", "Avoid literal translation", "Check glossary terms"]),
        }

    @keyword("Generate Localization String")
    def generate_localization_string(self, locale="ar-SA", key=None, source_text=None, translated_text=None, status=None):
        """Generates a localization key/string record with plural/context metadata.

        Arguments:
        - ``locale`` (default ``'ar-SA'``): Optional locale value; the default or a generated value is used when omitted.
        - ``key`` (default ``None``): Key or identifier value.
        - ``source_text`` (default ``None``): Optional source text override; generated when omitted.
        - ``translated_text`` (default ``None``): Optional translated text override; generated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``string_id``, ``key``, ``locale``, ``source_text``, ``translated_text``, ``context``, ``max_length``, ``plural_form``, ``placeholder_tokens``, ``is_rtl``, ``status``, ``updated_by``, ``updated_at``.

        Example:
        | ${result}= | Generate Localization String |
        """
        locale = locale or random.choice(["ar-SA", "en-US", "fr-FR", "es-ES", "de-DE", "tr-TR"])
        source = source_text or random.choice(self.SAMPLE_TEXTS)[0]
        if translated_text:
            target = translated_text
        elif str(locale).lower().startswith("ar"):
            target = random.choice(self.SAMPLE_TEXTS)[1]
        elif str(locale).lower().startswith("fr"):
            target = random.choice(self.SAMPLE_TEXTS)[2]
        else:
            target = f"[{locale}] {source}"
        key = key or f"{random.choice(['common', 'auth', 'checkout', 'profile', 'dashboard', 'errors', 'nav'])}.{random.choice(['title', 'subtitle', 'button', 'label', 'message', 'error', 'placeholder'])}"
        return {
            "string_id": f"loc_{secrets.token_hex(4)}",
            "key": key,
            "locale": locale,
            "source_text": source,
            "translated_text": target,
            "context": random.choice(["Button label", "Page heading", "Form placeholder", "Error message", "Notification", "Email body", "Menu item"]),
            "max_length": random.choice([12, 20, 30, 50, 80, 120, None]),
            "plural_form": random.choice(["one", "other", "zero", "two", "few", "many", None]),
            "placeholder_tokens": [token.strip("{}") for token in __import__("re").findall(r"\{[^}]+\}", source)],
            "is_rtl": str(locale).lower().startswith(("ar", "ur", "fa", "he")),
            "status": status or random.choice(["draft", "translated", "translated", "reviewed", "approved", "needs_update"]),
            "updated_by": f"user_{secrets.token_hex(3)}",
            "updated_at": self._iso(self._now() - timedelta(hours=random.randint(1, 720))),
        }

    @keyword("Generate Glossary Term")
    def generate_glossary_term(self, source_term=None, target_term=None, source_language="en", target_language="ar", domain=None):
        """Generates a bilingual glossary term with definition, usage and approval.

        Arguments:
        - ``source_term`` (default ``None``): Optional source term value; the default or a generated value is used when omitted.
        - ``target_term`` (default ``None``): Optional target term value; the default or a generated value is used when omitted.
        - ``source_language`` (default ``'en'``): Optional source language value; the default or a generated value is used when omitted.
        - ``target_language`` (default ``'ar'``): Optional target language value; the default or a generated value is used when omitted.
        - ``domain`` (default ``None``): Optional domain value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``term_id``, ``source_term``, ``target_term``, ``source_language``, ``target_language``, ``domain``, ``definition``, ``part_of_speech``, ``do_not_translate``, ``case_sensitive``, ``usage_note``, ``approved``, ``approved_by``, ``created_at``, ``updated_at``.

        Example:
        | ${result}= | Generate Glossary Term |
        """
        source_term = source_term or random.choice(["Dashboard", "Invoice", "Order", "Customer", "Subscription", "Refund", "Account", "Payment", "Warranty", "Delivery"])
        target_term = target_term or {
            "ar": "لوحة التحكم" if source_term == "Dashboard" else "فاتورة" if source_term == "Invoice" else f"مصطلح {source_term}",
            "fr": f"Terme {source_term}",
        }.get(str(target_language).lower(), f"[{target_language}] {source_term}")
        return {
            "term_id": f"glo_{secrets.token_hex(4)}",
            "source_term": source_term,
            "target_term": target_term,
            "source_language": source_language,
            "target_language": target_language,
            "domain": domain or random.choice(self.DOMAINS),
            "definition": f"A standardized translation for '{source_term}' used in {domain or 'product'} content.",
            "part_of_speech": random.choice(self.PART_OF_SPEECH),
            "do_not_translate": random.choice([False, False, False, True]),
            "case_sensitive": random.choice([True, False]),
            "usage_note": random.choice(["", "Use consistently across UI", "Capitalize in headings", "Forbidden in legal texts", "Approved by client"]),
            "approved": random.choice([True, True, False]),
            "approved_by": f"linguist_{secrets.token_hex(3)}" if random.random() < 0.7 else None,
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 365))),
            "updated_at": self._iso(self._now() - timedelta(days=random.randint(0, 60))),
        }

    @keyword("Generate Translator Profile")
    def generate_translator_profile(self, name=None, source_language=None, target_language=None, specialization=None):
        """Generates a freelance translator profile with language pairs, rate and rating.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``source_language`` (default ``None``): Optional source language value; the default or a generated value is used when omitted.
        - ``target_language`` (default ``None``): Optional target language value; the default or a generated value is used when omitted.
        - ``specialization`` (default ``None``): Optional specialization value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``translator_id``, ``name``, ``email``, ``phone``, ``country``, ``source_languages``, ``target_languages``, ``language_pairs``, ``specialization``, ``rate_per_word``, ``currency``, ``years_experience``, ``rating``, ``completed_projects``, ``on_time_delivery_percent``, ``certifications``, ``software``, ``availability``, ``native_language``, ``profile_created_at``.

        Example:
        | ${result}= | Generate Translator Profile |
        """
        source = self._language(source_language)
        target = self._language(target_language)
        if target[0] == source[0]:
            target = next(lang for lang in self.LANGUAGES if lang[0] != source[0])
        first = random.choice(["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Yousef", "Mariam", "Faisal", "Huda"])
        last = random.choice(["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Hassan", "Mansour", "Saleh"])
        return {
            "translator_id": f"trl_{secrets.token_hex(4)}",
            "name": name or f"{first} {last}",
            "email": f"translator_{secrets.token_hex(3)}@example.com",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "country": random.choice(self.CITIES),
            "source_languages": [source[0]],
            "target_languages": [target[0]],
            "language_pairs": [f"{source[0]}>{target[0]}"],
            "specialization": specialization or random.sample(self.DOMAINS, k=random.randint(1, 3)),
            "rate_per_word": round(random.uniform(0.06, 0.40), 2),
            "currency": random.choice(["USD", "SAR", "EUR"]),
            "years_experience": random.randint(1, 25),
            "rating": round(random.uniform(3.5, 5.0), 1),
            "completed_projects": random.randint(5, 500),
            "on_time_delivery_percent": round(random.uniform(82, 100), 1),
            "certifications": random.sample(self.CERTIFICATIONS, k=random.randint(0, 3)),
            "software": random.sample(["Trados Studio", "MemoQ", "Memsource", "Wordfast", "MateCat", "Xbench"], k=random.randint(1, 4)),
            "availability": random.choice(["available", "available", "busy", "on_vacation", "unavailable"]),
            "native_language": source[0],
            "profile_created_at": (date.today() - timedelta(days=random.randint(30, 2000))).isoformat(),
        }

    @keyword("Generate Translation QA Review")
    def generate_translation_qa_review(self, job=None, project=None, reviewer=None, status=None):
        """Generates a translation QA review with accuracy/style/terminology scores and errors.

        Arguments:
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``reviewer`` (default ``None``): Optional reviewer value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``review_id``, ``review_number``, ``project_id``, ``job_id``, ``segment_id``, ``source_text``, ``target_text``, ``reviewer``, ``accuracy_score``, ``terminology_score``, ``style_score``, ``overall_score``, ``errors``, ``errors_count``, ``critical_errors``, ``passed``, ``status``, ``reviewed_at``, ``duration_minutes``.

        Example:
        | ${result}= | Generate Translation QA Review |
        """
        project = project or self.generate_translation_project()
        job = job or self.generate_translation_job(project=project)
        error_categories = ["Accuracy", "Terminology", "Grammar", "Spelling", "Style", "Formatting", "Omission", "Addition", "Locale"]
        errors = []
        for _ in range(random.randint(0, 4)):
            errors.append({
                "category": random.choice(error_categories),
                "severity": random.choice(["minor", "minor", "major", "critical"]),
                "source_segment": job.get("source_text"),
                "suggested_fix": random.choice(["Use approved glossary term", "Rephrase for natural style", "Fix punctuation", "Keep placeholder unchanged", "Restore omitted clause"]),
            })
        accuracy = round(random.uniform(75, 100), 1)
        terminology = round(random.uniform(75, 100), 1)
        style = round(random.uniform(70, 100), 1)
        overall = round((accuracy + terminology + style) / 3.0, 1)
        return {
            "review_id": f"qa_{secrets.token_hex(4)}",
            "review_number": f"QA-{random.randint(100000, 999999)}",
            "project_id": project.get("project_id"),
            "job_id": job.get("job_id"),
            "segment_id": job.get("segment_id"),
            "source_text": job.get("source_text"),
            "target_text": job.get("target_text"),
            "reviewer": reviewer or f"rev_{secrets.token_hex(3)}",
            "accuracy_score": accuracy,
            "terminology_score": terminology,
            "style_score": style,
            "overall_score": overall,
            "errors": errors,
            "errors_count": len(errors),
            "critical_errors": sum(1 for error in errors if error["severity"] == "critical"),
            "passed": overall >= 85 and all(error["severity"] != "critical" for error in errors),
            "status": status or random.choice(["completed", "completed", "pending_review", "rework_required"]),
            "reviewed_at": self._iso(self._now() - timedelta(hours=random.randint(1, 120))),
            "duration_minutes": random.randint(5, 60),
        }

    @keyword("Generate Translation Memory Match")
    def generate_translation_memory_match(self, source_text=None, source_language="en", target_language="ar", match_percent=None):
        """Generates a translation memory match pair with similarity score and usage metadata.

        Arguments:
        - ``source_text`` (default ``None``): Optional source text override; generated when omitted.
        - ``source_language`` (default ``'en'``): Optional source language value; the default or a generated value is used when omitted.
        - ``target_language`` (default ``'ar'``): Optional target language value; the default or a generated value is used when omitted.
        - ``match_percent`` (default ``None``): Optional match percent value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``match_id``, ``source_language``, ``target_language``, ``source_text``, ``target_text``, ``match_percent``, ``leverage_type``, ``segment_id``, ``origin_project``, ``created_by``, ``last_used_at``, ``usage_count``, ``domain``, ``approved``, ``quality_score``, ``penalty_points``.

        Example:
        | ${result}= | Generate Translation Memory Match |
        """
        if not source_text:
            sample = random.choice(self.SAMPLE_TEXTS)
            source_text = sample[0]
            target_text = sample[1] if str(target_language).lower().startswith("ar") else sample[2] if str(target_language).lower().startswith("fr") else f"[{target_language}] {sample[0]}"
        else:
            target_text = random.choice(self.SAMPLE_TEXTS)[1] if str(target_language).lower().startswith("ar") else f"[{target_language}] {source_text}"
        match = int(match_percent) if match_percent is not None else random.choice([55, 65, 75, 85, 95, 100])
        leverage = "exact" if match == 100 else ("fuzzy" if match >= 70 else "low_fuzzy")
        return {
            "match_id": f"tm_{secrets.token_hex(4)}",
            "source_language": source_language,
            "target_language": target_language,
            "source_text": source_text,
            "target_text": target_text,
            "match_percent": match,
            "leverage_type": leverage,
            "segment_id": f"seg_{secrets.token_hex(4)}",
            "origin_project": f"tp_{secrets.token_hex(4)}",
            "created_by": f"trl_{secrets.token_hex(3)}",
            "last_used_at": self._iso(self._now() - timedelta(days=random.randint(0, 90))),
            "usage_count": random.randint(1, 50),
            "domain": random.choice(self.DOMAINS),
            "approved": random.choice([True, True, False]),
            "quality_score": round(random.uniform(70, 100), 1),
            "penalty_points": 0 if match == 100 else round((100 - match) * 0.25, 2),
        }
