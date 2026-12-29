import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class PokeBowlShopDataGenerator:
    """Robot Framework library for poke-bowl-shop test data: shops, chefs, customers, products, orders, deliveries, combos, catering orders, quality checks and invoices.

    Generators are dynamic, derive product margins, order totals from counts and discounts, combo prices, catering totals, quality grades and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${shop}= | Generate Poke Bowl Shop | city=Riyadh |
    | ${product}= | Generate Poke Bowl Product | base=White Rice | protein=Salmon |
    | ${order}= | Generate Poke Bowl Order | items_count=3 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    BASES=["White Rice","Brown Rice","Sushi Rice","Quinoa","Mixed Greens","Zucchini Noodles","Soba Noodles","Cauliflower Rice"]
    PROTEINS=["Salmon","Tuna","Shrimp","Chicken","Tofu","Beef","Octopus","Egg"]
    TOPPINGS=["Avocado","Edamame","Cucumber","Carrot","Corn","Seaweed","Mango","Radish","Ginger","Scallion","Sesame","Crispy Onion"]
    DRESSINGS=["Soy Sesame","Spicy Mayo","Ponzu","Miso","Wasabi","Poke Sauce","Citrus","No Dressing"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    SHOPS=["Poke House","Al Noor Poke","Fresh Bowl","Pacific Poke","Crescent Poke","Oasis Bowls","Falcon Poke","Blue Bowl"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(PokeBowlShopDataGenerator.NAMES)} {random.choice(PokeBowlShopDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,14)))
    @keyword("Get Poke Bowl Bases")
    def get_poke_bowl_bases(self):
        """Returns supported poke bowl bases.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Poke Bowl Bases |
        """
        return list(self.BASES)
    @keyword("Get Poke Bowl Toppings")
    def get_poke_bowl_toppings(self):
        """Returns supported poke bowl toppings.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Poke Bowl Toppings |
        """
        return list(self.TOPPINGS)
    @keyword("Generate Poke Bowl Shop")
    def generate_poke_bowl_shop(self,name=None,city=None,status=None,overrides=None):
        """Generates a poke bowl shop with bases, proteins, toppings, services and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``shop_id``, ``shop_code``, ``name``, ``owner_name``, ``shop_manager``, ``head_chef``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``branches_count``, ``chefs_count``, ``seats_count``, ``bases``, ``proteins``, ``toppings``, ``dressings``, ``sides``, ``drinks``, ``build_your_own``, ``dine_in``, ``takeaway``, ``delivery``, ``catering``, ``vegan_options``, ``gluten_free_options``, ``halal_certified``, ``haccp``, ``base_price``, ``topping_price``, ``drink_price``, ``opening_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Poke Bowl Shop |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.SHOPS)} {city}"
        record={"shop_id":f"pks_{secrets.token_hex(4)}","shop_code":f"PK-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"shop_manager":self._person(),"head_chef":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"orders_{secrets.token_hex(3)}@poke.example.sa","website":f"https://www.poke_{secrets.token_hex(2)}.example.sa","branches_count":random.randint(1,15),"chefs_count":random.randint(2,24),"seats_count":random.randint(10,140),"bases":random.sample(self.BASES,k=random.randint(5,8)),"proteins":random.sample(self.PROTEINS,k=random.randint(5,8)),"toppings":random.sample(self.TOPPINGS,k=random.randint(7,11)),"dressings":random.sample(self.DRESSINGS,k=random.randint(4,7)),"sides":random.sample(["Miso Soup","Seaweed Salad","Edamame","Gyoza","Rice","Chips"],k=random.randint(3,5)),"drinks":random.sample(["Green Tea","Lemonade","Sparkling Water","Coconut Water","Iced Tea","Cola"],k=random.randint(3,5)),"build_your_own":random.choice([True,True,True]),"dine_in":random.choice([True,True,True]),"takeaway":random.choice([True,True,True]),"delivery":random.choice([True,True,True]),"catering":random.choice([True,True,False]),"vegan_options":random.choice([True,True,False]),"gluten_free_options":random.choice([True,True,False]),"halal_certified":True,"haccp":random.choice([True,True,False]),"base_price":round(random.uniform(18,34),2),"topping_price":round(random.uniform(4,10),2),"drink_price":round(random.uniform(5,12),2),"opening_hours":random.choice(["10:00-23:00","11:00-00:00","11:00-23:00","12:00-23:30"]),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,2200),"currency":"SAR","status":status or random.choice(["open","open","busy","preparing","maintenance","closed"]),"notes":random.choice(["","Build your own","Fresh salmon","Catering available","Healthy bowls"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Poke Bowl Chef")
    def generate_poke_bowl_chef(self,shop=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a poke bowl chef with specialty, certifications, experience, languages and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``chef_id``, ``chef_code``, ``shop_id``, ``shop_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``bowls_per_hour``, ``languages``, ``shift``, ``monthly_salary``, ``rating``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Poke Bowl Chef |
        """
        shop=shop or self.generate_poke_bowl_shop(); name=name or self._person()
        record={"chef_id":f"pkc_{secrets.token_hex(4)}","chef_code":f"CHEF-{random.randint(10000,99999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@chef.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Salmon Bowls","Tuna Bowls","Sushi Rice","Poke Sauces","Vegan Bowls","Catering","Grill","Plating"]),"certifications":random.sample(["Food Safety Level 1","Food Safety Level 2","HACCP","Sushi Masterclass","Knife Skills","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"bowls_per_hour":random.randint(15,70),"languages":random.sample(["Arabic","English","Japanese","Urdu","Tagalog"],k=random.randint(1,3)),"shift":random.choice(["Morning","Afternoon","Evening","Late Night","Rotating"]),"monthly_salary":round(random.uniform(4500,16000),2),"rating":round(random.uniform(4.1,5.0),1),"shop":shop,"currency":"SAR","status":status or random.choice(["active","active","on_shift","preparing","training","on_leave","inactive"]),"notes":random.choice(["","Knife expert","Sauce specialist","Bilingual","Fast hands"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Poke Bowl Customer")
    def generate_poke_bowl_customer(self,shop=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates a poke bowl customer with type, contact, preferences, history and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``shop_id``, ``name``, ``phone``, ``email``, ``customer_type``, ``city``, ``district``, ``address``, ``favorite_base``, ``favorite_protein``, ``favorite_dressing``, ``spicy_preference``, ``no_onions``, ``extra_protein``, ``extra_avocado``, ``gluten_free``, ``delivery_preferred``, ``orders_count``, ``lifetime_spend``, ``loyalty_points``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Poke Bowl Customer |
        """
        shop=shop or self.generate_poke_bowl_shop(); name=name or self._person()
        record={"customer_id":f"pkcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","shop_id":shop.get("shop_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","customer_type":customer_type or random.choice(["Individual","Family","Office","Gym","Catering","Delivery Regular","VIP","Student"]),"city":shop.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","favorite_base":random.choice(self.BASES),"favorite_protein":random.choice(self.PROTEINS),"favorite_dressing":random.choice(self.DRESSINGS),"spicy_preference":random.choice(["Mild","Medium","Hot","Extra Hot"]),"no_onions":random.choice([True,False]),"extra_protein":random.choice([True,False]),"extra_avocado":random.choice([True,False]),"gluten_free":random.choice([True,False]),"delivery_preferred":random.choice([True,True,False]),"orders_count":random.randint(1,200),"lifetime_spend":round(random.uniform(50,12000),2),"loyalty_points":random.randint(0,1800),"shop":shop,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Extra protein","No onions","Gym regular","Office lunch"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Poke Bowl Product")
    def generate_poke_bowl_product(self,shop=None,name=None,base=None,protein=None,toppings_count=None,price=None,overrides=None):
        """Generates a poke bowl product with base, protein, toppings, price, cost, margin and calories.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``base`` (default ``None``): Optional base value; the default or a generated value is used when omitted.
        - ``protein`` (default ``None``): Optional protein value; the default or a generated value is used when omitted.
        - ``toppings_count`` (default ``None``): Optional number of toppings items; randomized when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``shop_id``, ``shop_name``, ``name``, ``base``, ``protein``, ``toppings_count``, ``toppings``, ``dressing``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``calories``, ``protein_g``, ``spicy_level``, ``vegan``, ``gluten_free``, ``halal``, ``prepared_minutes``, ``available``, ``units_sold_weekly``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Poke Bowl Product |
        """
        shop=shop or self.generate_poke_bowl_shop(); base=base or random.choice(shop.get("bases",self.BASES)); protein=protein or random.choice(shop.get("proteins",self.PROTEINS)); count=int(toppings_count) if toppings_count is not None else random.randint(3,6); name=name or f"{protein} Poke Bowl"; p=float(price) if price is not None else round(float(shop.get("base_price",24.0))+random.uniform(0,14),2); cost=round(p*random.uniform(0.35,0.58),2)
        record={"product_id":f"pkp_{secrets.token_hex(4)}","sku":f"PK-{random.randint(10000,99999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"name":name,"base":base,"protein":protein,"toppings_count":count,"toppings":random.sample(shop.get("toppings",self.TOPPINGS),k=min(len(shop.get("toppings",self.TOPPINGS)),count)),"dressing":random.choice(shop.get("dressings",self.DRESSINGS)),"price":p,"cost_price":cost,"margin_amount":round(p-cost,2),"margin_percent":round((p-cost)/p*100.0,1) if p else 0.0,"calories":random.randint(320,850),"protein_g":random.randint(12,45),"spicy_level":random.choice(["Mild","Medium","Hot","Extra Hot"]),"vegan":protein in ("Tofu",) or random.choice([False,False,True]),"gluten_free":base in ("Quinoa","Zucchini Noodles","Cauliflower Rice") or random.choice([False,False,True]),"halal":True,"prepared_minutes":random.randint(4,12),"available":random.choice([True,True,True,False]),"units_sold_weekly":random.randint(0,450),"shop":shop,"currency":"SAR","status":random.choice(["available","available","available","limited","sold_out"]),"notes":random.choice(["","Best seller","Fresh protein","Spicy favorite","New recipe"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Poke Bowl Order")
    def generate_poke_bowl_order(self,shop=None,product=None,customer=None,items_count=None,order_date=None,discount_percent=None,status=None,overrides=None):
        """Generates a poke bowl order with item count, subtotal, discount, delivery, VAT and total.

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
        Dictionary with keys: ``order_id``, ``order_number``, ``shop_id``, ``shop_name``, ``customer_id``, ``customer_name``, ``product_id``, ``product_name``, ``items_count``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``delivery_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``pickup_minutes``, ``fulfillment``, ``extra_protein``, ``extra_avocado``, ``no_onions``, ``dressing``, ``payment_method``, ``paid``, ``shop``, ``product``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Poke Bowl Order |
        """
        shop=shop or self.generate_poke_bowl_shop(); product=product or self.generate_poke_bowl_product(shop=shop); customer=customer or self.generate_poke_bowl_customer(shop=shop); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); count=int(items_count) if items_count is not None else random.randint(1,8); sub=round(count*float(product.get("price",24.0)),2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=3 else 0); disc=round(sub*dp/100.0,2); delivery=round(random.choice([0,5,10,15,20]),2); vat=round((sub-disc+delivery)*0.15,2)
        record={"order_id":f"pko_{secrets.token_hex(4)}","order_number":f"ORD-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"product_id":product.get("product_id"),"product_name":product.get("name"),"items_count":count,"unit_price":float(product.get("price",24.0)),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"delivery_fee":delivery,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+delivery+vat,2),"order_date":day.isoformat(),"pickup_minutes":random.randint(5,18),"fulfillment":random.choice(["Pickup","Pickup","Delivery","Dine-in"]),"extra_protein":random.choice([True,True,False]),"extra_avocado":random.choice([True,False]),"no_onions":random.choice([True,False]),"dressing":random.choice(shop.get("dressings",self.DRESSINGS)),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"paid":random.choice([True,True,False]),"shop":shop,"product":product,"customer":customer,"currency":"SAR","status":status or random.choice(["placed","preparing","assembling","ready","completed","completed","cancelled"]),"notes":random.choice(["","Extra protein","No onions","Office lunch","Healthy dinner"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Poke Bowl Delivery")
    def generate_poke_bowl_delivery(self,shop=None,order=None,driver=None,delivery_date=None,status=None,overrides=None):
        """Generates a poke bowl delivery with distance, timing, fee, tip and status.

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
        | ${result}= | Generate Poke Bowl Delivery |
        """
        shop=shop or self.generate_poke_bowl_shop(); order=order or self.generate_poke_bowl_order(shop=shop); driver=driver or self._person(); day=date.fromisoformat(str(delivery_date)) if delivery_date else self._date_from_days(0); dist=round(random.uniform(1.0,25.0),1); fee=float(order.get("delivery_fee",10.0)); tip=round(random.choice([0,5,10,15]),2); est=random.randint(15,45); act=max(10,est+random.randint(-4,15))
        record={"delivery_id":f"pkd_{secrets.token_hex(4)}","delivery_code":f"DLV-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"order_id":order.get("order_id"),"order_number":order.get("order_number"),"customer_id":order.get("customer_id"),"customer_name":order.get("customer_name"),"driver_name":driver,"date":day.isoformat(),"distance_km":dist,"vehicle":random.choice(["Motorbike","Car","Bicycle","Van"]),"estimated_minutes":est,"actual_minutes":act,"delivery_fee":fee,"tip":tip,"total_collected":round(fee+tip,2),"on_time":act<=est,"insulated_bag":random.choice([True,True,True,False]),"sealed":random.choice([True,True,True,False]),"contactless":random.choice([True,True,False]),"temperature_c":round(random.uniform(4,12),1),"shop":shop,"order":order,"currency":"SAR","status":status or random.choice(["assigned","out_for_delivery","delivered","delivered","delayed","failed","cancelled"]),"notes":random.choice(["","Keep cold","Left at reception","Customer called","Delivered on time"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Poke Bowl Combo")
    def generate_poke_bowl_combo(self,shop=None,product=None,name=None,side=None,drink=None,price=None,combo_date=None,status=None,overrides=None):
        """Generates a poke bowl combo with side, drink, price, cost, margin, VAT and total.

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
        Dictionary with keys: ``combo_id``, ``combo_code``, ``shop_id``, ``shop_name``, ``name``, ``product_id``, ``product_name``, ``side``, ``drink``, ``date``, ``a_la_carte_price``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``savings``, ``vat_percent``, ``vat_amount``, ``total``, ``extra_protein``, ``available``, ``shop``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Poke Bowl Combo |
        """
        shop=shop or self.generate_poke_bowl_shop(); product=product or self.generate_poke_bowl_product(shop=shop); side=side or random.choice(shop.get("sides",["Seaweed Salad"])); drink=drink or random.choice(shop.get("drinks",["Green Tea"])); name=name or f"{product.get('name')} Combo"; base=round(float(product.get("price",24.0))+float(shop.get("topping_price",7.0))*1.5+float(shop.get("drink_price",8.0)),2); p=float(price) if price is not None else round(base*0.9,2); cost=round(float(product.get("cost_price",9.0))+10.0*0.35+float(shop.get("drink_price",8.0))*0.3,2); day=date.fromisoformat(str(combo_date)) if combo_date else self._date_from_days(0); vat=round(p*0.15,2)
        record={"combo_id":f"pkcm_{secrets.token_hex(4)}","combo_code":f"COMBO-{random.randint(1000,9999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"name":name,"product_id":product.get("product_id"),"product_name":product.get("name"),"side":side,"drink":drink,"date":day.isoformat(),"a_la_carte_price":base,"price":p,"cost_price":cost,"margin_amount":round(p-cost,2),"margin_percent":round((p-cost)/p*100.0,1) if p else 0.0,"savings":round(base-p,2),"vat_percent":15.0,"vat_amount":vat,"total":round(p+vat,2),"extra_protein":random.choice([True,False]),"available":random.choice([True,True,True,False]),"shop":shop,"product":product,"currency":"SAR","status":status or random.choice(["available","available","available","limited","sold_out"]),"notes":random.choice(["","Best value","Lunch combo","Bowl + drink","Family combo"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Poke Bowl Catering Order")
    def generate_poke_bowl_catering_order(self,shop=None,customer=None,event_date=None,guests=None,per_guest=None,discount_percent=None,status=None,overrides=None):
        """Generates a poke bowl catering order with guests, per-guest price, discount, VAT and total.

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
        Dictionary with keys: ``catering_id``, ``catering_code``, ``shop_id``, ``customer_id``, ``customer_name``, ``date``, ``event_time``, ``delivery_address``, ``guests``, ``per_guest_price``, ``bowls_count``, ``stations_count``, ``servers_count``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``setup_included``, ``poke_bar``, ``halal_menu``, ``deposit``, ``shop``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Poke Bowl Catering Order |
        """
        shop=shop or self.generate_poke_bowl_shop(); customer=customer or self.generate_poke_bowl_customer(shop=shop,customer_type="Catering"); day=date.fromisoformat(str(event_date)) if event_date else self._date_from_days(0); count=int(guests) if guests is not None else random.randint(10,150); pp=float(per_guest) if per_guest is not None else round(float(shop.get("base_price",24.0))*random.uniform(1.4,2.2),2); sub=round(count*pp,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=20 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"catering_id":f"pkcat_{secrets.token_hex(4)}","catering_code":f"CATER-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"event_time":random.choice(["11:00","12:00","13:00","17:00","18:00","19:00"]),"delivery_address":customer.get("address"),"guests":count,"per_guest_price":pp,"bowls_count":count,"stations_count":max(1,count//25),"servers_count":max(1,count//30),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"setup_included":random.choice([True,True,False]),"poke_bar":random.choice([True,True,False]),"halal_menu":True,"deposit":round((sub-disc+vat)*0.3,2),"shop":shop,"customer":customer,"currency":"SAR","status":status or random.choice(["enquiry","confirmed","confirmed","preparing","delivered","completed","cancelled"]),"notes":random.choice(["","Office lunch","Poke bar","Setup included","Deposit received"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Poke Bowl Quality Check")
    def generate_poke_bowl_quality_check(self,shop=None,product=None,inspector=None,check_date=None,status=None,overrides=None):
        """Generates a poke bowl quality check with temperature, defects, score, grade, passed and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``check_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``check_id``, ``check_code``, ``shop_id``, ``product_id``, ``product_name``, ``inspector_name``, ``date``, ``check_type``, ``temperature_c``, ``fish_freshness``, ``defects_count``, ``defects``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``batch_number``, ``shop``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Poke Bowl Quality Check |
        """
        shop=shop or self.generate_poke_bowl_shop(); product=product or self.generate_poke_bowl_product(shop=shop); inspector=inspector or self._person(); day=date.fromisoformat(str(check_date)) if check_date else self._date_from_days(0); temp=round(random.uniform(2,12),1); defects=random.randint(0,5); score=max(0,min(100,int(100-defects*8-max(0,temp-8)*3))); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); passed=score>=80 and defects<=2 and temp<=8
        record={"check_id":f"pkq_{secrets.token_hex(4)}","check_code":f"QC-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"product_id":product.get("product_id"),"product_name":product.get("name"),"inspector_name":inspector,"date":day.isoformat(),"check_type":random.choice(["Temperature","Fish Freshness","Rice Texture","Topping Freshness","Sauce Quality","Presentation","Hygiene","Packaging"]),"temperature_c":temp,"fish_freshness":random.choice(["Fresh","Acceptable","Warm","Rejected"]),"defects_count":defects,"defects":random.sample(["Warm fish","Mushy rice","Too salty","Dull sauce","Missing topping","Poor seal"],k=min(defects,6)),"score":score,"grade":grade,"passed":passed,"corrective_action":"None" if passed else random.choice(["Replace fish","Chill bowl","Adjust sauce","Re-pack","Retrain chef"]),"batch_number":f"B-{random.randint(10000,99999)}","shop":shop,"product":product,"currency":"SAR","status":status or random.choice(["completed","completed","passed","failed"]),"notes":random.choice(["","Fresh fish","Rice approved","Temp checked","Recheck next batch"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Poke Bowl Shop Invoice")
    def generate_poke_bowl_shop_invoice(self,shop=None,order=None,delivery=None,combo=None,catering_order=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled poke bowl invoice from orders, deliveries, combos and catering orders.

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
        | ${result}= | Generate Poke Bowl Shop Invoice |
        """
        shop=shop or self.generate_poke_bowl_shop(); items=[]
        if order:
            items.append({"description":f"Order: {order.get('items_count',0)} x {order.get('product_name','Poke Bowl')}","quantity":1,"unit_price":float(order.get("subtotal",0.0))})
            if float(order.get("delivery_fee",0.0) or 0.0)>0: items.append({"description":"Order delivery","quantity":1,"unit_price":float(order.get("delivery_fee",0.0))})
        if combo: items.append({"description":f"Combo: {combo.get('name','')}","quantity":1,"unit_price":float(combo.get("price",0.0))})
        if catering_order: items.append({"description":f"Catering order ({catering_order.get('guests',0)} guests)","quantity":1,"unit_price":float(catering_order.get("subtotal",0.0))})
        if delivery and not order: items.append({"description":f"Delivery ({delivery.get('distance_km',0)} km)","quantity":1,"unit_price":float(delivery.get("delivery_fee",0.0))})
        if not items: items.append({"description":"Poke bowl order","quantity":1,"unit_price":float(shop.get("base_price",24.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"pki_{secrets.token_hex(4)}","invoice_number":f"INV-PK-{random.randint(100000,999999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"shop":shop,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Order included","Combo included","Catering included"])}
        return self._merge_overrides(record,overrides)
