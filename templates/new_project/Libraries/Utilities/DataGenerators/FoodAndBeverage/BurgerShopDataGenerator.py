import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class BurgerShopDataGenerator:
    """Robot Framework library for burger-shop test data: shops, chefs, customers, burger products, orders, deliveries, combo meals, catering orders, quality checks and invoices.

    Generators are dynamic, derive product margins, order totals from item counts and discounts, combo prices, catering totals, quality grades and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${shop}= | Generate Burger Shop | city=Riyadh |
    | ${product}= | Generate Burger Product | burger_type=Cheeseburger |
    | ${order}= | Generate Burger Order | burgers_count=4 | sides_count=2 | drinks_count=3 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    BURGER_TYPES=["Beef Classic","Cheeseburger","Double Beef","Chicken Burger","Spicy Chicken","Veggie","Mushroom Swiss","BBQ Bacon","Fish Burger","Lamb Burger","Kids Burger","Halloumi"]
    TOPPINGS=["Lettuce","Tomato","Onion","Pickles","Cheese","Bacon","Mushrooms","Jalapenos","Avocado","Fried Egg","Caramelized Onion","Special Sauce"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    SHOPS=["Burger House","Al Noor Burger","Flame Grill","Burger Lab","Stack & Co","Crescent Burger","Desert Burger","Smash Burger"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(BurgerShopDataGenerator.NAMES)} {random.choice(BurgerShopDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,14)))
    @keyword("Get Burger Types")
    def get_burger_types(self):
        """Returns supported burger types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Burger Types |
        """
        return list(self.BURGER_TYPES)
    @keyword("Get Burger Toppings")
    def get_burger_toppings(self):
        """Returns supported burger toppings.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Burger Toppings |
        """
        return list(self.TOPPINGS)
    @keyword("Generate Burger Shop")
    def generate_burger_shop(self,name=None,city=None,status=None,overrides=None):
        """Generates a burger shop with kitchens, chefs, menu, services and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``shop_id``, ``shop_code``, ``name``, ``owner_name``, ``shop_manager``, ``head_chef``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``branches_count``, ``chefs_count``, ``burger_types``, ``toppings``, ``beef_options``, ``chicken_options``, ``veggie_options``, ``halal_certified``, ``haccp``, ``dine_in``, ``drive_thru``, ``delivery``, ``catering``, ``kids_meals``, ``combo_meals``, ``sides``, ``drinks``, ``burger_base_price``, ``side_price``, ``drink_price``, ``opening_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Burger Shop |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.SHOPS)} {city}"
        record={"shop_id":f"bgr_{secrets.token_hex(4)}","shop_code":f"BGR-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"shop_manager":self._person(),"head_chef":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"orders_{secrets.token_hex(3)}@burger.example.sa","website":f"https://www.burger_{secrets.token_hex(2)}.example.sa","branches_count":random.randint(1,15),"chefs_count":random.randint(2,30),"burger_types":random.sample(self.BURGER_TYPES,k=random.randint(6,10)),"toppings":random.sample(self.TOPPINGS,k=random.randint(6,11)),"beef_options":random.choice([True,True,True]),"chicken_options":random.choice([True,True,True]),"veggie_options":random.choice([True,True,False]),"halal_certified":True,"haccp":random.choice([True,True,False]),"dine_in":random.choice([True,True,False]),"drive_thru":random.choice([True,True,False]),"delivery":random.choice([True,True,True]),"catering":random.choice([True,True,False]),"kids_meals":random.choice([True,True,False]),"combo_meals":random.choice([True,True,True]),"sides":random.sample(["Fries","Curly Fries","Onion Rings","Coleslaw","Salad","Wedges"],k=random.randint(3,5)),"drinks":random.sample(["Cola","Diet Cola","Lemonade","Iced Tea","Water","Orange Juice"],k=random.randint(3,5)),"burger_base_price":round(random.uniform(24,52),2),"side_price":round(random.uniform(8,18),2),"drink_price":round(random.uniform(6,14),2),"opening_hours":random.choice(["11:00-02:00","11:00-01:00","12:00-02:00","10:00-23:00"]),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,2200),"currency":"SAR","status":status or random.choice(["open","open","busy","packing","maintenance","closed"]),"notes":random.choice(["","Smash burgers","Drive-thru","Catering available","Family friendly"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Burger Chef")
    def generate_burger_chef(self,shop=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a burger chef with specialty, certifications, experience, languages and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``chef_id``, ``chef_code``, ``shop_id``, ``shop_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``burgers_per_hour``, ``languages``, ``shift``, ``monthly_salary``, ``rating``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Burger Chef |
        """
        shop=shop or self.generate_burger_shop(); name=name or self._person()
        record={"chef_id":f"bgc_{secrets.token_hex(4)}","chef_code":f"CHEF-{random.randint(10000,99999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@chef.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Beef Burgers","Chicken Burgers","Veggie Burgers","Grill","Sauces","Smash Burgers","Catering","Quality Control"]),"certifications":random.sample(["Food Safety Level 1","Food Safety Level 2","HACCP","Burger Masterclass","Grill Certification","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"burgers_per_hour":random.randint(20,90),"languages":random.sample(["Arabic","English","Urdu","Hindi","Tagalog"],k=random.randint(1,3)),"shift":random.choice(["Morning","Afternoon","Evening","Night","Rotating"]),"monthly_salary":round(random.uniform(5000,18000),2),"rating":round(random.uniform(4.1,5.0),1),"shop":shop,"currency":"SAR","status":status or random.choice(["active","active","on_shift","training","on_leave","inactive"]),"notes":random.choice(["","Grill expert","Fast hands","Bilingual","Quality focused"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Burger Customer")
    def generate_burger_customer(self,shop=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates a burger customer with type, contact, preferences, history and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``shop_id``, ``name``, ``phone``, ``email``, ``customer_type``, ``city``, ``district``, ``address``, ``favorite_burger``, ``favorite_topping``, ``spicy_preference``, ``meal_preference``, ``delivery_preferred``, ``orders_count``, ``lifetime_spend``, ``loyalty_points``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Burger Customer |
        """
        shop=shop or self.generate_burger_shop(); name=name or self._person()
        record={"customer_id":f"bgcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","shop_id":shop.get("shop_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","customer_type":customer_type or random.choice(["Individual","Family","Office","School","Catering","Delivery Regular","Drive-Thru","VIP"]),"city":shop.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","favorite_burger":random.choice(self.BURGER_TYPES),"favorite_topping":random.choice(self.TOPPINGS),"spicy_preference":random.choice(["Mild","Medium","Hot"]),"meal_preference":random.choice(["Single","Combo","Family Meal","Kids Meal"]),"delivery_preferred":random.choice([True,True,False]),"orders_count":random.randint(1,200),"lifetime_spend":round(random.uniform(50,12000),2),"loyalty_points":random.randint(0,2000),"shop":shop,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Extra sauce","No onions","Office lunch","Family regular"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Burger Product")
    def generate_burger_product(self,shop=None,name=None,burger_type=None,toppings_count=None,price=None,overrides=None):
        """Generates a burger product with type, toppings, price, cost, margin and calories.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``burger_type`` (default ``None``): Optional burger type override; a realistic value is chosen when omitted.
        - ``toppings_count`` (default ``None``): Optional number of toppings items; randomized when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``shop_id``, ``shop_name``, ``name``, ``burger_type``, ``patty_type``, ``patty_weight_grams``, ``toppings_count``, ``toppings``, ``cheese``, ``sauce``, ``bun``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``calories``, ``spicy_level``, ``allergens``, ``available``, ``prepared_minutes``, ``units_sold_weekly``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Burger Product |
        """
        shop=shop or self.generate_burger_shop(); btype=burger_type or random.choice(shop.get("burger_types",self.BURGER_TYPES)); count=int(toppings_count) if toppings_count is not None else random.randint(2,6); name=name or f"{btype} Burger"; p=float(price) if price is not None else round(float(shop.get("burger_base_price",35.0))*random.uniform(0.9,1.6),2); cost=round(p*random.uniform(0.4,0.62),2)
        record={"product_id":f"bgp_{secrets.token_hex(4)}","sku":f"BGR-{random.randint(10000,99999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"name":name,"burger_type":btype,"patty_type":random.choice(["Beef","Chicken","Fish","Lamb","Veggie","Halloumi"]),"patty_weight_grams":random.choice([90,110,120,150,180,220]),"toppings_count":count,"toppings":random.sample(shop.get("toppings",self.TOPPINGS),k=min(count,len(shop.get("toppings",self.TOPPINGS)))),"cheese":random.choice([True,True,False]),"sauce":random.choice(["Classic","Spicy","BBQ","Garlic","Tahini","Special"]),"bun":random.choice(["Sesame","Brioche","Whole Wheat","Potato","Lettuce Wrap"]),"price":p,"cost_price":cost,"margin_amount":round(p-cost,2),"margin_percent":round((p-cost)/p*100.0,1) if p else 0.0,"calories":random.randint(350,1100),"spicy_level":random.choice(["None","Mild","Medium","Hot","Extra Hot"]),"allergens":random.sample(["Gluten","Dairy","Egg","Sesame","Soy","None"],k=random.randint(1,2)),"available":random.choice([True,True,True,False]),"prepared_minutes":random.randint(5,20),"units_sold_weekly":random.randint(0,400),"shop":shop,"currency":"SAR","status":random.choice(["available","available","available","limited","sold_out"]),"notes":random.choice(["","Best seller","New recipe","Spicy favorite","Kids choice"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Burger Order")
    def generate_burger_order(self,shop=None,product=None,customer=None,burgers_count=None,sides_count=None,drinks_count=None,order_date=None,discount_percent=None,status=None,overrides=None):
        """Generates a burger order with item counts, subtotal, discount, delivery, VAT and total.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``burgers_count`` (default ``None``): Optional number of burgers items; randomized when omitted.
        - ``sides_count`` (default ``None``): Optional number of sides items; randomized when omitted.
        - ``drinks_count`` (default ``None``): Optional number of drinks items; randomized when omitted.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``shop_id``, ``shop_name``, ``customer_id``, ``customer_name``, ``product_id``, ``product_name``, ``date``, ``burgers_count``, ``sides_count``, ``drinks_count``, ``burgers_amount``, ``sides_amount``, ``drinks_amount``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``delivery_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``order_type``, ``extra_sauce``, ``no_onions``, ``meal_deal``, ``payment_method``, ``paid``, ``pickup_minutes``, ``shop``, ``product``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Burger Order |
        """
        shop=shop or self.generate_burger_shop(); product=product or self.generate_burger_product(shop=shop); customer=customer or self.generate_burger_customer(shop=shop); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); bc=int(burgers_count) if burgers_count is not None else random.randint(1,6); sc=int(sides_count) if sides_count is not None else random.randint(0,4); dc=int(drinks_count) if drinks_count is not None else random.randint(0,5); burgers=round(bc*float(product.get("price",35.0)),2); sides=round(sc*float(shop.get("side_price",12.0)),2); drinks=round(dc*float(shop.get("drink_price",9.0)),2); sub=round(burgers+sides+drinks,2); dp=float(discount_percent) if discount_percent is not None else (10 if bc>=4 else 0); disc=round(sub*dp/100.0,2); delivery=round(random.choice([0,5,10,15,20]),2); vat=round((sub-disc+delivery)*0.15,2)
        record={"order_id":f"bgo_{secrets.token_hex(4)}","order_number":f"ORD-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"product_id":product.get("product_id"),"product_name":product.get("name"),"date":day.isoformat(),"burgers_count":bc,"sides_count":sc,"drinks_count":dc,"burgers_amount":burgers,"sides_amount":sides,"drinks_amount":drinks,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"delivery_fee":delivery,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+delivery+vat,2),"order_type":random.choice(["Dine-in","Takeaway","Delivery","Drive-thru"]),"extra_sauce":random.choice([True,False]),"no_onions":random.choice([True,False]),"meal_deal":sc>0 and dc>0,"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"paid":random.choice([True,True,False]),"pickup_minutes":random.randint(8,25),"shop":shop,"product":product,"customer":customer,"currency":"SAR","status":status or random.choice(["placed","preparing","grilling","ready","completed","completed","cancelled"]),"notes":random.choice(["","No onions","Extra sauce","Family order","Office lunch"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Burger Delivery")
    def generate_burger_delivery(self,shop=None,order=None,driver=None,delivery_date=None,status=None,overrides=None):
        """Generates a burger delivery with distance, timing, fee, tip and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``delivery_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``delivery_id``, ``delivery_code``, ``shop_id``, ``order_id``, ``order_number``, ``customer_id``, ``customer_name``, ``driver_name``, ``date``, ``distance_km``, ``vehicle``, ``estimated_minutes``, ``actual_minutes``, ``delivery_fee``, ``tip``, ``total_collected``, ``on_time``, ``hot_bag_used``, ``sealed``, ``contactless``, ``temperature_c``, ``shop``, ``order``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Burger Delivery |
        """
        shop=shop or self.generate_burger_shop(); order=order or self.generate_burger_order(shop=shop); driver=driver or self._person(); day=date.fromisoformat(str(delivery_date)) if delivery_date else self._date_from_days(0); dist=round(random.uniform(1.0,25.0),1); fee=float(order.get("delivery_fee",10.0)); tip=round(random.choice([0,5,10,15]),2); est=random.randint(15,45); act=max(8,est+random.randint(-4,15))
        record={"delivery_id":f"bgd_{secrets.token_hex(4)}","delivery_code":f"DLV-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"order_id":order.get("order_id"),"order_number":order.get("order_number"),"customer_id":order.get("customer_id"),"customer_name":order.get("customer_name"),"driver_name":driver,"date":day.isoformat(),"distance_km":dist,"vehicle":random.choice(["Motorbike","Car","Bicycle","Van"]),"estimated_minutes":est,"actual_minutes":act,"delivery_fee":fee,"tip":tip,"total_collected":round(fee+tip,2),"on_time":act<=est,"hot_bag_used":random.choice([True,True,True,False]),"sealed":random.choice([True,True,True,False]),"contactless":random.choice([True,True,False]),"temperature_c":round(random.uniform(45,65),1),"shop":shop,"order":order,"currency":"SAR","status":status or random.choice(["assigned","out_for_delivery","delivered","delivered","delayed","failed","cancelled"]),"notes":random.choice(["","Hot bag used","Left at reception","Customer called","Delivered on time"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Burger Combo Meal")
    def generate_burger_combo_meal(self,shop=None,product=None,name=None,side=None,drink=None,price=None,combo_date=None,status=None,overrides=None):
        """Generates a combo meal with burger, side, drink, price, cost, margin, VAT and total.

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
        Dictionary with keys: ``combo_id``, ``combo_code``, ``shop_id``, ``shop_name``, ``name``, ``burger_id``, ``burger_name``, ``side``, ``drink``, ``date``, ``a_la_carte_price``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``savings``, ``vat_percent``, ``vat_amount``, ``total``, ``upsize_option``, ``available``, ``shop``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Burger Combo Meal |
        """
        shop=shop or self.generate_burger_shop(); product=product or self.generate_burger_product(shop=shop); side=side or random.choice(shop.get("sides",["Fries"])); drink=drink or random.choice(shop.get("drinks",["Cola"])); name=name or f"{product.get('name')} Combo"; base=round(float(product.get("price",35.0))+float(shop.get("side_price",12.0))+float(shop.get("drink_price",9.0)),2); p=float(price) if price is not None else round(base*0.92,2); cost=round(float(product.get("cost_price",20.0))+float(shop.get("side_price",12.0))*0.35+float(shop.get("drink_price",9.0))*0.3,2); day=date.fromisoformat(str(combo_date)) if combo_date else self._date_from_days(0); vat=round(p*0.15,2)
        record={"combo_id":f"bgcm_{secrets.token_hex(4)}","combo_code":f"COMBO-{random.randint(1000,9999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"name":name,"burger_id":product.get("product_id"),"burger_name":product.get("name"),"side":side,"drink":drink,"date":day.isoformat(),"a_la_carte_price":base,"price":p,"cost_price":cost,"margin_amount":round(p-cost,2),"margin_percent":round((p-cost)/p*100.0,1) if p else 0.0,"savings":round(base-p,2),"vat_percent":15.0,"vat_amount":vat,"total":round(p+vat,2),"upsize_option":random.choice([True,True,False]),"available":random.choice([True,True,True,False]),"shop":shop,"product":product,"currency":"SAR","status":status or random.choice(["available","available","available","limited","sold_out"]),"notes":random.choice(["","Best value","Upsize available","Lunch special","Family combo"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Burger Catering Order")
    def generate_burger_catering_order(self,shop=None,customer=None,event_date=None,guests=None,per_guest=None,discount_percent=None,status=None,overrides=None):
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
        Dictionary with keys: ``catering_id``, ``catering_code``, ``shop_id``, ``customer_id``, ``customer_name``, ``date``, ``event_time``, ``delivery_address``, ``guests``, ``per_guest_price``, ``burgers_count``, ``sides_platters``, ``drinks_count``, ``servers_count``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``setup_included``, ``chafing_dishes``, ``halal_menu``, ``deposit``, ``shop``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Burger Catering Order |
        """
        shop=shop or self.generate_burger_shop(); customer=customer or self.generate_burger_customer(shop=shop,customer_type="Catering"); day=date.fromisoformat(str(event_date)) if event_date else self._date_from_days(0); count=int(guests) if guests is not None else random.randint(10,150); pp=float(per_guest) if per_guest is not None else round(float(shop.get("burger_base_price",35.0))*random.uniform(1.0,1.5),2); sub=round(count*pp,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=20 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"catering_id":f"bgcat_{secrets.token_hex(4)}","catering_code":f"CATER-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"event_time":random.choice(["11:00","12:00","13:00","17:00","18:00","19:00"]),"delivery_address":customer.get("address"),"guests":count,"per_guest_price":pp,"burgers_count":count,"sides_platters":max(1,count//10),"drinks_count":count,"servers_count":max(1,count//30),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"setup_included":random.choice([True,True,False]),"chafing_dishes":random.choice([True,True,False]),"halal_menu":True,"deposit":round((sub-disc+vat)*0.3,2),"shop":shop,"customer":customer,"currency":"SAR","status":status or random.choice(["enquiry","confirmed","confirmed","preparing","delivered","completed","cancelled"]),"notes":random.choice(["","Office lunch","School event","Setup included","Deposit received"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Burger Quality Check")
    def generate_burger_quality_check(self,shop=None,product=None,inspector=None,check_date=None,status=None,overrides=None):
        """Generates a burger quality check with temperature, defects, score, grade, passed and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``check_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``check_id``, ``check_code``, ``shop_id``, ``product_id``, ``product_name``, ``inspector_name``, ``date``, ``check_type``, ``patty_temperature_c``, ``weight_grams``, ``defects_count``, ``defects``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``batch_number``, ``shop``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Burger Quality Check |
        """
        shop=shop or self.generate_burger_shop(); product=product or self.generate_burger_product(shop=shop); inspector=inspector or self._person(); day=date.fromisoformat(str(check_date)) if check_date else self._date_from_days(0); temp=round(random.uniform(55,78),1); defects=random.randint(0,5); score=max(0,min(100,int(100-defects*8-max(0,65-temp)*2))); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); passed=score>=80 and defects<=2 and temp>=65
        record={"check_id":f"bqq_{secrets.token_hex(4)}","check_code":f"QC-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"product_id":product.get("product_id"),"product_name":product.get("name"),"inspector_name":inspector,"date":day.isoformat(),"check_type":random.choice(["Temperature","Presentation","Taste","Weight Check","Hygiene","Packaging","Patty Doneness"]),"patty_temperature_c":temp,"weight_grams":random.randint(80,260),"defects_count":defects,"defects":random.sample(["Undercooked","Dry patty","Soggy bun","Missing sauce","Cold side","Poor packaging"],k=min(defects,6)),"score":score,"grade":grade,"passed":passed,"corrective_action":"None" if passed else random.choice(["Re-grill patty","Replace bun","Add sauce","Re-package","Retrain chef"]),"batch_number":f"B-{random.randint(10000,99999)}","shop":shop,"product":product,"currency":"SAR","status":status or random.choice(["completed","completed","passed","failed"]),"notes":random.choice(["","Temp checked","Presentation approved","Chef retrained","Recheck next batch"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Burger Shop Invoice")
    def generate_burger_shop_invoice(self,shop=None,order=None,delivery=None,combo=None,catering_order=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled burger-shop invoice from orders, deliveries, combos and catering orders.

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
        | ${result}= | Generate Burger Shop Invoice |
        """
        shop=shop or self.generate_burger_shop(); items=[]
        if order:
            items.append({"description":f"Order: {order.get('burgers_count',0)} burger(s), {order.get('sides_count',0)} side(s), {order.get('drinks_count',0)} drink(s)","quantity":1,"unit_price":float(order.get("subtotal",0.0))})
            if float(order.get("delivery_fee",0.0) or 0.0)>0: items.append({"description":"Order delivery","quantity":1,"unit_price":float(order.get("delivery_fee",0.0))})
        if combo: items.append({"description":f"Combo: {combo.get('name','')}","quantity":1,"unit_price":float(combo.get("price",0.0))})
        if catering_order: items.append({"description":f"Catering order ({catering_order.get('guests',0)} guests)","quantity":1,"unit_price":float(catering_order.get("subtotal",0.0))})
        if delivery and not order: items.append({"description":f"Delivery ({delivery.get('distance_km',0)} km)","quantity":1,"unit_price":float(delivery.get("delivery_fee",0.0))})
        if not items: items.append({"description":"Burger shop order","quantity":1,"unit_price":float(shop.get("burger_base_price",35.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"bgi_{secrets.token_hex(4)}","invoice_number":f"INV-BGR-{random.randint(100000,999999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"shop":shop,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Order included","Combo included","Catering included"])}
        return self._merge_overrides(record,overrides)
