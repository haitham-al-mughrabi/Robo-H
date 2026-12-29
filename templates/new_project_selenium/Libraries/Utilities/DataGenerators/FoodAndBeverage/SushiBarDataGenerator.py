import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class SushiBarDataGenerator:
    """Robot Framework library for sushi-bar test data: bars, chefs, customers, sushi products, orders, deliveries, platters, catering orders, quality checks and invoices.

    Generators are dynamic, derive product margins, order totals from counts and discounts, platter prices, catering totals, quality grades and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${bar}= | Generate Sushi Bar | city=Riyadh |
    | ${product}= | Generate Sushi Product | fish_type=Salmon | style=Nigiri |
    | ${order}= | Generate Sushi Order | items_count=3 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    FISH_TYPES=["Salmon","Tuna","Shrimp","Eel","Yellowtail","Mackerel","Crab","Octopus","Sea Bass","Scallop","Tofu","Avocado"]
    STYLES=["Nigiri","Sashimi","Maki Roll","Uramaki","Temaki","Poke Bowl","Sushi Platter","Chirashi"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    BARS=["Sushi House","Al Noor Sushi","Sakura Bar","Tokyo Corner","Crescent Sushi","Ocean Roll","Sushi Lab","Wasabi Room"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(SushiBarDataGenerator.NAMES)} {random.choice(SushiBarDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,14)))
    @keyword("Get Sushi Fish Types")
    def get_sushi_fish_types(self):
        """Returns supported sushi fish and filling types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Sushi Fish Types |
        """
        return list(self.FISH_TYPES)
    @keyword("Get Sushi Styles")
    def get_sushi_styles(self):
        """Returns supported sushi serving styles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Sushi Styles |
        """
        return list(self.STYLES)
    @keyword("Generate Sushi Bar")
    def generate_sushi_bar(self,name=None,city=None,status=None,overrides=None):
        """Generates a sushi bar with chefs, counter, menu, services, fish suppliers and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``bar_id``, ``bar_code``, ``name``, ``owner_name``, ``bar_manager``, ``head_chef``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``branches_count``, ``chefs_count``, ``seats_count``, ``fish_types``, ``styles``, ``counter_seats``, ``omakase``, ``delivery``, ``catering``, ``takeaway``, ``halal_certified``, ``haccp``, ``fresh_daily``, ``cold_chain``, ``base_price``, ``platter_price``, ``opening_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sushi Bar |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.BARS)} {city}"
        record={"bar_id":f"ssh_{secrets.token_hex(4)}","bar_code":f"SSH-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"bar_manager":self._person(),"head_chef":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"orders_{secrets.token_hex(3)}@sushi.example.sa","website":f"https://www.sushi_{secrets.token_hex(2)}.example.sa","branches_count":random.randint(1,12),"chefs_count":random.randint(2,25),"seats_count":random.randint(10,150),"fish_types":random.sample(self.FISH_TYPES,k=random.randint(6,11)),"styles":random.sample(self.STYLES,k=random.randint(4,7)),"counter_seats":random.randint(4,30),"omakase":random.choice([True,True,False]),"delivery":random.choice([True,True,True]),"catering":random.choice([True,True,False]),"takeaway":random.choice([True,True,True]),"halal_certified":True,"haccp":random.choice([True,True,False]),"fresh_daily":True,"cold_chain":True,"base_price":round(random.uniform(30,65),2),"platter_price":round(random.uniform(180,380),2),"opening_hours":random.choice(["12:00-23:00","12:00-00:00","13:00-23:30","11:30-22:30"]),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,2200),"currency":"SAR","status":status or random.choice(["open","open","busy","preparing","maintenance","closed"]),"notes":random.choice(["","Omakase counter","Fresh daily fish","Catering available","Japanese chef"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Sushi Chef")
    def generate_sushi_chef(self,bar=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a sushi chef with specialty, certifications, experience, languages and status.

        Arguments:
        - ``bar`` (default ``None``): Optional bar value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``chef_id``, ``chef_code``, ``bar_id``, ``bar_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``knife_skill``, ``languages``, ``shift``, ``monthly_salary``, ``rating``, ``bar``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sushi Chef |
        """
        bar=bar or self.generate_sushi_bar(); name=name or self._person()
        record={"chef_id":f"ssc_{secrets.token_hex(4)}","chef_code":f"CHEF-{random.randint(10000,99999)}","bar_id":bar.get("bar_id"),"bar_name":bar.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@chef.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Nigiri","Sashimi","Maki Rolls","Omakase","Poke Bowls","Platters","Catering","Knife Skills"]),"certifications":random.sample(["Food Safety Level 1","Food Safety Level 2","HACCP","Sushi Masterclass","Knife Skills","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"knife_skill":"Master" if random.choice([True,False]) else "Advanced","languages":random.sample(["Arabic","English","Japanese","Urdu","Tagalog"],k=random.randint(1,3)),"shift":random.choice(["Morning","Afternoon","Evening","Rotating"]),"monthly_salary":round(random.uniform(6000,28000),2),"rating":round(random.uniform(4.1,5.0),1),"bar":bar,"currency":"SAR","status":status or random.choice(["active","active","on_shift","preparing","training","on_leave","inactive"]),"notes":random.choice(["","Omakase expert","Fast roller","Bilingual","Quality focused"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Sushi Customer")
    def generate_sushi_customer(self,bar=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates a sushi customer with type, contact, preferences, history and status.

        Arguments:
        - ``bar`` (default ``None``): Optional bar value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``bar_id``, ``name``, ``phone``, ``email``, ``customer_type``, ``city``, ``district``, ``address``, ``favorite_fish``, ``favorite_style``, ``spicy_preference``, ``soy_free``, ``gluten_free``, ``delivery_preferred``, ``orders_count``, ``lifetime_spend``, ``loyalty_points``, ``bar``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sushi Customer |
        """
        bar=bar or self.generate_sushi_bar(); name=name or self._person()
        record={"customer_id":f"sscu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","bar_id":bar.get("bar_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","customer_type":customer_type or random.choice(["Individual","Family","Office","School","Catering","Delivery Regular","Sushi Lover","VIP"]),"city":bar.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","favorite_fish":random.choice(self.FISH_TYPES),"favorite_style":random.choice(self.STYLES),"spicy_preference":random.choice(["Mild","Medium","Hot"]),"soy_free":random.choice([True,False]),"gluten_free":random.choice([True,False]),"delivery_preferred":random.choice([True,True,False]),"orders_count":random.randint(1,200),"lifetime_spend":round(random.uniform(80,15000),2),"loyalty_points":random.randint(0,2000),"bar":bar,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Salmon lover","Extra ginger","Office lunch","Sushi platter fan"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Sushi Product")
    def generate_sushi_product(self,bar=None,name=None,fish_type=None,style=None,pieces=None,price=None,overrides=None):
        """Generates a sushi product with fish, style, piece count, price, cost, margin and calories.

        Arguments:
        - ``bar`` (default ``None``): Optional bar value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``fish_type`` (default ``None``): Optional fish type override; a realistic value is chosen when omitted.
        - ``style`` (default ``None``): Optional style override for the artist or design.
        - ``pieces`` (default ``None``): Optional pieces value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``bar_id``, ``bar_name``, ``name``, ``fish_type``, ``style``, ``pieces``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``rice_type``, ``seaweed``, ``sauce``, ``wasabi_included``, ``ginger_included``, ``calories``, ``allergens``, ``prepared_minutes``, ``available``, ``units_sold_weekly``, ``bar``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sushi Product |
        """
        bar=bar or self.generate_sushi_bar(); fish=fish_type or random.choice(bar.get("fish_types",self.FISH_TYPES)); st=style or random.choice(bar.get("styles",self.STYLES)); count=int(pieces) if pieces is not None else random.randint(2,16); name=name or f"{fish} {st}"; p=float(price) if price is not None else round(float(bar.get("base_price",40.0))*max(1.0,count/4.0)*random.uniform(0.9,1.3),2); cost=round(p*random.uniform(0.4,0.62),2)
        record={"product_id":f"ssp_{secrets.token_hex(4)}","sku":f"SSH-{random.randint(10000,99999)}","bar_id":bar.get("bar_id"),"bar_name":bar.get("name"),"name":name,"fish_type":fish,"style":st,"pieces":count,"price":p,"cost_price":cost,"margin_amount":round(p-cost,2),"margin_percent":round((p-cost)/p*100.0,1) if p else 0.0,"rice_type":random.choice(["Sushi Rice","Brown Rice","Cauliflower Rice"]),"seaweed":st in ("Maki Roll","Uramaki","Temaki"),"sauce":random.choice(["Soy","Spicy Mayo","Teriyaki","Ponzu","None"]),"wasabi_included":random.choice([True,True,False]),"ginger_included":random.choice([True,True,False]),"calories":random.randint(80,620),"allergens":random.sample(["Fish","Shellfish","Soy","Sesame","Gluten","None"],k=random.randint(1,3)),"prepared_minutes":random.randint(4,18),"available":random.choice([True,True,True,False]),"units_sold_weekly":random.randint(0,350),"bar":bar,"currency":"SAR","status":random.choice(["available","available","available","limited","sold_out"]),"notes":random.choice(["","Fresh catch","Best seller","Chef special","Spicy favorite"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Sushi Order")
    def generate_sushi_order(self,bar=None,product=None,customer=None,items_count=None,order_date=None,discount_percent=None,status=None,overrides=None):
        """Generates a sushi order with item count, subtotal, discount, delivery, VAT and total.

        Arguments:
        - ``bar`` (default ``None``): Optional bar value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``bar_id``, ``bar_name``, ``customer_id``, ``customer_name``, ``product_id``, ``product_name``, ``items_count``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``delivery_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``pickup_minutes``, ``fulfillment``, ``extra_wasabi``, ``extra_ginger``, ``chopsticks``, ``payment_method``, ``paid``, ``bar``, ``product``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sushi Order |
        """
        bar=bar or self.generate_sushi_bar(); product=product or self.generate_sushi_product(bar=bar); customer=customer or self.generate_sushi_customer(bar=bar); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); count=int(items_count) if items_count is not None else random.randint(1,6); sub=round(count*float(product.get("price",45.0)),2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=3 else 0); disc=round(sub*dp/100.0,2); delivery=round(random.choice([0,10,15,20,25]),2); vat=round((sub-disc+delivery)*0.15,2)
        record={"order_id":f"sso_{secrets.token_hex(4)}","order_number":f"ORD-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","bar_id":bar.get("bar_id"),"bar_name":bar.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"product_id":product.get("product_id"),"product_name":product.get("name"),"items_count":count,"unit_price":float(product.get("price",45.0)),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"delivery_fee":delivery,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+delivery+vat,2),"order_date":day.isoformat(),"pickup_minutes":random.randint(10,30),"fulfillment":random.choice(["Pickup","Pickup","Delivery","Dine-in"]),"extra_wasabi":random.choice([True,False]),"extra_ginger":random.choice([True,False]),"chopsticks":random.choice([True,True,False]),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"paid":random.choice([True,True,False]),"bar":bar,"product":product,"customer":customer,"currency":"SAR","status":status or random.choice(["placed","preparing","rolling","ready","completed","completed","cancelled"]),"notes":random.choice(["","Extra ginger","Office lunch","No wasabi","Family platter"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Sushi Delivery")
    def generate_sushi_delivery(self,bar=None,order=None,driver=None,delivery_date=None,status=None,overrides=None):
        """Generates a sushi delivery with distance, timing, fee, tip and status.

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
        | ${result}= | Generate Sushi Delivery |
        """
        bar=bar or self.generate_sushi_bar(); order=order or self.generate_sushi_order(bar=bar); driver=driver or self._person(); day=date.fromisoformat(str(delivery_date)) if delivery_date else self._date_from_days(0); dist=round(random.uniform(1.0,25.0),1); fee=float(order.get("delivery_fee",15.0)); tip=round(random.choice([0,5,10,15]),2); est=random.randint(15,45); act=max(8,est+random.randint(-4,15))
        record={"delivery_id":f"ssd_{secrets.token_hex(4)}","delivery_code":f"DLV-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","bar_id":bar.get("bar_id"),"order_id":order.get("order_id"),"order_number":order.get("order_number"),"customer_id":order.get("customer_id"),"customer_name":order.get("customer_name"),"driver_name":driver,"date":day.isoformat(),"distance_km":dist,"vehicle":random.choice(["Motorbike","Car","Bicycle","Van"]),"estimated_minutes":est,"actual_minutes":act,"delivery_fee":fee,"tip":tip,"total_collected":round(fee+tip,2),"on_time":act<=est,"insulated_bag":random.choice([True,True,True,False]),"sealed":random.choice([True,True,True,False]),"contactless":random.choice([True,True,False]),"temperature_c":round(random.uniform(2,8),1),"bar":bar,"order":order,"currency":"SAR","status":status or random.choice(["assigned","out_for_delivery","delivered","delivered","delayed","failed","cancelled"]),"notes":random.choice(["","Keep cold","Left at reception","Customer called","Delivered on time"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Sushi Platter")
    def generate_sushi_platter(self,bar=None,name=None,pieces=None,price=None,platter_date=None,status=None,overrides=None):
        """Generates a sushi platter with piece count, price, cost, margin, VAT and total.

        Arguments:
        - ``bar`` (default ``None``): Optional bar value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``pieces`` (default ``None``): Optional pieces value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``platter_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``platter_id``, ``platter_code``, ``bar_id``, ``bar_name``, ``name``, ``date``, ``pieces``, ``fish_types``, ``styles_included``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``vat_percent``, ``vat_amount``, ``total``, ``soy_sauce_included``, ``wasabi_included``, ``chopsticks_included``, ``available``, ``bar``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sushi Platter |
        """
        bar=bar or self.generate_sushi_bar(); count=int(pieces) if pieces is not None else random.choice([12,16,20,24,30,40]); name=name or random.choice(["Family Platter","Premium Platter","Chef Special Platter","Party Platter","Sushi Lovers Platter"]); base=float(bar.get("platter_price",220.0)); p=float(price) if price is not None else round(base*max(1.0,count/20.0)*random.uniform(0.95,1.2),2); cost=round(p*random.uniform(0.4,0.62),2); day=date.fromisoformat(str(platter_date)) if platter_date else self._date_from_days(0); vat=round(p*0.15,2)
        record={"platter_id":f"sspl_{secrets.token_hex(4)}","platter_code":f"PLATTER-{random.randint(1000,9999)}","bar_id":bar.get("bar_id"),"bar_name":bar.get("name"),"name":name,"date":day.isoformat(),"pieces":count,"fish_types":random.sample(bar.get("fish_types",self.FISH_TYPES),k=min(count,len(bar.get("fish_types",self.FISH_TYPES)))),"styles_included":random.sample(bar.get("styles",self.STYLES),k=min(len(bar.get("styles",self.STYLES)), random.randint(1,3))),"price":p,"cost_price":cost,"margin_amount":round(p-cost,2),"margin_percent":round((p-cost)/p*100.0,1) if p else 0.0,"vat_percent":15.0,"vat_amount":vat,"total":round(p+vat,2),"soy_sauce_included":random.choice([True,True,False]),"wasabi_included":random.choice([True,True,False]),"chopsticks_included":random.choice([True,True,False]),"available":random.choice([True,True,True,False]),"bar":bar,"currency":"SAR","status":status or random.choice(["available","available","available","limited","sold_out"]),"notes":random.choice(["","Party platter","Chef selected","Seaweed variety","Fresh daily"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Sushi Catering Order")
    def generate_sushi_catering_order(self,bar=None,customer=None,event_date=None,guests=None,per_guest=None,discount_percent=None,status=None,overrides=None):
        """Generates a sushi catering order with guests, per-guest price, discount, VAT and total.

        Arguments:
        - ``bar`` (default ``None``): Optional bar value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``event_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``guests`` (default ``None``): Optional guests value; the default or a generated value is used when omitted.
        - ``per_guest`` (default ``None``): Optional per guest value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``catering_id``, ``catering_code``, ``bar_id``, ``customer_id``, ``customer_name``, ``date``, ``event_time``, ``delivery_address``, ``guests``, ``per_guest_price``, ``platters_count``, ``chefs_assigned``, ``servers_count``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``setup_included``, ``live_station``, ``soy_free_option``, ``deposit``, ``bar``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sushi Catering Order |
        """
        bar=bar or self.generate_sushi_bar(); customer=customer or self.generate_sushi_customer(bar=bar,customer_type="Catering"); day=date.fromisoformat(str(event_date)) if event_date else self._date_from_days(0); count=int(guests) if guests is not None else random.randint(10,150); pp=float(per_guest) if per_guest is not None else round(float(bar.get("base_price",40.0))*random.uniform(1.4,2.4),2); sub=round(count*pp,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=20 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"catering_id":f"sscat_{secrets.token_hex(4)}","catering_code":f"CATER-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","bar_id":bar.get("bar_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"event_time":random.choice(["12:00","13:00","17:00","18:00","19:00"]),"delivery_address":customer.get("address"),"guests":count,"per_guest_price":pp,"platters_count":max(1,count//20),"chefs_assigned":max(1,count//40),"servers_count":max(1,count//30),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"setup_included":random.choice([True,True,False]),"live_station":random.choice([True,True,False]),"soy_free_option":random.choice([True,False]),"deposit":round((sub-disc+vat)*0.3,2),"bar":bar,"customer":customer,"currency":"SAR","status":status or random.choice(["enquiry","confirmed","confirmed","preparing","delivered","completed","cancelled"]),"notes":random.choice(["","Office lunch","Live station","Setup included","Deposit received"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Sushi Quality Check")
    def generate_sushi_quality_check(self,bar=None,product=None,inspector=None,check_date=None,status=None,overrides=None):
        """Generates a sushi quality check with temperature, defects, score, grade, passed and status.

        Arguments:
        - ``bar`` (default ``None``): Optional bar value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``check_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``check_id``, ``check_code``, ``bar_id``, ``product_id``, ``product_name``, ``inspector_name``, ``date``, ``check_type``, ``temperature_c``, ``rice_temperature_c``, ``defects_count``, ``defects``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``batch_number``, ``bar``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sushi Quality Check |
        """
        bar=bar or self.generate_sushi_bar(); product=product or self.generate_sushi_product(bar=bar); inspector=inspector or self._person(); day=date.fromisoformat(str(check_date)) if check_date else self._date_from_days(0); temp=round(random.uniform(1,8),1); defects=random.randint(0,5); score=max(0,min(100,int(100-defects*8-max(0,temp-4)*4))); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); passed=score>=80 and defects<=2 and temp<=4
        record={"check_id":f"sqq_{secrets.token_hex(4)}","check_code":f"QC-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","bar_id":bar.get("bar_id"),"product_id":product.get("product_id"),"product_name":product.get("name"),"inspector_name":inspector,"date":day.isoformat(),"check_type":random.choice(["Temperature","Freshness","Rice Texture","Knife Cut","Presentation","Hygiene","Packaging"]),"temperature_c":temp,"rice_temperature_c":round(random.uniform(30,42),1),"defects_count":defects,"defects":random.sample(["Dry rice","Loose roll","Dull fish","Uneven cut","Warm fish","Poor seal"],k=min(defects,6)),"score":score,"grade":grade,"passed":passed,"corrective_action":"None" if passed else random.choice(["Replace batch","Re-roll","Adjust rice","Improve cold chain","Retrain chef"]),"batch_number":f"B-{random.randint(10000,99999)}","bar":bar,"product":product,"currency":"SAR","status":status or random.choice(["completed","completed","passed","failed"]),"notes":random.choice(["","Fresh fish confirmed","Temp checked","Rice texture good","Recheck next batch"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Sushi Bar Invoice")
    def generate_sushi_bar_invoice(self,bar=None,order=None,delivery=None,platter=None,catering_order=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled sushi-bar invoice from orders, deliveries, platters and catering orders.

        Arguments:
        - ``bar`` (default ``None``): Optional bar value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``delivery`` (default ``None``): Optional delivery value; the default or a generated value is used when omitted.
        - ``platter`` (default ``None``): Optional platter value; the default or a generated value is used when omitted.
        - ``catering_order`` (default ``None``): Optional catering order value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``bar_id``, ``bar_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``bar``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sushi Bar Invoice |
        """
        bar=bar or self.generate_sushi_bar(); items=[]
        if order:
            items.append({"description":f"Order: {order.get('items_count',0)} x {order.get('product_name','Sushi')}","quantity":1,"unit_price":float(order.get("subtotal",0.0))})
            if float(order.get("delivery_fee",0.0) or 0.0)>0: items.append({"description":"Order delivery","quantity":1,"unit_price":float(order.get("delivery_fee",0.0))})
        if platter: items.append({"description":f"Platter: {platter.get('name','')} ({platter.get('pieces',0)} pieces)","quantity":1,"unit_price":float(platter.get("price",0.0))})
        if catering_order: items.append({"description":f"Catering order ({catering_order.get('guests',0)} guests)","quantity":1,"unit_price":float(catering_order.get("subtotal",0.0))})
        if delivery and not order: items.append({"description":f"Delivery ({delivery.get('distance_km',0)} km)","quantity":1,"unit_price":float(delivery.get("delivery_fee",0.0))})
        if not items: items.append({"description":"Sushi bar order","quantity":1,"unit_price":float(bar.get("base_price",45.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"ssi_{secrets.token_hex(4)}","invoice_number":f"INV-SSH-{random.randint(100000,999999)}","bar_id":bar.get("bar_id"),"bar_name":bar.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"bar":bar,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Order included","Platter included","Catering included"])}
        return self._merge_overrides(record,overrides)
