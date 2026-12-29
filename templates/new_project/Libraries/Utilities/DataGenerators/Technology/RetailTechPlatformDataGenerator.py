import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class RetailTechPlatformDataGenerator:
    """Robot Framework library for retail-technology test data: platforms, consultants, customers, products, sale orders, subscriptions, store audits, stock counts, training workshops and invoices.

    Generators are dynamic, derive product margins, sale order totals from quantities and discounts, subscription discounts, audit grades, stock variances, workshop margins and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${platform}= | Generate RetailTech Platform | city=Riyadh |
    | ${product}= | Generate Retail Product | cost=40 | price=80 | stock=120 |
    | ${order}= | Generate Retail Sale Order | quantity=5 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    MODULES=["Inventory","POS","Orders","Customers","Suppliers","Warehouses","Analytics","Loyalty","Promotions","Deliveries","Returns","Accounting"]
    PLANS={"Starter":199.0,"Growth":499.0,"Professional":999.0,"Enterprise":2499.0,"POS Add-on":399.0,"Loyalty Add-on":299.0}
    CATEGORIES=["Electronics","Fashion","Groceries","Beauty","Home","Sports","Toys","Books","Pharmacy","Pet Supplies"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    PLATFORMS=["RetailNova","Al Noor RetailTech","StoreHub","ShopBridge","ShelfIQ","Crescent Retail","Falcon POS","BrightStore"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(RetailTechPlatformDataGenerator.NAMES)} {random.choice(RetailTechPlatformDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get RetailTech Modules")
    def get_retailtech_modules(self):
        """Returns supported retail technology platform modules.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get RetailTech Modules |
        """
        return list(self.MODULES)
    @keyword("Get RetailTech Plans")
    def get_retailtech_plans(self):
        """Returns supported retail technology subscription plans.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get RetailTech Plans |
        """
        return list(self.PLANS.keys())
    @keyword("Generate RetailTech Platform")
    def generate_retailtech_platform(self,name=None,city=None,status=None,overrides=None):
        """Generates a retail-tech platform with modules, plans, features, integrations and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``platform_id``, ``platform_code``, ``name``, ``founder_name``, ``ceo_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``employees_count``, ``customers_count``, ``modules``, ``plans``, ``languages``, ``categories``, ``pos_support``, ``inventory_tracking``, ``barcode_scanner``, ``loyalty_program``, ``ecommerce_sync``, ``delivery_integration``, ``supplier_portal``, ``analytics_dashboard``, ``mobile_app``, ``multi_store``, ``accounting_sync``, ``currency``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate RetailTech Platform |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.PLATFORMS)} {city}"
        record={"platform_id":f"rtp_{secrets.token_hex(4)}","platform_code":f"RTL-{city[:3].upper()}-{random.randint(10,99)}","name":name,"founder_name":self._person(),"ceo_name":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Digital City'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"support_{secrets.token_hex(3)}@retailtech.example.sa","website":f"https://www.retailtech_{secrets.token_hex(2)}.example.sa","employees_count":random.randint(5,300),"customers_count":random.randint(5,1800),"modules":random.sample(self.MODULES,k=random.randint(5,10)),"plans":list(self.PLANS.keys()),"languages":random.sample(["Arabic","English","French","Urdu"],k=random.randint(1,3)),"categories":random.sample(self.CATEGORIES,k=random.randint(4,8)),"pos_support":random.choice([True,True,True]),"inventory_tracking":random.choice([True,True,True]),"barcode_scanner":random.choice([True,True,False]),"loyalty_program":random.choice([True,True,False]),"ecommerce_sync":random.choice([True,True,False]),"delivery_integration":random.choice([True,True,False]),"supplier_portal":random.choice([True,True,False]),"analytics_dashboard":random.choice([True,True,False]),"mobile_app":random.choice([True,True,False]),"multi_store":random.choice([True,True,False]),"accounting_sync":random.choice([True,True,False]),"currency":"SAR","rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1800),"status":status or random.choice(["active","active","growing","maintenance","inactive"]),"notes":random.choice(["","POS support","Inventory tracking","Loyalty program","Multi-store ready"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate RetailTech Consultant")
    def generate_retailtech_consultant(self,platform=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a retail-tech consultant with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultant_id``, ``consultant_code``, ``platform_id``, ``platform_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``clients_served``, ``languages``, ``hourly_rate``, ``rating``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate RetailTech Consultant |
        """
        platform=platform or self.generate_retailtech_platform(); name=name or self._person()
        record={"consultant_id":f"rtco_{secrets.token_hex(4)}","consultant_code":f"CONS-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@consultant.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["POS Implementation","Inventory Control","Retail Analytics","Loyalty Programs","Ecommerce Integration","Store Operations","Pricing","Supply Chain"]),"certifications":random.sample(["Retail Management","POS Certification","Inventory Certification","Analytics Certification","Project Management","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"clients_served":random.randint(5,300),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(160,650),2),"rating":round(random.uniform(4.1,5.0),1),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","on_project","on_leave","training","inactive"]),"notes":random.choice(["","POS expert","Inventory specialist","Bilingual","Retail analytics"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate RetailTech Customer")
    def generate_retailtech_customer(self,platform=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates a retail customer with business details, store count, sales, loyalty and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``platform_id``, ``platform_name``, ``name``, ``contact_name``, ``contact_email``, ``phone``, ``customer_type``, ``city``, ``district``, ``address``, ``stores_count``, ``monthly_sales``, ``sku_count``, ``loyalty_members``, ``ecommerce_enabled``, ``pos_terminals``, ``onboarding_complete``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate RetailTech Customer |
        """
        platform=platform or self.generate_retailtech_platform(); name=name or random.choice(["Al Noor Retail","Saudi Mart","Gulf Stores","Crescent Market","Falcon Retail","Oasis Shops","Cedar Trading","Green Mart"])+" "+self._person(); stores=random.randint(1,80)
        record={"customer_id":f"rtcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"contact_name":self._person(),"contact_email":f"retail_{secrets.token_hex(3)}@customer.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","customer_type":customer_type or random.choice(["SME","Retail Chain","Franchise","Ecommerce","Wholesaler","Grocery","Pharmacy","Fashion"]),"city":random.choice(self.CITIES),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","stores_count":stores,"monthly_sales":round(random.uniform(20000,2500000),2),"sku_count":random.randint(50,15000),"loyalty_members":random.randint(0,50000),"ecommerce_enabled":random.choice([True,True,False]),"pos_terminals":stores*random.randint(1,6),"onboarding_complete":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Multi-store","Loyalty program","Ecommerce sync","POS rollout"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Retail Product")
    def generate_retail_product(self,platform=None,customer=None,name=None,category=None,cost=None,price=None,stock=None,overrides=None):
        """Generates a retail product with category, cost, price, margin, stock and reorder level.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``cost`` (default ``None``): Optional cost override; calculated when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``stock`` (default ``None``): Optional stock value; the default or a generated value is used when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``platform_id``, ``customer_id``, ``name``, ``category``, ``brand``, ``supplier``, ``barcode``, ``cost``, ``price``, ``margin_amount``, ``margin_percent``, ``stock``, ``reorder_level``, ``unit``, ``taxable``, ``weight_kg``, ``shelf_location``, ``active``, ``platform``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Retail Product |
        """
        platform=platform or self.generate_retailtech_platform(); customer=customer or self.generate_retailtech_customer(platform=platform); cat=category or random.choice(platform.get("categories",self.CATEGORIES)); name=name or f"{cat} Item {random.randint(100,999)}"; c=float(cost) if cost is not None else round(random.uniform(10,500),2); p=float(price) if price is not None else round(c*random.uniform(1.25,2.2),2); qty=int(stock) if stock is not None else random.randint(0,500)
        record={"product_id":f"rtpr_{secrets.token_hex(4)}","sku":f"SKU-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"name":name,"category":cat,"brand":random.choice(["Al Noor","Saudi Basics","Gulf Home","Prime","Nature","City","Falcon"]),"supplier":random.choice(["Al Noor Trading","Gulf Supplies","Saudi Imports","Prime Distribution","Oasis Wholesale"]),"barcode":f"{random.randint(100000000000,999999999999)}","cost":c,"price":p,"margin_amount":round(p-c,2),"margin_percent":round((p-c)/p*100.0,1) if p else 0.0,"stock":qty,"reorder_level":max(5,random.randint(5,60)),"unit":random.choice(["Piece","Box","Pack","Kg","Set"]),"taxable":True,"weight_kg":round(random.uniform(0.1,25),2),"shelf_location":random.choice(["A1","A2","B1","B2","C1","C2"]),"active":random.choice([True,True,True,False]),"platform":platform,"customer":customer,"currency":"SAR","status":random.choice(["active","active","active","low_stock","out_of_stock","discontinued"]),"notes":random.choice(["","Fast mover","New arrival","Promotional item","Reordered"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Retail Sale Order")
    def generate_retail_sale_order(self,platform=None,customer=None,product=None,quantity=None,sale_date=None,discount_percent=None,status=None,overrides=None):
        """Generates a retail sale order with item quantity, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``sale_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``sale_order_id``, ``order_number``, ``platform_id``, ``customer_id``, ``customer_name``, ``product_id``, ``sku``, ``product_name``, ``date``, ``quantity``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``cost_of_goods``, ``gross_profit``, ``store``, ``payment_method``, ``cashier_name``, ``receipt_printed``, ``fulfilled``, ``platform``, ``customer``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Retail Sale Order |
        """
        platform=platform or self.generate_retailtech_platform(); customer=customer or self.generate_retailtech_customer(platform=platform); product=product or self.generate_retail_product(platform=platform,customer=customer); qty=int(quantity) if quantity is not None else random.randint(1,10); day=date.fromisoformat(str(sale_date)) if sale_date else self._date_from_days(0); unit=float(product.get("price",100.0)); sub=round(qty*unit,2); dp=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10,15]); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2); cost=round(qty*float(product.get("cost",60.0)),2)
        record={"sale_order_id":f"rtso_{secrets.token_hex(4)}","order_number":f"SO-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"product_id":product.get("product_id"),"sku":product.get("sku"),"product_name":product.get("name"),"date":day.isoformat(),"quantity":qty,"unit_price":unit,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"cost_of_goods":cost,"gross_profit":round(sub-disc-cost,2),"store":random.choice(["Store 1","Store 2","Flagship","Online"]),"payment_method":random.choice(["Card","Apple Pay","Cash","Online","Tabby"]),"cashier_name":self._person(),"receipt_printed":random.choice([True,True,False]),"fulfilled":random.choice([True,True,False]),"platform":platform,"customer":customer,"product":product,"currency":"SAR","status":status or random.choice(["placed","paid","paid","packed","completed","returned","cancelled"]),"notes":random.choice(["","In-store sale","Online order","Promo applied","Click and collect"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate RetailTech Subscription")
    def generate_retailtech_subscription(self,platform=None,customer_name=None,plan=None,months=None,stores=None,start_date=None,status=None,overrides=None):
        """Generates a retail-tech subscription with plan, stores, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``stores`` (default ``None``): Optional stores value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``platform_id``, ``platform_name``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``stores``, ``price_per_month``, ``modules_included``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``onboarding_included``, ``support_level``, ``auto_renew``, ``paid``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate RetailTech Subscription |
        """
        platform=platform or self.generate_retailtech_platform(); customer_name=customer_name or random.choice(["Al Noor Retail","Saudi Mart","Gulf Stores","Crescent Market","Falcon Retail","Oasis Shops","Cedar Trading"]); plan=plan if plan in self.PLANS else random.choice(list(self.PLANS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); count=int(stores) if stores is not None else random.choice([1,2,5,10,25]); price=float(self.PLANS[plan]); sub=round(price*(count if plan in ("Enterprise","POS Add-on","Loyalty Add-on") else 1)*dur/12.0,2); dp=15 if dur>=12 else (8 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"subscription_id":f"rtsub_{secrets.token_hex(4)}","subscription_number":f"SUB-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"customer_name":customer_name,"plan":plan,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"stores":count,"price_per_month":price,"modules_included":random.sample(platform.get("modules",self.MODULES),k=min(len(platform.get("modules",self.MODULES)),random.randint(4,8))),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"onboarding_included":True,"support_level":random.choice(["Standard","Priority","Dedicated"]),"auto_renew":random.choice([True,True,False]),"paid":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["trial","active","active","pending","paused","expired","cancelled"]),"notes":random.choice(["","Annual discount","Onboarding scheduled","Priority support","Renewal in 30 days"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Retail Store Audit")
    def generate_retail_store_audit(self,platform=None,customer=None,auditor=None,audit_date=None,status=None,overrides=None):
        """Generates a retail store audit with issues, score, grade, pass status, fee, VAT and total.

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
        | ${result}= | Generate Retail Store Audit |
        """
        platform=platform or self.generate_retailtech_platform(); customer=customer or self.generate_retailtech_customer(platform=platform); auditor=auditor or self._person(); day=date.fromisoformat(str(audit_date)) if audit_date else self._date_from_days(0); issues=random.randint(0,6); score=max(0,100-issues*random.randint(8,15)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(300,1800),2); vat=round(fee*0.15,2)
        record={"audit_id":f"rtau_{secrets.token_hex(4)}","audit_code":f"AUDIT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"auditor_name":auditor,"date":day.isoformat(),"audit_type":random.choice(["Store Standards","Inventory Accuracy","POS Compliance","Pricing Check","Loyalty Program","Hygiene","Customer Service"]),"issues_found":issues,"findings":random.sample(["Missing price tags","Stock mismatch","POS offline","Untrained staff","Poor displays","Expired promo"],k=min(issues,6)),"score":score,"grade":grade,"passed":score>=80,"corrective_action":"None" if score>=80 else random.choice(["Retrain staff","Fix pricing","Stock recount","Update POS","Refresh displays"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"next_audit_months":random.choice([3,6,12]),"platform":platform,"customer":customer,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Store audit passed","Pricing gaps","Staff trained","Follow-up audit set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Retail Stock Count")
    def generate_retail_stock_count(self,platform=None,customer=None,product=None,count_date=None,system_qty=None,counted_qty=None,status=None,overrides=None):
        """Generates a stock count with system and counted quantities, variance, variance value and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``count_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``system_qty`` (default ``None``): Optional system qty value; the default or a generated value is used when omitted.
        - ``counted_qty`` (default ``None``): Optional counted qty value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``count_id``, ``count_code``, ``platform_id``, ``customer_id``, ``product_id``, ``sku``, ``product_name``, ``date``, ``store``, ``system_qty``, ``counted_qty``, ``variance``, ``unit_cost``, ``variance_value``, ``count_method``, ``counted_by``, ``recount_required``, ``approved_by``, ``platform``, ``customer``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Retail Stock Count |
        """
        platform=platform or self.generate_retailtech_platform(); customer=customer or self.generate_retailtech_customer(platform=platform); product=product or self.generate_retail_product(platform=platform,customer=customer); day=date.fromisoformat(str(count_date)) if count_date else self._date_from_days(0); system=int(system_qty) if system_qty is not None else int(product.get("stock",50) or 50); counted=int(counted_qty) if counted_qty is not None else max(0,system+random.randint(-8,8)); variance=counted-system; unit_cost=float(product.get("cost",50.0) or 50.0); var_value=round(variance*unit_cost,2)
        record={"count_id":f"rtcnt_{secrets.token_hex(4)}","count_code":f"COUNT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"product_id":product.get("product_id"),"sku":product.get("sku"),"product_name":product.get("name"),"date":day.isoformat(),"store":random.choice(["Store 1","Store 2","Flagship","Warehouse"]),"system_qty":system,"counted_qty":counted,"variance":variance,"unit_cost":unit_cost,"variance_value":var_value,"count_method":random.choice(["Barcode Scan","Manual Count","Cycle Count","Full Count"]),"counted_by":self._person(),"recount_required":abs(variance)>5,"approved_by":self._person() if random.choice([True,False]) else None,"platform":platform,"customer":customer,"product":product,"currency":"SAR","status":status or random.choice(["pending","in_progress","completed","completed","variance_found","adjusted"]),"notes":random.choice(["","Variance found","Recount required","Inventory adjusted","Count balanced"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Retail Training Workshop")
    def generate_retail_training_workshop(self,platform=None,title=None,hours=None,price=None,seats=None,workshop_date=None,status=None,overrides=None):
        """Generates a retail training workshop with hours, price, cost, margin, VAT and total.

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
        | ${result}= | Generate Retail Training Workshop |
        """
        platform=platform or self.generate_retailtech_platform(); title=title or random.choice(["POS Basics","Inventory Excellence","Retail Analytics","Loyalty Programs","Visual Merchandising","Loss Prevention","Customer Service","Ecommerce Fulfilment"]); dur=float(hours) if hours is not None else random.choice([2,4,6,8,12]); p=float(price) if price is not None else round(dur*random.uniform(60,180),2); cost=round(p*random.uniform(0.35,0.6),2); count=int(seats) if seats is not None else random.choice([10,15,20,30,50]); day=date.fromisoformat(str(workshop_date)) if workshop_date else self._date_from_days(random.randint(3,60)); vat=round(p*0.15,2)
        record={"workshop_id":f"rttw_{secrets.token_hex(4)}","workshop_code":f"WS-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"title":title,"date":day.isoformat(),"duration_hours":dur,"delivery_mode":random.choice(["Live Online","In-person","Blended","Self-paced"]),"language":random.choice(["Arabic","English","Bilingual"]),"price":p,"cost_price":cost,"margin_amount":round(p-cost,2),"margin_percent":round((p-cost)/p*100.0,1) if p else 0.0,"seats":count,"seats_available":random.randint(0,count),"trainer_name":self._person(),"certificate_included":random.choice([True,True,False]),"materials_included":random.choice([True,True,False]),"vat_percent":15.0,"vat_amount":vat,"total":round(p+vat,2),"platform":platform,"currency":"SAR","status":status or random.choice(["scheduled","open","full","completed","cancelled"]),"notes":random.choice(["","Certificate included","Hands-on workshop","Store team","New content"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate RetailTech Platform Invoice")
    def generate_retailtech_platform_invoice(self,platform=None,subscription=None,sale_order=None,audit=None,training_workshop=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled retail-tech invoice from subscriptions, sale orders, audits and workshops.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``sale_order`` (default ``None``): Optional sale order value; the default or a generated value is used when omitted.
        - ``audit`` (default ``None``): Optional audit value; the default or a generated value is used when omitted.
        - ``training_workshop`` (default ``None``): Optional training workshop value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``platform_id``, ``platform_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``platform``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate RetailTech Platform Invoice |
        """
        platform=platform or self.generate_retailtech_platform(); items=[]
        if subscription: items.append({"description":f"{subscription.get('plan','')} ({subscription.get('stores',0)} stores, {subscription.get('months',1)} months)","quantity":1,"unit_price":float(subscription.get("subtotal",0.0))})
        if sale_order: items.append({"description":f"Sale order: {sale_order.get('product_name','')} x {sale_order.get('quantity',0)}","quantity":1,"unit_price":float(sale_order.get("subtotal",0.0))})
        if audit: items.append({"description":f"Store audit: {audit.get('audit_type','')}","quantity":1,"unit_price":float(audit.get("fee",0.0))})
        if training_workshop: items.append({"description":f"Workshop: {training_workshop.get('title','')}","quantity":1,"unit_price":float(training_workshop.get("price",0.0))})
        if not items: items.append({"description":"RetailTech platform subscription","quantity":1,"unit_price":float(self.PLANS["Starter"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"rti_{secrets.token_hex(4)}","invoice_number":f"INV-RTL-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=15)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Online","Cheque"]),"platform":platform,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Subscription included","Sale order included","Audit included"])}
        return self._merge_overrides(record,overrides)
