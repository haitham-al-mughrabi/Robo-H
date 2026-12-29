import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class CandyShopDataGenerator:
    """Robot Framework library for candy-shop test data: shops, candy makers, customers, candy products, orders, deliveries, gift boxes, subscriptions, quality inspections and invoices.

    Generators are dynamic, derive product margins, order totals, subscription discounts, inspection grades and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${shop}= | Generate Candy Shop | city=Riyadh |
    | ${product}= | Generate Candy Product | candy_type=Gummy | weight_grams=500 |
    | ${order}= | Generate Candy Order | quantity_grams=1000 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    CANDY_TYPES=["Gummy","Chocolate","Lollipop","Marshmallow","Hard Candy","Caramel","Fudge","Licorice","Sour Candy","Jelly Beans","Nougat","Toffee","Truffle","Candy Cane"]
    PACK_TYPES=["100g Pouch","250g Pouch","500g Bag","1kg Bag","Gift Box","Jar","Loose Mix","Party Pack"]
    PLANS={"Monthly Sweet Box":150.0,"Family Candy Box":280.0,"Chocolate Lovers Box":420.0,"Kids Party Box":250.0,"Premium Truffle Box":550.0,"Corporate Gift Box":700.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    SHOPS=["Sweet Corner","Sugar Rush","Al Noor Candy","Candyland","Chocolate House","Lollipop Shop","Sweet Factory","Sugar Cloud"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(CandyShopDataGenerator.NAMES)} {random.choice(CandyShopDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,14)))
    @keyword("Get Candy Shop Candy Types")
    def get_candy_shop_candy_types(self):
        """Returns supported candy types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Candy Shop Candy Types |
        """
        return list(self.CANDY_TYPES)
    @keyword("Get Candy Shop Pack Types")
    def get_candy_shop_pack_types(self):
        """Returns supported candy pack types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Candy Shop Pack Types |
        """
        return list(self.PACK_TYPES)
    @keyword("Generate Candy Shop")
    def generate_candy_shop(self,name=None,city=None,status=None,overrides=None):
        """Generates a candy shop with counters, candy makers, products, services and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``shop_id``, ``shop_code``, ``name``, ``owner_name``, ``shop_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``branches_count``, ``candy_makers_count``, ``candy_types``, ``pack_types``, ``color_themes``, ``sugar_free_options``, ``halal_certified``, ``gift_boxes``, ``party_packs``, ``custom_mix``, ``corporate_gifts``, ``delivery_service``, ``event_catering``, ``subscription_service``, ``workshops``, ``haccp``, ``delivery_radius_km``, ``opening_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Candy Shop |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.SHOPS)} {city}"
        record={"shop_id":f"cnd_{secrets.token_hex(4)}","shop_code":f"CND-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"shop_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"orders_{secrets.token_hex(3)}@candy.example.sa","website":f"https://www.candy_{secrets.token_hex(2)}.example.sa","branches_count":random.randint(1,15),"candy_makers_count":random.randint(2,20),"candy_types":random.sample(self.CANDY_TYPES,k=random.randint(6,11)),"pack_types":random.sample(self.PACK_TYPES,k=random.randint(4,7)),"color_themes":random.sample(["Rainbow","Pastel","Gold","Pink","Blue","Classic"],k=random.randint(1,3)),"sugar_free_options":random.choice([True,True,False]),"halal_certified":True,"gift_boxes":random.choice([True,True,False]),"party_packs":random.choice([True,True,False]),"custom_mix":random.choice([True,True,False]),"corporate_gifts":random.choice([True,True,False]),"delivery_service":random.choice([True,True,False]),"event_catering":random.choice([True,True,False]),"subscription_service":random.choice([True,True,False]),"workshops":random.choice([True,False]),"haccp":random.choice([True,True,False]),"delivery_radius_km":random.randint(3,80),"opening_hours":random.choice(["09:00-23:00","10:00-00:00","08:00-22:00","24 hours"]),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1500),"currency":"SAR","status":status or random.choice(["open","open","busy","packing","maintenance","closed"]),"notes":random.choice(["","Gift boxes","Custom mixes","Sugar-free options","Party packs"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Candy Maker")
    def generate_candy_maker(self,shop=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a candy maker with specialty, certifications, experience, languages and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``candy_maker_id``, ``candy_maker_code``, ``shop_id``, ``shop_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``shift``, ``kg_per_week``, ``rating``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Candy Maker |
        """
        shop=shop or self.generate_candy_shop(); name=name or self._person()
        record={"candy_maker_id":f"cndm_{secrets.token_hex(4)}","candy_maker_code":f"MAKER-{random.randint(10000,99999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@candymaker.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Chocolate","Truffles","Gummies","Lollipops","Caramel","Hard Candy","Sugar-Free","Arabic Sweets","Party Packs"]),"certifications":random.sample(["Food Safety Level 1","Food Safety Level 2","HACCP","Confectionery Diploma","First Aid","Chocolate Tempering"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"languages":random.sample(["Arabic","English","French","Turkish","Hindi"],k=random.randint(1,3)),"shift":random.choice(["Morning","Afternoon","Evening","Rotating"]),"kg_per_week":random.randint(20,600),"rating":round(random.uniform(4.1,5.0),1),"shop":shop,"currency":"SAR","status":status or random.choice(["active","active","on_shift","on_leave","training","inactive"]),"notes":random.choice(["","Chocolate expert","Sugar-free specialist","Great decorator","Fast maker"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Candy Customer")
    def generate_candy_customer(self,shop=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates a candy customer with type, contact, preferences, history and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``shop_id``, ``name``, ``phone``, ``email``, ``customer_type``, ``city``, ``district``, ``address``, ``favorite_candy``, ``preferred_pack``, ``sugar_free_preference``, ``gift_buyer``, ``delivery_preferred``, ``orders_count``, ``lifetime_spend``, ``loyalty_points``, ``subscription_active``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Candy Customer |
        """
        shop=shop or self.generate_candy_shop(); name=name or self._person()
        record={"customer_id":f"cndcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","shop_id":shop.get("shop_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","customer_type":customer_type or random.choice(["Individual","Family","Corporate","School","Event Planner","Party Planner","Hotel","Wholesaler"]),"city":shop.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","favorite_candy":random.choice(self.CANDY_TYPES),"preferred_pack":random.choice(self.PACK_TYPES),"sugar_free_preference":random.choice([True,False]),"gift_buyer":random.choice([True,False]),"delivery_preferred":random.choice([True,True,False]),"orders_count":random.randint(1,200),"lifetime_spend":round(random.uniform(50,18000),2),"loyalty_points":random.randint(0,2000),"subscription_active":random.choice([True,False]),"shop":shop,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Party planner","Corporate gifts","Chocolate lover","Sugar-free"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Candy Product")
    def generate_candy_product(self,shop=None,name=None,candy_type=None,pack_type=None,weight_grams=None,price_per_kg=None,overrides=None):
        """Generates a candy product with type, pack, weight, price, total price, cost, margin and shelf life.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``candy_type`` (default ``None``): Optional candy type override; a realistic value is chosen when omitted.
        - ``pack_type`` (default ``None``): Optional pack type override; a realistic value is chosen when omitted.
        - ``weight_grams`` (default ``None``): Optional weight grams value; the default or a generated value is used when omitted.
        - ``price_per_kg`` (default ``None``): Optional price per kg value; the default or a generated value is used when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``shop_id``, ``shop_name``, ``name``, ``candy_type``, ``pack_type``, ``weight_grams``, ``price_per_kg``, ``total_price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``flavor``, ``colors``, ``sugar_free``, ``vegan``, ``gelatin_free``, ``halal_certified``, ``ingredients``, ``allergens``, ``packaging``, ``storage``, ``shelf_life_months``, ``prepared_date``, ``expiry_date``, ``stock_kg``, ``available``, ``units_sold_weekly``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Candy Product |
        """
        shop=shop or self.generate_candy_shop(); ctype=candy_type or random.choice(shop.get("candy_types",self.CANDY_TYPES)); pack=pack_type or random.choice(shop.get("pack_types",self.PACK_TYPES)); name=name or f"{ctype} {pack}"; weight=float(weight_grams) if weight_grams is not None else random.choice([100,250,500,1000]); price=float(price_per_kg) if price_per_kg is not None else round(random.uniform(55,240),2); total=round(weight/1000.0*price,2); cost=round(total*random.uniform(0.45,0.7),2)
        record={"product_id":f"cndp_{secrets.token_hex(4)}","sku":f"CND-{random.randint(10000,99999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"name":name,"candy_type":ctype,"pack_type":pack,"weight_grams":weight,"price_per_kg":price,"total_price":total,"cost_price":cost,"margin_amount":round(total-cost,2),"margin_percent":round((total-cost)/total*100.0,1) if total else 0.0,"flavor":random.choice(["Strawberry","Orange","Lemon","Cola","Mint","Watermelon","Mango","Chocolate","Caramel","Mixed Fruit"]),"colors":random.sample(["Red","Orange","Yellow","Green","Blue","Purple","Pink","White","Brown"],k=random.randint(1,4)),"sugar_free":random.choice([True,False]),"vegan":random.choice([False,False,True]),"gelatin_free":random.choice([True,True,False]),"halal_certified":True,"ingredients":random.sample(["Sugar","Glucose syrup","Gelatin","Cocoa","Milk powder","Citric acid","Natural flavors","Food coloring","Butter"],k=random.randint(3,6)),"allergens":random.sample(["Milk","Soy","Nuts","Gluten","None"],k=random.randint(1,2)),"packaging":random.choice(["Pouch","Box","Jar","Bag","Party Pack","Gift Box"]),"storage":random.choice(["Cool Dry Place","Room Temperature","Refrigerated"]),"shelf_life_months":random.choice([6,9,12,18]),"prepared_date":self._date_from_days(0).isoformat(),"expiry_date":(self._date_from_days(0)+timedelta(days=30*random.choice([6,9,12,18]))).isoformat(),"stock_kg":round(random.uniform(0,60),2),"available":random.choice([True,True,True,False]),"units_sold_weekly":random.randint(0,300),"shop":shop,"currency":"SAR","status":random.choice(["in_stock","in_stock","in_stock","low_stock","sold_out","seasonal"]),"notes":random.choice(["","Best seller","Sugar-free","Party favorite","New flavor"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Candy Order")
    def generate_candy_order(self,shop=None,product=None,customer=None,quantity_grams=None,order_date=None,status=None,overrides=None):
        """Generates a candy order with weight, subtotal, discount, delivery, VAT and total.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``quantity_grams`` (default ``None``): Optional quantity grams value; the default or a generated value is used when omitted.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``shop_id``, ``shop_name``, ``customer_id``, ``customer_name``, ``product_id``, ``product_name``, ``candy_type``, ``quantity_grams``, ``price_per_kg``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``delivery_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``pickup_date``, ``fulfillment``, ``gift_wrap``, ``party_pack``, ``payment_method``, ``paid``, ``shop``, ``product``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Candy Order |
        """
        shop=shop or self.generate_candy_shop(); product=product or self.generate_candy_product(shop=shop); customer=customer or self.generate_candy_customer(shop=shop); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); qty=float(quantity_grams) if quantity_grams is not None else random.choice([250,500,1000,2000]); price=float(product.get("price_per_kg",90.0)); sub=round(qty/1000.0*price,2); dp=10 if qty>=1000 else (5 if qty>=500 else 0); disc=round(sub*dp/100.0,2); delivery=round(random.choice([0,10,15,20,25]),2); vat=round((sub-disc+delivery)*0.15,2)
        record={"order_id":f"cndo_{secrets.token_hex(4)}","order_number":f"ORD-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"product_id":product.get("product_id"),"product_name":product.get("name"),"candy_type":product.get("candy_type"),"quantity_grams":qty,"price_per_kg":price,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"delivery_fee":delivery,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+delivery+vat,2),"order_date":day.isoformat(),"pickup_date":(day+timedelta(days=random.choice([0,1,1,2]))).isoformat(),"fulfillment":random.choice(["Pickup","Pickup","Delivery"]),"gift_wrap":random.choice([True,False]),"party_pack":random.choice([True,False]),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"paid":random.choice([True,True,False]),"shop":shop,"product":product,"customer":customer,"currency":"SAR","status":status or random.choice(["placed","confirmed","packing","ready","completed","completed","cancelled"]),"notes":random.choice(["","Gift wrap","Party order","Call on arrival","Custom mix"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Candy Delivery")
    def generate_candy_delivery(self,shop=None,order=None,driver=None,delivery_date=None,status=None,overrides=None):
        """Generates a candy delivery with driver, distance, timing, fee, tip and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``delivery_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``delivery_id``, ``delivery_code``, ``shop_id``, ``order_id``, ``order_number``, ``customer_id``, ``customer_name``, ``driver_name``, ``date``, ``distance_km``, ``vehicle``, ``estimated_minutes``, ``actual_minutes``, ``delivery_fee``, ``tip``, ``total_collected``, ``on_time``, ``temperature_c``, ``sealed``, ``contactless``, ``shop``, ``order``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Candy Delivery |
        """
        shop=shop or self.generate_candy_shop(); order=order or self.generate_candy_order(shop=shop); driver=driver or self._person(); day=date.fromisoformat(str(delivery_date)) if delivery_date else self._date_from_days(0); dist=round(random.uniform(1.0,30.0),1); fee=float(order.get("delivery_fee",15.0)); tip=round(random.choice([0,5,10,15]),2); est=random.randint(20,60); act=max(10,est+random.randint(-5,20))
        record={"delivery_id":f"cndd_{secrets.token_hex(4)}","delivery_code":f"DLV-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"order_id":order.get("order_id"),"order_number":order.get("order_number"),"customer_id":order.get("customer_id"),"customer_name":order.get("customer_name"),"driver_name":driver,"date":day.isoformat(),"distance_km":dist,"vehicle":random.choice(["Van","Motorbike","Car","Bicycle"]),"estimated_minutes":est,"actual_minutes":act,"delivery_fee":fee,"tip":tip,"total_collected":round(fee+tip,2),"on_time":act<=est,"temperature_c":round(random.uniform(18,28),1),"sealed":random.choice([True,True,True,False]),"contactless":random.choice([True,True,False]),"shop":shop,"order":order,"currency":"SAR","status":status or random.choice(["assigned","out_for_delivery","delivered","delivered","delayed","failed","cancelled"]),"notes":random.choice(["","Keep cool","Left with security","Customer called","Delivered on time"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Candy Gift Box")
    def generate_candy_gift_box(self,shop=None,customer=None,name=None,candy_count=None,price=None,order_date=None,status=None,overrides=None):
        """Generates a candy gift box with candy count, packaging, price, cost, margin, VAT and total.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``candy_count`` (default ``None``): Optional number of candy items; randomized when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``gift_box_id``, ``box_code``, ``shop_id``, ``customer_id``, ``customer_name``, ``name``, ``candy_count``, ``candy_types``, ``total_weight_grams``, ``packaging``, ``ribbon``, ``personalized_card``, ``balloon_addon``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``pickup_date``, ``payment_method``, ``paid``, ``shop``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Candy Gift Box |
        """
        shop=shop or self.generate_candy_shop(); customer=customer or self.generate_candy_customer(shop=shop); name=name or random.choice(["Rainbow Gift Box","Luxury Chocolate Box","Kids Party Box","Corporate Gift Box","Ramadan Candy Box","Birthday Box"]); count=int(candy_count) if candy_count is not None else random.randint(6,24); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); box=float(price) if price is not None else round(count*random.uniform(8,25),2); cost=round(box*random.uniform(0.45,0.7),2); vat=round(box*0.15,2)
        record={"gift_box_id":f"cndg_{secrets.token_hex(4)}","box_code":f"BOX-{random.randint(10000,99999)}","shop_id":shop.get("shop_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"name":name,"candy_count":count,"candy_types":random.sample(self.CANDY_TYPES,k=min(count,len(self.CANDY_TYPES))),"total_weight_grams":count*random.choice([15,20,25,30,50]),"packaging":random.choice(["Gift Box","Metal Tin","Wooden Box","Cardboard Box","Bucket","Party Bag"]),"ribbon":random.choice([True,True,False]),"personalized_card":random.choice([True,True,False]),"balloon_addon":random.choice([True,False]),"price":box,"cost_price":cost,"margin_amount":round(box-cost,2),"margin_percent":round((box-cost)/box*100.0,1) if box else 0.0,"vat_percent":15.0,"vat_amount":vat,"total":round(box+vat,2),"order_date":day.isoformat(),"pickup_date":(day+timedelta(days=random.choice([0,1,2]))).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"paid":random.choice([True,True,False]),"shop":shop,"customer":customer,"currency":"SAR","status":status or random.choice(["requested","confirmed","packing","ready","delivered","completed","cancelled"]),"notes":random.choice(["","Gift wrap","Corporate gift","Party theme","Personalized card"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Candy Subscription")
    def generate_candy_subscription(self,shop=None,customer=None,plan=None,weeks=None,start_date=None,status=None,overrides=None):
        """Generates a candy subscription with plan, weekly boxes, discount, VAT, total and remaining boxes.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``shop_id``, ``shop_name``, ``customer_id``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``weeks``, ``boxes_included``, ``boxes_delivered``, ``boxes_remaining``, ``price_per_box``, ``weight_per_box_grams``, ``candy_types_per_box``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``delivery_day``, ``delivery_window``, ``sugar_free``, ``pause_allowed``, ``auto_renew``, ``shop``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Candy Subscription |
        """
        shop=shop or self.generate_candy_shop(); customer=customer or self.generate_candy_customer(shop=shop); plan=plan if plan in self.PLANS else random.choice(list(self.PLANS.keys())); dur=int(weeks) if weeks is not None else random.choice([2,4,8,12,16]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); price=float(self.PLANS[plan]); sub=round(price*dur,2); dp=15 if dur>=12 else (10 if dur>=8 else (5 if dur>=4 else 0)); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"subscription_id":f"cndsub_{secrets.token_hex(4)}","subscription_number":f"SUB-{random.randint(100000,999999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"plan":plan,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*7)).isoformat(),"weeks":dur,"boxes_included":dur,"boxes_delivered":random.randint(0,dur),"boxes_remaining":0,"price_per_box":price,"weight_per_box_grams":random.choice([300,500,750,1000,1500]),"candy_types_per_box":random.randint(2,6),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"delivery_day":random.choice(["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"]),"delivery_window":random.choice(["09:00-12:00","14:00-17:00","17:00-20:00"]),"sugar_free":random.choice([True,False]),"pause_allowed":random.choice([True,True,False]),"auto_renew":random.choice([True,False]),"shop":shop,"customer":customer,"currency":"SAR","status":status or random.choice(["active","active","paused","pending","expired","cancelled"]),"notes":random.choice(["","Kids love it","Sugar-free","Gift packaging","Auto-renew enabled"])}
        record["boxes_remaining"]=max(0,dur-int(record["boxes_delivered"]))
        return self._merge_overrides(record,overrides)
    @keyword("Generate Candy Quality Inspection")
    def generate_candy_quality_inspection(self,shop=None,product=None,inspector=None,inspection_date=None,status=None,overrides=None):
        """Generates a candy quality inspection with moisture, defects, score, grade, passed and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``shop_id``, ``product_id``, ``product_name``, ``inspector_name``, ``date``, ``inspection_type``, ``moisture_percent``, ``defects_count``, ``defect_types``, ``hygiene_score``, ``label_ok``, ``allergen_label_ok``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``batch_number``, ``shop``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Candy Quality Inspection |
        """
        shop=shop or self.generate_candy_shop(); product=product or self.generate_candy_product(shop=shop); inspector=inspector or self._person(); day=date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0); moisture=round(random.uniform(2,12),1); defects=random.randint(0,6); score=max(0,min(100,int(100-defects*7-max(0,moisture-8)*4))); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); passed=score>=80 and defects<=2 and moisture<=10
        record={"inspection_id":f"cndqi_{secrets.token_hex(4)}","inspection_code":f"QI-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"product_id":product.get("product_id"),"product_name":product.get("name"),"inspector_name":inspector,"date":day.isoformat(),"inspection_type":random.choice(["Incoming","Batch Release","Daily Check","Hygiene","Label Check","Allergen Check"]),"moisture_percent":moisture,"defects_count":defects,"defect_types":random.sample(["Broken pieces","Discoloration","Sugar bloom","Wrapped damaged","Missing label","Stale smell"],k=min(defects,6)),"hygiene_score":random.randint(70,100),"label_ok":random.choice([True,True,True,False]),"allergen_label_ok":random.choice([True,True,True,False]),"score":score,"grade":grade,"passed":passed,"corrective_action":"None" if passed else random.choice(["Re-sort batch","Repackage","Reject batch","Retest","Notify maker"]),"batch_number":f"B-{random.randint(10000,99999)}","shop":shop,"product":product,"currency":"SAR","status":status or random.choice(["completed","completed","passed","failed"]),"notes":random.choice(["","Batch approved","Hygiene ok","Label verified","Recheck next batch"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Candy Shop Invoice")
    def generate_candy_shop_invoice(self,shop=None,order=None,delivery=None,gift_box=None,subscription=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled candy shop invoice from orders, deliveries, gift boxes and subscriptions.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``delivery`` (default ``None``): Optional delivery value; the default or a generated value is used when omitted.
        - ``gift_box`` (default ``None``): Optional gift box value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``shop_id``, ``shop_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``shop``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Candy Shop Invoice |
        """
        shop=shop or self.generate_candy_shop(); items=[]
        if order:
            items.append({"description":f"{order.get('quantity_grams',0)} g {order.get('product_name','Candy')}","quantity":1,"unit_price":float(order.get("subtotal",0.0))})
            if float(order.get("delivery_fee",0.0) or 0.0)>0: items.append({"description":"Order delivery","quantity":1,"unit_price":float(order.get("delivery_fee",0.0))})
        if gift_box: items.append({"description":f"Gift box: {gift_box.get('name','')}","quantity":1,"unit_price":float(gift_box.get("price",0.0))})
        if subscription: items.append({"description":f"{subscription.get('plan','')} ({subscription.get('weeks',1)} weeks)","quantity":1,"unit_price":float(subscription.get("subtotal",0.0))})
        if delivery and not order: items.append({"description":f"Delivery ({delivery.get('distance_km',0)} km)","quantity":1,"unit_price":float(delivery.get("delivery_fee",0.0))})
        if not items: items.append({"description":"Candy shop order","quantity":1,"unit_price":100.0})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"cndi_{secrets.token_hex(4)}","invoice_number":f"INV-CND-{random.randint(100000,999999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"shop":shop,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Order included","Gift box included","Subscription included"])}
        return self._merge_overrides(record,overrides)
