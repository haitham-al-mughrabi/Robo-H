import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class HoneyShopDataGenerator:
    """Robot Framework library for honey-shop test data: shops, beekeepers, customers, honey products, orders, deliveries, gift boxes, subscriptions, quality tests and invoices.

    Generators are dynamic, derive product margins, order totals from gram quantities and discounts, gift box totals, subscription renewals, quality grades and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${shop}= | Generate Honey Shop | city=Riyadh |
    | ${product}= | Generate Honey Product | honey_type=Sidr | weight_grams=500 |
    | ${order}= | Generate Honey Order | quantity_grams=1000 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    HONEY_TYPES=["Sidr","Acacia","Wildflower","Zahra","Blackseed","Mountain Honey","Clover","Eucalyptus","Citrus","Lavender","Manuka","Desert Thorn","Tamarisk","Comb Honey"]
    PACK_TYPES=["250g Jar","500g Jar","1kg Jar","2kg Tub","Gift Box","Squeeze Bottle","Comb Box","Bulk Bucket"]
    PLANS={"Monthly Honey Box":140.0,"Family Jar Box":260.0,"Raw Honey Club":380.0,"Kids Sweet Box":210.0,"Premium Sidr Box":520.0,"Corporate Gift Box":650.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    SHOPS=["Honey House","Al Noor Honey","Sidr Gold","Bee Natural","Golden Hive","Desert Bees","Pure Honey","Hive & Co"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(HoneyShopDataGenerator.NAMES)} {random.choice(HoneyShopDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,14)))
    @keyword("Get Honey Shop Types")
    def get_honey_shop_types(self):
        """Returns supported honey types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Honey Shop Types |
        """
        return list(self.HONEY_TYPES)
    @keyword("Get Honey Pack Types")
    def get_honey_pack_types(self):
        """Returns supported honey pack types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Honey Pack Types |
        """
        return list(self.PACK_TYPES)
    @keyword("Generate Honey Shop")
    def generate_honey_shop(self,name=None,city=None,status=None,overrides=None):
        """Generates a honey shop with beekeepers, products, services, certifications and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``shop_id``, ``shop_code``, ``name``, ``owner_name``, ``shop_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``branches_count``, ``beekeepers_count``, ``honey_types``, ``pack_types``, ``raw_honey``, ``organic_certified``, ``lab_tested``, ``halal_certified``, ``single_origin``, ``comb_honey``, ``honeycomb_products``, ``beekeeping_tours``, ``gift_boxes``, ``subscription_service``, ``corporate_gifts``, ``delivery_service``, ``honey_tasting``, ``opening_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Honey Shop |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.SHOPS)} {city}"
        record={"shop_id":f"hny_{secrets.token_hex(4)}","shop_code":f"HNY-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"shop_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"orders_{secrets.token_hex(3)}@honey.example.sa","website":f"https://www.honey_{secrets.token_hex(2)}.example.sa","branches_count":random.randint(1,10),"beekeepers_count":random.randint(2,30),"honey_types":random.sample(self.HONEY_TYPES,k=random.randint(6,11)),"pack_types":random.sample(self.PACK_TYPES,k=random.randint(4,8)),"raw_honey":random.choice([True,True,True]),"organic_certified":random.choice([True,True,False]),"lab_tested":True,"halal_certified":True,"single_origin":random.choice([True,True,False]),"comb_honey":random.choice([True,True,False]),"honeycomb_products":random.choice([True,False]),"beekeeping_tours":random.choice([True,False]),"gift_boxes":random.choice([True,True,False]),"subscription_service":random.choice([True,True,False]),"corporate_gifts":random.choice([True,True,False]),"delivery_service":random.choice([True,True,False]),"honey_tasting":random.choice([True,False]),"opening_hours":random.choice(["09:00-22:00","10:00-23:00","08:00-21:00","Sun-Thu 09:00-18:00"]),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1400),"currency":"SAR","status":status or random.choice(["open","open","busy","packing","maintenance","closed"]),"notes":random.choice(["","Raw honey","Lab tested","Gift boxes","Honey tasting"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Honey Beekeeper")
    def generate_honey_beekeeper(self,shop=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a beekeeper with specialty, certifications, experience, languages and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``beekeeper_id``, ``beekeeper_code``, ``shop_id``, ``shop_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``hives_count``, ``apiaries``, ``languages``, ``yearly_production_kg``, ``rating``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Honey Beekeeper |
        """
        shop=shop or self.generate_honey_shop(); name=name or self._person()
        record={"beekeeper_id":f"hnyb_{secrets.token_hex(4)}","beekeeper_code":f"BEE-{random.randint(10000,99999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@beekeeper.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Sidr Honey","Wildflower Honey","Acacia Honey","Mountain Honey","Comb Honey","Queen Breeding","Bee Health","Desert Beekeeping","Organic Honey"]),"certifications":random.sample(["Beekeeping Certificate","Organic Certification","Food Safety Level 2","HACCP","First Aid","Queen Rearing"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"hives_count":random.randint(10,600),"apiaries":[random.choice(["Al Qassim","Al Baha","Asir","Jazan","AlUla","Taif"]) for _ in range(random.randint(1,3))],"languages":random.sample(["Arabic","English","French","Hindi"],k=random.randint(1,3)),"yearly_production_kg":random.randint(200,8000),"rating":round(random.uniform(4.1,5.0),1),"shop":shop,"currency":"SAR","status":status or random.choice(["active","active","in_field","harvesting","training","inactive"]),"notes":random.choice(["","Sidr specialist","Organic practices","Mountain apiary","Queen breeder"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Honey Customer")
    def generate_honey_customer(self,shop=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates a honey customer with type, contact, preferences, history and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``shop_id``, ``name``, ``phone``, ``email``, ``customer_type``, ``city``, ``district``, ``address``, ``favorite_honey``, ``preferred_pack``, ``raw_only``, ``gift_buyer``, ``subscription_active``, ``delivery_preferred``, ``orders_count``, ``lifetime_spend``, ``loyalty_points``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Honey Customer |
        """
        shop=shop or self.generate_honey_shop(); name=name or self._person()
        record={"customer_id":f"hnycu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","shop_id":shop.get("shop_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","customer_type":customer_type or random.choice(["Individual","Family","Corporate","Hospitality","Restaurant","Clinic","Gift Buyer","Wholesaler"]),"city":shop.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","favorite_honey":random.choice(self.HONEY_TYPES),"preferred_pack":random.choice(self.PACK_TYPES),"raw_only":random.choice([True,False]),"gift_buyer":random.choice([True,False]),"subscription_active":random.choice([True,False]),"delivery_preferred":random.choice([True,True,False]),"orders_count":random.randint(1,120),"lifetime_spend":round(random.uniform(80,15000),2),"loyalty_points":random.randint(0,1500),"shop":shop,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Sidr lover","Corporate gifts","Bulk buyer","Raw honey only"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Honey Product")
    def generate_honey_product(self,shop=None,name=None,honey_type=None,pack_type=None,weight_grams=None,price_per_kg=None,overrides=None):
        """Generates a honey product with type, pack, weight, price, total price, cost, margin and shelf life.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``honey_type`` (default ``None``): Optional honey type override; a realistic value is chosen when omitted.
        - ``pack_type`` (default ``None``): Optional pack type override; a realistic value is chosen when omitted.
        - ``weight_grams`` (default ``None``): Optional weight grams value; the default or a generated value is used when omitted.
        - ``price_per_kg`` (default ``None``): Optional price per kg value; the default or a generated value is used when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``shop_id``, ``shop_name``, ``name``, ``honey_type``, ``pack_type``, ``weight_grams``, ``price_per_kg``, ``total_price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``origin``, ``color``, ``raw``, ``organic``, ``single_origin``, ``comb_honey``, ``harvest_season``, ``moisture_percent``, ``lab_tested``, ``halal_certified``, ``packaging``, ``storage_tip``, ``prepared_date``, ``expiry_date``, ``stock_jar``, ``available``, ``units_sold_weekly``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Honey Product |
        """
        shop=shop or self.generate_honey_shop(); htype=honey_type or random.choice(shop.get("honey_types",self.HONEY_TYPES)); pack=pack_type or random.choice(shop.get("pack_types",self.PACK_TYPES)); name=name or f"{htype} Honey {pack}"; weight=float(weight_grams) if weight_grams is not None else random.choice([250,500,1000,2000]); price=float(price_per_kg) if price_per_kg is not None else round(random.uniform(120,650),2); total=round(weight/1000.0*price,2); cost=round(total*random.uniform(0.4,0.68),2)
        record={"product_id":f"hnyp_{secrets.token_hex(4)}","sku":f"HNY-{random.randint(10000,99999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"name":name,"honey_type":htype,"pack_type":pack,"weight_grams":weight,"price_per_kg":price,"total_price":total,"cost_price":cost,"margin_amount":round(total-cost,2),"margin_percent":round((total-cost)/total*100.0,1) if total else 0.0,"origin":random.choice(["Al Qassim","Al Baha","Asir","Jazan","AlUla","Taif","Hail","Tabuk"]),"color":random.choice(["Light Amber","Amber","Dark Amber","Golden","Creamy"]),"raw":random.choice([True,True,True,False]),"organic":random.choice([True,True,False]),"single_origin":random.choice([True,True,False]),"comb_honey":htype=="Comb Honey","harvest_season":random.choice(["Spring","Summer","Autumn","Winter","Year-round"]),"moisture_percent":round(random.uniform(14,19.5),1),"lab_tested":True,"halal_certified":True,"packaging":random.choice(["Glass Jar","Plastic Jar","Squeeze Bottle","Gift Box","Bucket","Comb Box"]),"storage_tip":random.choice(["Store at room temperature","Avoid direct sunlight","Keep airtight","Keep cool and dry"]),"prepared_date":self._date_from_days(0).isoformat(),"expiry_date":(self._date_from_days(0)+timedelta(days=random.choice([365,540,730]))).isoformat(),"stock_jar":random.randint(0,500),"available":random.choice([True,True,True,False]),"units_sold_weekly":random.randint(0,200),"shop":shop,"currency":"SAR","status":random.choice(["in_stock","in_stock","in_stock","low_stock","sold_out","seasonal"]),"notes":random.choice(["","Raw and unfiltered","Single origin","Best seller","New harvest"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Honey Order")
    def generate_honey_order(self,shop=None,product=None,customer=None,quantity_grams=None,order_date=None,status=None,overrides=None):
        """Generates a honey order with weight, subtotal, discount, delivery, VAT and total.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``quantity_grams`` (default ``None``): Optional quantity grams value; the default or a generated value is used when omitted.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``shop_id``, ``shop_name``, ``customer_id``, ``customer_name``, ``product_id``, ``product_name``, ``honey_type``, ``quantity_grams``, ``price_per_kg``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``delivery_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``pickup_date``, ``fulfillment``, ``gift_wrap``, ``gift_message``, ``payment_method``, ``paid``, ``shop``, ``product``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Honey Order |
        """
        shop=shop or self.generate_honey_shop(); product=product or self.generate_honey_product(shop=shop); customer=customer or self.generate_honey_customer(shop=shop); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); qty=float(quantity_grams) if quantity_grams is not None else random.choice([250,500,1000,2000]); price=float(product.get("price_per_kg",220.0)); sub=round(qty/1000.0*price,2); dp=12 if qty>=2000 else (8 if qty>=1000 else (5 if qty>=500 else 0)); disc=round(sub*dp/100.0,2); delivery=round(random.choice([0,10,15,20,25]),2); vat=round((sub-disc+delivery)*0.15,2)
        record={"order_id":f"hnyo_{secrets.token_hex(4)}","order_number":f"ORD-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"product_id":product.get("product_id"),"product_name":product.get("name"),"honey_type":product.get("honey_type"),"quantity_grams":qty,"price_per_kg":price,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"delivery_fee":delivery,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+delivery+vat,2),"order_date":day.isoformat(),"pickup_date":(day+timedelta(days=random.choice([0,1,1,2]))).isoformat(),"fulfillment":random.choice(["Pickup","Pickup","Delivery"]),"gift_wrap":random.choice([True,False]),"gift_message":"" if random.choice([True,False]) else random.choice(["With love","Get well soon","Enjoy","Best wishes"]),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"paid":random.choice([True,True,False]),"shop":shop,"product":product,"customer":customer,"currency":"SAR","status":status or random.choice(["placed","confirmed","packing","ready","completed","completed","cancelled"]),"notes":random.choice(["","Gift wrap","Call on arrival","Bulk order","Raw honey request"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Honey Delivery")
    def generate_honey_delivery(self,shop=None,order=None,driver=None,delivery_date=None,status=None,overrides=None):
        """Generates a honey delivery with driver, distance, timing, fee, tip and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``delivery_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``delivery_id``, ``delivery_code``, ``shop_id``, ``order_id``, ``order_number``, ``customer_id``, ``customer_name``, ``driver_name``, ``date``, ``distance_km``, ``vehicle``, ``estimated_minutes``, ``actual_minutes``, ``delivery_fee``, ``tip``, ``total_collected``, ``on_time``, ``fragile_handled``, ``sealed``, ``contactless``, ``temperature_c``, ``shop``, ``order``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Honey Delivery |
        """
        shop=shop or self.generate_honey_shop(); order=order or self.generate_honey_order(shop=shop); driver=driver or self._person(); day=date.fromisoformat(str(delivery_date)) if delivery_date else self._date_from_days(0); dist=round(random.uniform(1.0,35.0),1); fee=float(order.get("delivery_fee",15.0)); tip=round(random.choice([0,5,10,15,20]),2); est=random.randint(20,70); act=max(10,est+random.randint(-5,25))
        record={"delivery_id":f"hnyd_{secrets.token_hex(4)}","delivery_code":f"DLV-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"order_id":order.get("order_id"),"order_number":order.get("order_number"),"customer_id":order.get("customer_id"),"customer_name":order.get("customer_name"),"driver_name":driver,"date":day.isoformat(),"distance_km":dist,"vehicle":random.choice(["Van","Car","Motorbike","Bicycle"]),"estimated_minutes":est,"actual_minutes":act,"delivery_fee":fee,"tip":tip,"total_collected":round(fee+tip,2),"on_time":act<=est,"fragile_handled":random.choice([True,True,True,False]),"sealed":random.choice([True,True,True,False]),"contactless":random.choice([True,True,False]),"temperature_c":round(random.uniform(18,30),1),"shop":shop,"order":order,"currency":"SAR","status":status or random.choice(["assigned","out_for_delivery","delivered","delivered","delayed","failed","cancelled"]),"notes":random.choice(["","Handle with care","Left with security","Customer called","Delivered on time"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Honey Gift Box")
    def generate_honey_gift_box(self,shop=None,customer=None,name=None,jar_count=None,price=None,order_date=None,status=None,overrides=None):
        """Generates a honey gift box with jar count, packaging, price, cost, margin, VAT and total.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``jar_count`` (default ``None``): Optional number of jar items; randomized when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``gift_box_id``, ``box_code``, ``shop_id``, ``customer_id``, ``customer_name``, ``name``, ``jar_count``, ``honey_types``, ``total_weight_grams``, ``packaging``, ``wooden_spoon``, ``honey_dipper``, ``personalized_card``, ``ribbon``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``pickup_date``, ``payment_method``, ``paid``, ``shop``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Honey Gift Box |
        """
        shop=shop or self.generate_honey_shop(); customer=customer or self.generate_honey_customer(shop=shop); name=name or random.choice(["Sidr Gift Box","Raw Honey Collection","Family Gift Box","Corporate Gift Box","Ramadan Honey Box","Luxury Gift Box"]); count=int(jar_count) if jar_count is not None else random.randint(3,12); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); box=float(price) if price is not None else round(count*random.uniform(45,190),2); cost=round(box*random.uniform(0.45,0.7),2); vat=round(box*0.15,2)
        record={"gift_box_id":f"hnyg_{secrets.token_hex(4)}","box_code":f"BOX-{random.randint(10000,99999)}","shop_id":shop.get("shop_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"name":name,"jar_count":count,"honey_types":random.sample(self.HONEY_TYPES,k=min(count,len(self.HONEY_TYPES))),"total_weight_grams":count*random.choice([250,500,1000]),"packaging":random.choice(["Wooden Box","Gift Box","Metal Tin","Woven Basket","Cardboard Box","Luxury Case"]),"wooden_spoon":random.choice([True,True,False]),"honey_dipper":random.choice([True,True,False]),"personalized_card":random.choice([True,True,False]),"ribbon":random.choice([True,True,False]),"price":box,"cost_price":cost,"margin_amount":round(box-cost,2),"margin_percent":round((box-cost)/box*100.0,1) if box else 0.0,"vat_percent":15.0,"vat_amount":vat,"total":round(box+vat,2),"order_date":day.isoformat(),"pickup_date":(day+timedelta(days=random.choice([0,1,2]))).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"paid":random.choice([True,True,False]),"shop":shop,"customer":customer,"currency":"SAR","status":status or random.choice(["requested","confirmed","packing","ready","delivered","completed","cancelled"]),"notes":random.choice(["","Gift wrap","Corporate gift","Personalized card","Honey dipper included"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Honey Subscription")
    def generate_honey_subscription(self,shop=None,customer=None,plan=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a honey subscription with plan, monthly jars, discount, VAT, total and remaining deliveries.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``shop_id``, ``shop_name``, ``customer_id``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``deliveries_included``, ``deliveries_completed``, ``deliveries_remaining``, ``price_per_delivery``, ``jars_per_delivery``, ``honey_types_per_delivery``, ``total_honey_grams``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``delivery_day``, ``delivery_window``, ``pause_allowed``, ``auto_renew``, ``shop``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Honey Subscription |
        """
        shop=shop or self.generate_honey_shop(); customer=customer or self.generate_honey_customer(shop=shop); plan=plan if plan in self.PLANS else random.choice(list(self.PLANS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); price=float(self.PLANS[plan]); sub=round(price*dur,2); dp=15 if dur>=12 else (8 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"subscription_id":f"hnysub_{secrets.token_hex(4)}","subscription_number":f"SUB-{random.randint(100000,999999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"plan":plan,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"deliveries_included":dur,"deliveries_completed":random.randint(0,dur),"deliveries_remaining":0,"price_per_delivery":price,"jars_per_delivery":random.choice([2,3,4,6]),"honey_types_per_delivery":random.randint(1,4),"total_honey_grams":dur*random.choice([500,750,1000,1500]),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"delivery_day":random.choice(["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"]),"delivery_window":random.choice(["09:00-12:00","14:00-17:00","17:00-20:00"]),"pause_allowed":random.choice([True,True,False]),"auto_renew":random.choice([True,False]),"shop":shop,"customer":customer,"currency":"SAR","status":status or random.choice(["active","active","paused","pending","expired","cancelled"]),"notes":random.choice(["","Monthly gift","Raw honey only","Gift packaging","Auto-renew enabled"])}
        record["deliveries_remaining"]=max(0,dur-int(record["deliveries_completed"]))
        return self._merge_overrides(record,overrides)
    @keyword("Generate Honey Quality Test")
    def generate_honey_quality_test(self,shop=None,product=None,inspector=None,test_date=None,status=None,overrides=None):
        """Generates a honey quality test with moisture, purity, defects, score, grade, passed and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``test_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``test_id``, ``test_code``, ``shop_id``, ``product_id``, ``product_name``, ``inspector_name``, ``date``, ``test_type``, ``moisture_percent``, ``purity_percent``, ``sucrose_percent``, ``hmf_mg_kg``, ``pollen_present``, ``defects_count``, ``defects``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``batch_number``, ``lab_name``, ``shop``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Honey Quality Test |
        """
        shop=shop or self.generate_honey_shop(); product=product or self.generate_honey_product(shop=shop); inspector=inspector or self._person(); day=date.fromisoformat(str(test_date)) if test_date else self._date_from_days(0); moisture=round(random.uniform(13.5,21),1); defects=random.randint(0,5); purity=round(random.uniform(92,100),1); score=max(0,min(100,int(100-defects*8-max(0,moisture-24)*2-max(0,100-purity)*1.5))); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); passed=score>=80 and defects<=2 and moisture<=20
        record={"test_id":f"hnyq_{secrets.token_hex(4)}","test_code":f"TEST-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","shop_id":shop.get("shop_id"),"product_id":product.get("product_id"),"product_name":product.get("name"),"inspector_name":inspector,"date":day.isoformat(),"test_type":random.choice(["Purity","Moisture","Sucrose","HMF","Pollen Analysis","Antibiotic Screen","Heavy Metals","Label Check"]),"moisture_percent":moisture,"purity_percent":purity,"sucrose_percent":round(random.uniform(0.1,4.5),2),"hmf_mg_kg":round(random.uniform(1,35),1),"pollen_present":random.choice([True,True,False]),"defects_count":defects,"defects":random.sample(["Crystallization","Foam","Fermentation smell","Poor seal","Label missing","Sediment"],k=min(defects,6)),"score":score,"grade":grade,"passed":passed,"corrective_action":"None" if passed else random.choice(["Re-filter batch","Reject batch","Retest","Add label warning","Notify beekeeper"]),"batch_number":f"B-{random.randint(10000,99999)}","lab_name":random.choice(["Accredited Food Lab","National Honey Lab","Private Testing Lab","Municipal Lab"]),"shop":shop,"product":product,"currency":"SAR","status":status or random.choice(["completed","completed","passed","failed"]),"notes":random.choice(["","Batch approved","Pollen confirmed","Moisture ok","Recheck next batch"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Honey Shop Invoice")
    def generate_honey_shop_invoice(self,shop=None,order=None,delivery=None,gift_box=None,subscription=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled honey shop invoice from orders, deliveries, gift boxes and subscriptions.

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
        | ${result}= | Generate Honey Shop Invoice |
        """
        shop=shop or self.generate_honey_shop(); items=[]
        if order:
            items.append({"description":f"{order.get('quantity_grams',0)} g {order.get('product_name','Honey')}","quantity":1,"unit_price":float(order.get("subtotal",0.0))})
            if float(order.get("delivery_fee",0.0) or 0.0)>0: items.append({"description":"Order delivery","quantity":1,"unit_price":float(order.get("delivery_fee",0.0))})
        if gift_box: items.append({"description":f"Gift box: {gift_box.get('name','')}","quantity":1,"unit_price":float(gift_box.get("price",0.0))})
        if subscription: items.append({"description":f"{subscription.get('plan','')} ({subscription.get('months',1)} months)","quantity":1,"unit_price":float(subscription.get("subtotal",0.0))})
        if delivery and not order: items.append({"description":f"Delivery ({delivery.get('distance_km',0)} km)","quantity":1,"unit_price":float(delivery.get("delivery_fee",0.0))})
        if not items: items.append({"description":"Honey shop order","quantity":1,"unit_price":150.0})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"hnyi_{secrets.token_hex(4)}","invoice_number":f"INV-HNY-{random.randint(100000,999999)}","shop_id":shop.get("shop_id"),"shop_name":shop.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"shop":shop,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Order included","Gift box included","Subscription included"])}
        return self._merge_overrides(record,overrides)
