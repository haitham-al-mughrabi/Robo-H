import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class DatesShopDataGenerator:
    """Robot Framework library for date-shop test data: shops, suppliers, customers, date products, orders, deliveries, gift boxes, subscriptions, quality inspections and invoices.

    Generators are dynamic, derive product prices, margins, order weights, subscription totals, inspection grades and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${shop}= | Generate Dates Shop | city=Riyadh |
    | ${product}= | Generate Date Product | variety=Ajwa | weight_grams=1000 |
    | ${order}= | Generate Dates Order | quantity_kg=2 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    VARIETIES=["Ajwa","Sukkari","Khalas","Medjool","Deglet Noor","Safawi","Rutab","Barhi","Nabtat Ali","Khudri","Segae","Raziz"]
    PACK_TYPES=["250g Box","500g Box","1kg Box","2kg Box","5kg Carton","Gift Box","Vacuum Pack","Loose"]
    PLANS={"Weekly Dates Box":180.0,"Family Dates Box":340.0,"Premium Ajwa Box":620.0,"Ramadan Dates Box":450.0,"Healthy Snack Box":220.0,"Corporate Gift Box":780.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    SHOPS=["Al Noor Dates","Saudi Dates House","Ajwa Palace","Desert Dates","Palm Harvest","Golden Dates","Madinah Dates","Oasis Dates"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(DatesShopDataGenerator.NAMES)} {random.choice(DatesShopDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,14)))
    @keyword("Get Dates Shop Date Varieties")
    def get_dates_shop_date_varieties(self):
        """Returns supported date varieties.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Dates Shop Date Varieties |
        """
        return list(self.VARIETIES)
    @keyword("Get Dates Shop Pack Types")
    def get_dates_shop_pack_types(self):
        """Returns supported date pack types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Dates Shop Pack Types |
        """
        return list(self.PACK_TYPES)
    @keyword("Generate Dates Shop")
    def generate_dates_shop(self,name=None,city=None,status=None,overrides=None):
        """Generates a date shop with varieties, packs, cold storage, services and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``shop_id``, ``shop_code``, ``name``, ``owner_name``, ``shop_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``branches_count``, ``cold_rooms_count``, ``varieties``, ``pack_types``, ``origins``, ``harvest_year``, ``organic_options``, ``gift_boxes``, ``vacuum_packing``, ``custom_packaging``, ``delivery_service``, ``wholesale``, ``export_service``, ``lab_testing``, ``halal_certified``, ``haccp``, ``delivery_radius_km``, ``opening_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dates Shop |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.SHOPS)} {city}"
        record={"shop_id":f"dts_{secrets.token_hex(4)}","shop_code":f"DTS-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"shop_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"orders_{secrets.token_hex(3)}@dates.example.sa","website":f"https://www.dates_{secrets.token_hex(2)}.example.sa","branches_count":random.randint(1,20),"cold_rooms_count":random.randint(1,8),"varieties":random.sample(self.VARIETIES,k=random.randint(6,11)),"pack_types":random.sample(self.PACK_TYPES,k=random.randint(4,7)),"origins":random.sample(["Madinah","AlUla","Qassim","AlAhsa","Taif","Tabuk","Local Farm"],k=random.randint(2,4)),"harvest_year":self._now().year,"organic_options":random.choice([True,True,False]),"gift_boxes":random.choice([True,True,True,False]),"vacuum_packing":random.choice([True,True,False]),"custom_packaging":random.choice([True,False]),"delivery_service":random.choice([True,True,False]),"wholesale":random.choice([True,True,False]),"export_service":random.choice([True,False]),"lab_testing":random.choice([True,True,False]),"halal_certified":True,"haccp":random.choice([True,True,False]),"delivery_radius_km":random.randint(3,80),"opening_hours":random.choice(["08:00-23:00","09:00-22:00","07:00-00:00","24 hours"]),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1400),"currency":"SAR","status":status or random.choice(["open","open","busy","packing","maintenance","closed"]),"notes":random.choice(["","Premium Ajwa","Gift boxes","Lab tested","Wholesale pricing"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dates Supplier")
    def generate_dates_supplier(self,shop=None,name=None,category=None,status=None,overrides=None):
        """Generates a date supplier with category, varieties, lead time, quality rating and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``supplier_id``, ``supplier_code``, ``shop_id``, ``name``, ``contact_person``, ``email``, ``phone``, ``category``, ``varieties_supplied``, ``city``, ``lead_time_days``, ``minimum_order_kg``, ``payment_terms``, ``delivery_fee``, ``cold_chain``, ``quality_rating``, ``on_time_delivery_percent``, ``contract_expiry``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dates Supplier |
        """
        shop=shop or self.generate_dates_shop(); name=name or random.choice(["Madinah Palm Farms","AlUla Dates Co","Qassim Harvest","AlAhsa Palm Grove","Taif Dates","Local Farmers Coop"])
        record={"supplier_id":f"dtss_{secrets.token_hex(4)}","supplier_code":f"SUPP-{random.randint(1000,9999)}","shop_id":shop.get("shop_id"),"name":name,"contact_person":self._person(),"email":f"orders_{secrets.token_hex(3)}@supplier.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","category":category or random.choice(["Farm","Packing House","Cold Storage","Organic","Wholesale","Gift Packaging","Export"]),"varieties_supplied":random.sample(self.VARIETIES,k=random.randint(2,5)),"city":random.choice(self.CITIES),"lead_time_days":random.randint(1,14),"minimum_order_kg":random.randint(20,500),"payment_terms":random.choice(["Cash","Net 7","Net 15","Net 30","Net 45"]),"delivery_fee":round(random.uniform(0,300),2),"cold_chain":random.choice([True,True,False]),"quality_rating":round(random.uniform(3.8,5.0),1),"on_time_delivery_percent":round(random.uniform(78,100),1),"contract_expiry":self._date_from_days(random.randint(30,540)).isoformat(),"shop":shop,"currency":"SAR","status":status or random.choice(["active","active","preferred","on_hold","inactive"]),"notes":random.choice(["","Reliable supplier","Madinah farm","Organic certified","Requires 2-day notice"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dates Customer")
    def generate_dates_customer(self,shop=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates a customer with type, contact, preferences, order history and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``shop_id``, ``name``, ``phone``, ``email``, ``customer_type``, ``city``, ``district``, ``address``, ``favorite_variety``, ``preferred_pack``, ``preferred_weight_kg``, ``gift_buyer``, ``delivery_preferred``, ``orders_count``, ``lifetime_spend``, ``loyalty_points``, ``subscription_active``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dates Customer |
        """
        shop=shop or self.generate_dates_shop(); name=name or self._person()
        record={"customer_id":f"dtcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","shop_id":shop.get("shop_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","customer_type":customer_type or random.choice(["Individual","Individual","Family","Corporate","Hotel","Caterer","Wholesale","Exporter"]),"city":shop.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","favorite_variety":random.choice(self.VARIETIES),"preferred_pack":random.choice(self.PACK_TYPES),"preferred_weight_kg":random.choice([0.5,1.0,2.0,5.0]),"gift_buyer":random.choice([True,False]),"delivery_preferred":random.choice([True,True,False]),"orders_count":random.randint(1,250),"lifetime_spend":round(random.uniform(50,20000),2),"loyalty_points":random.randint(0,1500),"subscription_active":random.choice([True,False]),"shop":shop,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Prefers Ajwa","Gift boxes","Corporate account","Ramadan orders"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Date Product")
    def generate_date_product(self,shop=None,name=None,variety=None,pack_type=None,weight_grams=None,price_per_kg=None,overrides=None):
        """Generates a date product with variety, pack, weight, price, total price, cost, margin and shelf life.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``variety`` (default ``None``): Optional variety value; the default or a generated value is used when omitted.
        - ``pack_type`` (default ``None``): Optional pack type override; a realistic value is chosen when omitted.
        - ``weight_grams`` (default ``None``): Optional weight grams value; the default or a generated value is used when omitted.
        - ``price_per_kg`` (default ``None``): Optional price per kg value; the default or a generated value is used when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``shop_id``, ``shop_name``, ``name``, ``variety``, ``pack_type``, ``weight_grams``, ``price_per_kg``, ``total_price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``origin``, ``harvest_year``, ``grade``, ``organic``, ``packaging``, ``storage``, ``shelf_life_months``, ``prepared_date``, ``expiry_date``, ``stock_kg``, ``available``, ``units_sold_weekly``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Date Product |
        """
        shop=shop or self.generate_dates_shop(); variety=variety or random.choice(shop.get("varieties",self.VARIETIES)); pack=pack_type or random.choice(shop.get("pack_types",self.PACK_TYPES)); name=name or f"{variety} {pack}"; weight=float(weight_grams) if weight_grams is not None else random.choice([250,500,1000,2000,5000]); price=float(price_per_kg) if price_per_kg is not None else round(random.uniform(35,160) if variety in ("Ajwa","Medjool","Sukkari") else random.uniform(20,85),2); total=round(weight/1000.0*price,2); cost=round(total*random.uniform(0.55,0.78),2)
        record={"product_id":f"dtp_{secrets.token_hex(4)}","sku":f"DTS-{random.randint(10000,99999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"name":name,"variety":variety,"pack_type":pack,"weight_grams":weight,"price_per_kg":price,"total_price":total,"cost_price":cost,"margin_amount":round(total-cost,2),"margin_percent":round((total-cost)/total*100.0,1) if total else 0.0,"origin":random.choice(shop.get("origins",["Madinah","AlUla","Qassim","AlAhsa"])),"harvest_year":random.choice([self._now().year,self._now().year,self._now().year-1]),"grade":random.choice(["Premium","Premium","Grade A","Grade B","Standard"]),"organic":random.choice([True,True,False]),"packaging":random.choice(["Cardboard Box","Gift Box","Vacuum Pack","Plastic Container","Wooden Box"]),"storage":random.choice(["Room Temperature","Cool Dry Place","Refrigerated 2-8C","Frozen -18C"]),"shelf_life_months":random.choice([6,9,12,18,24]),"prepared_date":self._date_from_days(0).isoformat(),"expiry_date":(self._date_from_days(0)+timedelta(days=30*random.choice([6,9,12,18,24]))).isoformat(),"stock_kg":round(random.uniform(0,80),2),"available":random.choice([True,True,True,False]),"units_sold_weekly":random.randint(0,250),"shop":shop,"currency":"SAR","status":random.choice(["in_stock","in_stock","in_stock","low_stock","sold_out","seasonal"]),"notes":random.choice(["","Premium grade","Gift pack","Vacuum packed","Best seller"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dates Order")
    def generate_dates_order(self,shop=None,product=None,customer=None,quantity_kg=None,order_date=None,status=None,overrides=None):
        """Generates a dates order with weight, subtotal, discount, delivery, VAT and total.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``quantity_kg`` (default ``None``): Optional quantity kg value; the default or a generated value is used when omitted.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``shop_id``, ``shop_name``, ``customer_id``, ``customer_name``, ``product_id``, ``product_name``, ``variety``, ``pack_type``, ``quantity_kg``, ``price_per_kg``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``delivery_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``pickup_date``, ``fulfillment``, ``gift_wrap``, ``payment_method``, ``paid``, ``shop``, ``product``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dates Order |
        """
        shop=shop or self.generate_dates_shop(); product=product or self.generate_date_product(shop=shop); customer=customer or self.generate_dates_customer(shop=shop); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); qty=float(quantity_kg) if quantity_kg is not None else round(random.uniform(0.5,10.0),2); price=float(product.get("price_per_kg",55.0)); sub=round(qty*price,2); dp=10 if qty>=5 else (5 if qty>=2 else 0); disc=round(sub*dp/100.0,2); delivery=round(random.choice([0,10,15,20,25]),2); vat=round((sub-disc+delivery)*0.15,2)
        record={"order_id":f"dto_{secrets.token_hex(4)}","order_number":f"ORD-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"product_id":product.get("product_id"),"product_name":product.get("name"),"variety":product.get("variety"),"pack_type":product.get("pack_type"),"quantity_kg":qty,"price_per_kg":price,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"delivery_fee":delivery,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+delivery+vat,2),"order_date":day.isoformat(),"pickup_date":(day+timedelta(days=random.choice([0,1,1,2]))).isoformat(),"fulfillment":random.choice(["Pickup","Pickup","Delivery"]),"gift_wrap":random.choice([True,False]),"payment_method":random.choice(["Card","Apple Pay","Cash","Bank Transfer"]),"paid":random.choice([True,True,False]),"shop":shop,"product":product,"customer":customer,"currency":"SAR","status":status or random.choice(["placed","confirmed","packed","ready","completed","completed","cancelled"]),"notes":random.choice(["","Gift wrap requested","Vacuum packed","Call on arrival","Ramadan order"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dates Delivery")
    def generate_dates_delivery(self,shop=None,order=None,driver=None,delivery_date=None,status=None,overrides=None):
        """Generates a dates delivery with driver, distance, cold-chain check, fee, tip and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``delivery_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``delivery_id``, ``delivery_code``, ``shop_id``, ``order_id``, ``order_number``, ``customer_id``, ``customer_name``, ``driver_name``, ``date``, ``distance_km``, ``vehicle``, ``estimated_minutes``, ``actual_minutes``, ``delivery_fee``, ``tip``, ``total_collected``, ``on_time``, ``temperature_c``, ``temperature_ok``, ``contactless``, ``shop``, ``order``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dates Delivery |
        """
        shop=shop or self.generate_dates_shop(); order=order or self.generate_dates_order(shop=shop); driver=driver or self._person(); day=date.fromisoformat(str(delivery_date)) if delivery_date else self._date_from_days(0); dist=round(random.uniform(1.0,30.0),1); fee=float(order.get("delivery_fee",15.0)); tip=round(random.choice([0,5,10,15]),2); est=random.randint(20,60); act=max(10,est+random.randint(-5,20))
        record={"delivery_id":f"dtd_{secrets.token_hex(4)}","delivery_code":f"DLV-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"order_id":order.get("order_id"),"order_number":order.get("order_number"),"customer_id":order.get("customer_id"),"customer_name":order.get("customer_name"),"driver_name":driver,"date":day.isoformat(),"distance_km":dist,"vehicle":random.choice(["Van","Motorbike","Car","Pickup"]),"estimated_minutes":est,"actual_minutes":act,"delivery_fee":fee,"tip":tip,"total_collected":round(fee+tip,2),"on_time":act<=est,"temperature_c":round(random.uniform(15,30),1),"temperature_ok":random.choice([True,True,True,False]),"contactless":random.choice([True,True,False]),"shop":shop,"order":order,"currency":"SAR","status":status or random.choice(["assigned","out_for_delivery","delivered","delivered","delayed","failed","cancelled"]),"notes":random.choice(["","Keep cool","Left with security","Customer called","Delivered on time"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dates Gift Box")
    def generate_dates_gift_box(self,shop=None,customer=None,name=None,varieties_count=None,price=None,order_date=None,status=None,overrides=None):
        """Generates a dates gift box with varieties, weight, price, cost, margin, VAT and total.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``varieties_count`` (default ``None``): Optional number of varieties items; randomized when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``gift_box_id``, ``box_code``, ``shop_id``, ``customer_id``, ``customer_name``, ``name``, ``varieties_count``, ``varieties``, ``total_weight_grams``, ``packaging``, ``personalized_card``, ``gift_wrap``, ``includes_dallah``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``pickup_date``, ``payment_method``, ``paid``, ``shop``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dates Gift Box |
        """
        shop=shop or self.generate_dates_shop(); customer=customer or self.generate_dates_customer(shop=shop); name=name or random.choice(["Royal Dates Gift Box","Ramadan Gift Box","Premium Ajwa Box","Corporate Gift Box","Heritage Dates Box","Wedding Favors"]); count=int(varieties_count) if varieties_count is not None else random.randint(2,6); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); box=float(price) if price is not None else round(count*random.uniform(70,180),2); cost=round(box*random.uniform(0.45,0.7),2); vat=round(box*0.15,2)
        record={"gift_box_id":f"dtg_{secrets.token_hex(4)}","box_code":f"BOX-{random.randint(10000,99999)}","shop_id":shop.get("shop_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"name":name,"varieties_count":count,"varieties":random.sample(self.VARIETIES,k=min(count,len(self.VARIETIES))),"total_weight_grams":count*random.choice([250,500,750,1000]),"packaging":random.choice(["Wooden Box","Luxury Gift Box","Metal Tin","Leather Box","Cardboard Gift Box"]),"personalized_card":random.choice([True,True,False]),"gift_wrap":random.choice([True,True,False]),"includes_dallah":random.choice([True,False]),"price":box,"cost_price":cost,"margin_amount":round(box-cost,2),"margin_percent":round((box-cost)/box*100.0,1) if box else 0.0,"vat_percent":15.0,"vat_amount":vat,"total":round(box+vat,2),"order_date":day.isoformat(),"pickup_date":(day+timedelta(days=random.choice([0,1,2]))).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"paid":random.choice([True,True,False]),"shop":shop,"customer":customer,"currency":"SAR","status":status or random.choice(["requested","confirmed","packing","ready","delivered","completed","cancelled"]),"notes":random.choice(["","Gift wrap","Corporate gift","Wedding favors","Personalized card"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dates Subscription")
    def generate_dates_subscription(self,shop=None,customer=None,plan=None,weeks=None,start_date=None,status=None,overrides=None):
        """Generates a dates subscription with plan, weekly boxes, discount, VAT, total and remaining boxes.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``shop_id``, ``shop_name``, ``customer_id``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``weeks``, ``boxes_included``, ``boxes_delivered``, ``boxes_remaining``, ``price_per_box``, ``weight_per_box_kg``, ``varieties_per_box``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``delivery_day``, ``delivery_window``, ``pause_allowed``, ``auto_renew``, ``shop``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dates Subscription |
        """
        shop=shop or self.generate_dates_shop(); customer=customer or self.generate_dates_customer(shop=shop); plan=plan if plan in self.PLANS else random.choice(list(self.PLANS.keys())); dur=int(weeks) if weeks is not None else random.choice([2,4,8,12,16]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); price=float(self.PLANS[plan]); sub=round(price*dur,2); dp=15 if dur>=12 else (10 if dur>=8 else (5 if dur>=4 else 0)); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"subscription_id":f"dtsub_{secrets.token_hex(4)}","subscription_number":f"SUB-{random.randint(100000,999999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"plan":plan,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*7)).isoformat(),"weeks":dur,"boxes_included":dur,"boxes_delivered":random.randint(0,dur),"boxes_remaining":0,"price_per_box":price,"weight_per_box_kg":random.choice([1.0,1.5,2.0,3.0,5.0]),"varieties_per_box":random.randint(2,5),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"delivery_day":random.choice(["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"]),"delivery_window":random.choice(["09:00-12:00","14:00-17:00","17:00-20:00"]),"pause_allowed":random.choice([True,True,False]),"auto_renew":random.choice([True,False]),"shop":shop,"customer":customer,"currency":"SAR","status":status or random.choice(["active","active","paused","pending","expired","cancelled"]),"notes":random.choice(["","No Ajwa","Gift box packaging","Ramadan schedule","Auto-renew enabled"])}
        record["boxes_remaining"]=max(0,dur-int(record["boxes_delivered"]))
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dates Quality Inspection")
    def generate_dates_quality_inspection(self,shop=None,product=None,inspector=None,inspection_date=None,status=None,overrides=None):
        """Generates a dates quality inspection with moisture, sugar, defects, score, grade, passed and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``shop_id``, ``product_id``, ``product_name``, ``inspector_name``, ``date``, ``inspection_type``, ``moisture_percent``, ``sugar_percent``, ``defects_count``, ``defect_types``, ``pesticide_ok``, ``microbio_ok``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``batch_number``, ``shop``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dates Quality Inspection |
        """
        shop=shop or self.generate_dates_shop(); product=product or self.generate_date_product(shop=shop); inspector=inspector or self._person(); day=date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0); moisture=round(random.uniform(10,25),1); sugar=round(random.uniform(60,82),1); defects=random.randint(0,6); score=max(0,min(100,int(100-defects*6-max(0,moisture-20)*3))); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); passed=score>=80 and moisture<=20 and defects<=2
        record={"inspection_id":f"dtqi_{secrets.token_hex(4)}","inspection_code":f"QI-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"product_id":product.get("product_id"),"product_name":product.get("name"),"inspector_name":inspector,"date":day.isoformat(),"inspection_type":random.choice(["Incoming","Batch Release","Supplier Audit","Moisture","Pest Check","Export Check"]),"moisture_percent":moisture,"sugar_percent":sugar,"defects_count":defects,"defect_types":random.sample(["Cracked skin","Mold","Insect damage","Foreign matter","Fermentation","Dry skin"],k=min(defects,6)),"pesticide_ok":random.choice([True,True,True,False]),"microbio_ok":random.choice([True,True,True,False]),"score":score,"grade":grade,"passed":passed,"corrective_action":"None" if passed else random.choice(["Re-dry batch","Sort defects","Reject batch","Retest","Notify supplier"]),"batch_number":f"B-{random.randint(10000,99999)}","shop":shop,"product":product,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Lab report filed","Batch approved","Supplier notified","Recheck in 2 weeks"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dates Shop Invoice")
    def generate_dates_shop_invoice(self,shop=None,order=None,delivery=None,gift_box=None,subscription=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled dates shop invoice from orders, deliveries, gift boxes and subscriptions.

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
        | ${result}= | Generate Dates Shop Invoice |
        """
        shop=shop or self.generate_dates_shop(); items=[]
        if order:
            items.append({"description":f"{order.get('quantity_kg',0)} kg {order.get('product_name','Dates')}","quantity":1,"unit_price":float(order.get("subtotal",0.0))})
            if float(order.get("delivery_fee",0.0) or 0.0)>0: items.append({"description":"Order delivery","quantity":1,"unit_price":float(order.get("delivery_fee",0.0))})
        if gift_box: items.append({"description":f"Gift box: {gift_box.get('name','')}","quantity":1,"unit_price":float(gift_box.get("price",0.0))})
        if subscription: items.append({"description":f"{subscription.get('plan','')} ({subscription.get('weeks',1)} weeks)","quantity":1,"unit_price":float(subscription.get("subtotal",0.0))})
        if delivery and not order: items.append({"description":f"Delivery ({delivery.get('distance_km',0)} km)","quantity":1,"unit_price":float(delivery.get("delivery_fee",0.0))})
        if not items: items.append({"description":"Dates shop order","quantity":1,"unit_price":100.0})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"dti_{secrets.token_hex(4)}","invoice_number":f"INV-DTS-{random.randint(100000,999999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Bank Transfer"]),"shop":shop,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Order included","Gift box included","Subscription included"])}
        return self._merge_overrides(record,overrides)
