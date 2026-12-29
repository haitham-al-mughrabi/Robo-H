import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class DimSumDataGenerator:
    """Robot Framework library for dim-sum test data: restaurants, chefs, customers, dim sum products, orders, deliveries, combos, catering orders, quality checks and invoices.

    Generators are dynamic, derive product margins, order totals from counts and discounts, combo prices, catering totals, quality grades and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${restaurant}= | Generate Dim Sum Restaurant | city=Riyadh |
    | ${product}= | Generate Dim Sum Product | dim_sum_type=Har Gow |
    | ${order}= | Generate Dim Sum Order | items_count=3 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    DIM_SUM_TYPES=["Har Gow","Siu Mai","Char Siu Bao","Xiao Long Bao","Cheung Fun","Turnip Cake","Spring Roll","Dumpling","Wonton","Rice Roll","Egg Tart","Mango Pudding"]
    TEAS=["Jasmine","Oolong","Pu-erh","Green Tea","Chrysanthemum","Tie Guan Yin","Black Tea","Lemon Tea"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    RESTAURANTS=["Golden Bamboo","Al Noor Dim Sum","Jade Garden","Lotus House","Crescent Dim Sum","Dragon Pearl","Bamboo Garden","Red Lantern"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(DimSumDataGenerator.NAMES)} {random.choice(DimSumDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,14)))
    @keyword("Get Dim Sum Types")
    def get_dim_sum_types(self):
        """Returns supported dim sum types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Dim Sum Types |
        """
        return list(self.DIM_SUM_TYPES)
    @keyword("Get Dim Sum Teas")
    def get_dim_sum_teas(self):
        """Returns supported dim sum teas.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Dim Sum Teas |
        """
        return list(self.TEAS)
    @keyword("Generate Dim Sum Restaurant")
    def generate_dim_sum_restaurant(self,name=None,city=None,status=None,overrides=None):
        """Generates a dim sum restaurant with dining rooms, chefs, teas, menu, services and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``restaurant_id``, ``restaurant_code``, ``name``, ``owner_name``, ``restaurant_manager``, ``head_chef``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``branches_count``, ``chefs_count``, ``seats_count``, ``dim_sum_types``, ``teas``, ``sauces``, ``steamers_count``, ``cart_service``, ``yum_cha``, ``dine_in``, ``takeaway``, ``delivery``, ``catering``, ``vegetarian_options``, ``make_your_own``, ``dim_sum_all_you_can_eat``, ``base_price``, ``tea_price``, ``opening_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dim Sum Restaurant |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.RESTAURANTS)} {city}"
        record={"restaurant_id":f"dsr_{secrets.token_hex(4)}","restaurant_code":f"DS-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"restaurant_manager":self._person(),"head_chef":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"orders_{secrets.token_hex(3)}@dimsum.example.sa","website":f"https://www.dimsum_{secrets.token_hex(2)}.example.sa","branches_count":random.randint(1,12),"chefs_count":random.randint(3,28),"seats_count":random.randint(20,180),"dim_sum_types":random.sample(self.DIM_SUM_TYPES,k=random.randint(7,11)),"teas":random.sample(self.TEAS,k=random.randint(4,7)),"sauces":random.sample(["Chili Oil","Soy Sauce","Hoisin","Vinegar","Mustard"],k=random.randint(3,5)),"steamers_count":random.randint(2,20),"cart_service":random.choice([True,True,False]),"yum_cha":random.choice([True,True,True]),"dine_in":random.choice([True,True,True]),"takeaway":random.choice([True,True,False]),"delivery":random.choice([True,True,True]),"catering":random.choice([True,True,False]),"vegetarian_options":random.choice([True,True,False]),"make_your_own":random.choice([True,True,False]),"dim_sum_all_you_can_eat":random.choice([True,False]),"base_price":round(random.uniform(16,32),2),"tea_price":round(random.uniform(6,14),2),"opening_hours":random.choice(["11:00-23:00","11:00-00:00","12:00-23:30","10:00-22:00"]),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,2500),"currency":"SAR","status":status or random.choice(["open","open","busy","yum_cha","maintenance","closed"]),"notes":random.choice(["","Yum cha service","Steamed fresh","Cart service","Catering available"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dim Sum Chef")
    def generate_dim_sum_chef(self,restaurant=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a dim sum chef with specialty, certifications, experience, languages and status.

        Arguments:
        - ``restaurant`` (default ``None``): Optional restaurant value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``chef_id``, ``chef_code``, ``restaurant_id``, ``restaurant_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``dim_sum_per_hour``, ``languages``, ``shift``, ``monthly_salary``, ``rating``, ``restaurant``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dim Sum Chef |
        """
        restaurant=restaurant or self.generate_dim_sum_restaurant(); name=name or self._person()
        record={"chef_id":f"dsc_{secrets.token_hex(4)}","chef_code":f"CHEF-{random.randint(10000,99999)}","restaurant_id":restaurant.get("restaurant_id"),"restaurant_name":restaurant.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@chef.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Har Gow","Siu Mai","Xiao Long Bao","Char Siu Bao","Cheung Fun","Dumplings","Steamed Buns","Tea Service"]),"certifications":random.sample(["Food Safety Level 1","Food Safety Level 2","HACCP","Dim Sum Masterclass","Knife Skills","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"dim_sum_per_hour":random.randint(20,100),"languages":random.sample(["Arabic","English","Chinese","Urdu","Tagalog"],k=random.randint(1,3)),"shift":random.choice(["Morning","Afternoon","Evening","Late Night","Rotating"]),"monthly_salary":round(random.uniform(5000,18000),2),"rating":round(random.uniform(4.1,5.0),1),"restaurant":restaurant,"currency":"SAR","status":status or random.choice(["active","active","on_shift","steaming","training","on_leave","inactive"]),"notes":random.choice(["","Steamer expert","Fast hands","Bilingual","Bao specialist"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dim Sum Customer")
    def generate_dim_sum_customer(self,restaurant=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates a dim sum customer with type, contact, preferences, history and status.

        Arguments:
        - ``restaurant`` (default ``None``): Optional restaurant value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``restaurant_id``, ``name``, ``phone``, ``email``, ``customer_type``, ``city``, ``district``, ``address``, ``favorite_dim_sum``, ``favorite_tea``, ``tea_preference``, ``spicy_sauce``, ``no_pork``, ``vegetarian``, ``delivery_preferred``, ``orders_count``, ``lifetime_spend``, ``loyalty_points``, ``restaurant``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dim Sum Customer |
        """
        restaurant=restaurant or self.generate_dim_sum_restaurant(); name=name or self._person()
        record={"customer_id":f"dscu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","restaurant_id":restaurant.get("restaurant_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","customer_type":customer_type or random.choice(["Individual","Family","Office","Yum Cha Regular","Catering","Delivery Regular","VIP","Tour Group"]),"city":restaurant.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","favorite_dim_sum":random.choice(self.DIM_SUM_TYPES),"favorite_tea":random.choice(self.TEAS),"tea_preference":random.choice(["Jasmine","Oolong","Pu-erh","Green Tea"]),"spicy_sauce":random.choice([True,True,False]),"no_pork":random.choice([True,False]),"vegetarian":random.choice([True,False]),"delivery_preferred":random.choice([True,True,False]),"orders_count":random.randint(1,200),"lifetime_spend":round(random.uniform(50,14000),2),"loyalty_points":random.randint(0,2000),"restaurant":restaurant,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Yum cha regular","No pork","Extra chili oil","Office lunch"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dim Sum Product")
    def generate_dim_sum_product(self,restaurant=None,name=None,dim_sum_type=None,price=None,overrides=None):
        """Generates a dim sum product with type, pieces, price, cost, margin and calories.

        Arguments:
        - ``restaurant`` (default ``None``): Optional restaurant value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``dim_sum_type`` (default ``None``): Optional dim sum type override; a realistic value is chosen when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``restaurant_id``, ``restaurant_name``, ``name``, ``dim_sum_type``, ``pieces``, ``steamed``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``calories``, ``spicy_level``, ``sauce``, ``vegetarian``, ``contains_pork``, ``halal``, ``prepared_minutes``, ``available``, ``units_sold_weekly``, ``restaurant``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dim Sum Product |
        """
        restaurant=restaurant or self.generate_dim_sum_restaurant(); dtype=dim_sum_type or random.choice(restaurant.get("dim_sum_types",self.DIM_SUM_TYPES)); name=name or f"{dtype} Basket"; pieces=random.choice([3,4,5,6]); p=float(price) if price is not None else round(float(restaurant.get("base_price",20.0))*random.uniform(0.95,1.6),2); cost=round(p*random.uniform(0.35,0.58),2)
        record={"product_id":f"dsp_{secrets.token_hex(4)}","sku":f"DS-{random.randint(10000,99999)}","restaurant_id":restaurant.get("restaurant_id"),"restaurant_name":restaurant.get("name"),"name":name,"dim_sum_type":dtype,"pieces":pieces,"steamed":dtype not in ("Spring Roll","Egg Tart","Mango Pudding"),"price":p,"cost_price":cost,"margin_amount":round(p-cost,2),"margin_percent":round((p-cost)/p*100.0,1) if p else 0.0,"calories":random.randint(120,520),"spicy_level":random.choice(["None","Mild","Medium","Hot"]),"sauce":random.choice(restaurant.get("sauces",["Chili Oil","Soy Sauce","Hoisin"])),"vegetarian":dtype in ("Turnip Cake","Spring Roll","Mango Pudding") or random.choice([False,False,True]),"contains_pork":dtype in ("Siu Mai","Char Siu Bao","Xiao Long Bao","Cheung Fun") and random.choice([True,False]),"halal":True,"prepared_minutes":random.randint(4,14),"available":random.choice([True,True,True,False]),"units_sold_weekly":random.randint(0,500),"restaurant":restaurant,"currency":"SAR","status":random.choice(["available","available","available","limited","sold_out"]),"notes":random.choice(["","Best seller","Fresh steamed","Spicy favorite","New recipe"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dim Sum Order")
    def generate_dim_sum_order(self,restaurant=None,product=None,customer=None,items_count=None,order_date=None,discount_percent=None,status=None,overrides=None):
        """Generates a dim sum order with item count, subtotal, discount, delivery, VAT and total.

        Arguments:
        - ``restaurant`` (default ``None``): Optional restaurant value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``restaurant_id``, ``restaurant_name``, ``customer_id``, ``customer_name``, ``product_id``, ``product_name``, ``items_count``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``delivery_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``pickup_minutes``, ``fulfillment``, ``extra_tea``, ``extra_chili_oil``, ``no_pork``, ``tea_type``, ``payment_method``, ``paid``, ``restaurant``, ``product``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dim Sum Order |
        """
        restaurant=restaurant or self.generate_dim_sum_restaurant(); product=product or self.generate_dim_sum_product(restaurant=restaurant); customer=customer or self.generate_dim_sum_customer(restaurant=restaurant); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); count=int(items_count) if items_count is not None else random.randint(1,8); sub=round(count*float(product.get("price",20.0)),2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=3 else 0); disc=round(sub*dp/100.0,2); delivery=round(random.choice([0,5,10,15,20]),2); vat=round((sub-disc+delivery)*0.15,2)
        record={"order_id":f"dso_{secrets.token_hex(4)}","order_number":f"ORD-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","restaurant_id":restaurant.get("restaurant_id"),"restaurant_name":restaurant.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"product_id":product.get("product_id"),"product_name":product.get("name"),"items_count":count,"unit_price":float(product.get("price",20.0)),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"delivery_fee":delivery,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+delivery+vat,2),"order_date":day.isoformat(),"pickup_minutes":random.randint(8,24),"fulfillment":random.choice(["Pickup","Pickup","Delivery","Dine-in"]),"extra_tea":random.choice([True,True,False]),"extra_chili_oil":random.choice([True,False]),"no_pork":random.choice([True,False]),"tea_type":random.choice(restaurant.get("teas",self.TEAS)),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"paid":random.choice([True,True,False]),"restaurant":restaurant,"product":product,"customer":customer,"currency":"SAR","status":status or random.choice(["placed","steaming","preparing","ready","completed","completed","cancelled"]),"notes":random.choice(["","Extra tea","No pork","Yum cha order","Office lunch"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dim Sum Delivery")
    def generate_dim_sum_delivery(self,restaurant=None,order=None,driver=None,delivery_date=None,status=None,overrides=None):
        """Generates a dim sum delivery with distance, timing, fee, tip and status.

        Arguments:
        - ``restaurant`` (default ``None``): Optional restaurant value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``delivery_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``delivery_id``, ``delivery_code``, ``restaurant_id``, ``order_id``, ``order_number``, ``customer_id``, ``customer_name``, ``driver_name``, ``date``, ``distance_km``, ``vehicle``, ``estimated_minutes``, ``actual_minutes``, ``delivery_fee``, ``tip``, ``total_collected``, ``on_time``, ``insulated_bag``, ``sealed``, ``contactless``, ``temperature_c``, ``restaurant``, ``order``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dim Sum Delivery |
        """
        restaurant=restaurant or self.generate_dim_sum_restaurant(); order=order or self.generate_dim_sum_order(restaurant=restaurant); driver=driver or self._person(); day=date.fromisoformat(str(delivery_date)) if delivery_date else self._date_from_days(0); dist=round(random.uniform(1.0,25.0),1); fee=float(order.get("delivery_fee",10.0)); tip=round(random.choice([0,5,10,15]),2); est=random.randint(15,45); act=max(10,est+random.randint(-4,15))
        record={"delivery_id":f"dsd_{secrets.token_hex(4)}","delivery_code":f"DLV-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","restaurant_id":restaurant.get("restaurant_id"),"order_id":order.get("order_id"),"order_number":order.get("order_number"),"customer_id":order.get("customer_id"),"customer_name":order.get("customer_name"),"driver_name":driver,"date":day.isoformat(),"distance_km":dist,"vehicle":random.choice(["Motorbike","Car","Bicycle","Van"]),"estimated_minutes":est,"actual_minutes":act,"delivery_fee":fee,"tip":tip,"total_collected":round(fee+tip,2),"on_time":act<=est,"insulated_bag":random.choice([True,True,True,False]),"sealed":random.choice([True,True,True,False]),"contactless":random.choice([True,True,False]),"temperature_c":round(random.uniform(55,70),1),"restaurant":restaurant,"order":order,"currency":"SAR","status":status or random.choice(["assigned","out_for_delivery","delivered","delivered","delayed","failed","cancelled"]),"notes":random.choice(["","Keep warm","Left at reception","Customer called","Delivered on time"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dim Sum Combo")
    def generate_dim_sum_combo(self,restaurant=None,product=None,name=None,tea=None,side=None,price=None,combo_date=None,status=None,overrides=None):
        """Generates a dim sum combo with tea, side, price, cost, margin, VAT and total.

        Arguments:
        - ``restaurant`` (default ``None``): Optional restaurant value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``name`` (default ``None``): Optional display name override.
        - ``tea`` (default ``None``): Optional tea value; the default or a generated value is used when omitted.
        - ``side`` (default ``None``): Optional side value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``combo_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``combo_id``, ``combo_code``, ``restaurant_id``, ``restaurant_name``, ``name``, ``product_id``, ``product_name``, ``tea``, ``side``, ``date``, ``a_la_carte_price``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``savings``, ``vat_percent``, ``vat_amount``, ``total``, ``extra_dim_sum``, ``available``, ``restaurant``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dim Sum Combo |
        """
        restaurant=restaurant or self.generate_dim_sum_restaurant(); product=product or self.generate_dim_sum_product(restaurant=restaurant); tea=tea or random.choice(restaurant.get("teas",self.TEAS)); side=side or random.choice(["Spring Roll","Turnip Cake","Egg Tart","Mango Pudding"]); name=name or f"{product.get('name')} Combo"; base=round(float(product.get("price",20.0))+float(restaurant.get("tea_price",9.0))+12.0,2); p=float(price) if price is not None else round(base*0.9,2); cost=round(float(product.get("cost_price",8.0))+float(restaurant.get("tea_price",9.0))*0.25+4.0,2); day=date.fromisoformat(str(combo_date)) if combo_date else self._date_from_days(0); vat=round(p*0.15,2)
        record={"combo_id":f"dscombo_{secrets.token_hex(4)}","combo_code":f"COMBO-{random.randint(1000,9999)}","restaurant_id":restaurant.get("restaurant_id"),"restaurant_name":restaurant.get("name"),"name":name,"product_id":product.get("product_id"),"product_name":product.get("name"),"tea":tea,"side":side,"date":day.isoformat(),"a_la_carte_price":base,"price":p,"cost_price":cost,"margin_amount":round(p-cost,2),"margin_percent":round((p-cost)/p*100.0,1) if p else 0.0,"savings":round(base-p,2),"vat_percent":15.0,"vat_amount":vat,"total":round(p+vat,2),"extra_dim_sum":random.choice([True,False]),"available":random.choice([True,True,True,False]),"restaurant":restaurant,"product":product,"currency":"SAR","status":status or random.choice(["available","available","available","limited","sold_out"]),"notes":random.choice(["","Best value","Yum cha combo","Dim sum + tea","Family combo"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dim Sum Catering Order")
    def generate_dim_sum_catering_order(self,restaurant=None,customer=None,event_date=None,guests=None,per_guest=None,discount_percent=None,status=None,overrides=None):
        """Generates a dim sum catering order with guests, per-guest price, discount, VAT and total.

        Arguments:
        - ``restaurant`` (default ``None``): Optional restaurant value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``event_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``guests`` (default ``None``): Optional guests value; the default or a generated value is used when omitted.
        - ``per_guest`` (default ``None``): Optional per guest value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``catering_id``, ``catering_code``, ``restaurant_id``, ``customer_id``, ``customer_name``, ``date``, ``event_time``, ``delivery_address``, ``guests``, ``per_guest_price``, ``baskets_count``, ``steamers_count``, ``servers_count``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``setup_included``, ``dim_sum_station``, ``halal_menu``, ``deposit``, ``restaurant``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dim Sum Catering Order |
        """
        restaurant=restaurant or self.generate_dim_sum_restaurant(); customer=customer or self.generate_dim_sum_customer(restaurant=restaurant,customer_type="Catering"); day=date.fromisoformat(str(event_date)) if event_date else self._date_from_days(0); count=int(guests) if guests is not None else random.randint(10,150); pp=float(per_guest) if per_guest is not None else round(float(restaurant.get("base_price",20.0))*random.uniform(1.6,2.6),2); sub=round(count*pp,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=20 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"catering_id":f"dscat_{secrets.token_hex(4)}","catering_code":f"CATER-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","restaurant_id":restaurant.get("restaurant_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"event_time":random.choice(["11:00","12:00","13:00","17:00","18:00","19:00"]),"delivery_address":customer.get("address"),"guests":count,"per_guest_price":pp,"baskets_count":max(1,count//4),"steamers_count":max(2,count//3),"servers_count":max(1,count//30),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"setup_included":random.choice([True,True,False]),"dim_sum_station":random.choice([True,True,False]),"halal_menu":True,"deposit":round((sub-disc+vat)*0.3,2),"restaurant":restaurant,"customer":customer,"currency":"SAR","status":status or random.choice(["enquiry","confirmed","confirmed","preparing","delivered","completed","cancelled"]),"notes":random.choice(["","Office lunch","Dim sum station","Setup included","Deposit received"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dim Sum Quality Check")
    def generate_dim_sum_quality_check(self,restaurant=None,product=None,inspector=None,check_date=None,status=None,overrides=None):
        """Generates a dim sum quality check with temperature, defects, score, grade, passed and status.

        Arguments:
        - ``restaurant`` (default ``None``): Optional restaurant value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``check_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``check_id``, ``check_code``, ``restaurant_id``, ``product_id``, ``product_name``, ``inspector_name``, ``date``, ``check_type``, ``temperature_c``, ``wrapper_texture``, ``defects_count``, ``defects``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``batch_number``, ``restaurant``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dim Sum Quality Check |
        """
        restaurant=restaurant or self.generate_dim_sum_restaurant(); product=product or self.generate_dim_sum_product(restaurant=restaurant); inspector=inspector or self._person(); day=date.fromisoformat(str(check_date)) if check_date else self._date_from_days(0); temp=round(random.uniform(55,78),1); defects=random.randint(0,5); score=max(0,min(100,int(100-defects*8-max(0,65-temp)*2))); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); passed=score>=80 and defects<=2 and temp>=65
        record={"check_id":f"dsq_{secrets.token_hex(4)}","check_code":f"QC-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","restaurant_id":restaurant.get("restaurant_id"),"product_id":product.get("product_id"),"product_name":product.get("name"),"inspector_name":inspector,"date":day.isoformat(),"check_type":random.choice(["Temperature","Wrapper Freshness","Filling Taste","Sauce Quality","Presentation","Hygiene","Packaging"]),"temperature_c":temp,"wrapper_texture":random.choice(["Soft","Firm","Dry","Torn"]),"defects_count":defects,"defects":random.sample(["Cold filling","Hard wrapper","Too salty","Soggy","Missing sauce","Poor wrap"],k=min(defects,6)),"score":score,"grade":grade,"passed":passed,"corrective_action":"None" if passed else random.choice(["Reheat filling","Steam longer","Adjust sauce","Re-wrap","Retrain chef"]),"batch_number":f"B-{random.randint(10000,99999)}","restaurant":restaurant,"product":product,"currency":"SAR","status":status or random.choice(["completed","completed","passed","failed"]),"notes":random.choice(["","Fresh wrapper","Sauce approved","Temp checked","Recheck next batch"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dim Sum Restaurant Invoice")
    def generate_dim_sum_restaurant_invoice(self,restaurant=None,order=None,delivery=None,combo=None,catering_order=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled dim sum invoice from orders, deliveries, combos and catering orders.

        Arguments:
        - ``restaurant`` (default ``None``): Optional restaurant value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``delivery`` (default ``None``): Optional delivery value; the default or a generated value is used when omitted.
        - ``combo`` (default ``None``): Optional combo value; the default or a generated value is used when omitted.
        - ``catering_order`` (default ``None``): Optional catering order value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``restaurant_id``, ``restaurant_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``restaurant``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dim Sum Restaurant Invoice |
        """
        restaurant=restaurant or self.generate_dim_sum_restaurant(); items=[]
        if order:
            items.append({"description":f"Order: {order.get('items_count',0)} x {order.get('product_name','Dim Sum')}","quantity":1,"unit_price":float(order.get("subtotal",0.0))})
            if float(order.get("delivery_fee",0.0) or 0.0)>0: items.append({"description":"Order delivery","quantity":1,"unit_price":float(order.get("delivery_fee",0.0))})
        if combo: items.append({"description":f"Combo: {combo.get('name','')}","quantity":1,"unit_price":float(combo.get("price",0.0))})
        if catering_order: items.append({"description":f"Catering order ({catering_order.get('guests',0)} guests)","quantity":1,"unit_price":float(catering_order.get("subtotal",0.0))})
        if delivery and not order: items.append({"description":f"Delivery ({delivery.get('distance_km',0)} km)","quantity":1,"unit_price":float(delivery.get("delivery_fee",0.0))})
        if not items: items.append({"description":"Dim sum order","quantity":1,"unit_price":float(restaurant.get("base_price",20.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"dsi_{secrets.token_hex(4)}","invoice_number":f"INV-DS-{random.randint(100000,999999)}","restaurant_id":restaurant.get("restaurant_id"),"restaurant_name":restaurant.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"restaurant":restaurant,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Order included","Combo included","Catering included"])}
        return self._merge_overrides(record,overrides)
