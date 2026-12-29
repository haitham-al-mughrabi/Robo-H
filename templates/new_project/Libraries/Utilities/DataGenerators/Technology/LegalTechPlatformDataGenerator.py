import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class LegalTechPlatformDataGenerator:
    """Robot Framework library for legal-tech test data: platforms, consultants, customers, legal cases, contract reviews, time entries, subscriptions, compliance audits, training workshops and invoices.

    Generators are dynamic, derive contract review totals from pages and rates, time entry totals from hours and rates, subscription discounts, audit grades, workshop margins and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${platform}= | Generate LegalTech Platform | city=Riyadh |
    | ${case}= | Generate Legal Case | case_type=Litigation |
    | ${review}= | Generate Contract Review | pages=25 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    MODULES=["Case Management","Document Automation","Client Intake","Billing","Time Tracking","Contract Review","E-Signature","Court Calendar","Compliance","Trust Accounting","Legal Research","Analytics"]
    PLANS={"Starter":299.0,"Growth":799.0,"Professional":1699.0,"Enterprise":3499.0,"Contract Add-on":599.0,"Billing Add-on":499.0}
    PRACTICE_AREAS=["Corporate","Litigation","Family","Real Estate","Criminal","Labor","Intellectual Property","Tax","Immigration","Banking"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    PLATFORMS=["LegalNova","Al Noor LegalTech","CaseHub","LawBridge","DocketIQ","Crescent Legal","Falcon Law","BrightLaw"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(LegalTechPlatformDataGenerator.NAMES)} {random.choice(LegalTechPlatformDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get LegalTech Modules")
    def get_legaltech_modules(self):
        """Returns supported legal technology platform modules.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get LegalTech Modules |
        """
        return list(self.MODULES)
    @keyword("Get LegalTech Plans")
    def get_legaltech_plans(self):
        """Returns supported legal technology subscription plans.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get LegalTech Plans |
        """
        return list(self.PLANS.keys())
    @keyword("Generate LegalTech Platform")
    def generate_legaltech_platform(self,name=None,city=None,status=None,overrides=None):
        """Generates a legal-tech platform with modules, plans, features, integrations and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``platform_id``, ``platform_code``, ``name``, ``founder_name``, ``ceo_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``employees_count``, ``customers_count``, ``modules``, ``plans``, ``languages``, ``practice_areas``, ``document_automation``, ``e_signature``, ``billing_integration``, ``court_calendar``, ``contract_review_ai``, ``client_portal``, ``trust_accounting``, ``compliance_tracking``, ``arabic_support``, ``mobile_app``, ``api_access``, ``currency``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate LegalTech Platform |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.PLATFORMS)} {city}"
        record={"platform_id":f"ltp_{secrets.token_hex(4)}","platform_code":f"LEG-{city[:3].upper()}-{random.randint(10,99)}","name":name,"founder_name":self._person(),"ceo_name":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Financial District'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"support_{secrets.token_hex(3)}@legaltech.example.sa","website":f"https://www.legaltech_{secrets.token_hex(2)}.example.sa","employees_count":random.randint(5,300),"customers_count":random.randint(5,1500),"modules":random.sample(self.MODULES,k=random.randint(5,10)),"plans":list(self.PLANS.keys()),"languages":random.sample(["Arabic","English","French","Urdu"],k=random.randint(1,3)),"practice_areas":random.sample(self.PRACTICE_AREAS,k=random.randint(4,8)),"document_automation":random.choice([True,True,True]),"e_signature":random.choice([True,True,False]),"billing_integration":random.choice([True,True,False]),"court_calendar":random.choice([True,True,False]),"contract_review_ai":random.choice([True,True,False]),"client_portal":random.choice([True,True,False]),"trust_accounting":random.choice([True,True,False]),"compliance_tracking":random.choice([True,True,False]),"arabic_support":random.choice([True,True,True]),"mobile_app":random.choice([True,True,False]),"api_access":random.choice([True,True,False]),"currency":"SAR","rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1600),"status":status or random.choice(["active","active","growing","maintenance","inactive"]),"notes":random.choice(["","Document automation","E-signature","Arabic support","Trust accounting"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate LegalTech Consultant")
    def generate_legaltech_consultant(self,platform=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a legal-tech consultant with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultant_id``, ``consultant_code``, ``platform_id``, ``platform_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``clients_served``, ``languages``, ``hourly_rate``, ``rating``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate LegalTech Consultant |
        """
        platform=platform or self.generate_legaltech_platform(); name=name or self._person()
        record={"consultant_id":f"ltco_{secrets.token_hex(4)}","consultant_code":f"CONS-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@consultant.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Case Management","Document Automation","Legal Billing","Contract Review","Compliance","Legal Analytics","Client Intake","E-Signature"]),"certifications":random.sample(["Legal Tech Certification","Project Management","Compliance Certification","E-Signature Specialist","Legal Analytics","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"clients_served":random.randint(5,300),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(180,750),2),"rating":round(random.uniform(4.1,5.0),1),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","on_project","on_leave","training","inactive"]),"notes":random.choice(["","Billing expert","Document automation","Bilingual","Compliance specialist"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate LegalTech Customer")
    def generate_legaltech_customer(self,platform=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates a legal customer with firm details, size, practice area, users and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``platform_id``, ``platform_name``, ``name``, ``contact_name``, ``contact_email``, ``phone``, ``customer_type``, ``city``, ``district``, ``address``, ``firm_size``, ``users``, ``primary_practice_area``, ``active_cases``, ``monthly_legal_spend``, ``client_portal_enabled``, ``e_signature_enabled``, ``onboarding_complete``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate LegalTech Customer |
        """
        platform=platform or self.generate_legaltech_platform(); name=name or random.choice(["Al Noor Law","Saudi Legal Group","Gulf Advocates","Crescent Law Firm","Falcon Legal","Oasis Law","Cedar Legal","Justice Partners"])+" "+self._person(); users=random.randint(1,250)
        record={"customer_id":f"ltcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"contact_name":self._person(),"contact_email":f"legal_{secrets.token_hex(3)}@customer.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","customer_type":customer_type or random.choice(["Solo Firm","Boutique Firm","Corporate Legal","Government","Law Firm","In-house Counsel","Notary","Legal Department"]),"city":random.choice(self.CITIES),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","firm_size":random.choice(["1-5","6-20","21-50","51-200","200+"]),"users":users,"primary_practice_area":random.choice(platform.get("practice_areas",self.PRACTICE_AREAS)),"active_cases":random.randint(1,200),"monthly_legal_spend":round(random.uniform(20000,2000000),2),"client_portal_enabled":random.choice([True,True,False]),"e_signature_enabled":random.choice([True,True,False]),"onboarding_complete":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Multi-user firm","Client portal","Corporate legal","E-signature enabled"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Legal Case")
    def generate_legal_case(self,platform=None,customer=None,case_type=None,case_title=None,opened_date=None,months=None,budget=None,priority=None,status=None,overrides=None):
        """Generates a legal case with type, client, dates, budget, billable target and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``case_type`` (default ``None``): Optional case type override; a realistic value is chosen when omitted.
        - ``case_title`` (default ``None``): Optional case title override; generated when omitted.
        - ``opened_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``budget`` (default ``None``): Optional budget value; the default or a generated value is used when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``case_id``, ``case_number``, ``platform_id``, ``customer_id``, ``customer_name``, ``case_title``, ``case_type``, ``opened_date``, ``target_close_date``, ``months``, ``budget``, ``billable_target``, ``priority``, ``lead_lawyer``, ``court``, ``opposing_party``, ``documents_count``, ``hearings_count``, ``billing_method``, ``confidential``, ``platform``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Legal Case |
        """
        platform=platform or self.generate_legaltech_platform(); customer=customer or self.generate_legaltech_customer(platform=platform); ctype=case_type or random.choice(platform.get("practice_areas",self.PRACTICE_AREAS)); title=case_title or f"{ctype} Case {random.randint(100,999)}"; day=date.fromisoformat(str(opened_date)) if opened_date else self._date_from_days(0); dur=int(months) if months is not None else random.choice([1,3,6,12,18,24]); b=float(budget) if budget is not None else round(random.uniform(10000,500000),2); billable=round(b*0.9,2)
        record={"case_id":f"ltcase_{secrets.token_hex(4)}","case_number":f"CASE-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"case_title":title,"case_type":ctype,"opened_date":day.isoformat(),"target_close_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"budget":b,"billable_target":billable,"priority":priority or random.choice(["Low","Medium","High","Urgent"]),"lead_lawyer":self._person(),"court":random.choice(["Commercial Court","Labor Court","General Court","Arbitration Center","Family Court"]),"opposing_party":random.choice(["Al Noor Trading","Saudi Holdings","Gulf Contractors","Crescent Group","Private Party"]),"documents_count":random.randint(5,250),"hearings_count":random.randint(0,12),"billing_method":random.choice(["Hourly","Fixed Fee","Retainer","Contingency"]),"confidential":random.choice([True,True,False]),"platform":platform,"customer":customer,"currency":"SAR","status":status or random.choice(["intake","open","open","in_progress","hearing","settled","closed"]),"notes":random.choice(["","Documents filed","Hearing scheduled","Settlement talks","Client updated"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Contract Review")
    def generate_contract_review(self,platform=None,customer=None,contract_name=None,reviewer=None,review_date=None,pages=None,rate_per_page=None,discount_percent=None,status=None,overrides=None):
        """Generates a contract review with pages, rate, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``contract_name`` (default ``None``): Optional contract name override; a realistic value is chosen when omitted.
        - ``reviewer`` (default ``None``): Optional reviewer value; the default or a generated value is used when omitted.
        - ``review_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``pages`` (default ``None``): Optional pages value; the default or a generated value is used when omitted.
        - ``rate_per_page`` (default ``None``): Optional rate per page value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``review_id``, ``review_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``contract_name``, ``reviewer_name``, ``date``, ``pages``, ``rate_per_page``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``risk_level``, ``issues_found``, ``clauses_flagged``, ``redlines_count``, ``e_signature_sent``, ``deadline``, ``platform``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Contract Review |
        """
        platform=platform or self.generate_legaltech_platform(); customer=customer or self.generate_legaltech_customer(platform=platform); name=contract_name or random.choice(["Supply Agreement","Lease Contract","Service Agreement","NDA","Employment Contract","Partnership Agreement","Distribution Agreement"]); reviewer=reviewer or self._person(); day=date.fromisoformat(str(review_date)) if review_date else self._date_from_days(0); count=int(pages) if pages is not None else random.randint(5,80); rate=float(rate_per_page) if rate_per_page is not None else round(random.uniform(40,150),2); sub=round(count*rate,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=20 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"review_id":f"ltcr_{secrets.token_hex(4)}","review_code":f"REV-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"contract_name":name,"reviewer_name":reviewer,"date":day.isoformat(),"pages":count,"rate_per_page":rate,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"risk_level":random.choice(["Low","Medium","High"]),"issues_found":random.randint(0,15),"clauses_flagged":random.randint(0,20),"redlines_count":random.randint(0,30),"e_signature_sent":random.choice([True,True,False]),"deadline":(day+timedelta(days=random.choice([3,5,7,14]))).isoformat(),"platform":platform,"customer":customer,"currency":"SAR","status":status or random.choice(["requested","in_review","in_review","completed","completed","cancelled"]),"notes":random.choice(["","Redlines shared","Risk clauses flagged","E-signature sent","Client approved"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Legal Time Entry")
    def generate_legal_time_entry(self,platform=None,customer=None,legal_case=None,lawyer=None,entry_date=None,hours=None,hourly_rate=None,discount_percent=None,status=None,overrides=None):
        """Generates a billable time entry with hours, hourly rate, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``legal_case`` (default ``None``): Optional legal case value; the default or a generated value is used when omitted.
        - ``lawyer`` (default ``None``): Optional lawyer value; the default or a generated value is used when omitted.
        - ``entry_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``hourly_rate`` (default ``None``): Optional hourly rate value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``time_entry_id``, ``entry_code``, ``platform_id``, ``customer_id``, ``case_id``, ``case_number``, ``case_title``, ``lawyer_name``, ``date``, ``hours``, ``hourly_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``activity``, ``narrative``, ``billable``, ``invoiced``, ``platform``, ``customer``, ``legal_case``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Legal Time Entry |
        """
        platform=platform or self.generate_legaltech_platform(); customer=customer or self.generate_legaltech_customer(platform=platform); legal_case=legal_case or self.generate_legal_case(platform=platform,customer=customer); lawyer=lawyer or self._person(); day=date.fromisoformat(str(entry_date)) if entry_date else self._date_from_days(0); dur=float(hours) if hours is not None else random.choice([0.5,1,1.5,2,3,4,6]); rate=float(hourly_rate) if hourly_rate is not None else round(random.uniform(300,1500),2); sub=round(dur*rate,2); dp=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"time_entry_id":f"ltte_{secrets.token_hex(4)}","entry_code":f"TIME-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"case_id":legal_case.get("case_id"),"case_number":legal_case.get("case_number"),"case_title":legal_case.get("case_title"),"lawyer_name":lawyer,"date":day.isoformat(),"hours":dur,"hourly_rate":rate,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"activity":random.choice(["Court Hearing","Client Meeting","Drafting","Research","Review","Negotiation","Filing","Call"]),"narrative":random.choice(["Reviewed documents","Prepared draft","Attended hearing","Client call","Legal research"]),"billable":random.choice([True,True,True,False]),"invoiced":random.choice([True,False]),"platform":platform,"customer":customer,"legal_case":legal_case,"currency":"SAR","status":status or random.choice(["draft","submitted","approved","approved","invoiced","written_off"]),"notes":random.choice(["","Billable entry","Client meeting","Court prep","Draft prepared"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate LegalTech Subscription")
    def generate_legaltech_subscription(self,platform=None,customer_name=None,plan=None,months=None,users=None,start_date=None,status=None,overrides=None):
        """Generates a legal-tech subscription with plan, users, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``users`` (default ``None``): Optional users value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``platform_id``, ``platform_name``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``users``, ``price_per_month``, ``modules_included``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``onboarding_included``, ``support_level``, ``auto_renew``, ``paid``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate LegalTech Subscription |
        """
        platform=platform or self.generate_legaltech_platform(); customer_name=customer_name or random.choice(["Al Noor Law","Saudi Legal Group","Gulf Advocates","Crescent Law Firm","Falcon Legal","Oasis Law","Cedar Legal"]); plan=plan if plan in self.PLANS else random.choice(list(self.PLANS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); count=int(users) if users is not None else random.choice([1,3,5,10,25,50]); price=float(self.PLANS[plan]); sub=round(price*(count if plan in ("Enterprise","Contract Add-on","Billing Add-on") else 1)*dur/12.0,2); dp=15 if dur>=12 else (8 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"subscription_id":f"ltsub_{secrets.token_hex(4)}","subscription_number":f"SUB-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"customer_name":customer_name,"plan":plan,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"users":count,"price_per_month":price,"modules_included":random.sample(platform.get("modules",self.MODULES),k=min(len(platform.get("modules",self.MODULES)),random.randint(4,8))),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"onboarding_included":True,"support_level":random.choice(["Standard","Priority","Dedicated"]),"auto_renew":random.choice([True,True,False]),"paid":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["trial","active","active","pending","paused","expired","cancelled"]),"notes":random.choice(["","Annual discount","Onboarding scheduled","Priority support","Renewal in 30 days"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Legal Compliance Audit")
    def generate_legal_compliance_audit(self,platform=None,customer=None,auditor=None,audit_date=None,status=None,overrides=None):
        """Generates a legal compliance audit with issues, score, grade, pass status, fee, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``auditor`` (default ``None``): Optional auditor value; the default or a generated value is used when omitted.
        - ``audit_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``audit_id``, ``audit_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``auditor_name``, ``date``, ``audit_type``, ``issues_found``, ``findings``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``next_audit_months``, ``platform``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Legal Compliance Audit |
        """
        platform=platform or self.generate_legaltech_platform(); customer=customer or self.generate_legaltech_customer(platform=platform); auditor=auditor or self._person(); day=date.fromisoformat(str(audit_date)) if audit_date else self._date_from_days(0); issues=random.randint(0,6); score=max(0,100-issues*random.randint(8,15)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(500,2500),2); vat=round(fee*0.15,2)
        record={"audit_id":f"ltau_{secrets.token_hex(4)}","audit_code":f"AUDIT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"auditor_name":auditor,"date":day.isoformat(),"audit_type":random.choice(["Trust Account Audit","Confidentiality Audit","Billing Compliance","Document Retention","Client Onboarding","AML Check"]),"issues_found":issues,"findings":random.sample(["Missing client consent","Billing mismatch","Retention gap","Confidentiality risk","KYC incomplete","Conflict check pending"],k=min(issues,6)),"score":score,"grade":grade,"passed":score>=80,"corrective_action":"None" if score>=80 else random.choice(["Fix billing","Update consent forms","Complete KYC","Review retention","Run conflict check"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"next_audit_months":random.choice([6,12,24]),"platform":platform,"customer":customer,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Audit passed","KYC gaps","Trust account checked","Follow-up audit set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Legal Training Workshop")
    def generate_legal_training_workshop(self,platform=None,title=None,hours=None,price=None,seats=None,workshop_date=None,status=None,overrides=None):
        """Generates a legal training workshop with hours, price, cost, margin, seats and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``seats`` (default ``None``): Optional seats value; the default or a generated value is used when omitted.
        - ``workshop_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``workshop_id``, ``workshop_code``, ``platform_id``, ``platform_name``, ``title``, ``date``, ``duration_hours``, ``delivery_mode``, ``language``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``seats``, ``seats_available``, ``trainer_name``, ``certificate_included``, ``materials_included``, ``vat_percent``, ``vat_amount``, ``total``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Legal Training Workshop |
        """
        platform=platform or self.generate_legaltech_platform(); title=title or random.choice(["Legal Tech Basics","Contract Review Skills","Billing Best Practices","Trust Accounting","E-Signature Compliance","Legal Analytics","Client Intake","Document Automation"]); dur=float(hours) if hours is not None else random.choice([2,4,6,8,12]); p=float(price) if price is not None else round(dur*random.uniform(80,220),2); cost=round(p*random.uniform(0.35,0.6),2); count=int(seats) if seats is not None else random.choice([10,15,20,30,50]); day=date.fromisoformat(str(workshop_date)) if workshop_date else self._date_from_days(random.randint(3,60)); vat=round(p*0.15,2)
        record={"workshop_id":f"lttw_{secrets.token_hex(4)}","workshop_code":f"WS-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"title":title,"date":day.isoformat(),"duration_hours":dur,"delivery_mode":random.choice(["Live Online","In-person","Blended","Self-paced"]),"language":random.choice(["Arabic","English","Bilingual"]),"price":p,"cost_price":cost,"margin_amount":round(p-cost,2),"margin_percent":round((p-cost)/p*100.0,1) if p else 0.0,"seats":count,"seats_available":random.randint(0,count),"trainer_name":self._person(),"certificate_included":random.choice([True,True,False]),"materials_included":random.choice([True,True,False]),"vat_percent":15.0,"vat_amount":vat,"total":round(p+vat,2),"platform":platform,"currency":"SAR","status":status or random.choice(["scheduled","open","full","completed","cancelled"]),"notes":random.choice(["","Certificate included","Hands-on workshop","Firm team","New content"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate LegalTech Platform Invoice")
    def generate_legaltech_platform_invoice(self,platform=None,subscription=None,contract_review=None,time_entry=None,compliance_audit=None,training_workshop=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled legal-tech invoice from subscriptions, contract reviews, time entries, audits and workshops.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``contract_review`` (default ``None``): Optional contract review value; the default or a generated value is used when omitted.
        - ``time_entry`` (default ``None``): Optional time entry value; the default or a generated value is used when omitted.
        - ``compliance_audit`` (default ``None``): Optional compliance audit value; the default or a generated value is used when omitted.
        - ``training_workshop`` (default ``None``): Optional training workshop value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``platform_id``, ``platform_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``platform``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate LegalTech Platform Invoice |
        """
        platform=platform or self.generate_legaltech_platform(); items=[]
        if subscription: items.append({"description":f"{subscription.get('plan','')} ({subscription.get('users',0)} users, {subscription.get('months',1)} months)","quantity":1,"unit_price":float(subscription.get("subtotal",0.0))})
        if contract_review: items.append({"description":f"Contract review: {contract_review.get('contract_name','')} ({contract_review.get('pages',0)} pages)","quantity":1,"unit_price":float(contract_review.get("subtotal",0.0))})
        if time_entry: items.append({"description":f"Legal time: {time_entry.get('case_title','')} ({time_entry.get('hours',0)} h)","quantity":1,"unit_price":float(time_entry.get("subtotal",0.0))})
        if compliance_audit: items.append({"description":f"Compliance audit: {compliance_audit.get('audit_type','')}","quantity":1,"unit_price":float(compliance_audit.get("fee",0.0))})
        if training_workshop: items.append({"description":f"Workshop: {training_workshop.get('title','')}","quantity":1,"unit_price":float(training_workshop.get("price",0.0))})
        if not items: items.append({"description":"LegalTech platform subscription","quantity":1,"unit_price":float(self.PLANS["Starter"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"lti_{secrets.token_hex(4)}","invoice_number":f"INV-LEG-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=15)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Online","Cheque"]),"platform":platform,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Subscription included","Contract review included","Time entry included"])}
        return self._merge_overrides(record,overrides)
