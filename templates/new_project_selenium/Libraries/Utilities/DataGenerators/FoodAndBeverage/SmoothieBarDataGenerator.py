import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class SmoothieBarDataGenerator:
    """Robot Framework library for smoothie-bar test data: bars, chefs, customers, smoothie products, orders, deliveries, combos, subscriptions, quality checks and invoices.

    Generators are dynamic, derive product margins, order totals from counts and discounts, combo prices, subscription discounts, quality grades and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${bar}= | Generate Smoothie Bar | city=Riyadh |
    | ${product}= | Generate Smoothie Product | smoothie_type=Berry Blast | size=Large |
    | ${order}= | Generate Smoothie Order | smoothies_count=3 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    SMOOTHIE_TYPES=["Berry Blast","Mango Tango","Green Detox","Banana Protein","Strawberry Banana","Tropical Mix","Peanut Butter","Acai Bowl","Avocado Spinach","Orange Sunrise","Blueberry Yogurt","Watermelon Mint","Pineapple Ginger","Kiwi Lime"]
    SIZES={"Small":0.8,"Medium":1.0,"Large":1.3,"Family":1.8}
    PLANS={"Weekly Boost":120.0,"Family Smoothie Box":260.0,"Green Detox Plan":320.0,"Protein Plan":380.0,"Kids Smoothie Box":220.0,"Corporate Wellness":600.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    BARS=["Smoothie Lab","Al Noor Smoothies","Blend Bar","Fresh Blend","Crescent Smoothies","Juice & Co","Tropical Bar","Green Blend"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(SmoothieBarDataGenerator.NAMES)} {random.choice(SmoothieBarDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,14)))
    @keyword("Get Smoothie Types")
    def get_smoothie_types(self):
        """Returns supported smoothie types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Smoothie Types |
        """
        return list(self.SMOOTHIE_TYPES)
    @keyword("Get Smoothie Sizes")
    def get_smoothie_sizes(self):
        """Returns supported smoothie sizes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Smoothie Sizes |
        """
        return list(self.SIZES.keys())
    @keyword("Generate Smoothie Bar")
    def generate_smoothie_bar(self,name=None,city=None,status=None,overrides=None):
        """Generates a smoothie bar with blenders, chefs, menu, services, ingredients and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``bar_id``, ``bar_code``, ``name``, ``owner_name``, ``bar_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``branches_count``, ``chefs_count``, ``smoothie_types``, ``sizes``, ``blenders_count``, ``vegan_options``, ``sugar_free_options``, ``protein_addons``, ``acai_bowls``, ``fresh_fruit``, ``halal_certified``, ``haccp``, ``dine_in``, ``delivery``, ``subscription_service``, ``catering``, ``base_price``, ``snack_price``, ``addon_price``, ``opening_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Smoothie Bar |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.BARS)} {city}"
        record={"bar_id":f"smb_{secrets.token_hex(4)}","bar_code":f"SMB-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"bar_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"orders_{secrets.token_hex(3)}@smoothie.example.sa","website":f"https://www.smoothie_{secrets.token_hex(2)}.example.sa","branches_count":random.randint(1,15),"chefs_count":random.randint(2,25),"smoothie_types":random.sample(self.SMOOTHIE_TYPES,k=random.randint(6,12)),"sizes":list(self.SIZES.keys()),"blenders_count":random.randint(2,18),"vegan_options":random.choice([True,True,False]),"sugar_free_options":random.choice([True,True,False]),"protein_addons":random.choice([True,True,False]),"acai_bowls":random.choice([True,True,False]),"fresh_fruit":True,"halal_certified":True,"haccp":random.choice([True,True,False]),"dine_in":random.choice([True,True,False]),"delivery":random.choice([True,True,True]),"subscription_service":random.choice([True,True,False]),"catering":random.choice([True,True,False]),"base_price":round(random.uniform(18,32),2),"snack_price":round(random.uniform(8,16),2),"addon_price":round(random.uniform(4,10),2),"opening_hours":random.choice(["07:00-23:00","08:00-00:00","09:00-23:00","06:00-22:00"]),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,2000),"currency":"SAR","status":status or random.choice(["open","open","busy","blending","maintenance","closed"]),"notes":random.choice(["","Fresh fruit daily","Protein add-ons","Acai bowls","Vegan options"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Smoothie Chef")
    def generate_smoothie_chef(self,bar=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a smoothie chef with specialty, certifications, experience, languages and status.

        Arguments:
        - ``bar`` (default ``None``): Optional bar value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``chef_id``, ``chef_code``, ``bar_id``, ``bar_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``smoothies_per_hour``, ``languages``, ``shift``, ``monthly_salary``, ``rating``, ``bar``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Smoothie Chef |
        """
        bar=bar or self.generate_smoothie_bar(); name=name or self._person()
        record={"chef_id":f"smc_{secrets.token_hex(4)}","chef_code":f"CHEF-{random.randint(10000,99999)}","bar_id":bar.get("bar_id"),"bar_name":bar.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@chef.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Fruit Blends","Protein Smoothies","Green Detox","Acai Bowls","Vegan Blends","Kids Smoothies","Catering","Quality Control"]),"certifications":random.sample(["Food Safety Level 1","Food Safety Level 2","HACCP","Juice & Smoothie Certification","Nutrition Basics","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,22),"smoothies_per_hour":random.randint(15,70),"languages":random.sample(["Arabic","English","Urdu","Hindi","Tagalog"],k=random.randint(1,3)),"shift":random.choice(["Morning","Afternoon","Evening","Rotating"]),"monthly_salary":round(random.uniform(4000,14000),2),"rating":round(random.uniform(4.1,5.0),1),"bar":bar,"currency":"SAR","status":status or random.choice(["active","active","on_shift","training","on_leave","inactive"]),"notes":random.choice(["","Fast blender","Protein expert","Bilingual","Quality focused"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Smoothie Customer")
    def generate_smoothie_customer(self,bar=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates a smoothie customer with type, contact, preferences, history and status.

        Arguments:
        - ``bar`` (default ``None``): Optional bar value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``bar_id``, ``name``, ``phone``, ``email``, ``customer_type``, ``city``, ``district``, ``address``, ``favorite_smoothie``, ``favorite_size``, ``protein_addon``, ``sugar_free``, ``delivery_preferred``, ``orders_count``, ``lifetime_spend``, ``loyalty_points``, ``subscription_active``, ``bar``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Smoothie Customer |
        """
        bar=bar or self.generate_smoothie_bar(); name=name or self._person()
        record={"customer_id":f"smcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","bar_id":bar.get("bar_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","customer_type":customer_type or random.choice(["Individual","Family","Office","School","Gym","Catering","Delivery Regular","VIP"]),"city":bar.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","favorite_smoothie":random.choice(self.SMOOTHIE_TYPES),"favorite_size":random.choice(list(self.SIZES.keys())),"protein_addon":random.choice([True,False]),"sugar_free":random.choice([True,False]),"delivery_preferred":random.choice([True,True,False]),"orders_count":random.randint(1,200),"lifetime_spend":round(random.uniform(50,10000),2),"loyalty_points":random.randint(0,1600),"subscription_active":random.choice([True,False]),"bar":bar,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Protein add-on","No sugar","Kids favorite","Office order"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Smoothie Product")
    def generate_smoothie_product(self,bar=None,name=None,smoothie_type=None,size=None,price=None,overrides=None):
        """Generates a smoothie product with type, size, ingredients, price, cost, margin and calories.

        Arguments:
        - ``bar`` (default ``None``): Optional bar value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``smoothie_type`` (default ``None``): Optional smoothie type override; a realistic value is chosen when omitted.
        - ``size`` (default ``None``): Optional size override or crew size depending on the keyword.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``bar_id``, ``bar_name``, ``name``, ``smoothie_type``, ``size``, ``size_multiplier``, ``volume_ml``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``ingredients``, ``vegan``, ``sugar_free``, ``protein_grams``, ``calories``, ``allergens``, ``prepared_minutes``, ``available``, ``units_sold_weekly``, ``bar``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Smoothie Product |
        """
        bar=bar or self.generate_smoothie_bar(); stype=smoothie_type or random.choice(bar.get("smoothie_types",self.SMOOTHIE_TYPES)); sz=size if size in self.SIZES else random.choice(list(self.SIZES.keys())); base=float(bar.get("base_price",25.0)); p=float(price) if price is not None else round(base*float(self.SIZES[sz])*random.uniform(0.95,1.2),2); cost=round(p*random.uniform(0.35,0.58),2); name=name or f"{stype} {sz}"
        record={"product_id":f"smp_{secrets.token_hex(4)}","sku":f"SMB-{random.randint(10000,99999)}","bar_id":bar.get("bar_id"),"bar_name":bar.get("name"),"name":name,"smoothie_type":stype,"size":sz,"size_multiplier":float(self.SIZES[sz]),"volume_ml":{"Small":250,"Medium":350,"Large":500,"Family":800}.get(sz,350),"price":p,"cost_price":cost,"margin_amount":round(p-cost,2),"margin_percent":round((p-cost)/p*100.0,1) if p else 0.0,"ingredients":random.sample(["Banana","Strawberry","Mango","Spinach","Blueberry","Yogurt","Milk","Orange","Avocado","Protein Powder","Honey","Ice"],k=random.randint(3,6)),"vegan":random.choice([True,True,False]),"sugar_free":random.choice([True,True,False]),"protein_grams":random.randint(2,35),"calories":random.randint(120,520),"allergens":random.sample(["Milk","Nuts","Soy","Sesame","None"],k=random.randint(1,2)),"prepared_minutes":random.randint(2,10),"available":random.choice([True,True,True,False]),"units_sold_weekly":random.randint(0,350),"bar":bar,"currency":"SAR","status":random.choice(["available","available","available","limited","sold_out"]),"notes":random.choice(["","Best seller","Protein boost","Kids favorite","New blend"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Smoothie Order")
    def generate_smoothie_order(self,bar=None,product=None,customer=None,smoothies_count=None,order_date=None,discount_percent=None,status=None,overrides=None):
        """Generates a smoothie order with item count, subtotal, discount, delivery, VAT and total.

        Arguments:
        - ``bar`` (default ``None``): Optional bar value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``smoothies_count`` (default ``None``): Optional number of smoothies items; randomized when omitted.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``bar_id``, ``bar_name``, ``customer_id``, ``customer_name``, ``product_id``, ``product_name``, ``smoothie_type``, ``size``, ``smoothies_count``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``delivery_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``pickup_minutes``, ``fulfillment``, ``protein_addon``, ``extra_fruit``, ``no_sugar``, ``payment_method``, ``paid``, ``bar``, ``product``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Smoothie Order |
        """
        bar=bar or self.generate_smoothie_bar(); product=product or self.generate_smoothie_product(bar=bar); customer=customer or self.generate_smoothie_customer(bar=bar); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); count=int(smoothies_count) if smoothies_count is not None else random.randint(1,6); sub=round(count*float(product.get("price",25.0)),2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=3 else 0); disc=round(sub*dp/100.0,2); delivery=round(random.choice([0,5,10,15]),2); vat=round((sub-disc+delivery)*0.15,2)
        record={"order_id":f"smo_{secrets.token_hex(4)}","order_number":f"ORD-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","bar_id":bar.get("bar_id"),"bar_name":bar.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"product_id":product.get("product_id"),"product_name":product.get("name"),"smoothie_type":product.get("smoothie_type"),"size":product.get("size"),"smoothies_count":count,"unit_price":float(product.get("price",25.0)),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"delivery_fee":delivery,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+delivery+vat,2),"order_date":day.isoformat(),"pickup_minutes":random.randint(5,15),"fulfillment":random.choice(["Pickup","Pickup","Delivery"]),"protein_addon":random.choice([True,False]),"extra_fruit":random.choice([True,False]),"no_sugar":random.choice([True,False]),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"paid":random.choice([True,True,False]),"bar":bar,"product":product,"customer":customer,"currency":"SAR","status":status or random.choice(["placed","blending","ready","completed","completed","completed","cancelled"]),"notes":random.choice(["","Extra protein","No sugar","Office order","Family order"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Smoothie Delivery")
    def generate_smoothie_delivery(self,bar=None,order=None,driver=None,delivery_date=None,status=None,overrides=None):
        """Generates a smoothie delivery with distance, timing, fee, tip and status.

        Arguments:
        - ``bar`` (default ``None``): Optional bar value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``delivery_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``delivery_id``, ``delivery_code``, ``bar_id``, ``order_id``, ``order_number``, ``customer_id``, ``customer_name``, ``driver_name``, ``date``, ``distance_km``, ``vehicle``, ``estimated_minutes``, ``actual_minutes``, ``delivery_fee``, ``tip``, ``total_collected``, ``on_time``, ``insulated_bag``, ``sealed``, ``contactless``, ``temperature_c``, ``bar``, ``order``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Smoothie Delivery |
        """
        bar=bar or self.generate_smoothie_bar(); order=order or self.generate_smoothie_order(bar=bar); driver=driver or self._person(); day=date.fromisoformat(str(delivery_date)) if delivery_date else self._date_from_days(0); dist=round(random.uniform(1.0,25.0),1); fee=float(order.get("delivery_fee",10.0)); tip=round(random.choice([0,5,10,15]),2); est=random.randint(12,40); act=max(8,est+random.randint(-4,15))
        record={"delivery_id":f"smd_{secrets.token_hex(4)}","delivery_code":f"DLV-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","bar_id":bar.get("bar_id"),"order_id":order.get("order_id"),"order_number":order.get("order_number"),"customer_id":order.get("customer_id"),"customer_name":order.get("customer_name"),"driver_name":driver,"date":day.isoformat(),"distance_km":dist,"vehicle":random.choice(["Motorbike","Car","Bicycle","Van"]),"estimated_minutes":est,"actual_minutes":act,"delivery_fee":fee,"tip":tip,"total_collected":round(fee+tip,2),"on_time":act<=est,"insulated_bag":random.choice([True,True,True,False]),"sealed":random.choice([True,True,True,False]),"contactless":random.choice([True,True,False]),"temperature_c":round(random.uniform(2,8),1),"bar":bar,"order":order,"currency":"SAR","status":status or random.choice(["assigned","out_for_delivery","delivered","delivered","delayed","failed","cancelled"]),"notes":random.choice(["","Keep cold","Left with security","Customer called","Delivered on time"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Smoothie Combo")
    def generate_smoothie_combo(self,bar=None,product=None,name=None,snack=None,price=None,combo_date=None,status=None,overrides=None):
        """Generates a smoothie combo with snack, price, cost, margin, VAT and total.

        Arguments:
        - ``bar`` (default ``None``): Optional bar value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``name`` (default ``None``): Optional display name override.
        - ``snack`` (default ``None``): Optional snack value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``combo_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``combo_id``, ``combo_code``, ``bar_id``, ``bar_name``, ``name``, ``product_id``, ``product_name``, ``snack``, ``date``, ``a_la_carte_price``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``savings``, ``vat_percent``, ``vat_amount``, ``total``, ``protein_snack``, ``available``, ``bar``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Smoothie Combo |
        """
        bar=bar or self.generate_smoothie_bar(); product=product or self.generate_smoothie_product(bar=bar); snack=snack or random.choice(["Energy Ball","Granola Bar","Fruit Cup","Protein Bite","Chia Pudding","Nuts Mix"]); name=name or f"{product.get('name')} Combo"; base=round(float(product.get("price",25.0))+float(bar.get("snack_price",12.0)),2); p=float(price) if price is not None else round(base*0.9,2); cost=round(float(product.get("cost_price",12.0))+float(bar.get("snack_price",12.0))*0.4,2); day=date.fromisoformat(str(combo_date)) if combo_date else self._date_from_days(0); vat=round(p*0.15,2)
        record={"combo_id":f"smcm_{secrets.token_hex(4)}","combo_code":f"COMBO-{random.randint(1000,9999)}","bar_id":bar.get("bar_id"),"bar_name":bar.get("name"),"name":name,"product_id":product.get("product_id"),"product_name":product.get("name"),"snack":snack,"date":day.isoformat(),"a_la_carte_price":base,"price":p,"cost_price":cost,"margin_amount":round(p-cost,2),"margin_percent":round((p-cost)/p*100.0,1) if p else 0.0,"savings":round(base-p,2),"vat_percent":15.0,"vat_amount":vat,"total":round(p+vat,2),"protein_snack":random.choice([True,True,False]),"available":random.choice([True,True,True,False]),"bar":bar,"product":product,"currency":"SAR","status":status or random.choice(["available","available","available","limited","sold_out"]),"notes":random.choice(["","Best value","Lunch combo","Post-workout","Kids combo"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Smoothie Subscription")
    def generate_smoothie_subscription(self,bar=None,customer=None,plan=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a smoothie subscription with plan, discounts, VAT, total and remaining deliveries.

        Arguments:
        - ``bar`` (default ``None``): Optional bar value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``bar_id``, ``bar_name``, ``customer_id``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``deliveries_included``, ``deliveries_completed``, ``deliveries_remaining``, ``price_per_month``, ``smoothies_per_delivery``, ``size``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``delivery_day``, ``pause_allowed``, ``auto_renew``, ``bar``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Smoothie Subscription |
        """
        bar=bar or self.generate_smoothie_bar(); customer=customer or self.generate_smoothie_customer(bar=bar); plan=plan if plan in self.PLANS else random.choice(list(self.PLANS.keys())); dur=int(months) if months is not None else random.choice([1,3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); price=float(self.PLANS[plan]); sub=round(price*dur,2); dp=15 if dur>=12 else (8 if dur>=6 else (5 if dur>=3 else 0)); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"subscription_id":f"smsub_{secrets.token_hex(4)}","subscription_number":f"SUB-{random.randint(100000,999999)}","bar_id":bar.get("bar_id"),"bar_name":bar.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"plan":plan,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"deliveries_included":dur*4,"deliveries_completed":random.randint(0,dur*4),"deliveries_remaining":0,"price_per_month":price,"smoothies_per_delivery":random.choice([2,3,4,6]),"size":random.choice(list(self.SIZES.keys())),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"delivery_day":random.choice(["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"]),"pause_allowed":random.choice([True,True,False]),"auto_renew":random.choice([True,False]),"bar":bar,"customer":customer,"currency":"SAR","status":status or random.choice(["active","active","paused","pending","expired","cancelled"]),"notes":random.choice(["","Weekly delivery","Protein plan","Family box","Auto-renew enabled"])}
        record["deliveries_remaining"]=max(0,int(record["deliveries_included"])-int(record["deliveries_completed"]))
        return self._merge_overrides(record,overrides)
    @keyword("Generate Smoothie Quality Check")
    def generate_smoothie_quality_check(self,bar=None,product=None,inspector=None,check_date=None,status=None,overrides=None):
        """Generates a smoothie quality check with temperature, defects, score, grade, passed and status.

        Arguments:
        - ``bar`` (default ``None``): Optional bar value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``check_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``check_id``, ``check_code``, ``bar_id``, ``product_id``, ``product_name``, ``inspector_name``, ``date``, ``check_type``, ``temperature_c``, ``brix_level``, ``viscosity``, ``defects_count``, ``defects``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``batch_number``, ``bar``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Smoothie Quality Check |
        """
        bar=bar or self.generate_smoothie_bar(); product=product or self.generate_smoothie_product(bar=bar); inspector=inspector or self._person(); day=date.fromisoformat(str(check_date)) if check_date else self._date_from_days(0); temp=round(random.uniform(2,10),1); defects=random.randint(0,5); score=max(0,min(100,int(100-defects*8-max(0,temp-5)*4))); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); passed=score>=80 and defects<=2 and temp<=5
        record={"check_id":f"smq_{secrets.token_hex(4)}","check_code":f"QC-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","bar_id":bar.get("bar_id"),"product_id":product.get("product_id"),"product_name":product.get("name"),"inspector_name":inspector,"date":day.isoformat(),"check_type":random.choice(["Temperature","Taste","Consistency","Fruit Freshness","Hygiene","Packaging","Blend Time"]),"temperature_c":temp,"brix_level":round(random.uniform(8,18),1),"viscosity":random.choice(["Thin","Normal","Thick"]),"defects_count":defects,"defects":random.sample(["Watery","Too sweet","Ice chunks","Separation","Bitter","Poor seal"],k=min(defects,6)),"score":score,"grade":grade,"passed":passed,"corrective_action":"None" if passed else random.choice(["Re-blend","Adjust recipe","Replace fruit","Re-package","Retrain chef"]),"batch_number":f"B-{random.randint(10000,99999)}","bar":bar,"product":product,"currency":"SAR","status":status or random.choice(["completed","completed","passed","failed"]),"notes":random.choice(["","Fresh fruit used","Temp checked","Consistency approved","Recheck next batch"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Smoothie Bar Invoice")
    def generate_smoothie_bar_invoice(self,bar=None,order=None,delivery=None,combo=None,subscription=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled smoothie-bar invoice from orders, deliveries, combos and subscriptions.

        Arguments:
        - ``bar`` (default ``None``): Optional bar value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``delivery`` (default ``None``): Optional delivery value; the default or a generated value is used when omitted.
        - ``combo`` (default ``None``): Optional combo value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``bar_id``, ``bar_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``bar``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Smoothie Bar Invoice |
        """
        bar=bar or self.generate_smoothie_bar(); items=[]
        if order:
            items.append({"description":f"Order: {order.get('smoothies_count',0)} x {order.get('product_name','Smoothie')}","quantity":1,"unit_price":float(order.get("subtotal",0.0))})
            if float(order.get("delivery_fee",0.0) or 0.0)>0: items.append({"description":"Order delivery","quantity":1,"unit_price":float(order.get("delivery_fee",0.0))})
        if combo: items.append({"description":f"Combo: {combo.get('name','')}","quantity":1,"unit_price":float(combo.get("price",0.0))})
        if subscription: items.append({"description":f"{subscription.get('plan','')} ({subscription.get('months',1)} months)","quantity":1,"unit_price":float(subscription.get("subtotal",0.0))})
        if delivery and not order: items.append({"description":f"Delivery ({delivery.get('distance_km',0)} km)","quantity":1,"unit_price":float(delivery.get("delivery_fee",0.0))})
        if not items: items.append({"description":"Smoothie bar order","quantity":1,"unit_price":float(bar.get("base_price",25.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"smi_{secrets.token_hex(4)}","invoice_number":f"INV-SMB-{random.randint(100000,999999)}","bar_id":bar.get("bar_id"),"bar_name":bar.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"bar":bar,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Order included","Combo included","Subscription included"])}
        return self._merge_overrides(record,overrides)
