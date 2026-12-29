import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class FinTechPlatformDataGenerator:
    """Robot Framework library for fintech-platform test data: platforms, consultants, customers, payment transactions, refunds, settlements, subscriptions, compliance audits, risk assessments and invoices.

    Generators are dynamic, derive payment fees, VAT and net amounts, refund totals, settlement net payouts, subscription discounts, compliance scores, risk grades and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${platform}= | Generate FinTech Platform | city=Riyadh |
    | ${transaction}= | Generate FinTech Payment Transaction | amount=1000 | fee_percent=1.5 |
    | ${settlement}= | Generate FinTech Settlement | transactions_count=25 | gross_amount=50000 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    MODULES=["Payments","Invoicing","Wallet","Lending","KYC","Fraud Detection","Virtual Cards","Settlement","Reconciliation","Open Banking","BNPL","Tax Reporting"]
    PLANS={"Starter":499.0,"Growth":1299.0,"Professional":2999.0,"Enterprise":6499.0,"Merchant Add-on":899.0,"KYC Add-on":999.0}
    FRAMEWORKS=["PCI DSS","SOC 2","ISO 27001","SAMA","GDPR","Open Banking"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    PLATFORMS=["PayNova","Al Noor FinTech","PayBridge","FinEdge","Crescent Pay","Falcon Finance","Oasis Pay","BrightPay"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(FinTechPlatformDataGenerator.NAMES)} {random.choice(FinTechPlatformDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get FinTech Modules")
    def get_fintech_modules(self):
        """Returns supported fintech platform modules.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get FinTech Modules |
        """
        return list(self.MODULES)
    @keyword("Get FinTech Plans")
    def get_fintech_plans(self):
        """Returns supported fintech subscription plans.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get FinTech Plans |
        """
        return list(self.PLANS.keys())
    @keyword("Generate FinTech Platform")
    def generate_fintech_platform(self,name=None,city=None,status=None,overrides=None):
        """Generates a fintech platform with modules, plans, features, compliance frameworks and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``platform_id``, ``platform_code``, ``name``, ``founder_name``, ``ceo_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``employees_count``, ``customers_count``, ``modules``, ``plans``, ``languages``, ``frameworks_supported``, ``payments``, ``invoicing``, ``wallet``, ``lending``, ``kyc``, ``fraud_detection``, ``virtual_cards``, ``settlement``, ``reconciliation``, ``open_banking``, ``bnpl``, ``tax_reporting``, ``api_access``, ``currency``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate FinTech Platform |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.PLATFORMS)} {city}"
        record={"platform_id":f"ftp_{secrets.token_hex(4)}","platform_code":f"FIN-{city[:3].upper()}-{random.randint(10,99)}","name":name,"founder_name":self._person(),"ceo_name":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Financial District'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"support_{secrets.token_hex(3)}@fintech.example.sa","website":f"https://www.fintech_{secrets.token_hex(2)}.example.sa","employees_count":random.randint(5,350),"customers_count":random.randint(10,2500),"modules":random.sample(self.MODULES,k=random.randint(6,11)),"plans":list(self.PLANS.keys()),"languages":random.sample(["Arabic","English","French","Urdu"],k=random.randint(1,3)),"frameworks_supported":random.sample(self.FRAMEWORKS,k=random.randint(3,6)),"payments":random.choice([True,True,True]),"invoicing":random.choice([True,True,False]),"wallet":random.choice([True,True,False]),"lending":random.choice([True,True,False]),"kyc":random.choice([True,True,True]),"fraud_detection":random.choice([True,True,False]),"virtual_cards":random.choice([True,True,False]),"settlement":random.choice([True,True,False]),"reconciliation":random.choice([True,True,False]),"open_banking":random.choice([True,True,False]),"bnpl":random.choice([True,True,False]),"tax_reporting":random.choice([True,True,False]),"api_access":random.choice([True,True,False]),"currency":"SAR","rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1600),"status":status or random.choice(["active","active","growing","maintenance","inactive"]),"notes":random.choice(["","Payments platform","KYC and fraud detection","Settlement support","Open banking"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate FinTech Consultant")
    def generate_fintech_consultant(self,platform=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a fintech consultant with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultant_id``, ``consultant_code``, ``platform_id``, ``platform_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``clients_served``, ``languages``, ``hourly_rate``, ``rating``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate FinTech Consultant |
        """
        platform=platform or self.generate_fintech_platform(); name=name or self._person()
        record={"consultant_id":f"ftco_{secrets.token_hex(4)}","consultant_code":f"CONS-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@consultant.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Payments","Fraud Prevention","KYC","Compliance","Lending","Open Banking","Settlement","Financial Analytics"]),"certifications":random.sample(["CISSP","CAMS","PCI DSS","PMP","FinTech Certification","Risk Management"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"clients_served":random.randint(5,300),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(200,850),2),"rating":round(random.uniform(4.1,5.0),1),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","on_project","on_leave","training","inactive"]),"notes":random.choice(["","KYC expert","Compliance focused","Bilingual","Payments specialist"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate FinTech Customer")
    def generate_fintech_customer(self,platform=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates a fintech customer with business details, accounts, merchants, spend, risk and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``platform_id``, ``platform_name``, ``name``, ``contact_name``, ``contact_email``, ``phone``, ``customer_type``, ``industry``, ``city``, ``district``, ``address``, ``employees_count``, ``merchants_count``, ``payment_methods``, ``monthly_spend``, ``monthly_volume``, ``risk_level``, ``kyc_verified``, ``settlement_enabled``, ``payout_schedule``, ``compliance_frameworks``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate FinTech Customer |
        """
        platform=platform or self.generate_fintech_platform(); name=name or random.choice(["Al Noor Retail","Saudi Bank","Gulf Pay","Crescent Store","Falcon Finance","Oasis Market","Cedar Group","Green Valley"])+" "+self._person(); merchants=random.randint(5,5000)
        record={"customer_id":f"ftcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"contact_name":self._person(),"contact_email":f"finance_{secrets.token_hex(3)}@customer.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","customer_type":customer_type or random.choice(["Merchant","Bank","Marketplace","SaaS","Lender","Retailer","Agency","Startup"]),"industry":random.choice(["Retail","Banking","Marketplace","SaaS","Logistics","Government","Energy","Education"]),"city":random.choice(self.CITIES),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","employees_count":random.randint(10,8000),"merchants_count":merchants,"payment_methods":random.sample(["Card","Wallet","Bank Transfer","Apple Pay","BNPL"],k=random.randint(2,4)),"monthly_spend":round(random.uniform(2500,150000),2),"monthly_volume":round(random.uniform(50000,5000000),2),"risk_level":random.choice(["Low","Medium","High"]),"kyc_verified":random.choice([True,True,False]),"settlement_enabled":random.choice([True,True,False]),"payout_schedule":random.choice(["Daily","Weekly","Biweekly","Monthly"]),"compliance_frameworks":random.sample(self.FRAMEWORKS,k=random.randint(1,3)),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","new","pending_kyc","vip","inactive"]),"notes":random.choice(["","KYC verified","High volume","Weekly settlement","Compliance review"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate FinTech Payment Transaction")
    def generate_fintech_payment_transaction(self,platform=None,customer=None,transaction_date=None,amount=None,currency=None,fee_percent=None,status=None,overrides=None):
        """Generates a payment transaction with gross amount, fee, VAT on fee, net amount and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``transaction_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``currency`` (default ``None``): ISO currency code override (for example ``SAR``).
        - ``fee_percent`` (default ``None``): Optional fee percent value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``transaction_id``, ``transaction_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``date``, ``time``, ``amount``, ``currency``, ``fee_percent``, ``fee_amount``, ``vat_percent``, ``vat_amount``, ``net_amount``, ``total``, ``payment_method``, ``channel``, ``status_code``, ``fraud_score``, ``risk_flag``, ``customer_fee_paid``, ``settled``, ``platform``, ``customer``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate FinTech Payment Transaction |
        """
        platform=platform or self.generate_fintech_platform(); customer=customer or self.generate_fintech_customer(platform=platform); day=date.fromisoformat(str(transaction_date)) if transaction_date else self._date_from_days(0); amt=float(amount) if amount is not None else round(random.uniform(20,15000),2); fp=float(fee_percent) if fee_percent is not None else round(random.uniform(1.0,2.8),2); fee=round(amt*fp/100.0,2); vat=round(fee*0.15,2); net=round(amt-fee,2)
        record={"transaction_id":f"ftt_{secrets.token_hex(4)}","transaction_code":f"TXN-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"time":random.choice(["00:15","08:20","10:45","12:30","15:10","18:40","21:55"]),"amount":amt,"currency":currency or "SAR","fee_percent":fp,"fee_amount":fee,"vat_percent":15.0,"vat_amount":vat,"net_amount":net,"total":round(amt,2),"payment_method":random.choice(["Card","Wallet","Bank Transfer","Apple Pay","BNPL"]),"channel":random.choice(["Online","POS","Mobile App","API","Invoice"]),"status_code":random.choice(["00","00","00","51","05"]),"fraud_score":random.randint(1,100),"risk_flag":random.choice(["Low","Low","Medium","High"]),"customer_fee_paid":random.choice([True,False]),"settled":random.choice([True,True,False]),"platform":platform,"customer":customer,"status":status or random.choice(["authorized","captured","captured","captured","failed","refunded","pending"]),"notes":random.choice(["","Captured successfully","Fraud check passed","Settled daily","Customer fee applied"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate FinTech Refund")
    def generate_fintech_refund(self,platform=None,transaction=None,customer=None,refund_date=None,amount=None,reason=None,status=None,overrides=None):
        """Generates a refund with refund amount, VAT, total and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``transaction`` (default ``None``): Optional transaction value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``refund_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``reason`` (default ``None``): Optional reason value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``refund_id``, ``refund_code``, ``platform_id``, ``transaction_id``, ``transaction_code``, ``customer_id``, ``customer_name``, ``date``, ``amount``, ``vat_percent``, ``vat_amount``, ``total``, ``reason``, ``refund_method``, ``fee_reversed``, ``processed_by``, ``platform``, ``transaction``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate FinTech Refund |
        """
        platform=platform or self.generate_fintech_platform(); transaction=transaction or self.generate_fintech_payment_transaction(platform=platform); customer=customer or transaction.get("customer") or self.generate_fintech_customer(platform=platform); day=date.fromisoformat(str(refund_date)) if refund_date else self._date_from_days(0); original=float(transaction.get("amount",1000.0)); amt=float(amount) if amount is not None else round(original*random.uniform(0.2,1.0),2); vat=round(amt*0.15,2)
        record={"refund_id":f"ftr_{secrets.token_hex(4)}","refund_code":f"REF-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"transaction_id":transaction.get("transaction_id"),"transaction_code":transaction.get("transaction_code"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"amount":amt,"vat_percent":15.0,"vat_amount":vat,"total":round(amt+vat,2),"reason":reason or random.choice(["Customer request","Duplicate payment","Fraud","Service not delivered","Product return","Chargeback"]),"refund_method":random.choice(["Original Card","Wallet","Bank Transfer","Store Credit"]),"fee_reversed":random.choice([True,False]),"processed_by":self._person(),"platform":platform,"transaction":transaction,"customer":customer,"currency":"SAR","status":status or random.choice(["requested","requested","approved","processed","processed","rejected"]),"notes":random.choice(["","Customer requested","Refund approved","Original method credited","Chargeback initiated"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate FinTech Settlement")
    def generate_fintech_settlement(self,platform=None,customer=None,settlement_date=None,transactions_count=None,gross_amount=None,fee_percent=None,status=None,overrides=None):
        """Generates a merchant settlement with transaction count, gross amount, fee, VAT and net payout.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``settlement_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``transactions_count`` (default ``None``): Optional number of transactions items; randomized when omitted.
        - ``gross_amount`` (default ``None``): Optional gross amount override; calculated when omitted.
        - ``fee_percent`` (default ``None``): Optional fee percent value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``settlement_id``, ``settlement_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``date``, ``transactions_count``, ``gross_amount``, ``fee_percent``, ``fee_amount``, ``vat_percent``, ``vat_amount``, ``net_amount``, ``total``, ``payout_method``, ``payout_reference``, ``reconciled``, ``platform``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate FinTech Settlement |
        """
        platform=platform or self.generate_fintech_platform(); customer=customer or self.generate_fintech_customer(platform=platform); day=date.fromisoformat(str(settlement_date)) if settlement_date else self._date_from_days(0); count=int(transactions_count) if transactions_count is not None else random.randint(5,200); gross=float(gross_amount) if gross_amount is not None else round(random.uniform(5000,250000),2); fp=float(fee_percent) if fee_percent is not None else round(random.uniform(0.8,2.2),2); fee=round(gross*fp/100.0,2); vat=round(fee*0.15,2); net=round(gross-fee,2)
        record={"settlement_id":f"fts_{secrets.token_hex(4)}","settlement_code":f"STL-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"transactions_count":count,"gross_amount":gross,"fee_percent":fp,"fee_amount":fee,"vat_percent":15.0,"vat_amount":vat,"net_amount":net,"total":round(net,2),"payout_method":random.choice(["Bank Transfer","Wallet","Instant Payout"]),"payout_reference":f"PAY-{random.randint(100000,999999)}","reconciled":random.choice([True,True,False]),"platform":platform,"customer":customer,"currency":"SAR","status":status or random.choice(["pending","processing","completed","completed","completed","failed"]),"notes":random.choice(["","Settlement processed","Payout sent","Reconciled with bank","Scheduled payout"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate FinTech Subscription")
    def generate_fintech_subscription(self,platform=None,customer_name=None,plan=None,months=None,units=None,start_date=None,status=None,overrides=None):
        """Generates a fintech subscription with plan, units, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``units`` (default ``None``): Optional units value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``platform_id``, ``platform_name``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``units``, ``price_per_month``, ``modules_included``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``onboarding_included``, ``support_level``, ``auto_renew``, ``paid``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate FinTech Subscription |
        """
        platform=platform or self.generate_fintech_platform(); customer_name=customer_name or random.choice(["Al Noor Retail","Saudi Bank","Gulf Pay","Crescent Store","Falcon Finance","Oasis Market","Cedar Group"]); plan=plan if plan in self.PLANS else random.choice(list(self.PLANS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); count=int(units) if units is not None else random.choice([5,10,25,50,100]); price=float(self.PLANS[plan]); sub=round(price*(count/10.0 if plan in ("Merchant Add-on","KYC Add-on") else 1)*dur/12.0,2); dp=15 if dur>=12 else (8 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"subscription_id":f"ftsub_{secrets.token_hex(4)}","subscription_number":f"SUB-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"customer_name":customer_name,"plan":plan,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"units":count,"price_per_month":price,"modules_included":random.sample(platform.get("modules",self.MODULES),k=min(len(platform.get("modules",self.MODULES)),random.randint(5,9))),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"onboarding_included":True,"support_level":random.choice(["Standard","Priority","Dedicated"]),"auto_renew":random.choice([True,True,False]),"paid":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["trial","active","active","pending","paused","expired","cancelled"]),"notes":random.choice(["","Annual discount","Onboarding scheduled","Priority support","Renewal in 30 days"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate FinTech Compliance Audit")
    def generate_fintech_compliance_audit(self,platform=None,customer=None,consultant=None,framework=None,audit_date=None,controls_failed=None,status=None,overrides=None):
        """Generates a compliance audit with controls, score, grade, pass status, fee, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``consultant`` (default ``None``): Optional consultant value; the default or a generated value is used when omitted.
        - ``framework`` (default ``None``): Optional framework value; the default or a generated value is used when omitted.
        - ``audit_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``controls_failed`` (default ``None``): Optional controls failed value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``audit_id``, ``audit_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``consultant_id``, ``consultant_name``, ``framework``, ``date``, ``controls_total``, ``controls_passed``, ``controls_failed``, ``score``, ``grade``, ``passed``, ``failed_controls``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``next_audit_months``, ``certificate_issued``, ``platform``, ``customer``, ``consultant``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate FinTech Compliance Audit |
        """
        platform=platform or self.generate_fintech_platform(); customer=customer or self.generate_fintech_customer(platform=platform); consultant=consultant or self.generate_fintech_consultant(platform=platform); fw=framework or random.choice(self.FRAMEWORKS); day=date.fromisoformat(str(audit_date)) if audit_date else self._date_from_days(0); total=max(20,random.choice([40,60,80,100,120,150])); failed=int(controls_failed) if controls_failed is not None else random.randint(0,20); failed=min(failed,total); passed=total-failed; score=round(passed/total*100.0,1); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(2000,12000),2); vat=round(fee*0.15,2)
        record={"audit_id":f"ftca_{secrets.token_hex(4)}","audit_code":f"AUD-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"consultant_id":consultant.get("consultant_id"),"consultant_name":consultant.get("name"),"framework":fw,"date":day.isoformat(),"controls_total":total,"controls_passed":passed,"controls_failed":failed,"score":score,"grade":grade,"passed":score>=80,"failed_controls":random.sample(["KYC monitoring","Transaction monitoring","Access control","Encryption","Logging","Vendor management","Fraud alerts","Data retention"],k=min(failed,8)),"corrective_action":"None" if score>=80 else random.choice(["Improve KYC","Add fraud alerts","Fix access controls","Encrypt data","Update retention policy"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"next_audit_months":random.choice([3,6,12]),"certificate_issued":score>=80,"platform":platform,"customer":customer,"consultant":consultant,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","passed","failed"]),"notes":random.choice(["","Audit passed","Controls failed","Remediation plan","Certificate issued"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate FinTech Risk Assessment")
    def generate_fintech_risk_assessment(self,platform=None,customer=None,consultant=None,assessment_date=None,findings=None,status=None,overrides=None):
        """Generates a risk assessment with findings, risk score, level, approval, fee, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``consultant`` (default ``None``): Optional consultant value; the default or a generated value is used when omitted.
        - ``assessment_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``findings`` (default ``None``): Optional findings value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``assessment_id``, ``assessment_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``consultant_id``, ``consultant_name``, ``date``, ``findings_count``, ``findings``, ``risk_score``, ``risk_level``, ``approved``, ``approval_conditions``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``review_months``, ``platform``, ``customer``, ``consultant``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate FinTech Risk Assessment |
        """
        platform=platform or self.generate_fintech_platform(); customer=customer or self.generate_fintech_customer(platform=platform); consultant=consultant or self.generate_fintech_consultant(platform=platform); day=date.fromisoformat(str(assessment_date)) if assessment_date else self._date_from_days(0); count=int(findings) if findings is not None else random.randint(0,8); score=min(100,max(0,20+count*random.randint(7,12))); level="Low" if score<=30 else ("Medium" if score<=60 else ("High" if score<=80 else "Critical")); approved=score<=60; fee=round(random.uniform(500,2500),2); vat=round(fee*0.15,2)
        record={"assessment_id":f"ftra_{secrets.token_hex(4)}","assessment_code":f"RISK-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"consultant_id":consultant.get("consultant_id"),"consultant_name":consultant.get("name"),"date":day.isoformat(),"findings_count":count,"findings":random.sample(["High fraud rate","Incomplete KYC","Weak authentication","Unusual refunds","High chargebacks","Poor settlement controls","Missing audit logs"],k=min(count,7)),"risk_score":score,"risk_level":level,"approved":approved,"approval_conditions":"Standard monitoring" if approved else random.choice(["Enhanced due diligence","Additional documents","Lower limits","Manual review"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"review_months":random.choice([3,6,12]),"platform":platform,"customer":customer,"consultant":consultant,"currency":"SAR","status":status or random.choice(["draft","completed","completed","approved","rejected"]),"notes":random.choice(["","Low risk approved","Enhanced review required","Monitoring set","Documents requested"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate FinTech Platform Invoice")
    def generate_fintech_platform_invoice(self,platform=None,subscription=None,payment_transaction=None,refund=None,settlement=None,compliance_audit=None,risk_assessment=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled fintech invoice from subscriptions, transactions, refunds, settlements, audits and risk assessments.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``payment_transaction`` (default ``None``): Optional payment transaction value; the default or a generated value is used when omitted.
        - ``refund`` (default ``None``): Optional refund value; the default or a generated value is used when omitted.
        - ``settlement`` (default ``None``): Optional settlement value; the default or a generated value is used when omitted.
        - ``compliance_audit`` (default ``None``): Optional compliance audit value; the default or a generated value is used when omitted.
        - ``risk_assessment`` (default ``None``): Optional risk assessment value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``platform_id``, ``platform_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``platform``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate FinTech Platform Invoice |
        """
        platform=platform or self.generate_fintech_platform(); items=[]
        if subscription: items.append({"description":f"{subscription.get('plan','')} ({subscription.get('units',0)} units, {subscription.get('months',1)} months)","quantity":1,"unit_price":float(subscription.get("subtotal",0.0))})
        if payment_transaction: items.append({"description":f"Payment processing fee: {payment_transaction.get('transaction_code','')}","quantity":1,"unit_price":float(payment_transaction.get("fee_amount",0.0))})
        if settlement: items.append({"description":f"Settlement processing fee: {settlement.get('settlement_code','')}","quantity":1,"unit_price":float(settlement.get("fee_amount",0.0))})
        if refund: items.append({"description":f"Refund handling: {refund.get('refund_code','')}","quantity":1,"unit_price":float(refund.get("vat_amount",0.0))})
        if compliance_audit: items.append({"description":f"Compliance audit: {compliance_audit.get('framework','')}","quantity":1,"unit_price":float(compliance_audit.get("fee",0.0))})
        if risk_assessment: items.append({"description":f"Risk assessment: {risk_assessment.get('risk_level','')}","quantity":1,"unit_price":float(risk_assessment.get("fee",0.0))})
        if not items: items.append({"description":"FinTech platform subscription","quantity":1,"unit_price":float(self.PLANS["Starter"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"fti_{secrets.token_hex(4)}","invoice_number":f"INV-FIN-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=15)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Online","Cheque"]),"platform":platform,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Subscription included","Processing fees included","Compliance audit included"])}
        return self._merge_overrides(record,overrides)
