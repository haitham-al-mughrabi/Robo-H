import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class SaaSProductDataGenerator:
    """Robot Framework library for SaaS-product test data: SaaS companies, products, customers, subscriptions, usage metrics, payments, invoices, feature requests, churn risks and support tickets.

    Generators are dynamic, derive subscription fees, seat overage costs, payment fees, churn scores, SLA outcomes and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate SaaS Company | city=Riyadh |
    | ${subscription}= | Generate SaaS Subscription | seats=25 | months=12 |
    | ${metric}= | Generate SaaS Usage Metric | active_users=30 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    CATEGORIES=["CRM","Project Management","HR","Accounting","Analytics","Marketing","Customer Support","E-Commerce","Education","Healthcare","Security","Developer Tools"]
    PLANS={"Free":0.0,"Starter":0.6,"Professional":1.0,"Business":1.6,"Enterprise":2.8,"Team":1.3,"Growth":1.8}
    PRICING_MODELS=["Per Seat","Flat","Tiered","Usage-Based","Freemium","Hybrid"]
    INDUSTRIES=["Banking","Retail","Healthcare","Government","Logistics","Telecom","Energy","Education","SaaS","Media"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    COMPANIES=["CloudSuite","Al Noor SaaS","StackFlow","BrightApps","Nexus Cloud","DigitalDesk","WorkPilot","DataPulse"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(SaaSProductDataGenerator.NAMES)} {random.choice(SaaSProductDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get SaaS Product Categories")
    def get_saas_product_categories(self):
        """Returns supported SaaS product categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get SaaS Product Categories |
        """
        return list(self.CATEGORIES)
    @keyword("Get SaaS Plans")
    def get_saas_plans(self):
        """Returns supported SaaS plan names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get SaaS Plans |
        """
        return list(self.PLANS.keys())
    @keyword("Generate SaaS Company")
    def generate_saas_company(self,name=None,city=None,status=None,overrides=None):
        """Generates a SaaS company with products, customers, employees, plans, cloud regions and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``founder_name``, ``ceo_name``, ``cto_name``, ``support_lead``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``products_count``, ``customers_count``, ``employees``, ``categories``, ``plans``, ``cloud_provider``, ``regions``, ``uptime_sla``, ``support_hours``, ``trial_days``, ``sso_available``, ``api_available``, ``mobile_app``, ``data_residency``, ``iso_27001``, ``soc2``, ``free_plan``, ``annual_discount_percent``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate SaaS Company |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.COMPANIES)} {city}"
        record={"company_id":f"saasc_{secrets.token_hex(4)}","company_code":f"SAS-{city[:3].upper()}-{random.randint(10,99)}","name":name,"founder_name":self._person(),"ceo_name":self._person(),"cto_name":self._person(),"support_lead":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"hello_{secrets.token_hex(3)}@saas.example.sa","website":f"https://www.saas_{secrets.token_hex(2)}.example.sa","products_count":random.randint(1,12),"customers_count":random.randint(10,2000),"employees":random.randint(10,300),"categories":random.sample(self.CATEGORIES,k=random.randint(1,4)),"plans":random.sample(list(self.PLANS.keys()),k=min(len(list(self.PLANS.keys())), random.randint(3,6))),"cloud_provider":random.choice(["AWS","Azure","Google Cloud","Oracle Cloud","Hybrid"]),"regions":random.sample(["Saudi Arabia","UAE","Bahrain","Europe","US East","Asia"],k=random.randint(1,4)),"uptime_sla":random.choice(["99.9%","99.95%","99.99%"]),"support_hours":random.choice(["Business hours","12x5","24x7"]),"trial_days":random.choice([7,14,30,60]),"sso_available":random.choice([True,True,False]),"api_available":random.choice([True,True,True]),"mobile_app":random.choice([True,True,False]),"data_residency":random.choice([True,True,False]),"iso_27001":random.choice([True,False]),"soc2":random.choice([True,False]),"free_plan":random.choice([True,True,False]),"annual_discount_percent":random.choice([10,15,20,25]),"staff_count":random.randint(15,350),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1300),"currency":"SAR","status":status or random.choice(["active","active","growing","launching","inactive"]),"notes":random.choice(["","Multi-product","24x7 support","SOC 2 certified","Free plan available"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate SaaS Product")
    def generate_saas_product(self,company=None,name=None,category=None,pricing_model=None,base_monthly_price=None,status=None,overrides=None):
        """Generates a SaaS product with category, pricing model, prices, trial, features, integrations and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``pricing_model`` (default ``None``): Optional pricing model value; the default or a generated value is used when omitted.
        - ``base_monthly_price`` (default ``None``): Optional base monthly price override; calculated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``product_code``, ``company_id``, ``company_name``, ``name``, ``category``, ``pricing_model``, ``base_monthly_price``, ``per_seat_price``, ``annual_price``, ``trial_days``, ``features``, ``features_count``, ``integrations``, ``api_available``, ``sso_included``, ``mobile_app``, ``languages``, ``regions``, ``free_plan``, ``launch_date``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate SaaS Product |
        """
        company=company or self.generate_saas_company(); category=category or random.choice(company.get("categories",self.CATEGORIES)); name=name or f"{random.choice(['Smart','Cloud','Pro','Unified','Next','Flow','Insight'])} {category}"; base=float(base_monthly_price) if base_monthly_price is not None else round(random.uniform(49,1500),2); per_seat=round(base*random.uniform(0.08,0.25),2); model=pricing_model or random.choice(self.PRICING_MODELS); trial=int(company.get("trial_days",14) or 14)
        record={"product_id":f"saasp_{secrets.token_hex(4)}","product_code":f"PRD-{random.randint(1000,9999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"category":category,"pricing_model":model,"base_monthly_price":base,"per_seat_price":per_seat,"annual_price":round(base*12*(1-float(company.get("annual_discount_percent",15) or 15)/100.0),2),"trial_days":trial,"features":random.sample(["Dashboard","Reports","Automation","Workflows","API","SSO","Audit Logs","Custom Fields","Mobile App","Integrations","Roles","Export"],k=random.randint(5,10)),"features_count":random.randint(5,40),"integrations":random.sample(["Slack","Microsoft Teams","Google Workspace","Salesforce","HubSpot","QuickBooks","Zapier","Stripe","WhatsApp","Zoom"],k=random.randint(2,5)),"api_available":random.choice([True,True,True,False]),"sso_included":random.choice([True,True,False]),"mobile_app":random.choice([True,True,False]),"languages":random.sample(["Arabic","English","French","Turkish"],k=random.randint(1,3)),"regions":random.sample(company.get("regions",["Saudi Arabia","UAE"]),k=min(len(company.get("regions",["Saudi Arabia","UAE"])),random.randint(1,3))),"free_plan":model=="Freemium" or random.choice([False,False,True]),"launch_date":self._date_from_days(-random.randint(0,1500)).isoformat(),"company":company,"currency":"SAR","status":status or random.choice(["active","active","active","beta","maintenance","deprecated"]),"notes":random.choice(["","Most popular","API included","AI-powered","Enterprise ready"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate SaaS Customer")
    def generate_saas_customer(self,company=None,name=None,industry=None,employees=None,status=None,overrides=None):
        """Generates a SaaS customer with industry, size, contact, plan, seats, spend and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``industry`` (default ``None``): Optional industry value; the default or a generated value is used when omitted.
        - ``employees`` (default ``None``): Optional employees value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``company_name``, ``name``, ``industry``, ``employees``, ``contact_name``, ``contact_title``, ``email``, ``phone``, ``city``, ``country``, ``current_plan``, ``seats``, ``monthly_spend``, ``trial``, ``signup_date``, ``onboarding_completed``, ``referral_source``, ``satisfaction_score``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate SaaS Customer |
        """
        company=company or self.generate_saas_company(); name=name or f"{random.choice(['Al Noor','Gulf','Saudi','Kingdom','Desert','Blue','Prime','Future'])} {random.choice(['Bank','Retail','Hospital','Logistics','Fintech','Agency','Academy','Corp'])}"; emp=int(employees) if employees is not None else random.choice([20,50,100,250,500,1000,2500]); plan=random.choice(list(self.PLANS.keys())); seats=random.choice([5,10,25,50,100,250,500])
        record={"customer_id":f"saascu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"industry":industry or random.choice(self.INDUSTRIES),"employees":emp,"contact_name":self._person(),"contact_title":random.choice(["CEO","CTO","COO","IT Manager","Head of Operations","Product Manager"]),"email":f"admin_{secrets.token_hex(3)}@customer.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","city":random.choice(self.CITIES),"country":random.choice(["Saudi Arabia","Saudi Arabia","Saudi Arabia","UAE","Kuwait","Bahrain"]),"current_plan":plan,"seats":seats,"monthly_spend":round(seats*random.uniform(30,120),2),"trial":random.choice([True,False]),"signup_date":self._date_from_days(-random.randint(1,900)).isoformat(),"onboarding_completed":random.choice([True,True,False]),"referral_source":random.choice(["Website","Google","Partner","Referral","Event","Outbound"]),"satisfaction_score":round(random.uniform(3.5,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["trial","active","active","active","past_due","churned","paused"]),"notes":random.choice(["","Power user","Needs onboarding","Expansion opportunity","Renewal upcoming"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate SaaS Subscription")
    def generate_saas_subscription(self,company=None,product=None,customer=None,plan=None,seats=None,months=None,start_date=None,monthly_fee=None,status=None,overrides=None):
        """Generates a subscription with plan, seats, term, derived monthly fee, discount, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``seats`` (default ``None``): Optional seats value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``monthly_fee`` (default ``None``): Optional monthly fee value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``company_id``, ``product_id``, ``product_name``, ``customer_id``, ``customer_name``, ``plan``, ``seats``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``billing_cycle``, ``auto_renew``, ``trial_ended``, ``included_features``, ``support_level``, ``sla_uptime``, ``renewal_notice_days``, ``company``, ``product``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate SaaS Subscription |
        """
        company=company or self.generate_saas_company(); product=product or self.generate_saas_product(company=company); customer=customer or self.generate_saas_customer(company=company); plan=plan if plan in self.PLANS else random.choice(list(self.PLANS.keys())); seat_count=int(seats) if seats is not None else int(customer.get("seats",10) or 10); dur=int(months) if months is not None else random.choice([3,6,12,24,36]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); mult=float(self.PLANS[plan]); fee=float(monthly_fee) if monthly_fee is not None else round(float(product.get("base_monthly_price",200.0))*mult+float(product.get("per_seat_price",30.0))*seat_count,2); sub=round(fee*dur,2); dp=15 if dur>=24 else (10 if dur>=12 else (5 if dur>=6 else 0)); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"subscription_id":f"saassub_{secrets.token_hex(4)}","subscription_number":f"SUB-{random.randint(100000,999999)}","company_id":company.get("company_id"),"product_id":product.get("product_id"),"product_name":product.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"plan":plan,"seats":seat_count,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"monthly_fee":fee,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"billing_cycle":random.choice(["Monthly","Annual","Quarterly"]),"auto_renew":random.choice([True,False]),"trial_ended":random.choice([True,True,False]),"included_features":random.sample(product.get("features",["Dashboard","Reports","API","SSO"]),k=min(len(product.get("features",["Dashboard","Reports","API","SSO"])),random.randint(3,6))),"support_level":random.choice(["Standard","Priority","24x7","Dedicated"]),"sla_uptime":random.choice(["99.5%","99.9%","99.95%","99.99%"]),"renewal_notice_days":random.choice([30,60,90]),"company":company,"product":product,"customer":customer,"currency":"SAR","status":status or random.choice(["trial","active","active","active","past_due","cancelled","expired"]),"notes":random.choice(["","Annual contract","Seat expansion expected","Auto-renew enabled","Renewal review scheduled"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate SaaS Usage Metric")
    def generate_saas_usage_metric(self,company=None,product=None,customer=None,subscription=None,metric_date=None,active_users=None,storage_gb=None,api_calls=None,status=None,overrides=None):
        """Generates a usage metric with active users, seat overage, overage cost, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``metric_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``active_users`` (default ``None``): Optional active users value; the default or a generated value is used when omitted.
        - ``storage_gb`` (default ``None``): Optional storage gb value; the default or a generated value is used when omitted.
        - ``api_calls`` (default ``None``): Optional api calls value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``metric_id``, ``metric_code``, ``company_id``, ``product_id``, ``product_name``, ``customer_id``, ``customer_name``, ``subscription_id``, ``date``, ``active_users``, ``seats``, ``seat_utilization_percent``, ``overage_users``, ``storage_gb``, ``api_calls``, ``api_calls_included``, ``features_used``, ``login_days``, ``health_score``, ``overage_cost``, ``vat_percent``, ``vat_amount``, ``total``, ``company``, ``product``, ``customer``, ``subscription``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate SaaS Usage Metric |
        """
        company=company or self.generate_saas_company(); product=product or self.generate_saas_product(company=company); customer=customer or self.generate_saas_customer(company=company); subscription=subscription or self.generate_saas_subscription(company=company,product=product,customer=customer); day=date.fromisoformat(str(metric_date)) if metric_date else self._date_from_days(0); active=int(active_users) if active_users is not None else max(1,int(subscription.get("seats",10) or 10)+random.randint(-3,15)); storage=float(storage_gb) if storage_gb is not None else round(random.uniform(1,500),1); calls=int(api_calls) if api_calls is not None else random.randint(0,500000); seats=int(subscription.get("seats",10) or 10); overage_users=max(0,active-seats); overage_cost=round(overage_users*float(product.get("per_seat_price",30.0)),2); vat=round(overage_cost*0.15,2)
        record={"metric_id":f"saasum_{secrets.token_hex(4)}","metric_code":f"USG-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","company_id":company.get("company_id"),"product_id":product.get("product_id"),"product_name":product.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"subscription_id":subscription.get("subscription_id"),"date":day.isoformat(),"active_users":active,"seats":seats,"seat_utilization_percent":round(active/max(1,seats)*100.0,1),"overage_users":overage_users,"storage_gb":storage,"api_calls":calls,"api_calls_included":random.choice([10000,50000,100000,500000,1000000]),"features_used":random.sample(product.get("features",["Dashboard","Reports","API","SSO"]),k=min(len(product.get("features",["Dashboard","Reports","API","SSO"])),random.randint(1,4))),"login_days":random.randint(1,31),"health_score":max(0,min(100,100-int(max(0,active-seats)*2)-random.randint(0,20))),"overage_cost":overage_cost,"vat_percent":15.0,"vat_amount":vat,"total":round(overage_cost+vat,2),"company":company,"product":product,"customer":customer,"subscription":subscription,"currency":"SAR","status":status or random.choice(["recorded","recorded","recorded","processed","billed"]),"notes":random.choice(["","Seat overage detected","High API usage","Expansion opportunity","Healthy usage"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate SaaS Payment")
    def generate_saas_payment(self,company=None,customer=None,subscription=None,amount=None,payment_date=None,status=None,overrides=None):
        """Generates a payment with method, processing fee, net amount and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``payment_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``payment_id``, ``payment_number``, ``company_id``, ``customer_id``, ``customer_name``, ``subscription_id``, ``date``, ``amount``, ``currency``, ``method``, ``processing_fee_percent``, ``processing_fee_fixed``, ``processing_fee``, ``net_amount``, ``gateway``, ``transaction_id``, ``card_last4``, ``invoice_number``, ``refunded``, ``company``, ``customer``, ``subscription``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate SaaS Payment |
        """
        company=company or self.generate_saas_company(); customer=customer or self.generate_saas_customer(company=company); subscription=subscription or self.generate_saas_subscription(company=company,customer=customer); day=date.fromisoformat(str(payment_date)) if payment_date else self._date_from_days(0); amt=float(amount) if amount is not None else float(subscription.get("monthly_fee",500.0)); pct=random.choice([2.2,2.5,2.9,3.2]); fixed=random.choice([0.0,0.5,1.0]); fee=round(amt*pct/100.0+fixed,2); net=round(amt-fee,2)
        record={"payment_id":f"saaspay_{secrets.token_hex(4)}","payment_number":f"PAY-{random.randint(100000,999999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"subscription_id":subscription.get("subscription_id"),"date":day.isoformat(),"amount":amt,"currency":"SAR","method":random.choice(["Card","Mada","Visa","Mastercard","Bank Transfer","Apple Pay","STC Pay"]),"processing_fee_percent":pct,"processing_fee_fixed":fixed,"processing_fee":fee,"net_amount":net,"gateway":random.choice(["Stripe","PayTabs","HyperPay","Moyasar","Tap"]),"transaction_id":f"txn_{secrets.token_hex(5)}","card_last4":f"{random.randint(1000,9999)}","invoice_number":f"INV-SAS-{random.randint(100000,999999)}","refunded":random.choice([False,False,False,True]),"company":company,"customer":customer,"subscription":subscription,"status":status or random.choice(["pending","succeeded","succeeded","succeeded","failed","refunded"]),"notes":random.choice(["","Auto-charged","Payment retried","Receipt emailed","Manual payment"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate SaaS Invoice")
    def generate_saas_invoice(self,company=None,customer=None,subscription=None,usage_metric=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled SaaS invoice from subscriptions and usage metrics.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``usage_metric`` (default ``None``): Optional usage metric value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``customer_id``, ``customer_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate SaaS Invoice |
        """
        company=company or self.generate_saas_company()
        if customer is None: customer=(subscription or {}).get("customer") or (usage_metric or {}).get("customer") or self.generate_saas_customer(company=company)
        items=[]
        if subscription: items.append({"description":f"{subscription.get('plan','')} subscription ({subscription.get('seats',0)} seats, {subscription.get('months',1)} months)","quantity":1,"unit_price":float(subscription.get("subtotal",0.0))})
        if usage_metric and float(usage_metric.get("overage_cost",0.0) or 0.0)>0: items.append({"description":f"Seat overage ({usage_metric.get('overage_users',0)} users)","quantity":1,"unit_price":float(usage_metric.get("overage_cost",0.0))})
        if not items: items.append({"description":"SaaS subscription","quantity":1,"unit_price":500.0})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"saasi_{secrets.token_hex(4)}","invoice_number":f"INV-SAS-{random.randint(100000,999999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=15)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Mada","Apple Pay"]),"company":company,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Subscription included","Overage included","Annual billing"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate SaaS Feature Request")
    def generate_saas_feature_request(self,company=None,product=None,customer=None,title=None,category=None,votes=None,priority=None,status=None,overrides=None):
        """Generates a feature request with votes, priority, effort, target quarter and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``category`` (default ``None``): Category value override.
        - ``votes`` (default ``None``): Optional votes value; the default or a generated value is used when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``request_id``, ``request_code``, ``company_id``, ``product_id``, ``product_name``, ``customer_id``, ``customer_name``, ``title``, ``category``, ``description``, ``votes``, ``priority``, ``effort_days``, ``target_quarter``, ``status_detail``, ``requested_date``, ``target_date``, ``customer_tier``, ``revenue_influenced``, ``owner_team``, ``company``, ``product``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate SaaS Feature Request |
        """
        company=company or self.generate_saas_company(); product=product or self.generate_saas_product(company=company); customer=customer or self.generate_saas_customer(company=company); title=title or random.choice(["Bulk import","Custom dashboards","Arabic RTL support","Mobile offline mode","Advanced permissions","Webhook retries","SSO with Azure AD","Usage alerts"]); cat=category or random.choice(["Reporting","Integrations","Security","UX","Mobile","API","Billing","AI"]); vote_count=int(votes) if votes is not None else random.randint(1,300); day=self._date_from_days(0); quarter=f"Q{random.randint(1,4)} {day.year}"
        record={"request_id":f"saasfr_{secrets.token_hex(4)}","request_code":f"FR-{random.randint(10000,99999)}","company_id":company.get("company_id"),"product_id":product.get("product_id"),"product_name":product.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"title":title,"category":cat,"description":random.choice(["Requested during quarterly review","Multiple customers asked","Needed for enterprise deal","Improves onboarding","Blocks expansion"]),"votes":vote_count,"priority":priority or random.choice(["Low","Medium","Medium","High","Critical"]),"effort_days":random.choice([3,5,8,13,21,34,55]),"target_quarter":quarter,"status_detail":random.choice(["Under review","In design","Planned","In development","Blocked by dependency"]),"requested_date":self._date_from_days(-random.randint(0,180)).isoformat(),"target_date":self._date_from_days(random.randint(14,180)).isoformat(),"customer_tier":customer.get("current_plan"),"revenue_influenced":round(random.uniform(0,80000),2),"owner_team":random.choice(["Product","Engineering","Design","Platform","Security"]),"company":company,"product":product,"customer":customer,"currency":"SAR","status":status or random.choice(["new","under_review","planned","in_progress","shipped","declined"]),"notes":random.choice(["","Enterprise blocker","Quick win","Needs research","Customer champion"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate SaaS Churn Risk")
    def generate_saas_churn_risk(self,company=None,customer=None,subscription=None,usage_metric=None,status=None,overrides=None):
        """Generates a churn-risk assessment with health score, risk level, factors and recommended action.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``usage_metric`` (default ``None``): Optional usage metric value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``assessment_id``, ``assessment_code``, ``company_id``, ``customer_id``, ``customer_name``, ``subscription_id``, ``date``, ``health_score``, ``risk_level``, ``risk_probability_percent``, ``mrr``, ``arr``, ``renewal_date``, ``days_to_renewal``, ``seat_utilization_percent``, ``reasons``, ``recommended_action``, ``owner_name``, ``company``, ``customer``, ``subscription``, ``usage_metric``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate SaaS Churn Risk |
        """
        company=company or self.generate_saas_company(); customer=customer or self.generate_saas_customer(company=company); subscription=subscription or self.generate_saas_subscription(company=company,customer=customer); usage=usage_metric or self.generate_saas_usage_metric(company=company,customer=customer,subscription=subscription); day=self._date_from_days(0); util=float(usage.get("seat_utilization_percent",50.0)); score=max(0,min(100,int(util*0.4+random.uniform(20,60)))); level="Low" if score>=75 else ("Medium" if score>=50 else ("High" if score>=30 else "Critical")); reasons=random.sample(["Low seat utilization","No login in 14 days","Support tickets increased","Champion left company","Invoice overdue","Renewal approaching","Usage dropped 30%","Competitor evaluation"],k=random.randint(1,4))
        record={"assessment_id":f"saascr_{secrets.token_hex(4)}","assessment_code":f"CR-{random.randint(10000,99999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"subscription_id":subscription.get("subscription_id"),"date":day.isoformat(),"health_score":score,"risk_level":level,"risk_probability_percent":100-score,"mrr":float(subscription.get("monthly_fee",0.0)),"arr":round(float(subscription.get("monthly_fee",0.0))*12,2),"renewal_date":subscription.get("end_date"),"days_to_renewal":max(0,(date.fromisoformat(str(subscription.get("end_date"))) - day).days) if subscription.get("end_date") else random.randint(10,180),"seat_utilization_percent":util,"reasons":reasons,"recommended_action":"Immediate outreach" if level in ("High","Critical") else random.choice(["Schedule QBR","Check in with admin","Share best practices","Onboarding review","Upsell expansion"]),"owner_name":self._person(),"company":company,"customer":customer,"subscription":subscription,"usage_metric":usage,"currency":"SAR","status":status or random.choice(["open","open","in_progress","mitigated","resolved"]),"notes":random.choice(["","Champion engaged","Expansion opportunity","Renewal risk","Needs executive sponsor"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate SaaS Support Ticket")
    def generate_saas_support_ticket(self,company=None,product=None,customer=None,ticket_date=None,priority=None,category=None,first_response_minutes=None,resolution_hours=None,status=None,overrides=None):
        """Generates a support ticket with priority, response/recovery timings, SLA outcome and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``ticket_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``first_response_minutes`` (default ``None``): Optional duration/value for first response minutes; generated when omitted.
        - ``resolution_hours`` (default ``None``): Optional duration/value for resolution hours; generated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``ticket_id``, ``ticket_number``, ``company_id``, ``product_id``, ``product_name``, ``customer_id``, ``customer_name``, ``date``, ``subject``, ``category``, ``priority``, ``channel``, ``first_response_minutes``, ``resolution_hours``, ``sla_first_response_minutes``, ``sla_resolution_hours``, ``sla_met``, ``resolved_on_first_contact``, ``assignee_name``, ``satisfaction_rating``, ``escalated``, ``company``, ``product``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate SaaS Support Ticket |
        """
        company=company or self.generate_saas_company(); product=product or self.generate_saas_product(company=company); customer=customer or self.generate_saas_customer(company=company); day=date.fromisoformat(str(ticket_date)) if ticket_date else self._date_from_days(0); prio=priority or random.choice(["Low","Medium","High","Critical"]); cat=category or random.choice(["Billing","Technical","Onboarding","Feature","Account","Security","Integration"]); fr=int(first_response_minutes) if first_response_minutes is not None else random.randint(2,240); res=float(resolution_hours) if resolution_hours is not None else round(random.uniform(0.5,72),1); sla_hours={"Critical":4,"High":8,"Medium":24,"Low":48}.get(prio,24); sla_first={"Critical":15,"High":30,"Medium":120,"Low":480}.get(prio,120); met=fr<=sla_first and res<=sla_hours
        record={"ticket_id":f"saastk_{secrets.token_hex(4)}","ticket_number":f"TKT-{random.randint(100000,999999)}","company_id":company.get("company_id"),"product_id":product.get("product_id"),"product_name":product.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"subject":random.choice(["Cannot login","Invoice question","API error","Report missing data","Import failed","SSO issue","Seat increase request","Data export"]),"category":cat,"priority":prio,"channel":random.choice(["Email","Chat","Phone","Portal"]),"first_response_minutes":fr,"resolution_hours":res,"sla_first_response_minutes":sla_first,"sla_resolution_hours":sla_hours,"sla_met":met,"resolved_on_first_contact":random.choice([True,True,False]),"assignee_name":self._person(),"satisfaction_rating":random.choice([3,4,4,5,5]),"escalated":random.choice([False,False,True]),"company":company,"product":product,"customer":customer,"currency":"SAR","status":status or random.choice(["open","open","in_progress","pending_customer","resolved","resolved","closed"]),"notes":random.choice(["","Customer updated","Root cause found","Escalated to engineering","Resolved and confirmed"])}
        return self._merge_overrides(record,overrides)
