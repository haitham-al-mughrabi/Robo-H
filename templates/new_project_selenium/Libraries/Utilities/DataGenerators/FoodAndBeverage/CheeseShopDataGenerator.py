import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class CheeseShopDataGenerator:
    """Robot Framework library for cheese-shop test data: shops, cheesemakers, customers, cheese products, orders, deliveries, gift boxes, subscriptions, quality tests and invoices.

    Generators are dynamic, derive product margins, order totals from gram quantities and discounts, gift box totals, subscription discounts, quality grades and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${shop}= | Generate Cheese Shop | city=Riyadh |
    | ${product}= | Generate Cheese Product | cheese_type=Cheddar | weight_grams=500 |
    | ${order}= | Generate Cheese Order | quantity_grams=1000 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    CHEESE_TYPES=["Cheddar","Gouda","Brie","Camembert","Feta","Mozzarella","Parmesan","Blue Cheese","Halloumi","Edam","Swiss","Goat Cheese","Cream Cheese","Roquefort"]
    PACK_TYPES=["200g Pack","250g Pack","500g Block","1kg Block","Wheel","Gift Box","Sliced Pack","Party Platter"]
    PLANS={"Monthly Cheese Box":180.0,"Family Cheese Box":320.0,"Artisan Cheese Box":450.0,"Grilled Cheese Box":240.0,"Premium Cheese Box":600.0,"Corporate Gift Box":750.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    SHOPS=["Cheese House","Al Noor Dairy","Curd & Co","Golden Cheese","Artisan Cheese","Crescent Cheese","Dairy Corner","Cheese Cellar"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(CheeseShopDataGenerator.NAMES)} {random.choice(CheeseShopDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,14)))
    @keyword("Get Cheese Types")
    def get_cheese_types(self):
        """Returns supported cheese types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cheese Types |
        """
        return list(self.CHEESE_TYPES)
    @keyword("Get Cheese Pack Types")
    def get_cheese_pack_types(self):
        """Returns supported cheese pack types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cheese Pack Types |
        """
        return list(self.PACK_TYPES)
    @keyword("Generate Cheese Shop")
    def generate_cheese_shop(self,name=None,city=None,status=None,overrides=None):
        """Generates a cheese shop with cheesemakers, products, services, certifications and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``shop_id``, ``shop_code``, ``name``, ``owner_name``, ``shop_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``branches_count``, ``cheesemakers_count``, ``cheese_types``, ``pack_types``, ``raw_milk_cheese``, ``pasteurized``, ``organic_options``, ``halal_certified``, ``haccp``, ``cold_chain``, ``cheese_tasting``, ``cheese_boards``, ``gift_boxes``, ``corporate_gifts``, ``subscription_service``, ``delivery_service``, ``workshops``, ``opening_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cheese Shop |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.SHOPS)} {city}"
        record={"shop_id":f"chs_{secrets.token_hex(4)}","shop_code":f"CHS-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"shop_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"orders_{secrets.token_hex(3)}@cheese.example.sa","website":f"https://www.cheese_{secrets.token_hex(2)}.example.sa","branches_count":random.randint(1,12),"cheesemakers_count":random.randint(2,25),"cheese_types":random.sample(self.CHEESE_TYPES,k=random.randint(6,11)),"pack_types":random.sample(self.PACK_TYPES,k=random.randint(4,8)),"raw_milk_cheese":random.choice([True,True,False]),"pasteurized":random.choice([True,True,True]),"organic_options":random.choice([True,True,False]),"halal_certified":True,"haccp":random.choice([True,True,False]),"cold_chain":True,"cheese_tasting":random.choice([True,False]),"cheese_boards":random.choice([True,True,False]),"gift_boxes":random.choice([True,True,False]),"corporate_gifts":random.choice([True,True,False]),"subscription_service":random.choice([True,True,False]),"delivery_service":random.choice([True,True,False]),"workshops":random.choice([True,False]),"opening_hours":random.choice(["09:00-22:00","10:00-23:00","08:00-21:00","Sun-Thu 09:00-18:00"]),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1400),"currency":"SAR","status":status or random.choice(["open","open","busy","packing","maintenance","closed"]),"notes":random.choice(["","Artisan cheese","Cheese boards","Lab tested","Gift boxes"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cheesemaker")
    def generate_cheesemaker(self,shop=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a cheesemaker with specialty, certifications, experience, languages and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``cheesemaker_id``, ``cheesemaker_code``, ``shop_id``, ``shop_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``cheese_varieties``, ``languages``, ``shift``, ``kg_per_week``, ``rating``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cheesemaker |
        """
        shop=shop or self.generate_cheese_shop(); name=name or self._person()
        record={"cheesemaker_id":f"chsm_{secrets.token_hex(4)}","cheesemaker_code":f"MAKER-{random.randint(10000,99999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@cheesemaker.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Cheddar","Gouda","Brie","Feta","Blue Cheese","Goat Cheese","Halloumi","Aged Cheese","Cream Cheese","Mozzarella"]),"certifications":random.sample(["Dairy Production","Food Safety Level 1","Food Safety Level 2","HACCP","Cheese Ripening","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"cheese_varieties":random.randint(1,12),"languages":random.sample(["Arabic","English","French","Dutch","Italian"],k=random.randint(1,3)),"shift":random.choice(["Morning","Afternoon","Evening","Rotating"]),"kg_per_week":random.randint(20,800),"rating":round(random.uniform(4.1,5.0),1),"shop":shop,"currency":"SAR","status":status or random.choice(["active","active","on_shift","aging","on_leave","inactive"]),"notes":random.choice(["","Aged cheese expert","Blue cheese specialist","Bilingual","Artisan maker"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cheese Customer")
    def generate_cheese_customer(self,shop=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates a cheese customer with type, contact, preferences, history and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``shop_id``, ``name``, ``phone``, ``email``, ``customer_type``, ``city``, ``district``, ``address``, ``favorite_cheese``, ``preferred_pack``, ``cheese_board_buyer``, ``gift_buyer``, ``subscription_active``, ``delivery_preferred``, ``orders_count``, ``lifetime_spend``, ``loyalty_points``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cheese Customer |
        """
        shop=shop or self.generate_cheese_shop(); name=name or self._person()
        record={"customer_id":f"chscu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","shop_id":shop.get("shop_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","customer_type":customer_type or random.choice(["Individual","Family","Corporate","Restaurant","Hotel","Caterer","Event Planner","Wholesaler"]),"city":shop.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","favorite_cheese":random.choice(self.CHEESE_TYPES),"preferred_pack":random.choice(self.PACK_TYPES),"cheese_board_buyer":random.choice([True,False]),"gift_buyer":random.choice([True,False]),"subscription_active":random.choice([True,False]),"delivery_preferred":random.choice([True,True,False]),"orders_count":random.randint(1,120),"lifetime_spend":round(random.uniform(80,18000),2),"loyalty_points":random.randint(0,1500),"shop":shop,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Cheese board fan","Corporate gifts","Restaurant account","Artisan cheese lover"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cheese Product")
    def generate_cheese_product(self,shop=None,name=None,cheese_type=None,pack_type=None,weight_grams=None,price_per_kg=None,overrides=None):
        """Generates a cheese product with type, pack, weight, price, total price, cost, margin and expiry.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``cheese_type`` (default ``None``): Optional cheese type override; a realistic value is chosen when omitted.
        - ``pack_type`` (default ``None``): Optional pack type override; a realistic value is chosen when omitted.
        - ``weight_grams`` (default ``None``): Optional weight grams value; the default or a generated value is used when omitted.
        - ``price_per_kg`` (default ``None``): Optional price per kg value; the default or a generated value is used when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``shop_id``, ``shop_name``, ``name``, ``cheese_type``, ``pack_type``, ``weight_grams``, ``price_per_kg``, ``total_price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``origin``, ``milk_type``, ``aging_months``, ``pasteurized``, ``organic``, ``raw_milk``, ``fat_percent``, ``moisture_percent``, ``intensity``, ``rind``, ``pairings``, ``storage``, ``shelf_life_days``, ``prepared_date``, ``expiry_date``, ``stock_blocks``, ``available``, ``units_sold_weekly``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cheese Product |
        """
        shop=shop or self.generate_cheese_shop(); ctype=cheese_type or random.choice(shop.get("cheese_types",self.CHEESE_TYPES)); pack=pack_type or random.choice(shop.get("pack_types",self.PACK_TYPES)); name=name or f"{ctype} {pack}"; weight=float(weight_grams) if weight_grams is not None else random.choice([200,250,500,1000]); price=float(price_per_kg) if price_per_kg is not None else round(random.uniform(70,360),2); total=round(weight/1000.0*price,2); cost=round(total*random.uniform(0.4,0.68),2)
        record={"product_id":f"chsp_{secrets.token_hex(4)}","sku":f"CHS-{random.randint(10000,99999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"name":name,"cheese_type":ctype,"pack_type":pack,"weight_grams":weight,"price_per_kg":price,"total_price":total,"cost_price":cost,"margin_amount":round(total-cost,2),"margin_percent":round((total-cost)/total*100.0,1) if total else 0.0,"origin":random.choice(["Local Dairy","Netherlands","France","Italy","Switzerland","Greece","Spain","UK"]),"milk_type":random.choice(["Cow","Goat","Sheep","Buffalo","Mixed"]),"aging_months":random.choice([0,1,2,3,6,12,18,24]),"pasteurized":random.choice([True,True,True,False]),"organic":random.choice([True,True,False]),"raw_milk":random.choice([True,False]),"fat_percent":round(random.uniform(15,38),1),"moisture_percent":round(random.uniform(30,55),1),"intensity":random.choice(["Mild","Medium","Strong","Very Strong"]),"rind":random.choice(["Wax","Natural","Foil","None","Herbs"]),"pairings":random.sample(["Crackers","Grapes","Olives","Honey","Dates","Nuts","Bread"],k=random.randint(1,4)),"storage":random.choice(["Refrigerated","Cool Dry Place","Refrigerated 2-6C"]),"shelf_life_days":random.choice([14,21,30,60,90,180]),"prepared_date":self._date_from_days(0).isoformat(),"expiry_date":(self._date_from_days(0)+timedelta(days=random.choice([14,21,30,60,90,180]))).isoformat(),"stock_blocks":random.randint(0,150),"available":random.choice([True,True,True,False]),"units_sold_weekly":random.randint(0,200),"shop":shop,"currency":"SAR","status":random.choice(["in_stock","in_stock","in_stock","low_stock","sold_out","seasonal"]),"notes":random.choice(["","Aged cheese","Perfect for boards","Best seller","New arrival"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cheese Order")
    def generate_cheese_order(self,shop=None,product=None,customer=None,quantity_grams=None,order_date=None,status=None,overrides=None):
        """Generates a cheese order with weight, subtotal, discount, delivery, VAT and total.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``quantity_grams`` (default ``None``): Optional quantity grams value; the default or a generated value is used when omitted.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``shop_id``, ``shop_name``, ``customer_id``, ``customer_name``, ``product_id``, ``product_name``, ``cheese_type``, ``quantity_grams``, ``price_per_kg``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``delivery_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``pickup_date``, ``fulfillment``, ``sliced``, ``vacuum_packed``, ``gift_box``, ``payment_method``, ``paid``, ``shop``, ``product``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cheese Order |
        """
        shop=shop or self.generate_cheese_shop(); product=product or self.generate_cheese_product(shop=shop); customer=customer or self.generate_cheese_customer(shop=shop); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); qty=float(quantity_grams) if quantity_grams is not None else random.choice([250,500,1000,2000]); price=float(product.get("price_per_kg",120.0)); sub=round(qty/1000.0*price,2); dp=12 if qty>=2000 else (8 if qty>=1000 else (5 if qty>=500 else 0)); disc=round(sub*dp/100.0,2); delivery=round(random.choice([0,10,15,20,25]),2); vat=round((sub-disc+delivery)*0.15,2)
        record={"order_id":f"chso_{secrets.token_hex(4)}","order_number":f"ORD-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"product_id":product.get("product_id"),"product_name":product.get("name"),"cheese_type":product.get("cheese_type"),"quantity_grams":qty,"price_per_kg":price,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"delivery_fee":delivery,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+delivery+vat,2),"order_date":day.isoformat(),"pickup_date":(day+timedelta(days=random.choice([0,1,1,2]))).isoformat(),"fulfillment":random.choice(["Pickup","Pickup","Delivery"]),"sliced":random.choice([True,False]),"vacuum_packed":random.choice([True,True,False]),"gift_box":random.choice([True,False]),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"paid":random.choice([True,True,False]),"shop":shop,"product":product,"customer":customer,"currency":"SAR","status":status or random.choice(["placed","confirmed","packing","ready","completed","completed","cancelled"]),"notes":random.choice(["","Keep refrigerated","Sliced for order","Gift box requested","Call on arrival"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cheese Delivery")
    def generate_cheese_delivery(self,shop=None,order=None,driver=None,delivery_date=None,status=None,overrides=None):
        """Generates a cheese delivery with driver, distance, timing, temperature, fee, tip and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``delivery_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``delivery_id``, ``delivery_code``, ``shop_id``, ``order_id``, ``order_number``, ``customer_id``, ``customer_name``, ``driver_name``, ``date``, ``distance_km``, ``vehicle``, ``estimated_minutes``, ``actual_minutes``, ``delivery_fee``, ``tip``, ``total_collected``, ``on_time``, ``cold_chain_maintained``, ``temperature_c``, ``sealed``, ``contactless``, ``shop``, ``order``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cheese Delivery |
        """
        shop=shop or self.generate_cheese_shop(); order=order or self.generate_cheese_order(shop=shop); driver=driver or self._person(); day=date.fromisoformat(str(delivery_date)) if delivery_date else self._date_from_days(0); dist=round(random.uniform(1.0,35.0),1); fee=float(order.get("delivery_fee",15.0)); tip=round(random.choice([0,5,10,15,20]),2); est=random.randint(20,70); act=max(10,est+random.randint(-5,25))
        record={"delivery_id":f"chsd_{secrets.token_hex(4)}","delivery_code":f"DLV-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"order_id":order.get("order_id"),"order_number":order.get("order_number"),"customer_id":order.get("customer_id"),"customer_name":order.get("customer_name"),"driver_name":driver,"date":day.isoformat(),"distance_km":dist,"vehicle":random.choice(["Refrigerated Van","Van","Car","Motorbike"]),"estimated_minutes":est,"actual_minutes":act,"delivery_fee":fee,"tip":tip,"total_collected":round(fee+tip,2),"on_time":act<=est,"cold_chain_maintained":random.choice([True,True,True,False]),"temperature_c":round(random.uniform(2,6),1),"sealed":random.choice([True,True,True,False]),"contactless":random.choice([True,True,False]),"shop":shop,"order":order,"currency":"SAR","status":status or random.choice(["assigned","out_for_delivery","delivered","delivered","delayed","failed","cancelled"]),"notes":random.choice(["","Keep refrigerated","Left with security","Customer called","Delivered on time"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cheese Gift Box")
    def generate_cheese_gift_box(self,shop=None,customer=None,name=None,cheese_count=None,price=None,order_date=None,status=None,overrides=None):
        """Generates a cheese gift box with cheese count, packaging, price, cost, margin, VAT and total.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``cheese_count`` (default ``None``): Optional number of cheese items; randomized when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``gift_box_id``, ``box_code``, ``shop_id``, ``customer_id``, ``customer_name``, ``name``, ``cheese_count``, ``cheese_types``, ``total_weight_grams``, ``packaging``, ``cheese_knife``, ``serving_board``, ``personalized_card``, ``ribbon``, ``crackers_included``, ``honey_pot_included``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``pickup_date``, ``payment_method``, ``paid``, ``shop``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cheese Gift Box |
        """
        shop=shop or self.generate_cheese_shop(); customer=customer or self.generate_cheese_customer(shop=shop); name=name or random.choice(["Artisan Cheese Box","Cheese Lovers Box","Family Gift Box","Corporate Gift Box","Ramadan Cheese Box","Luxury Cheese Box"]); count=int(cheese_count) if cheese_count is not None else random.randint(3,12); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); box=float(price) if price is not None else round(count*random.uniform(35,160),2); cost=round(box*random.uniform(0.45,0.7),2); vat=round(box*0.15,2)
        record={"gift_box_id":f"chsg_{secrets.token_hex(4)}","box_code":f"BOX-{random.randint(10000,99999)}","shop_id":shop.get("shop_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"name":name,"cheese_count":count,"cheese_types":random.sample(self.CHEESE_TYPES,k=min(count,len(self.CHEESE_TYPES))),"total_weight_grams":count*random.choice([150,200,250,500]),"packaging":random.choice(["Wooden Box","Gift Box","Cool Box","Woven Basket","Cardboard Box","Luxury Case"]),"cheese_knife":random.choice([True,True,False]),"serving_board":random.choice([True,True,False]),"personalized_card":random.choice([True,True,False]),"ribbon":random.choice([True,True,False]),"crackers_included":random.choice([True,True,False]),"honey_pot_included":random.choice([True,False]),"price":box,"cost_price":cost,"margin_amount":round(box-cost,2),"margin_percent":round((box-cost)/box*100.0,1) if box else 0.0,"vat_percent":15.0,"vat_amount":vat,"total":round(box+vat,2),"order_date":day.isoformat(),"pickup_date":(day+timedelta(days=random.choice([0,1,2]))).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"paid":random.choice([True,True,False]),"shop":shop,"customer":customer,"currency":"SAR","status":status or random.choice(["requested","confirmed","packing","ready","delivered","completed","cancelled"]),"notes":random.choice(["","Gift wrap","Corporate gift","Personalized card","Serving board included"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cheese Subscription")
    def generate_cheese_subscription(self,shop=None,customer=None,plan=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a cheese subscription with plan, monthly boxes, discount, VAT, total and remaining deliveries.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``shop_id``, ``shop_name``, ``customer_id``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``deliveries_included``, ``deliveries_completed``, ``deliveries_remaining``, ``price_per_delivery``, ``cheeses_per_delivery``, ``cheese_types_per_delivery``, ``total_weight_grams``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``delivery_day``, ``delivery_window``, ``pause_allowed``, ``auto_renew``, ``shop``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cheese Subscription |
        """
        shop=shop or self.generate_cheese_shop(); customer=customer or self.generate_cheese_customer(shop=shop); plan=plan if plan in self.PLANS else random.choice(list(self.PLANS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); price=float(self.PLANS[plan]); sub=round(price*dur,2); dp=15 if dur>=12 else (8 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"subscription_id":f"chssub_{secrets.token_hex(4)}","subscription_number":f"SUB-{random.randint(100000,999999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"plan":plan,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"deliveries_included":dur,"deliveries_completed":random.randint(0,dur),"deliveries_remaining":0,"price_per_delivery":price,"cheeses_per_delivery":random.choice([3,4,5,6]),"cheese_types_per_delivery":random.randint(1,4),"total_weight_grams":dur*random.choice([500,750,1000,1500]),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"delivery_day":random.choice(["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"]),"delivery_window":random.choice(["09:00-12:00","14:00-17:00","17:00-20:00"]),"pause_allowed":random.choice([True,True,False]),"auto_renew":random.choice([True,False]),"shop":shop,"customer":customer,"currency":"SAR","status":status or random.choice(["active","active","paused","pending","expired","cancelled"]),"notes":random.choice(["","Monthly cheese box","Gift packaging","Cold-chain delivery","Auto-renew enabled"])}
        record["deliveries_remaining"]=max(0,dur-int(record["deliveries_completed"]))
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cheese Quality Test")
    def generate_cheese_quality_test(self,shop=None,product=None,inspector=None,test_date=None,status=None,overrides=None):
        """Generates a cheese quality test with moisture, fat, defects, score, grade, passed and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``test_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``test_id``, ``test_code``, ``shop_id``, ``product_id``, ``product_name``, ``inspector_name``, ``date``, ``test_type``, ``moisture_percent``, ``fat_percent``, ``salt_percent``, ``ph_level``, ``defects_count``, ``defects``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``batch_number``, ``lab_name``, ``shop``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cheese Quality Test |
        """
        shop=shop or self.generate_cheese_shop(); product=product or self.generate_cheese_product(shop=shop); inspector=inspector or self._person(); day=date.fromisoformat(str(test_date)) if test_date else self._date_from_days(0); moisture=round(random.uniform(30,58),1); defects=random.randint(0,5); score=max(0,min(100,int(100-defects*8-max(0,moisture-55)*3))); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); passed=score>=80 and defects<=2 and moisture<=55
        record={"test_id":f"chsq_{secrets.token_hex(4)}","test_code":f"TEST-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"product_id":product.get("product_id"),"product_name":product.get("name"),"inspector_name":inspector,"date":day.isoformat(),"test_type":random.choice(["Moisture","Fat Content","Microbiology","Salt Level","Ripeness","Antibiotic Screen","Label Check","Sensory"]),"moisture_percent":moisture,"fat_percent":round(random.uniform(15,38),1),"salt_percent":round(random.uniform(0.5,2.5),2),"ph_level":round(random.uniform(4.8,6.5),2),"defects_count":defects,"defects":random.sample(["Off smell","Uneven rind","Mold spot","Cracked block","Poor seal","Label missing"],k=min(defects,6)),"score":score,"grade":grade,"passed":passed,"corrective_action":"None" if passed else random.choice(["Reject batch","Re-test","Trim rind","Re-package","Notify maker"]),"batch_number":f"B-{random.randint(10000,99999)}","lab_name":random.choice(["Accredited Food Lab","National Dairy Lab","Private Testing Lab","Municipal Lab"]),"shop":shop,"product":product,"currency":"SAR","status":status or random.choice(["completed","completed","passed","failed"]),"notes":random.choice(["","Batch approved","Sensory passed","Cold chain verified","Recheck next batch"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cheese Shop Invoice")
    def generate_cheese_shop_invoice(self,shop=None,order=None,delivery=None,gift_box=None,subscription=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled cheese shop invoice from orders, deliveries, gift boxes and subscriptions.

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
        | ${result}= | Generate Cheese Shop Invoice |
        """
        shop=shop or self.generate_cheese_shop(); items=[]
        if order:
            items.append({"description":f"{order.get('quantity_grams',0)} g {order.get('product_name','Cheese')}","quantity":1,"unit_price":float(order.get("subtotal",0.0))})
            if float(order.get("delivery_fee",0.0) or 0.0)>0: items.append({"description":"Order delivery","quantity":1,"unit_price":float(order.get("delivery_fee",0.0))})
        if gift_box: items.append({"description":f"Gift box: {gift_box.get('name','')}","quantity":1,"unit_price":float(gift_box.get("price",0.0))})
        if subscription: items.append({"description":f"{subscription.get('plan','')} ({subscription.get('months',1)} months)","quantity":1,"unit_price":float(subscription.get("subtotal",0.0))})
        if delivery and not order: items.append({"description":f"Delivery ({delivery.get('distance_km',0)} km)","quantity":1,"unit_price":float(delivery.get("delivery_fee",0.0))})
        if not items: items.append({"description":"Cheese shop order","quantity":1,"unit_price":120.0})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"chsi_{secrets.token_hex(4)}","invoice_number":f"INV-CHS-{random.randint(100000,999999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"shop":shop,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Order included","Gift box included","Subscription included"])}
        return self._merge_overrides(record,overrides)
