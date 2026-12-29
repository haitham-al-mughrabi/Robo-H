import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class FalafelShopDataGenerator:
    """Robot Framework library for falafel-shop test data: shops, chefs, customers, products, orders, deliveries, combos, catering orders, quality checks and invoices.

    Generators are dynamic, derive product margins, order totals from counts and discounts, combo prices, catering totals, quality grades and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${shop}= | Generate Falafel Shop | city=Riyadh |
    | ${product}= | Generate Falafel Product | falafel_type=Classic | bread=Pita |
    | ${order}= | Generate Falafel Order | items_count=3 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    FALAFEL_TYPES=["Classic","Spicy","Herbal","Sesame","Chickpea","Fava","Beetroot","Cheese","Eggplant","Cauliflower","Pumpkin","Mixed"]
    SAUCES=["Tahini","Hummus","Garlic","Spicy","Yogurt","Amba","Lemon","Pomegranate"]
    BREADS=["Pita","Saj","Tortilla","Whole Wheat","Arabic","Gluten-Free"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    SHOPS=["Falafel House","Al Noor Falafel","Golden Falafel","Falafel Corner","Crescent Falafel","Oasis Falafel","Falcon Falafel","Cedar Falafel"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(FalafelShopDataGenerator.NAMES)} {random.choice(FalafelShopDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,14)))
    @keyword("Get Falafel Types")
    def get_falafel_types(self):
        """Returns supported falafel types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Falafel Types |
        """
        return list(self.FALAFEL_TYPES)
    @keyword("Get Falafel Sauces")
    def get_falafel_sauces(self):
        """Returns supported falafel sauces.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Falafel Sauces |
        """
        return list(self.SAUCES)
    @keyword("Generate Falafel Shop")
    def generate_falafel_shop(self,name=None,city=None,status=None,overrides=None):
        """Generates a falafel shop with fryers, chefs, breads, sauces, services and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``shop_id``, ``shop_code``, ``name``, ``owner_name``, ``shop_manager``, ``head_chef``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``branches_count``, ``chefs_count``, ``seats_count``, ``falafel_types``, ``sauces``, ``breads``, ``sides``, ``drinks``, ``fryers_count``, ``sandwich_service``, ``platter_service``, ``dine_in``, ``takeaway``, ``delivery``, ``catering``, ``halal_certified``, ``haccp``, ``vegan_options``, ``gluten_free_options``, ``base_price``, ``sandwich_price``, ``side_price``, ``drink_price``, ``opening_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Falafel Shop |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.SHOPS)} {city}"
        record={"shop_id":f"fls_{secrets.token_hex(4)}","shop_code":f"FLF-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"shop_manager":self._person(),"head_chef":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"orders_{secrets.token_hex(3)}@falafel.example.sa","website":f"https://www.falafel_{secrets.token_hex(2)}.example.sa","branches_count":random.randint(1,20),"chefs_count":random.randint(2,24),"seats_count":random.randint(10,120),"falafel_types":random.sample(self.FALAFEL_TYPES,k=random.randint(6,11)),"sauces":random.sample(self.SAUCES,k=random.randint(4,8)),"breads":random.sample(self.BREADS,k=random.randint(3,5)),"sides":random.sample(["Fries","Pickles","Tabouleh","Fattoush","Hummus","Rice","Salad"],k=random.randint(3,5)),"drinks":random.sample(["Lemonade","Tea","Cola","Water","Juice","Ayran"],k=random.randint(3,5)),"fryers_count":random.randint(1,8),"sandwich_service":random.choice([True,True,True]),"platter_service":random.choice([True,True,False]),"dine_in":random.choice([True,True,False]),"takeaway":random.choice([True,True,True]),"delivery":random.choice([True,True,True]),"catering":random.choice([True,True,False]),"halal_certified":True,"haccp":random.choice([True,True,False]),"vegan_options":random.choice([True,True,True]),"gluten_free_options":random.choice([True,True,False]),"base_price":round(random.uniform(10,22),2),"sandwich_price":round(random.uniform(8,18),2),"side_price":round(random.uniform(6,14),2),"drink_price":round(random.uniform(4,10),2),"opening_hours":random.choice(["07:00-23:00","08:00-00:00","09:00-23:30","10:00-23:00"]),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,2200),"currency":"SAR","status":status or random.choice(["open","open","busy","frying","maintenance","closed"]),"notes":random.choice(["","Fresh fried","Vegan options","Catering available","Late night"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Falafel Chef")
    def generate_falafel_chef(self,shop=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a falafel chef with specialty, certifications, experience, languages and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``chef_id``, ``chef_code``, ``shop_id``, ``shop_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``falafel_per_hour``, ``languages``, ``shift``, ``monthly_salary``, ``rating``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Falafel Chef |
        """
        shop=shop or self.generate_falafel_shop(); name=name or self._person()
        record={"chef_id":f"flc_{secrets.token_hex(4)}","chef_code":f"CHEF-{random.randint(10000,99999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@chef.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Classic Falafel","Spicy Falafel","Herbal Falafel","Fava Falafel","Platters","Sauces","Catering","Frying"]),"certifications":random.sample(["Food Safety Level 1","Food Safety Level 2","HACCP","Falafel Masterclass","Knife Skills","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"falafel_per_hour":random.randint(30,120),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"shift":random.choice(["Morning","Afternoon","Evening","Late Night","Rotating"]),"monthly_salary":round(random.uniform(4500,16000),2),"rating":round(random.uniform(4.1,5.0),1),"shop":shop,"currency":"SAR","status":status or random.choice(["active","active","on_shift","frying","training","on_leave","inactive"]),"notes":random.choice(["","Crispy expert","Sauce specialist","Bilingual","Fast hands"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Falafel Customer")
    def generate_falafel_customer(self,shop=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates a falafel customer with type, contact, preferences, history and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``shop_id``, ``name``, ``phone``, ``email``, ``customer_type``, ``city``, ``district``, ``address``, ``favorite_falafel``, ``favorite_sauce``, ``bread_preference``, ``spicy_preference``, ``extra_tahini``, ``no_pickles``, ``extra_salad``, ``delivery_preferred``, ``orders_count``, ``lifetime_spend``, ``loyalty_points``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Falafel Customer |
        """
        shop=shop or self.generate_falafel_shop(); name=name or self._person()
        record={"customer_id":f"flcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","shop_id":shop.get("shop_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","customer_type":customer_type or random.choice(["Individual","Family","Office","Student","Catering","Delivery Regular","Vegan","VIP"]),"city":shop.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","favorite_falafel":random.choice(self.FALAFEL_TYPES),"favorite_sauce":random.choice(self.SAUCES),"bread_preference":random.choice(self.BREADS),"spicy_preference":random.choice(["Mild","Medium","Hot","Extra Hot"]),"extra_tahini":random.choice([True,True,False]),"no_pickles":random.choice([True,False]),"extra_salad":random.choice([True,False]),"delivery_preferred":random.choice([True,True,False]),"orders_count":random.randint(1,250),"lifetime_spend":round(random.uniform(30,12000),2),"loyalty_points":random.randint(0,1800),"shop":shop,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Extra tahini","No pickles","Vegan regular","Office lunch"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Falafel Product")
    def generate_falafel_product(self,shop=None,name=None,falafel_type=None,bread=None,size=None,price=None,overrides=None):
        """Generates a falafel product with type, bread, size, price, cost, margin and calories.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``falafel_type`` (default ``None``): Optional falafel type override; a realistic value is chosen when omitted.
        - ``bread`` (default ``None``): Optional bread value; the default or a generated value is used when omitted.
        - ``size`` (default ``None``): Optional size override or crew size depending on the keyword.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``shop_id``, ``shop_name``, ``name``, ``falafel_type``, ``bread``, ``size``, ``sauce``, ``pieces_count``, ``sides_count``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``calories``, ``protein_g``, ``spicy_level``, ``vegan``, ``halal``, ``prepared_minutes``, ``available``, ``units_sold_weekly``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Falafel Product |
        """
        shop=shop or self.generate_falafel_shop(); ftype=falafel_type or random.choice(shop.get("falafel_types",self.FALAFEL_TYPES)); bread=bread or random.choice(shop.get("breads",self.BREADS)); size=size or random.choice(["Regular","Large","Double","Mini"]); name=name or f"{ftype} Falafel"; p=float(price) if price is not None else round(float(shop.get("base_price",16.0))*{"Mini":0.7,"Regular":1.0,"Large":1.35,"Double":1.7}.get(size,1.0)*random.uniform(0.95,1.2),2); cost=round(p*random.uniform(0.35,0.58),2)
        record={"product_id":f"flp_{secrets.token_hex(4)}","sku":f"FLF-{random.randint(10000,99999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"name":name,"falafel_type":ftype,"bread":bread,"size":size,"sauce":random.choice(shop.get("sauces",self.SAUCES)),"pieces_count":random.choice([3,4,5,6]),"sides_count":random.randint(0,2),"price":p,"cost_price":cost,"margin_amount":round(p-cost,2),"margin_percent":round((p-cost)/p*100.0,1) if p else 0.0,"calories":random.randint(250,750),"protein_g":random.randint(8,28),"spicy_level":random.choice(["Mild","Medium","Hot","Extra Hot"]),"vegan":ftype not in ("Cheese",) and random.choice([True,True,False]),"halal":True,"prepared_minutes":random.randint(3,10),"available":random.choice([True,True,True,False]),"units_sold_weekly":random.randint(0,700),"shop":shop,"currency":"SAR","status":random.choice(["available","available","available","limited","sold_out"]),"notes":random.choice(["","Best seller","Extra tahini","Spicy favorite","Fresh fried"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Falafel Order")
    def generate_falafel_order(self,shop=None,product=None,customer=None,items_count=None,order_date=None,discount_percent=None,status=None,overrides=None):
        """Generates a falafel order with item count, subtotal, discount, delivery, VAT and total.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``shop_id``, ``shop_name``, ``customer_id``, ``customer_name``, ``product_id``, ``product_name``, ``items_count``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``delivery_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``pickup_minutes``, ``fulfillment``, ``extra_tahini``, ``extra_sauce``, ``no_pickles``, ``sauce``, ``payment_method``, ``paid``, ``shop``, ``product``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Falafel Order |
        """
        shop=shop or self.generate_falafel_shop(); product=product or self.generate_falafel_product(shop=shop); customer=customer or self.generate_falafel_customer(shop=shop); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); count=int(items_count) if items_count is not None else random.randint(1,8); sub=round(count*float(product.get("price",16.0)),2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=3 else 0); disc=round(sub*dp/100.0,2); delivery=round(random.choice([0,5,10,15,20]),2); vat=round((sub-disc+delivery)*0.15,2)
        record={"order_id":f"flo_{secrets.token_hex(4)}","order_number":f"ORD-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"product_id":product.get("product_id"),"product_name":product.get("name"),"items_count":count,"unit_price":float(product.get("price",16.0)),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"delivery_fee":delivery,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+delivery+vat,2),"order_date":day.isoformat(),"pickup_minutes":random.randint(5,15),"fulfillment":random.choice(["Pickup","Pickup","Delivery","Dine-in"]),"extra_tahini":random.choice([True,True,False]),"extra_sauce":random.choice([True,False]),"no_pickles":random.choice([True,False]),"sauce":random.choice(shop.get("sauces",self.SAUCES)),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"paid":random.choice([True,True,False]),"shop":shop,"product":product,"customer":customer,"currency":"SAR","status":status or random.choice(["placed","preparing","frying","ready","completed","completed","cancelled"]),"notes":random.choice(["","Extra tahini","No pickles","Office lunch","Vegan order"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Falafel Delivery")
    def generate_falafel_delivery(self,shop=None,order=None,driver=None,delivery_date=None,status=None,overrides=None):
        """Generates a falafel delivery with distance, timing, fee, tip and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``delivery_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``delivery_id``, ``delivery_code``, ``shop_id``, ``order_id``, ``order_number``, ``customer_id``, ``customer_name``, ``driver_name``, ``date``, ``distance_km``, ``vehicle``, ``estimated_minutes``, ``actual_minutes``, ``delivery_fee``, ``tip``, ``total_collected``, ``on_time``, ``insulated_bag``, ``sealed``, ``contactless``, ``temperature_c``, ``shop``, ``order``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Falafel Delivery |
        """
        shop=shop or self.generate_falafel_shop(); order=order or self.generate_falafel_order(shop=shop); driver=driver or self._person(); day=date.fromisoformat(str(delivery_date)) if delivery_date else self._date_from_days(0); dist=round(random.uniform(1.0,25.0),1); fee=float(order.get("delivery_fee",10.0)); tip=round(random.choice([0,5,10,15]),2); est=random.randint(12,40); act=max(8,est+random.randint(-4,15))
        record={"delivery_id":f"fld_{secrets.token_hex(4)}","delivery_code":f"DLV-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"order_id":order.get("order_id"),"order_number":order.get("order_number"),"customer_id":order.get("customer_id"),"customer_name":order.get("customer_name"),"driver_name":driver,"date":day.isoformat(),"distance_km":dist,"vehicle":random.choice(["Motorbike","Car","Bicycle","Van"]),"estimated_minutes":est,"actual_minutes":act,"delivery_fee":fee,"tip":tip,"total_collected":round(fee+tip,2),"on_time":act<=est,"insulated_bag":random.choice([True,True,True,False]),"sealed":random.choice([True,True,True,False]),"contactless":random.choice([True,True,False]),"temperature_c":round(random.uniform(45,65),1),"shop":shop,"order":order,"currency":"SAR","status":status or random.choice(["assigned","out_for_delivery","delivered","delivered","delayed","failed","cancelled"]),"notes":random.choice(["","Keep warm","Left at reception","Customer called","Delivered on time"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Falafel Combo")
    def generate_falafel_combo(self,shop=None,product=None,name=None,side=None,drink=None,price=None,combo_date=None,status=None,overrides=None):
        """Generates a falafel combo with side, drink, price, cost, margin, VAT and total.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``name`` (default ``None``): Optional display name override.
        - ``side`` (default ``None``): Optional side value; the default or a generated value is used when omitted.
        - ``drink`` (default ``None``): Optional drink value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``combo_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``combo_id``, ``combo_code``, ``shop_id``, ``shop_name``, ``name``, ``product_id``, ``product_name``, ``side``, ``drink``, ``date``, ``a_la_carte_price``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``savings``, ``vat_percent``, ``vat_amount``, ``total``, ``extra_falafel``, ``available``, ``shop``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Falafel Combo |
        """
        shop=shop or self.generate_falafel_shop(); product=product or self.generate_falafel_product(shop=shop); side=side or random.choice(shop.get("sides",["Fries"])); drink=drink or random.choice(shop.get("drinks",["Lemonade"])); name=name or f"{product.get('name')} Combo"; base=round(float(product.get("price",16.0))+float(shop.get("side_price",9.0))+float(shop.get("drink_price",7.0)),2); p=float(price) if price is not None else round(base*0.9,2); cost=round(float(product.get("cost_price",7.0))+float(shop.get("side_price",9.0))*0.35+float(shop.get("drink_price",7.0))*0.3,2); day=date.fromisoformat(str(combo_date)) if combo_date else self._date_from_days(0); vat=round(p*0.15,2)
        record={"combo_id":f"flcm_{secrets.token_hex(4)}","combo_code":f"COMBO-{random.randint(1000,9999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"name":name,"product_id":product.get("product_id"),"product_name":product.get("name"),"side":side,"drink":drink,"date":day.isoformat(),"a_la_carte_price":base,"price":p,"cost_price":cost,"margin_amount":round(p-cost,2),"margin_percent":round((p-cost)/p*100.0,1) if p else 0.0,"savings":round(base-p,2),"vat_percent":15.0,"vat_amount":vat,"total":round(p+vat,2),"extra_falafel":random.choice([True,False]),"available":random.choice([True,True,True,False]),"shop":shop,"product":product,"currency":"SAR","status":status or random.choice(["available","available","available","limited","sold_out"]),"notes":random.choice(["","Best value","Lunch combo","Falafel + fries","Family combo"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Falafel Catering Order")
    def generate_falafel_catering_order(self,shop=None,customer=None,event_date=None,guests=None,per_guest=None,discount_percent=None,status=None,overrides=None):
        """Generates a falafel catering order with guests, per-guest price, discount, VAT and total.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``event_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``guests`` (default ``None``): Optional guests value; the default or a generated value is used when omitted.
        - ``per_guest`` (default ``None``): Optional per guest value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``catering_id``, ``catering_code``, ``shop_id``, ``customer_id``, ``customer_name``, ``date``, ``event_time``, ``delivery_address``, ``guests``, ``per_guest_price``, ``sandwiches_count``, ``stations_count``, ``servers_count``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``setup_included``, ``falafel_station``, ``halal_menu``, ``deposit``, ``shop``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Falafel Catering Order |
        """
        shop=shop or self.generate_falafel_shop(); customer=customer or self.generate_falafel_customer(shop=shop,customer_type="Catering"); day=date.fromisoformat(str(event_date)) if event_date else self._date_from_days(0); count=int(guests) if guests is not None else random.randint(10,200); pp=float(per_guest) if per_guest is not None else round(float(shop.get("base_price",16.0))*random.uniform(1.4,2.4),2); sub=round(count*pp,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=20 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"catering_id":f"flcat_{secrets.token_hex(4)}","catering_code":f"CATER-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"event_time":random.choice(["07:00","08:00","11:00","12:00","17:00","18:00"]),"delivery_address":customer.get("address"),"guests":count,"per_guest_price":pp,"sandwiches_count":count,"stations_count":max(1,count//30),"servers_count":max(1,count//35),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"setup_included":random.choice([True,True,False]),"falafel_station":random.choice([True,True,False]),"halal_menu":True,"deposit":round((sub-disc+vat)*0.3,2),"shop":shop,"customer":customer,"currency":"SAR","status":status or random.choice(["enquiry","confirmed","confirmed","preparing","delivered","completed","cancelled"]),"notes":random.choice(["","Office lunch","Falafel station","Setup included","Deposit received"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Falafel Quality Check")
    def generate_falafel_quality_check(self,shop=None,product=None,inspector=None,check_date=None,status=None,overrides=None):
        """Generates a falafel quality check with temperature, defects, score, grade, passed and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``check_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``check_id``, ``check_code``, ``shop_id``, ``product_id``, ``product_name``, ``inspector_name``, ``date``, ``check_type``, ``temperature_c``, ``texture``, ``defects_count``, ``defects``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``batch_number``, ``shop``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Falafel Quality Check |
        """
        shop=shop or self.generate_falafel_shop(); product=product or self.generate_falafel_product(shop=shop); inspector=inspector or self._person(); day=date.fromisoformat(str(check_date)) if check_date else self._date_from_days(0); temp=round(random.uniform(50,78),1); defects=random.randint(0,5); score=max(0,min(100,int(100-defects*8-max(0,63-temp)*2))); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); passed=score>=80 and defects<=2 and temp>=63
        record={"check_id":f"flq_{secrets.token_hex(4)}","check_code":f"QC-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"product_id":product.get("product_id"),"product_name":product.get("name"),"inspector_name":inspector,"date":day.isoformat(),"check_type":random.choice(["Temperature","Crispness","Taste","Sauce Quality","Presentation","Hygiene","Packaging"]),"temperature_c":temp,"texture":random.choice(["Crisp","Soft","Dry","Soggy"]),"defects_count":defects,"defects":random.sample(["Cold center","Too dry","Too salty","Soggy","Missing sauce","Poor wrap"],k=min(defects,6)),"score":score,"grade":grade,"passed":passed,"corrective_action":"None" if passed else random.choice(["Fry longer","Adjust seasoning","Refresh sauce","Re-wrap","Retrain chef"]),"batch_number":f"B-{random.randint(10000,99999)}","shop":shop,"product":product,"currency":"SAR","status":status or random.choice(["completed","completed","passed","failed"]),"notes":random.choice(["","Crispy batch","Sauce approved","Temp checked","Recheck next batch"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Falafel Shop Invoice")
    def generate_falafel_shop_invoice(self,shop=None,order=None,delivery=None,combo=None,catering_order=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled falafel-shop invoice from orders, deliveries, combos and catering orders.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``delivery`` (default ``None``): Optional delivery value; the default or a generated value is used when omitted.
        - ``combo`` (default ``None``): Optional combo value; the default or a generated value is used when omitted.
        - ``catering_order`` (default ``None``): Optional catering order value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``shop_id``, ``shop_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``shop``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Falafel Shop Invoice |
        """
        shop=shop or self.generate_falafel_shop(); items=[]
        if order:
            items.append({"description":f"Order: {order.get('items_count',0)} x {order.get('product_name','Falafel')}","quantity":1,"unit_price":float(order.get("subtotal",0.0))})
            if float(order.get("delivery_fee",0.0) or 0.0)>0: items.append({"description":"Order delivery","quantity":1,"unit_price":float(order.get("delivery_fee",0.0))})
        if combo: items.append({"description":f"Combo: {combo.get('name','')}","quantity":1,"unit_price":float(combo.get("price",0.0))})
        if catering_order: items.append({"description":f"Catering order ({catering_order.get('guests',0)} guests)","quantity":1,"unit_price":float(catering_order.get("subtotal",0.0))})
        if delivery and not order: items.append({"description":f"Delivery ({delivery.get('distance_km',0)} km)","quantity":1,"unit_price":float(delivery.get("delivery_fee",0.0))})
        if not items: items.append({"description":"Falafel order","quantity":1,"unit_price":float(shop.get("base_price",16.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"fli_{secrets.token_hex(4)}","invoice_number":f"INV-FLF-{random.randint(100000,999999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"shop":shop,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Order included","Combo included","Catering included"])}
        return self._merge_overrides(record,overrides)
