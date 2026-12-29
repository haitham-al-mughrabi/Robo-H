import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class WaffleShopDataGenerator:
    """Robot Framework library for waffle-shop test data: shops, chefs, customers, waffle products, orders, deliveries, combos, catering orders, quality checks and invoices.

    Generators are dynamic, derive product margins, order totals from counts and discounts, combo prices, catering totals, quality grades and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${shop}= | Generate Waffle Shop | city=Riyadh |
    | ${product}= | Generate Waffle Product | waffle_type=Belgian | toppings_count=4 |
    | ${order}= | Generate Waffle Order | waffles_count=3 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    WAFFLE_TYPES=["Belgian","Liege","Buttermilk","Bubble","Chicken & Waffle","Red Velvet","Chocolate","Nutella","Fruit","Salted Caramel","Matcha","Vegan","Pandan","Cinnamon"]
    TOPPINGS=["Strawberry","Banana","Blueberry","Chocolate Sauce","Caramel","Whipped Cream","Ice Cream","Powdered Sugar","Nuts","Honey","Kiwi","Mango","Biscoff","Sprinkles"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    SHOPS=["Waffle House","Al Noor Waffles","Sweet Grid","Golden Waffle","Crescent Waffles","Waffle Lab","Belgian Corner","Sugar Grid"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(WaffleShopDataGenerator.NAMES)} {random.choice(WaffleShopDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,14)))
    @keyword("Get Waffle Types")
    def get_waffle_types(self):
        """Returns supported waffle types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Waffle Types |
        """
        return list(self.WAFFLE_TYPES)
    @keyword("Get Waffle Toppings")
    def get_waffle_toppings(self):
        """Returns supported waffle toppings.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Waffle Toppings |
        """
        return list(self.TOPPINGS)
    @keyword("Generate Waffle Shop")
    def generate_waffle_shop(self,name=None,city=None,status=None,overrides=None):
        """Generates a waffle shop with irons, chefs, menu, services, toppings and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``shop_id``, ``shop_code``, ``name``, ``owner_name``, ``shop_manager``, ``head_chef``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``branches_count``, ``chefs_count``, ``waffle_types``, ``toppings``, ``waffle_irons``, ``gluten_free_options``, ``vegan_options``, ``sugar_free_options``, ``savory_options``, ``halal_certified``, ``haccp``, ``dine_in``, ``delivery``, ``catering``, ``combo_meals``, ``base_price``, ``drink_price``, ``opening_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Waffle Shop |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.SHOPS)} {city}"
        record={"shop_id":f"wfl_{secrets.token_hex(4)}","shop_code":f"WFL-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"shop_manager":self._person(),"head_chef":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"orders_{secrets.token_hex(3)}@waffle.example.sa","website":f"https://www.waffle_{secrets.token_hex(2)}.example.sa","branches_count":random.randint(1,15),"chefs_count":random.randint(2,25),"waffle_types":random.sample(self.WAFFLE_TYPES,k=random.randint(6,11)),"toppings":random.sample(self.TOPPINGS,k=random.randint(6,12)),"waffle_irons":random.randint(2,20),"gluten_free_options":random.choice([True,True,False]),"vegan_options":random.choice([True,True,False]),"sugar_free_options":random.choice([True,True,False]),"savory_options":random.choice([True,True,False]),"halal_certified":True,"haccp":random.choice([True,True,False]),"dine_in":random.choice([True,True,False]),"delivery":random.choice([True,True,True]),"catering":random.choice([True,True,False]),"combo_meals":random.choice([True,True,True]),"base_price":round(random.uniform(20,38),2),"drink_price":round(random.uniform(8,18),2),"opening_hours":random.choice(["08:00-23:00","09:00-00:00","10:00-23:00","07:00-22:00"]),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,2000),"currency":"SAR","status":status or random.choice(["open","open","busy","baking","maintenance","closed"]),"notes":random.choice(["","Fresh waffles","Gluten-free options","Catering available","Sweet & savory"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Waffle Chef")
    def generate_waffle_chef(self,shop=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a waffle chef with specialty, certifications, experience, languages and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``chef_id``, ``chef_code``, ``shop_id``, ``shop_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``waffles_per_hour``, ``languages``, ``shift``, ``monthly_salary``, ``rating``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Waffle Chef |
        """
        shop=shop or self.generate_waffle_shop(); name=name or self._person()
        record={"chef_id":f"wfc_{secrets.token_hex(4)}","chef_code":f"CHEF-{random.randint(10000,99999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@chef.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Belgian Waffles","Liege Waffles","Bubble Waffles","Chicken & Waffle","Dessert Plating","Vegan Waffles","Catering","Quality Control"]),"certifications":random.sample(["Food Safety Level 1","Food Safety Level 2","HACCP","Pastry Certification","Waffle Masterclass","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"waffles_per_hour":random.randint(15,70),"languages":random.sample(["Arabic","English","Urdu","Hindi","Tagalog"],k=random.randint(1,3)),"shift":random.choice(["Morning","Afternoon","Evening","Rotating"]),"monthly_salary":round(random.uniform(4000,16000),2),"rating":round(random.uniform(4.1,5.0),1),"shop":shop,"currency":"SAR","status":status or random.choice(["active","active","on_shift","training","on_leave","inactive"]),"notes":random.choice(["","Fast iron","Dessert expert","Bilingual","Quality focused"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Waffle Customer")
    def generate_waffle_customer(self,shop=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates a waffle customer with type, contact, preferences, history and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``shop_id``, ``name``, ``phone``, ``email``, ``customer_type``, ``city``, ``district``, ``address``, ``favorite_waffle``, ``favorite_topping``, ``sweet_preference``, ``delivery_preferred``, ``orders_count``, ``lifetime_spend``, ``loyalty_points``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Waffle Customer |
        """
        shop=shop or self.generate_waffle_shop(); name=name or self._person()
        record={"customer_id":f"wfcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","shop_id":shop.get("shop_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","customer_type":customer_type or random.choice(["Individual","Family","Office","School","Catering","Delivery Regular","Dessert Lover","VIP"]),"city":shop.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","favorite_waffle":random.choice(self.WAFFLE_TYPES),"favorite_topping":random.choice(self.TOPPINGS),"sweet_preference":random.choice(["Classic","Extra Sweet","Fruit","Chocolate"]),"delivery_preferred":random.choice([True,True,False]),"orders_count":random.randint(1,200),"lifetime_spend":round(random.uniform(50,10000),2),"loyalty_points":random.randint(0,1800),"shop":shop,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Extra chocolate","No nuts","Family order","Office dessert"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Waffle Product")
    def generate_waffle_product(self,shop=None,name=None,waffle_type=None,toppings_count=None,price=None,overrides=None):
        """Generates a waffle product with type, toppings, price, cost, margin and calories.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``waffle_type`` (default ``None``): Optional waffle type override; a realistic value is chosen when omitted.
        - ``toppings_count`` (default ``None``): Optional number of toppings items; randomized when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``shop_id``, ``shop_name``, ``name``, ``waffle_type``, ``toppings_count``, ``toppings``, ``batter``, ``serving_size``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``calories``, ``sugar_grams``, ``toppings_included``, ``ice_cream_scoop``, ``sauce``, ``available``, ``prepared_minutes``, ``units_sold_weekly``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Waffle Product |
        """
        shop=shop or self.generate_waffle_shop(); wtype=waffle_type or random.choice(shop.get("waffle_types",self.WAFFLE_TYPES)); count=int(toppings_count) if toppings_count is not None else random.randint(2,6); name=name or f"{wtype} Waffle"; p=float(price) if price is not None else round(float(shop.get("base_price",28.0))*random.uniform(0.95,1.45),2); cost=round(p*random.uniform(0.35,0.58),2)
        record={"product_id":f"wfp_{secrets.token_hex(4)}","sku":f"WFL-{random.randint(10000,99999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"name":name,"waffle_type":wtype,"toppings_count":count,"toppings":random.sample(shop.get("toppings",self.TOPPINGS),k=min(count,len(shop.get("toppings",self.TOPPINGS)))),"batter":random.choice(["Classic","Belgian","Liege","Chocolate","Red Velvet","Matcha","Vegan"]),"serving_size":random.choice(["Single","Double","Shareable","Kids"]),"price":p,"cost_price":cost,"margin_amount":round(p-cost,2),"margin_percent":round((p-cost)/p*100.0,1) if p else 0.0,"calories":random.randint(250,850),"sugar_grams":random.randint(8,55),"toppings_included":count>=4,"ice_cream_scoop":random.choice([True,True,False]),"sauce":random.choice(["Chocolate","Caramel","Nutella","Strawberry","Honey"]),"available":random.choice([True,True,True,False]),"prepared_minutes":random.randint(5,18),"units_sold_weekly":random.randint(0,350),"shop":shop,"currency":"SAR","status":random.choice(["available","available","available","limited","sold_out"]),"notes":random.choice(["","Best seller","Fruit loaded","Chocolate lover","New recipe"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Waffle Order")
    def generate_waffle_order(self,shop=None,product=None,customer=None,waffles_count=None,order_date=None,discount_percent=None,status=None,overrides=None):
        """Generates a waffle order with item count, subtotal, discount, delivery, VAT and total.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``waffles_count`` (default ``None``): Optional number of waffles items; randomized when omitted.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``shop_id``, ``shop_name``, ``customer_id``, ``customer_name``, ``product_id``, ``product_name``, ``waffle_type``, ``waffles_count``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``delivery_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``pickup_minutes``, ``fulfillment``, ``extra_topping``, ``whipped_cream``, ``no_nuts``, ``payment_method``, ``paid``, ``shop``, ``product``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Waffle Order |
        """
        shop=shop or self.generate_waffle_shop(); product=product or self.generate_waffle_product(shop=shop); customer=customer or self.generate_waffle_customer(shop=shop); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); count=int(waffles_count) if waffles_count is not None else random.randint(1,6); sub=round(count*float(product.get("price",28.0)),2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=3 else 0); disc=round(sub*dp/100.0,2); delivery=round(random.choice([0,5,10,15]),2); vat=round((sub-disc+delivery)*0.15,2)
        record={"order_id":f"wfo_{secrets.token_hex(4)}","order_number":f"ORD-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"product_id":product.get("product_id"),"product_name":product.get("name"),"waffle_type":product.get("waffle_type"),"waffles_count":count,"unit_price":float(product.get("price",28.0)),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"delivery_fee":delivery,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+delivery+vat,2),"order_date":day.isoformat(),"pickup_minutes":random.randint(8,20),"fulfillment":random.choice(["Pickup","Pickup","Delivery"]),"extra_topping":random.choice([True,True,False]),"whipped_cream":random.choice([True,True,False]),"no_nuts":random.choice([True,False]),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"paid":random.choice([True,True,False]),"shop":shop,"product":product,"customer":customer,"currency":"SAR","status":status or random.choice(["placed","baking","ready","completed","completed","completed","cancelled"]),"notes":random.choice(["","Extra chocolate","No nuts","Family order","Office dessert"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Waffle Delivery")
    def generate_waffle_delivery(self,shop=None,order=None,driver=None,delivery_date=None,status=None,overrides=None):
        """Generates a waffle delivery with distance, timing, fee, tip and status.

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
        | ${result}= | Generate Waffle Delivery |
        """
        shop=shop or self.generate_waffle_shop(); order=order or self.generate_waffle_order(shop=shop); driver=driver or self._person(); day=date.fromisoformat(str(delivery_date)) if delivery_date else self._date_from_days(0); dist=round(random.uniform(1.0,25.0),1); fee=float(order.get("delivery_fee",10.0)); tip=round(random.choice([0,5,10,15]),2); est=random.randint(15,45); act=max(8,est+random.randint(-4,15))
        record={"delivery_id":f"wfd_{secrets.token_hex(4)}","delivery_code":f"DLV-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"order_id":order.get("order_id"),"order_number":order.get("order_number"),"customer_id":order.get("customer_id"),"customer_name":order.get("customer_name"),"driver_name":driver,"date":day.isoformat(),"distance_km":dist,"vehicle":random.choice(["Motorbike","Car","Bicycle","Van"]),"estimated_minutes":est,"actual_minutes":act,"delivery_fee":fee,"tip":tip,"total_collected":round(fee+tip,2),"on_time":act<=est,"insulated_bag":random.choice([True,True,True,False]),"sealed":random.choice([True,True,True,False]),"contactless":random.choice([True,True,False]),"temperature_c":round(random.uniform(45,65),1),"shop":shop,"order":order,"currency":"SAR","status":status or random.choice(["assigned","out_for_delivery","delivered","delivered","delayed","failed","cancelled"]),"notes":random.choice(["","Keep warm","Left at reception","Customer called","Delivered on time"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Waffle Combo")
    def generate_waffle_combo(self,shop=None,product=None,name=None,drink=None,price=None,combo_date=None,status=None,overrides=None):
        """Generates a waffle combo with drink, price, cost, margin, VAT and total.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``name`` (default ``None``): Optional display name override.
        - ``drink`` (default ``None``): Optional drink value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``combo_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``combo_id``, ``combo_code``, ``shop_id``, ``shop_name``, ``name``, ``product_id``, ``product_name``, ``drink``, ``date``, ``a_la_carte_price``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``savings``, ``vat_percent``, ``vat_amount``, ``total``, ``drink_size``, ``available``, ``shop``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Waffle Combo |
        """
        shop=shop or self.generate_waffle_shop(); product=product or self.generate_waffle_product(shop=shop); drink=drink or random.choice(["Coffee","Tea","Hot Chocolate","Lemonade","Iced Latte","Soft Drink"]); name=name or f"{product.get('name')} Combo"; base=round(float(product.get("price",28.0))+float(shop.get("drink_price",12.0)),2); p=float(price) if price is not None else round(base*0.9,2); cost=round(float(product.get("cost_price",12.0))+float(shop.get("drink_price",12.0))*0.3,2); day=date.fromisoformat(str(combo_date)) if combo_date else self._date_from_days(0); vat=round(p*0.15,2)
        record={"combo_id":f"wfcm_{secrets.token_hex(4)}","combo_code":f"COMBO-{random.randint(1000,9999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"name":name,"product_id":product.get("product_id"),"product_name":product.get("name"),"drink":drink,"date":day.isoformat(),"a_la_carte_price":base,"price":p,"cost_price":cost,"margin_amount":round(p-cost,2),"margin_percent":round((p-cost)/p*100.0,1) if p else 0.0,"savings":round(base-p,2),"vat_percent":15.0,"vat_amount":vat,"total":round(p+vat,2),"drink_size":random.choice(["Small","Medium","Large"]),"available":random.choice([True,True,True,False]),"shop":shop,"product":product,"currency":"SAR","status":status or random.choice(["available","available","available","limited","sold_out"]),"notes":random.choice(["","Best value","Afternoon combo","Kids combo","Coffee combo"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Waffle Catering Order")
    def generate_waffle_catering_order(self,shop=None,customer=None,event_date=None,guests=None,per_guest=None,discount_percent=None,status=None,overrides=None):
        """Generates a catering order with guests, per-guest price, discount, VAT and total.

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
        Dictionary with keys: ``catering_id``, ``catering_code``, ``shop_id``, ``customer_id``, ``customer_name``, ``date``, ``event_time``, ``delivery_address``, ``guests``, ``per_guest_price``, ``waffles_count``, ``stations_count``, ``servers_count``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``setup_included``, ``toppings_bar``, ``gluten_free_option``, ``deposit``, ``shop``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Waffle Catering Order |
        """
        shop=shop or self.generate_waffle_shop(); customer=customer or self.generate_waffle_customer(shop=shop,customer_type="Catering"); day=date.fromisoformat(str(event_date)) if event_date else self._date_from_days(0); count=int(guests) if guests is not None else random.randint(10,150); pp=float(per_guest) if per_guest is not None else round(float(shop.get("base_price",28.0))*random.uniform(0.9,1.3),2); sub=round(count*pp,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=20 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"catering_id":f"wfcat_{secrets.token_hex(4)}","catering_code":f"CATER-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"event_time":random.choice(["09:00","10:00","11:00","14:00","16:00","18:00"]),"delivery_address":customer.get("address"),"guests":count,"per_guest_price":pp,"waffles_count":count,"stations_count":max(1,count//25),"servers_count":max(1,count//30),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"setup_included":random.choice([True,True,False]),"toppings_bar":random.choice([True,True,False]),"gluten_free_option":random.choice([True,False]),"deposit":round((sub-disc+vat)*0.3,2),"shop":shop,"customer":customer,"currency":"SAR","status":status or random.choice(["enquiry","confirmed","confirmed","preparing","delivered","completed","cancelled"]),"notes":random.choice(["","Office dessert","School event","Setup included","Deposit received"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Waffle Quality Check")
    def generate_waffle_quality_check(self,shop=None,product=None,inspector=None,check_date=None,status=None,overrides=None):
        """Generates a waffle quality check with temperature, defects, score, grade, passed and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``check_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``check_id``, ``check_code``, ``shop_id``, ``product_id``, ``product_name``, ``inspector_name``, ``date``, ``check_type``, ``temperature_c``, ``crispness_score``, ``defects_count``, ``defects``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``batch_number``, ``shop``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Waffle Quality Check |
        """
        shop=shop or self.generate_waffle_shop(); product=product or self.generate_waffle_product(shop=shop); inspector=inspector or self._person(); day=date.fromisoformat(str(check_date)) if check_date else self._date_from_days(0); temp=round(random.uniform(50,80),1); defects=random.randint(0,5); score=max(0,min(100,int(100-defects*8-max(0,65-temp)*2))); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); passed=score>=80 and defects<=2 and temp>=65
        record={"check_id":f"wfq_{secrets.token_hex(4)}","check_code":f"QC-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"product_id":product.get("product_id"),"product_name":product.get("name"),"inspector_name":inspector,"date":day.isoformat(),"check_type":random.choice(["Temperature","Crispness","Presentation","Taste","Topping Freshness","Hygiene","Batter Quality"]),"temperature_c":temp,"crispness_score":random.randint(60,100),"defects_count":defects,"defects":random.sample(["Soggy","Burnt edge","Too sweet","Missing topping","Cold","Poor plating"],k=min(defects,6)),"score":score,"grade":grade,"passed":passed,"corrective_action":"None" if passed else random.choice(["Re-bake","Adjust batter","Replace topping","Re-plate","Retrain chef"]),"batch_number":f"B-{random.randint(10000,99999)}","shop":shop,"product":product,"currency":"SAR","status":status or random.choice(["completed","completed","passed","failed"]),"notes":random.choice(["","Crisp outside","Temp checked","Plating approved","Recheck next batch"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Waffle Shop Invoice")
    def generate_waffle_shop_invoice(self,shop=None,order=None,delivery=None,combo=None,catering_order=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled waffle-shop invoice from orders, deliveries, combos and catering orders.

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
        | ${result}= | Generate Waffle Shop Invoice |
        """
        shop=shop or self.generate_waffle_shop(); items=[]
        if order:
            items.append({"description":f"Order: {order.get('waffles_count',0)} x {order.get('product_name','Waffle')}","quantity":1,"unit_price":float(order.get("subtotal",0.0))})
            if float(order.get("delivery_fee",0.0) or 0.0)>0: items.append({"description":"Order delivery","quantity":1,"unit_price":float(order.get("delivery_fee",0.0))})
        if combo: items.append({"description":f"Combo: {combo.get('name','')}","quantity":1,"unit_price":float(combo.get("price",0.0))})
        if catering_order: items.append({"description":f"Catering order ({catering_order.get('guests',0)} guests)","quantity":1,"unit_price":float(catering_order.get("subtotal",0.0))})
        if delivery and not order: items.append({"description":f"Delivery ({delivery.get('distance_km',0)} km)","quantity":1,"unit_price":float(delivery.get("delivery_fee",0.0))})
        if not items: items.append({"description":"Waffle shop order","quantity":1,"unit_price":float(shop.get("base_price",28.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"wfi_{secrets.token_hex(4)}","invoice_number":f"INV-WFL-{random.randint(100000,999999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"shop":shop,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Order included","Combo included","Catering included"])}
        return self._merge_overrides(record,overrides)
