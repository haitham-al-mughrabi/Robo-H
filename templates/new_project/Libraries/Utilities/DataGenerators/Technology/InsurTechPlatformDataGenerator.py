import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class InsurTechPlatformDataGenerator:
    """Robot Framework library for insurtech-platform test data: platforms, consultants, customers, policies, claims, quotes, subscriptions, commissions, renewals and invoices.

    Generators are dynamic, derive claim payouts from approved amounts and deductibles, quote premiums from coverage and rates, commissions from premiums, renewal pricing and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${platform}= | Generate InsurTech Platform | city=Riyadh |
    | ${policy}= | Generate Insurance Policy | policy_type=Health | premium=450 |
    | ${claim}= | Generate Insurance Claim | claim_amount=10000 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    MODULES=["Policy Admin","Claims","Underwriting","Quotes","Billing","Customer Portal","Fraud Detection","Reinsurance","Agent Management","Analytics","Renewals","Compliance"]
    PLANS={"Starter":399.0,"Growth":999.0,"Professional":1999.0,"Enterprise":4999.0,"Claims Add-on":799.0,"Agent Add-on":599.0}
    POLICY_TYPES=["Health","Motor","Home","Travel","Life","Commercial","Cyber","Pet","Marine","Event"]
    CLAIM_TYPES=["Accident","Hospitalization","Vehicle Damage","Theft","Fire","Water Damage","Trip Cancellation","Cyber Incident","Liability","Weather"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    PLATFORMS=["InsurNova","Al Noor InsurTech","PolicyHub","ClaimBridge","CoverSphere","Crescent Insure","Falcon InsurTech","BrightCover"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(InsurTechPlatformDataGenerator.NAMES)} {random.choice(InsurTechPlatformDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get InsurTech Modules")
    def get_insurtech_modules(self):
        """Returns supported insurtech platform modules.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get InsurTech Modules |
        """
        return list(self.MODULES)
    @keyword("Get InsurTech Plans")
    def get_insurtech_plans(self):
        """Returns supported insurtech platform subscription plans.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get InsurTech Plans |
        """
        return list(self.PLANS.keys())
    @keyword("Generate InsurTech Platform")
    def generate_insurtech_platform(self,name=None,city=None,status=None,overrides=None):
        """Generates an insurtech platform with modules, plans, features, integrations and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``platform_id``, ``platform_code``, ``name``, ``founder_name``, ``ceo_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``employees_count``, ``customers_count``, ``modules``, ``plans``, ``languages``, ``policy_types``, ``digital_quotes``, ``claims_automation``, ``fraud_detection``, ``agent_portal``, ``customer_app``, ``api_access``, ``reinsurance_support``, ``regulatory_reporting``, ``payment_gateway``, ``quote_engine``, ``currency``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate InsurTech Platform |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.PLATFORMS)} {city}"
        record={"platform_id":f"itp_{secrets.token_hex(4)}","platform_code":f"INS-{city[:3].upper()}-{random.randint(10,99)}","name":name,"founder_name":self._person(),"ceo_name":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Financial District'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"support_{secrets.token_hex(3)}@insurtech.example.sa","website":f"https://www.insurtech_{secrets.token_hex(2)}.example.sa","employees_count":random.randint(5,400),"customers_count":random.randint(5,1500),"modules":random.sample(self.MODULES,k=random.randint(5,10)),"plans":list(self.PLANS.keys()),"languages":random.sample(["Arabic","English","French","Urdu"],k=random.randint(1,3)),"policy_types":random.sample(self.POLICY_TYPES,k=random.randint(4,8)),"digital_quotes":random.choice([True,True,True]),"claims_automation":random.choice([True,True,False]),"fraud_detection":random.choice([True,True,False]),"agent_portal":random.choice([True,True,False]),"customer_app":random.choice([True,True,False]),"api_access":random.choice([True,True,False]),"reinsurance_support":random.choice([True,True,False]),"regulatory_reporting":random.choice([True,True,False]),"payment_gateway":random.choice([True,True,True]),"quote_engine":random.choice([True,True,False]),"currency":"SAR","rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1600),"status":status or random.choice(["active","active","growing","maintenance","inactive"]),"notes":random.choice(["","Digital quotes","Claims automation","Fraud detection","Agent portal"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate InsurTech Consultant")
    def generate_insurtech_consultant(self,platform=None,name=None,specialty=None,status=None,overrides=None):
        """Generates an insurtech consultant with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultant_id``, ``consultant_code``, ``platform_id``, ``platform_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``clients_served``, ``languages``, ``hourly_rate``, ``rating``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate InsurTech Consultant |
        """
        platform=platform or self.generate_insurtech_platform(); name=name or self._person()
        record={"consultant_id":f"itco_{secrets.token_hex(4)}","consultant_code":f"CONS-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@consultant.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Underwriting","Claims","Actuarial","Risk Management","Fraud Detection","Insurance Compliance","Product Design","Sales","Pricing"]),"certifications":random.sample(["Insurance Diploma","ACII","Actuarial Certification","Risk Management","Compliance Certification","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"clients_served":random.randint(5,300),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(180,700),2),"rating":round(random.uniform(4.1,5.0),1),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","on_project","on_leave","training","inactive"]),"notes":random.choice(["","Actuarial expert","Claims specialist","Bilingual","Compliance focused"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate InsurTech Customer")
    def generate_insurtech_customer(self,platform=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates an insurance customer with type, contact, risk profile, policies and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``platform_id``, ``platform_name``, ``name``, ``email``, ``phone``, ``customer_type``, ``city``, ``district``, ``address``, ``risk_score``, ``risk_level``, ``occupation``, ``annual_income``, ``existing_policies``, ``claims_history``, ``preferred_policy``, ``preferred_language``, ``kyc_verified``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate InsurTech Customer |
        """
        platform=platform or self.generate_insurtech_platform(); name=name or self._person()
        risk=random.randint(1,10)
        record={"customer_id":f"itcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","customer_type":customer_type or random.choice(["Individual","Family","SME","Corporate","Government","Agent","Broker"]),"city":random.choice(self.CITIES),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","risk_score":risk,"risk_level":"Low" if risk<=3 else ("Medium" if risk<=6 else ("High" if risk<=8 else "Very High")),"occupation":random.choice(["Engineer","Teacher","Doctor","Driver","Trader","Student","Manager","Consultant"]),"annual_income":round(random.uniform(60000,500000),2),"existing_policies":random.randint(0,8),"claims_history":random.randint(0,5),"preferred_policy":random.choice(platform.get("policy_types",self.POLICY_TYPES)),"preferred_language":random.choice(["Arabic","English","Bilingual"]),"kyc_verified":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","KYC verified","Bundle discount","Renewal upcoming","High value client"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Insurance Policy")
    def generate_insurance_policy(self,platform=None,customer=None,policy_type=None,coverage_amount=None,premium=None,start_date=None,months=None,status=None,overrides=None):
        """Generates an insurance policy with coverage, monthly premium, annual premium, VAT, total and dates.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``policy_type`` (default ``None``): Optional policy type override; a realistic value is chosen when omitted.
        - ``coverage_amount`` (default ``None``): Optional coverage amount override; calculated when omitted.
        - ``premium`` (default ``None``): Optional premium value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``policy_id``, ``policy_number``, ``platform_id``, ``platform_name``, ``customer_id``, ``customer_name``, ``policy_type``, ``coverage_amount``, ``premium``, ``annual_premium``, ``start_date``, ``end_date``, ``months``, ``deductible``, ``total_premium``, ``vat_percent``, ``vat_amount``, ``total``, ``beneficiaries``, ``add_ons``, ``auto_renew``, ``payment_frequency``, ``payment_method``, ``platform``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Insurance Policy |
        """
        platform=platform or self.generate_insurtech_platform(); customer=customer or self.generate_insurtech_customer(platform=platform); ptype=policy_type or random.choice(platform.get("policy_types",self.POLICY_TYPES)); coverage=float(coverage_amount) if coverage_amount is not None else round(random.choice([50000,100000,250000,500000,1000000,2500000]),2); prem=float(premium) if premium is not None else round(coverage*random.uniform(0.0015,0.005),2); dur=int(months) if months is not None else random.choice([6,12,24,36]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); ded=round(random.choice([0,250,500,1000,2000,5000]),2); total_prem=round(prem*dur,2); vat=round(total_prem*0.15,2)
        record={"policy_id":f"itpol_{secrets.token_hex(4)}","policy_number":f"POL-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"policy_type":ptype,"coverage_amount":coverage,"premium":prem,"annual_premium":round(prem*12,2),"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"deductible":ded,"total_premium":total_prem,"vat_percent":15.0,"vat_amount":vat,"total":round(total_prem+vat,2),"beneficiaries":random.randint(0,3),"add_ons":random.sample(["Roadside Assistance","Dental","Travel Cover","Home Emergency","Cyber Cover"],k=random.randint(0,2)),"auto_renew":random.choice([True,True,False]),"payment_frequency":random.choice(["Monthly","Quarterly","Annual"]),"payment_method":random.choice(["Card","Bank Transfer","Apple Pay","Online"]),"platform":platform,"customer":customer,"currency":"SAR","status":status or random.choice(["quoted","active","active","active","lapsed","cancelled"]),"notes":random.choice(["","Policy issued","Auto-renew set","Add-on included","Renewal reminder set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate InsurTech Claim")
    def generate_insurtech_claim(self,platform=None,policy=None,claim_type=None,incident_date=None,claim_amount=None,status=None,overrides=None):
        """Generates an insurance claim with approved amount, deductible, payout, processing fee, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``policy`` (default ``None``): Optional policy value; the default or a generated value is used when omitted.
        - ``claim_type`` (default ``None``): Optional damage claim type override.
        - ``incident_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``claim_amount`` (default ``None``): Optional claim amount override; calculated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``claim_id``, ``claim_number``, ``platform_id``, ``policy_id``, ``policy_number``, ``customer_id``, ``customer_name``, ``claim_type``, ``incident_date``, ``reported_date``, ``claim_amount``, ``approved_amount``, ``deductible``, ``payout``, ``processing_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``fraud_score``, ``documents_complete``, ``adjuster_name``, ``settlement_days``, ``platform``, ``policy``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate InsurTech Claim |
        """
        platform=platform or self.generate_insurtech_platform(); policy=policy or self.generate_insurance_policy(platform=platform); ctype=claim_type or random.choice(self.CLAIM_TYPES); day=date.fromisoformat(str(incident_date)) if incident_date else self._date_from_days(0); amount=float(claim_amount) if claim_amount is not None else round(random.uniform(500,25000),2); coverage=float(policy.get("coverage_amount",100000.0) or 100000.0); deductible=float(policy.get("deductible",500.0) or 0.0); approved=round(min(amount,coverage)*random.uniform(0.55,0.95),2); payout=round(max(0.0,approved-deductible),2); fee=round(payout*0.01,2); vat=round(fee*0.15,2)
        record={"claim_id":f"itclm_{secrets.token_hex(4)}","claim_number":f"CLM-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"policy_id":policy.get("policy_id"),"policy_number":policy.get("policy_number"),"customer_id":policy.get("customer_id"),"customer_name":policy.get("customer_name"),"claim_type":ctype,"incident_date":day.isoformat(),"reported_date":(day+timedelta(days=random.randint(0,5))).isoformat(),"claim_amount":amount,"approved_amount":approved,"deductible":deductible,"payout":payout,"processing_fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"fraud_score":round(random.uniform(0,100),1),"documents_complete":random.choice([True,True,False]),"adjuster_name":self._person(),"settlement_days":random.randint(1,30),"platform":platform,"policy":policy,"currency":"SAR","status":status or random.choice(["reported","under_review","approved","approved","paid","rejected","closed"]),"notes":random.choice(["","Documents verified","Adjuster assigned","Fast track","Payout processed"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Insurance Quote")
    def generate_insurance_quote(self,platform=None,customer=None,policy_type=None,coverage_amount=None,quote_date=None,discount_percent=None,status=None,overrides=None):
        """Generates an insurance quote with coverage, rate, base premium, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``policy_type`` (default ``None``): Optional policy type override; a realistic value is chosen when omitted.
        - ``coverage_amount`` (default ``None``): Optional coverage amount override; calculated when omitted.
        - ``quote_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``quote_id``, ``quote_number``, ``platform_id``, ``platform_name``, ``customer_id``, ``customer_name``, ``date``, ``valid_until``, ``policy_type``, ``coverage_amount``, ``rate_per_thousand``, ``base_premium``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``deductible``, ``add_ons``, ``risk_score``, ``accepted``, ``payment_plan``, ``platform``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Insurance Quote |
        """
        platform=platform or self.generate_insurtech_platform(); customer=customer or self.generate_insurtech_customer(platform=platform); ptype=policy_type or random.choice(platform.get("policy_types",self.POLICY_TYPES)); coverage=float(coverage_amount) if coverage_amount is not None else round(random.choice([50000,100000,250000,500000,1000000]),2); day=date.fromisoformat(str(quote_date)) if quote_date else self._date_from_days(0); rate=round(random.uniform(0.8,3.0),2); sub=round(coverage*rate/1000.0,2); dp=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"quote_id":f"itq_{secrets.token_hex(4)}","quote_number":f"QUO-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"valid_until":(day+timedelta(days=random.choice([7,14,30]))).isoformat(),"policy_type":ptype,"coverage_amount":coverage,"rate_per_thousand":rate,"base_premium":sub,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"deductible":round(random.choice([0,250,500,1000,2000]),2),"add_ons":random.sample(["Roadside Assistance","Dental","Travel Cover","Home Emergency"],k=random.randint(0,2)),"risk_score":customer.get("risk_score"),"accepted":random.choice([True,True,False]),"payment_plan":random.choice(["Monthly","Quarterly","Annual"]),"platform":platform,"customer":customer,"currency":"SAR","status":status or random.choice(["draft","sent","sent","accepted","accepted","declined","expired"]),"notes":random.choice(["","Online quote","Bundle discount","Follow-up call","Accepted"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate InsurTech Subscription")
    def generate_insurtech_subscription(self,platform=None,customer_name=None,plan=None,months=None,users=None,start_date=None,status=None,overrides=None):
        """Generates an insurtech subscription with plan, users, discount, VAT and total.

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
        | ${result}= | Generate InsurTech Subscription |
        """
        platform=platform or self.generate_insurtech_platform(); customer_name=customer_name or random.choice(["Al Noor Insurance","Saudi Brokerage","Gulf Assurance","Crescent Insure","Falcon Risk","Oasis Insurance","Cedar Cover"]); plan=plan if plan in self.PLANS else random.choice(list(self.PLANS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); count=int(users) if users is not None else random.choice([5,10,25,50,100]); price=float(self.PLANS[plan]); sub=round(price*(count if plan in ("Enterprise","Claims Add-on","Agent Add-on") else 1)*dur/12.0,2); dp=15 if dur>=12 else (8 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2); modules=platform.get("modules",self.MODULES)
        record={"subscription_id":f"itsub_{secrets.token_hex(4)}","subscription_number":f"SUB-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"customer_name":customer_name,"plan":plan,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"users":count,"price_per_month":price,"modules_included":random.sample(modules,k=min(len(modules),random.randint(4,8))),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"onboarding_included":True,"support_level":random.choice(["Standard","Priority","Dedicated"]),"auto_renew":random.choice([True,True,False]),"paid":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["trial","active","active","pending","paused","expired","cancelled"]),"notes":random.choice(["","Annual discount","Onboarding scheduled","Priority support","Renewal in 30 days"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate InsurTech Commission")
    def generate_insurtech_commission(self,platform=None,policy=None,agent_name=None,commission_percent=None,commission_date=None,status=None,overrides=None):
        """Generates an agent commission with rate, base premium, commission, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``policy`` (default ``None``): Optional policy value; the default or a generated value is used when omitted.
        - ``agent_name`` (default ``None``): Optional agent name override; a realistic value is chosen when omitted.
        - ``commission_percent`` (default ``None``): Optional commission percent value; the default or a generated value is used when omitted.
        - ``commission_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``commission_id``, ``commission_number``, ``platform_id``, ``platform_name``, ``policy_id``, ``policy_number``, ``policy_type``, ``customer_name``, ``agent_name``, ``date``, ``base_premium``, ``commission_percent``, ``commission_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``tier``, ``paid``, ``payment_method``, ``platform``, ``policy``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate InsurTech Commission |
        """
        platform=platform or self.generate_insurtech_platform(); policy=policy or self.generate_insurance_policy(platform=platform); agent=agent_name or self._person(); pct=float(commission_percent) if commission_percent is not None else random.choice([5,7.5,10,12.5,15,20]); day=date.fromisoformat(str(commission_date)) if commission_date else self._date_from_days(0); base=float(policy.get("total_premium",0.0) or round(float(policy.get("premium",500.0) or 500.0)*12,2)); comm=round(base*pct/100.0,2); vat=round(comm*0.15,2)
        record={"commission_id":f"itcm_{secrets.token_hex(4)}","commission_number":f"COMM-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"policy_id":policy.get("policy_id"),"policy_number":policy.get("policy_number"),"policy_type":policy.get("policy_type"),"customer_name":policy.get("customer_name"),"agent_name":agent,"date":day.isoformat(),"base_premium":base,"commission_percent":pct,"commission_amount":comm,"vat_percent":15.0,"vat_amount":vat,"total":round(comm+vat,2),"tier":random.choice(["Bronze","Silver","Gold","Platinum"]),"paid":random.choice([True,True,False]),"payment_method":random.choice(["Bank Transfer","Cheque","Wallet"]),"platform":platform,"policy":policy,"currency":"SAR","status":status or random.choice(["pending","pending","approved","paid","paid","clawed_back"]),"notes":random.choice(["","Policy issued","Paid on payroll","Clawback reviewed","Top agent"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Insurance Renewal")
    def generate_insurance_renewal(self,platform=None,policy=None,renewal_date=None,premium_change_percent=None,discount_percent=None,status=None,overrides=None):
        """Generates a policy renewal with changed premium, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``policy`` (default ``None``): Optional policy value; the default or a generated value is used when omitted.
        - ``renewal_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``premium_change_percent`` (default ``None``): Optional premium change percent value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``renewal_id``, ``renewal_number``, ``platform_id``, ``platform_name``, ``policy_id``, ``policy_number``, ``customer_id``, ``customer_name``, ``date``, ``previous_premium``, ``premium_change_percent``, ``new_premium``, ``months``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``renewal_status``, ``payment_method``, ``loyalty_discount``, ``add_ons_kept``, ``platform``, ``policy``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Insurance Renewal |
        """
        platform=platform or self.generate_insurtech_platform(); policy=policy or self.generate_insurance_policy(platform=platform); day=date.fromisoformat(str(renewal_date)) if renewal_date else self._date_from_days(0); change=float(premium_change_percent) if premium_change_percent is not None else random.choice([-5,0,5,10,15]); old_prem=float(policy.get("premium",500.0) or 500.0); new_prem=round(old_prem*(1+change/100.0),2); dur=int(policy.get("months",12) or 12); sub=round(new_prem*dur,2); dp=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"renewal_id":f"itren_{secrets.token_hex(4)}","renewal_number":f"REN-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"policy_id":policy.get("policy_id"),"policy_number":policy.get("policy_number"),"customer_id":policy.get("customer_id"),"customer_name":policy.get("customer_name"),"date":day.isoformat(),"previous_premium":old_prem,"premium_change_percent":change,"new_premium":new_prem,"months":dur,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"renewal_status":random.choice(["Invited","Accepted","Accepted","Declined"]),"payment_method":random.choice(["Card","Bank Transfer","Apple Pay","Online"]),"loyalty_discount":random.choice([True,True,False]),"add_ons_kept":random.choice([True,True,False]),"platform":platform,"policy":policy,"currency":"SAR","status":status or random.choice(["pending","sent","accepted","accepted","expired","cancelled"]),"notes":random.choice(["","Loyalty discount applied","Premium increased","Renewal accepted","Follow-up call"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate InsurTech Platform Invoice")
    def generate_insurtech_platform_invoice(self,platform=None,subscription=None,quote=None,commission=None,renewal=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled insurtech invoice from subscriptions, quotes, commissions and renewals.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``commission`` (default ``None``): Optional commission value; the default or a generated value is used when omitted.
        - ``renewal`` (default ``None``): Optional renewal value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``platform_id``, ``platform_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``platform``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate InsurTech Platform Invoice |
        """
        platform=platform or self.generate_insurtech_platform(); items=[]
        if subscription: items.append({"description":f"{subscription.get('plan','')} ({subscription.get('users',0)} users, {subscription.get('months',1)} months)","quantity":1,"unit_price":float(subscription.get("subtotal",0.0))})
        if quote: items.append({"description":f"Quote: {quote.get('policy_type','')} ({quote.get('customer_name','')})","quantity":1,"unit_price":float(quote.get("subtotal",0.0))})
        if commission: items.append({"description":f"Commission: {commission.get('agent_name','')} ({commission.get('commission_percent',0)}%)","quantity":1,"unit_price":float(commission.get("commission_amount",0.0))})
        if renewal: items.append({"description":f"Renewal: {renewal.get('policy_number','')}","quantity":1,"unit_price":float(renewal.get("subtotal",0.0))})
        if not items: items.append({"description":"InsurTech platform subscription","quantity":1,"unit_price":float(self.PLANS["Starter"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"iti_{secrets.token_hex(4)}","invoice_number":f"INV-INS-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=15)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Online","Cheque"]),"platform":platform,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Subscription included","Commission included","Renewal included"])}
        return self._merge_overrides(record,overrides)
