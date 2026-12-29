import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class RamenShopDataGenerator:
    """Robot Framework library for ramen-shop test data: shops, chefs, customers, ramen products, orders, deliveries, combos, catering orders, quality checks and invoices.

    Generators are dynamic, derive product margins, order totals from counts and discounts, combo prices, catering totals, quality grades and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${shop}= | Generate Ramen Shop | city=Riyadh |
    | ${product}= | Generate Ramen Product | broth_type=Tonkotsu | noodle_type=Thin |
    | ${order}= | Generate Ramen Order | items_count=3 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    BROTH_TYPES=["Tonkotsu","Shoyu","Miso","Shio","Spicy Miso","Veggie","Chicken","Seafood","Curry","Black Garlic"]
    NOODLE_TYPES=["Thin","Thick","Wavy","Straight","Whole Wheat","Rice","Kansui","Fresh"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    SHOPS=["Ramen House","Al Noor Ramen","Tonkotsu Bar","Miso Corner","Crescent Ramen","Noodle Lab","Sapporo Room","Broth & Bowl"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(RamenShopDataGenerator.NAMES)} {random.choice(RamenShopDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,14)))
    @keyword("Get Ramen Broth Types")
    def get_ramen_broth_types(self):
        """Returns supported ramen broth types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Ramen Broth Types |
        """
        return list(self.BROTH_TYPES)
    @keyword("Get Ramen Noodle Types")
    def get_ramen_noodle_types(self):
        """Returns supported ramen noodle types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Ramen Noodle Types |
        """
        return list(self.NOODLE_TYPES)
    @keyword("Generate Ramen Shop")
    def generate_ramen_shop(self,name=None,city=None,status=None,overrides=None):
        """Generates a ramen shop with chefs, counter, menu, services, broth kettles and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``shop_id``, ``shop_code``, ``name``, ``owner_name``, ``shop_manager``, ``head_chef``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``branches_count``, ``chefs_count``, ``seats_count``, ``broth_types``, ``noodle_types``, ``counter_seats``, ``simmer_hours``, ``spicy_levels``, ``toppings``, ``takeaway``, ``delivery``, ``catering``, ``halal_certified``, ``haccp``, ``vegetarian_options``, ``base_price``, ``side_price``, ``drink_price``, ``opening_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ramen Shop |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.SHOPS)} {city}"
        record={"shop_id":f"rmn_{secrets.token_hex(4)}","shop_code":f"RMN-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"shop_manager":self._person(),"head_chef":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"orders_{secrets.token_hex(3)}@ramen.example.sa","website":f"https://www.ramen_{secrets.token_hex(2)}.example.sa","branches_count":random.randint(1,12),"chefs_count":random.randint(2,25),"seats_count":random.randint(10,140),"broth_types":random.sample(self.BROTH_TYPES,k=random.randint(6,10)),"noodle_types":random.sample(self.NOODLE_TYPES,k=random.randint(4,7)),"counter_seats":random.randint(4,25),"simmer_hours":random.choice([8,12,16,18,24]),"spicy_levels":["Mild","Medium","Hot","Extra Hot"],"toppings":random.sample(["Chashu","Egg","Nori","Corn","Bamboo Shoots","Green Onions","Mushrooms","Naruto"],k=random.randint(4,8)),"takeaway":random.choice([True,True,True]),"delivery":random.choice([True,True,True]),"catering":random.choice([True,True,False]),"halal_certified":True,"haccp":random.choice([True,True,False]),"vegetarian_options":random.choice([True,True,False]),"base_price":round(random.uniform(32,58),2),"side_price":round(random.uniform(8,18),2),"drink_price":round(random.uniform(6,14),2),"opening_hours":random.choice(["12:00-23:00","12:00-00:00","13:00-23:30","11:30-22:30"]),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,2400),"currency":"SAR","status":status or random.choice(["open","open","busy","simmering","maintenance","closed"]),"notes":random.choice(["","Slow-cooked broth","Spicy miso","Catering available","Fresh noodles"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ramen Chef")
    def generate_ramen_chef(self,shop=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a ramen chef with specialty, certifications, experience, languages and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``chef_id``, ``chef_code``, ``shop_id``, ``shop_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``bowls_per_hour``, ``languages``, ``shift``, ``monthly_salary``, ``rating``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ramen Chef |
        """
        shop=shop or self.generate_ramen_shop(); name=name or self._person()
        record={"chef_id":f"rmc_{secrets.token_hex(4)}","chef_code":f"CHEF-{random.randint(10000,99999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@chef.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Tonkotsu","Shoyu","Miso","Spicy Ramen","Noodle Making","Broth Craft","Veggie Ramen","Catering"]),"certifications":random.sample(["Food Safety Level 1","Food Safety Level 2","HACCP","Ramen Masterclass","Noodle Making","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"bowls_per_hour":random.randint(15,70),"languages":random.sample(["Arabic","English","Japanese","Urdu","Tagalog"],k=random.randint(1,3)),"shift":random.choice(["Morning","Afternoon","Evening","Rotating"]),"monthly_salary":round(random.uniform(5000,22000),2),"rating":round(random.uniform(4.1,5.0),1),"shop":shop,"currency":"SAR","status":status or random.choice(["active","active","on_shift","cooking","training","on_leave","inactive"]),"notes":random.choice(["","Broth expert","Fast hands","Bilingual","Noodle specialist"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ramen Customer")
    def generate_ramen_customer(self,shop=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates a ramen customer with type, contact, preferences, history and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``shop_id``, ``name``, ``phone``, ``email``, ``customer_type``, ``city``, ``district``, ``address``, ``favorite_broth``, ``favorite_noodle``, ``spicy_level``, ``extra_noodles``, ``no_pork``, ``delivery_preferred``, ``orders_count``, ``lifetime_spend``, ``loyalty_points``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ramen Customer |
        """
        shop=shop or self.generate_ramen_shop(); name=name or self._person()
        record={"customer_id":f"rmcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","shop_id":shop.get("shop_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","customer_type":customer_type or random.choice(["Individual","Family","Office","School","Catering","Delivery Regular","Ramen Lover","VIP"]),"city":shop.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","favorite_broth":random.choice(self.BROTH_TYPES),"favorite_noodle":random.choice(self.NOODLE_TYPES),"spicy_level":random.choice(["Mild","Medium","Hot","Extra Hot"]),"extra_noodles":random.choice([True,False]),"no_pork":random.choice([True,False]),"delivery_preferred":random.choice([True,True,False]),"orders_count":random.randint(1,200),"lifetime_spend":round(random.uniform(80,14000),2),"loyalty_points":random.randint(0,1800),"shop":shop,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Spicy lover","Extra noodles","Office lunch","Tonkotsu fan"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ramen Product")
    def generate_ramen_product(self,shop=None,name=None,broth_type=None,noodle_type=None,toppings_count=None,price=None,overrides=None):
        """Generates a ramen product with broth, noodles, toppings, price, cost, margin and calories.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``broth_type`` (default ``None``): Optional broth type override; a realistic value is chosen when omitted.
        - ``noodle_type`` (default ``None``): Optional noodle type override; a realistic value is chosen when omitted.
        - ``toppings_count`` (default ``None``): Optional number of toppings items; randomized when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``shop_id``, ``shop_name``, ``name``, ``broth_type``, ``noodle_type``, ``toppings_count``, ``toppings``, ``spicy_level``, ``broth_simmer_hours``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``calories``, ``sodium_mg``, ``spicy``, ``vegetarian``, ``halal``, ``prepared_minutes``, ``available``, ``units_sold_weekly``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ramen Product |
        """
        shop=shop or self.generate_ramen_shop(); broth=broth_type or random.choice(shop.get("broth_types",self.BROTH_TYPES)); noodle=noodle_type or random.choice(shop.get("noodle_types",self.NOODLE_TYPES)); count=int(toppings_count) if toppings_count is not None else random.randint(2,6); name=name or f"{broth} {noodle} Ramen"; p=float(price) if price is not None else round(float(shop.get("base_price",42.0))*random.uniform(0.95,1.4),2); cost=round(p*random.uniform(0.35,0.58),2)
        record={"product_id":f"rmp_{secrets.token_hex(4)}","sku":f"RMN-{random.randint(10000,99999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"name":name,"broth_type":broth,"noodle_type":noodle,"toppings_count":count,"toppings":random.sample(shop.get("toppings",["Chashu","Egg","Nori","Corn","Bamboo Shoots","Green Onions","Mushrooms"]),k=min(count,len(shop.get("toppings",["Chashu","Egg","Nori","Corn","Bamboo Shoots","Green Onions","Mushrooms"])))),"spicy_level":random.choice(["Mild","Medium","Hot","Extra Hot"]),"broth_simmer_hours":int(shop.get("simmer_hours",12) or 12),"price":p,"cost_price":cost,"margin_amount":round(p-cost,2),"margin_percent":round((p-cost)/p*100.0,1) if p else 0.0,"calories":random.randint(450,980),"sodium_mg":random.randint(900,2500),"spicy":broth in ("Spicy Miso","Curry") or random.choice([True,False]),"vegetarian":broth in ("Veggie",),"halal":True,"prepared_minutes":random.randint(6,18),"available":random.choice([True,True,True,False]),"units_sold_weekly":random.randint(0,400),"shop":shop,"currency":"SAR","status":random.choice(["available","available","available","limited","sold_out"]),"notes":random.choice(["","Rich broth","Best seller","Spicy favorite","New recipe"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ramen Order")
    def generate_ramen_order(self,shop=None,product=None,customer=None,items_count=None,order_date=None,discount_percent=None,status=None,overrides=None):
        """Generates a ramen order with item count, subtotal, discount, delivery, VAT and total.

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
        Dictionary with keys: ``order_id``, ``order_number``, ``shop_id``, ``shop_name``, ``customer_id``, ``customer_name``, ``product_id``, ``product_name``, ``items_count``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``delivery_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``pickup_minutes``, ``fulfillment``, ``extra_noodles``, ``extra_egg``, ``spicy_level``, ``meal_deal``, ``payment_method``, ``paid``, ``shop``, ``product``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ramen Order |
        """
        shop=shop or self.generate_ramen_shop(); product=product or self.generate_ramen_product(shop=shop); customer=customer or self.generate_ramen_customer(shop=shop); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); count=int(items_count) if items_count is not None else random.randint(1,6); sub=round(count*float(product.get("price",45.0)),2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=3 else 0); disc=round(sub*dp/100.0,2); delivery=round(random.choice([0,10,15,20,25]),2); vat=round((sub-disc+delivery)*0.15,2)
        record={"order_id":f"rmo_{secrets.token_hex(4)}","order_number":f"ORD-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"product_id":product.get("product_id"),"product_name":product.get("name"),"items_count":count,"unit_price":float(product.get("price",45.0)),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"delivery_fee":delivery,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+delivery+vat,2),"order_date":day.isoformat(),"pickup_minutes":random.randint(10,30),"fulfillment":random.choice(["Pickup","Pickup","Delivery","Dine-in"]),"extra_noodles":random.choice([True,False]),"extra_egg":random.choice([True,False]),"spicy_level":random.choice(["Mild","Medium","Hot","Extra Hot"]),"meal_deal":random.choice([True,True,False]),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"paid":random.choice([True,True,False]),"shop":shop,"product":product,"customer":customer,"currency":"SAR","status":status or random.choice(["placed","preparing","cooking","ready","completed","completed","cancelled"]),"notes":random.choice(["","Extra noodles","Office lunch","No pork","Family order"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ramen Delivery")
    def generate_ramen_delivery(self,shop=None,order=None,driver=None,delivery_date=None,status=None,overrides=None):
        """Generates a ramen delivery with distance, timing, fee, tip and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``delivery_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``delivery_id``, ``delivery_code``, ``shop_id``, ``order_id``, ``order_number``, ``customer_id``, ``customer_name``, ``driver_name``, ``date``, ``distance_km``, ``vehicle``, ``estimated_minutes``, ``actual_minutes``, ``delivery_fee``, ``tip``, ``total_collected``, ``on_time``, ``insulated_bag``, ``sealed``, ``contactless``, ``broth_separate``, ``shop``, ``order``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ramen Delivery |
        """
        shop=shop or self.generate_ramen_shop(); order=order or self.generate_ramen_order(shop=shop); driver=driver or self._person(); day=date.fromisoformat(str(delivery_date)) if delivery_date else self._date_from_days(0); dist=round(random.uniform(1.0,25.0),1); fee=float(order.get("delivery_fee",15.0)); tip=round(random.choice([0,5,10,15]),2); est=random.randint(15,45); act=max(8,est+random.randint(-4,15))
        record={"delivery_id":f"rmd_{secrets.token_hex(4)}","delivery_code":f"DLV-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"order_id":order.get("order_id"),"order_number":order.get("order_number"),"customer_id":order.get("customer_id"),"customer_name":order.get("customer_name"),"driver_name":driver,"date":day.isoformat(),"distance_km":dist,"vehicle":random.choice(["Motorbike","Car","Bicycle","Van"]),"estimated_minutes":est,"actual_minutes":act,"delivery_fee":fee,"tip":tip,"total_collected":round(fee+tip,2),"on_time":act<=est,"insulated_bag":random.choice([True,True,True,False]),"sealed":random.choice([True,True,True,False]),"contactless":random.choice([True,True,False]),"broth_separate":random.choice([True,True,False]),"shop":shop,"order":order,"currency":"SAR","status":status or random.choice(["assigned","out_for_delivery","delivered","delivered","delayed","failed","cancelled"]),"notes":random.choice(["","Broth separate","Left at reception","Customer called","Delivered on time"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ramen Combo")
    def generate_ramen_combo(self,shop=None,product=None,name=None,side=None,drink=None,price=None,combo_date=None,status=None,overrides=None):
        """Generates a ramen combo with side, drink, price, cost, margin, VAT and total.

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
        Dictionary with keys: ``combo_id``, ``combo_code``, ``shop_id``, ``shop_name``, ``name``, ``product_id``, ``product_name``, ``side``, ``drink``, ``date``, ``a_la_carte_price``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``savings``, ``vat_percent``, ``vat_amount``, ``total``, ``extra_noodles``, ``available``, ``shop``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ramen Combo |
        """
        shop=shop or self.generate_ramen_shop(); product=product or self.generate_ramen_product(shop=shop); side=side or random.choice(["Gyoza","Karaage","Edamame","Rice Bowl","Spring Rolls"]); drink=drink or random.choice(["Green Tea","Cola","Lemonade","Ramune","Water"]); name=name or f"{product.get('name')} Combo"; base=round(float(product.get("price",45.0))+float(shop.get("side_price",12.0))+float(shop.get("drink_price",9.0)),2); p=float(price) if price is not None else round(base*0.9,2); cost=round(float(product.get("cost_price",18.0))+float(shop.get("side_price",12.0))*0.4+float(shop.get("drink_price",9.0))*0.3,2); day=date.fromisoformat(str(combo_date)) if combo_date else self._date_from_days(0); vat=round(p*0.15,2)
        record={"combo_id":f"rmcm_{secrets.token_hex(4)}","combo_code":f"COMBO-{random.randint(1000,9999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"name":name,"product_id":product.get("product_id"),"product_name":product.get("name"),"side":side,"drink":drink,"date":day.isoformat(),"a_la_carte_price":base,"price":p,"cost_price":cost,"margin_amount":round(p-cost,2),"margin_percent":round((p-cost)/p*100.0,1) if p else 0.0,"savings":round(base-p,2),"vat_percent":15.0,"vat_amount":vat,"total":round(p+vat,2),"extra_noodles":random.choice([True,False]),"available":random.choice([True,True,True,False]),"shop":shop,"product":product,"currency":"SAR","status":status or random.choice(["available","available","available","limited","sold_out"]),"notes":random.choice(["","Best value","Lunch combo","Ramen + gyoza","Family combo"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ramen Catering Order")
    def generate_ramen_catering_order(self,shop=None,customer=None,event_date=None,guests=None,per_guest=None,discount_percent=None,status=None,overrides=None):
        """Generates a ramen catering order with guests, per-guest price, discount, VAT and total.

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
        Dictionary with keys: ``catering_id``, ``catering_code``, ``shop_id``, ``customer_id``, ``customer_name``, ``date``, ``event_time``, ``delivery_address``, ``guests``, ``per_guest_price``, ``bowls_count``, ``stations_count``, ``chefs_assigned``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``setup_included``, ``live_station``, ``halal_menu``, ``deposit``, ``shop``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ramen Catering Order |
        """
        shop=shop or self.generate_ramen_shop(); customer=customer or self.generate_ramen_customer(shop=shop,customer_type="Catering"); day=date.fromisoformat(str(event_date)) if event_date else self._date_from_days(0); count=int(guests) if guests is not None else random.randint(10,150); pp=float(per_guest) if per_guest is not None else round(float(shop.get("base_price",42.0))*random.uniform(1.0,1.5),2); sub=round(count*pp,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=20 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"catering_id":f"rmcat_{secrets.token_hex(4)}","catering_code":f"CATER-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"event_time":random.choice(["12:00","13:00","17:00","18:00","19:00"]),"delivery_address":customer.get("address"),"guests":count,"per_guest_price":pp,"bowls_count":count,"stations_count":max(1,count//25),"chefs_assigned":max(1,count//30),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"setup_included":random.choice([True,True,False]),"live_station":random.choice([True,True,False]),"halal_menu":True,"deposit":round((sub-disc+vat)*0.3,2),"shop":shop,"customer":customer,"currency":"SAR","status":status or random.choice(["enquiry","confirmed","confirmed","preparing","delivered","completed","cancelled"]),"notes":random.choice(["","Office lunch","Live station","Setup included","Deposit received"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ramen Quality Check")
    def generate_ramen_quality_check(self,shop=None,product=None,inspector=None,check_date=None,status=None,overrides=None):
        """Generates a ramen quality check with broth temperature, defects, score, grade, passed and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``check_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``check_id``, ``check_code``, ``shop_id``, ``product_id``, ``product_name``, ``inspector_name``, ``date``, ``check_type``, ``broth_temperature_c``, ``noodle_firmness``, ``salt_percent``, ``defects_count``, ``defects``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``batch_number``, ``shop``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ramen Quality Check |
        """
        shop=shop or self.generate_ramen_shop(); product=product or self.generate_ramen_product(shop=shop); inspector=inspector or self._person(); day=date.fromisoformat(str(check_date)) if check_date else self._date_from_days(0); temp=round(random.uniform(70,98),1); defects=random.randint(0,5); score=max(0,min(100,int(100-defects*8-max(0,85-temp)*2))); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); passed=score>=80 and defects<=2 and temp>=85
        record={"check_id":f"rmq_{secrets.token_hex(4)}","check_code":f"QC-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"product_id":product.get("product_id"),"product_name":product.get("name"),"inspector_name":inspector,"date":day.isoformat(),"check_type":random.choice(["Temperature","Broth Taste","Noodle Texture","Topping Freshness","Hygiene","Packaging","Salt Level"]),"broth_temperature_c":temp,"noodle_firmness":random.choice(["Soft","Medium","Firm"]),"salt_percent":round(random.uniform(0.6,1.8),2),"defects_count":defects,"defects":random.sample(["Lukewarm broth","Soggy noodles","Salty","Missing topping","Cloudy broth","Poor seal"],k=min(defects,6)),"score":score,"grade":grade,"passed":passed,"corrective_action":"None" if passed else random.choice(["Reheat broth","Re-cook noodles","Adjust seasoning","Add topping","Re-package"]),"batch_number":f"B-{random.randint(10000,99999)}","shop":shop,"product":product,"currency":"SAR","status":status or random.choice(["completed","completed","passed","failed"]),"notes":random.choice(["","Broth rich","Noodle texture good","Temp checked","Recheck next batch"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ramen Shop Invoice")
    def generate_ramen_shop_invoice(self,shop=None,order=None,delivery=None,combo=None,catering_order=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled ramen-shop invoice from orders, deliveries, combos and catering orders.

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
        | ${result}= | Generate Ramen Shop Invoice |
        """
        shop=shop or self.generate_ramen_shop(); items=[]
        if order:
            items.append({"description":f"Order: {order.get('items_count',0)} x {order.get('product_name','Ramen')}","quantity":1,"unit_price":float(order.get("subtotal",0.0))})
            if float(order.get("delivery_fee",0.0) or 0.0)>0: items.append({"description":"Order delivery","quantity":1,"unit_price":float(order.get("delivery_fee",0.0))})
        if combo: items.append({"description":f"Combo: {combo.get('name','')}","quantity":1,"unit_price":float(combo.get("price",0.0))})
        if catering_order: items.append({"description":f"Catering order ({catering_order.get('guests',0)} guests)","quantity":1,"unit_price":float(catering_order.get("subtotal",0.0))})
        if delivery and not order: items.append({"description":f"Delivery ({delivery.get('distance_km',0)} km)","quantity":1,"unit_price":float(delivery.get("delivery_fee",0.0))})
        if not items: items.append({"description":"Ramen shop order","quantity":1,"unit_price":float(shop.get("base_price",42.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"rmi_{secrets.token_hex(4)}","invoice_number":f"INV-RMN-{random.randint(100000,999999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"shop":shop,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Order included","Combo included","Catering included"])}
        return self._merge_overrides(record,overrides)
