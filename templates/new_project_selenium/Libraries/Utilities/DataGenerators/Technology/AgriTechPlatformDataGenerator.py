import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class AgriTechPlatformDataGenerator:
    """Robot Framework library for agritech-platform test data: platforms, consultants, customers, farms, crop plans, sensor readings, subscriptions, yield forecasts, quality inspections and invoices.

    Generators are dynamic, derive crop plan totals, sensor alerts, subscription discounts, yield and profit forecasts, inspection grades, and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${platform}= | Generate AgriTech Platform | city=Riyadh |
    | ${farm}= | Generate AgriTech Farm | area_hectares=50 | crop_type=Wheat |
    | ${forecast}= | Generate AgriTech Yield Forecast | area_hectares=50 | yield_per_hectare=6 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    MODULES=["Farm Mapping","Crop Planning","Irrigation Control","Soil Monitoring","Weather Alerts","Yield Forecasting","Pest Detection","Sensor Network","Harvest Tracking","Traceability","Farm Accounting","Supply Chain"]
    PLANS={"Starter":499.0,"Growth":1299.0,"Professional":2799.0,"Enterprise":5999.0,"Hectare Add-on":799.0,"Sensor Add-on":899.0}
    CROP_TYPES=["Wheat","Dates","Tomato","Cucumber","Potato","Citrus","Olives","Alfalfa","Corn","Strawberry","Grapes","Barley"]
    SOIL_TYPES=["Sandy","Loam","Clay","Silt","Sandy Loam","Clay Loam","Chalky","Peaty"]
    IRRIGATION=["Drip","Sprinkler","Pivot","Flood","Subsurface","Manual"]
    SENSOR_TYPES=["Soil Moisture","Soil Temperature","Air Temperature","Humidity","Rainfall","pH","EC","Light","CO2"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    PLATFORMS=["AgriNova","Al Noor AgriTech","FarmBridge","CropIQ","Crescent Agri","Falcon Farms","Oasis Agri","BrightHarvest"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(AgriTechPlatformDataGenerator.NAMES)} {random.choice(AgriTechPlatformDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get AgriTech Modules")
    def get_agritech_modules(self):
        """Returns supported agritech platform modules.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get AgriTech Modules |
        """
        return list(self.MODULES)
    @keyword("Get AgriTech Plans")
    def get_agritech_plans(self):
        """Returns supported agritech subscription plans.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get AgriTech Plans |
        """
        return list(self.PLANS.keys())
    @keyword("Generate AgriTech Platform")
    def generate_agritech_platform(self,name=None,city=None,status=None,overrides=None):
        """Generates an agritech platform with modules, plans, features, integrations and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``platform_id``, ``platform_code``, ``name``, ``founder_name``, ``ceo_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``employees_count``, ``customers_count``, ``modules``, ``plans``, ``languages``, ``crop_types``, ``sensor_support``, ``irrigation_control``, ``weather_alerts``, ``yield_forecast``, ``pest_detection``, ``traceability``, ``farm_accounting``, ``mobile_app``, ``api_access``, ``currency``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate AgriTech Platform |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.PLATFORMS)} {city}"
        record={"platform_id":f"atp_{secrets.token_hex(4)}","platform_code":f"AGR-{city[:3].upper()}-{random.randint(10,99)}","name":name,"founder_name":self._person(),"ceo_name":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Financial District'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"support_{secrets.token_hex(3)}@agritech.example.sa","website":f"https://www.agritech_{secrets.token_hex(2)}.example.sa","employees_count":random.randint(5,350),"customers_count":random.randint(10,1800),"modules":random.sample(self.MODULES,k=random.randint(6,11)),"plans":list(self.PLANS.keys()),"languages":random.sample(["Arabic","English","French","Urdu"],k=random.randint(1,3)),"crop_types":random.sample(self.CROP_TYPES,k=random.randint(5,9)),"sensor_support":random.choice([True,True,True]),"irrigation_control":random.choice([True,True,False]),"weather_alerts":random.choice([True,True,True]),"yield_forecast":random.choice([True,True,False]),"pest_detection":random.choice([True,True,False]),"traceability":random.choice([True,True,False]),"farm_accounting":random.choice([True,True,False]),"mobile_app":random.choice([True,True,False]),"api_access":random.choice([True,True,False]),"currency":"SAR","rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1500),"status":status or random.choice(["active","active","growing","maintenance","inactive"]),"notes":random.choice(["","Sensor network","Yield forecasting","Irrigation control","Traceability"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate AgriTech Consultant")
    def generate_agritech_consultant(self,platform=None,name=None,specialty=None,status=None,overrides=None):
        """Generates an agritech consultant with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultant_id``, ``consultant_code``, ``platform_id``, ``platform_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``farms_supported``, ``languages``, ``hourly_rate``, ``rating``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate AgriTech Consultant |
        """
        platform=platform or self.generate_agritech_platform(); name=name or self._person()
        record={"consultant_id":f"atco_{secrets.token_hex(4)}","consultant_code":f"CONS-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@consultant.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Crop Planning","Irrigation","Soil Health","Precision Agriculture","Yield Forecasting","Pest Management","Farm Analytics","Sustainability"]),"certifications":random.sample(["Agronomy","Precision Agriculture","Irrigation Design","Crop Protection","Farm Management","GIS"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"farms_supported":random.randint(5,250),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(150,650),2),"rating":round(random.uniform(4.1,5.0),1),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","on_field","on_leave","training","inactive"]),"notes":random.choice(["","Irrigation expert","Bilingual","Yield specialist","Soil health"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate AgriTech Customer")
    def generate_agritech_customer(self,platform=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates an agritech customer with business details, farm count, hectares, spend and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``platform_id``, ``platform_name``, ``name``, ``contact_name``, ``contact_email``, ``phone``, ``customer_type``, ``city``, ``district``, ``address``, ``farms_count``, ``total_hectares``, ``monthly_spend``, ``sensors_count``, ``crop_types``, ``irrigation_types``, ``sensors_enabled``, ``irrigation_enabled``, ``yield_forecast_enabled``, ``traceability_enabled``, ``onboarding_complete``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate AgriTech Customer |
        """
        platform=platform or self.generate_agritech_platform(); name=name or random.choice(["Al Noor Farms","Saudi Agri Group","Gulf Harvest","Crescent Farms","Falcon Agriculture","Oasis Growers","Cedar Farms","Green Valley Farms"])+" "+self._person(); farms=random.randint(1,40); hectares=round(random.uniform(10,5000),1)
        record={"customer_id":f"atcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"contact_name":self._person(),"contact_email":f"farm_{secrets.token_hex(3)}@customer.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","customer_type":customer_type or random.choice(["Farm","Cooperative","Agribusiness","Greenhouse","Orchard","Research","Government","Livestock"]),"city":random.choice(self.CITIES),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","farms_count":farms,"total_hectares":hectares,"monthly_spend":round(random.uniform(2000,80000),2),"sensors_count":random.randint(5,1500),"crop_types":random.sample(self.CROP_TYPES,k=random.randint(2,5)),"irrigation_types":random.sample(self.IRRIGATION,k=random.randint(1,3)),"sensors_enabled":random.choice([True,True,False]),"irrigation_enabled":random.choice([True,True,False]),"yield_forecast_enabled":random.choice([True,True,False]),"traceability_enabled":random.choice([True,True,False]),"onboarding_complete":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Large farm","Sensor rollout","Yield forecasting","Irrigation automation"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate AgriTech Farm")
    def generate_agritech_farm(self,platform=None,customer=None,name=None,crop_type=None,area_hectares=None,fields_count=None,irrigation=None,soil_type=None,expected_yield_tons=None,status=None,overrides=None):
        """Generates an agritech farm with area, fields, crop, irrigation, soil, sensors and expected yield.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``crop_type`` (default ``None``): Optional crop type override; a realistic value is chosen when omitted.
        - ``area_hectares`` (default ``None``): Optional area hectares value; the default or a generated value is used when omitted.
        - ``fields_count`` (default ``None``): Optional number of fields items; randomized when omitted.
        - ``irrigation`` (default ``None``): Optional irrigation value; the default or a generated value is used when omitted.
        - ``soil_type`` (default ``None``): Optional soil type override; a realistic value is chosen when omitted.
        - ``expected_yield_tons`` (default ``None``): Expected yield tons used for comparison.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``farm_id``, ``farm_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``name``, ``crop_type``, ``city``, ``area_hectares``, ``fields_count``, ``average_field_hectares``, ``irrigation``, ``soil_type``, ``soil_ph``, ``organic_matter_percent``, ``water_source``, ``sensors_count``, ``expected_yield_tons``, ``expected_yield_per_hectare``, ``harvest_window``, ``organic_certified``, ``platform``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate AgriTech Farm |
        """
        platform=platform or self.generate_agritech_platform(); customer=customer or self.generate_agritech_customer(platform=platform); crop=crop_type or random.choice(platform.get("crop_types",self.CROP_TYPES)); area=float(area_hectares) if area_hectares is not None else round(random.uniform(5,500),1); fields=int(fields_count) if fields_count is not None else max(1,int(area/random.uniform(5,40))); irr=irrigation or random.choice(self.IRRIGATION); soil=soil_type or random.choice(self.SOIL_TYPES); yield_per=round(random.uniform(2,18),1); expected=float(expected_yield_tons) if expected_yield_tons is not None else round(area*yield_per,1)
        record={"farm_id":f"atf_{secrets.token_hex(4)}","farm_code":f"FARM-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"name":name or f"{random.choice(['Oasis','Crescent','Falcon','Green','Prime','Royal'])} {crop} Farm","crop_type":crop,"city":customer.get("city",random.choice(self.CITIES)),"area_hectares":area,"fields_count":fields,"average_field_hectares":round(area/fields,1) if fields else 0.0,"irrigation":irr,"soil_type":soil,"soil_ph":round(random.uniform(5.5,8.2),1),"organic_matter_percent":round(random.uniform(0.5,4.5),1),"water_source":random.choice(["Well","River","Reservoir","Desalinated","Municipal"]),"sensors_count":random.randint(1,80),"expected_yield_tons":expected,"expected_yield_per_hectare":round(expected/area,1) if area else 0.0,"harvest_window":random.choice(["Spring","Summer","Autumn","Winter","Year-round"]),"organic_certified":random.choice([True,False]),"platform":platform,"customer":customer,"currency":"SAR","status":status or random.choice(["active","active","active","planting","growing","harvesting","fallow","inactive"]),"notes":random.choice(["","Drip irrigated","Sensor network active","High yield","Organic certified"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate AgriTech Crop Plan")
    def generate_agritech_crop_plan(self,platform=None,farm=None,crop_type=None,planting_date=None,harvest_date=None,seed_cost=None,fertilizer_cost=None,labor_cost=None,discount_percent=None,status=None,overrides=None):
        """Generates a crop plan with dates, costs, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``crop_type`` (default ``None``): Optional crop type override; a realistic value is chosen when omitted.
        - ``planting_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``harvest_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``seed_cost`` (default ``None``): Optional seed cost override; calculated when omitted.
        - ``fertilizer_cost`` (default ``None``): Optional fertilizer cost override; calculated when omitted.
        - ``labor_cost`` (default ``None``): Optional labor cost override; calculated when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``platform_id``, ``farm_id``, ``farm_name``, ``customer_id``, ``crop_type``, ``planting_date``, ``harvest_date``, ``growing_days``, ``area_hectares``, ``seed_cost``, ``fertilizer_cost``, ``labor_cost``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``irrigation_schedule``, ``fertilizer_plan``, ``expected_harvest_tons``, ``platform``, ``farm``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate AgriTech Crop Plan |
        """
        platform=platform or self.generate_agritech_platform(); farm=farm or self.generate_agritech_farm(platform=platform); crop=crop_type or farm.get("crop_type",random.choice(self.CROP_TYPES)); day=date.fromisoformat(str(planting_date)) if planting_date else self._date_from_days(0); harvest=date.fromisoformat(str(harvest_date)) if harvest_date else day+timedelta(days=random.choice([90,120,150,180])); seed=float(seed_cost) if seed_cost is not None else round(float(farm.get("area_hectares",10.0))*random.uniform(80,250),2); fert=float(fertilizer_cost) if fertilizer_cost is not None else round(float(farm.get("area_hectares",10.0))*random.uniform(100,300),2); labor=float(labor_cost) if labor_cost is not None else round(float(farm.get("area_hectares",10.0))*random.uniform(150,450),2); sub=round(seed+fert+labor,2); dp=float(discount_percent) if discount_percent is not None else (5 if float(farm.get("area_hectares",0) or 0)>=50 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"plan_id":f"atcp_{secrets.token_hex(4)}","plan_code":f"PLAN-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"farm_id":farm.get("farm_id"),"farm_name":farm.get("name"),"customer_id":farm.get("customer_id"),"crop_type":crop,"planting_date":day.isoformat(),"harvest_date":harvest.isoformat(),"growing_days":(harvest-day).days,"area_hectares":farm.get("area_hectares"),"seed_cost":seed,"fertilizer_cost":fert,"labor_cost":labor,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"irrigation_schedule":random.choice(["Daily","Every 2 days","Twice weekly","Weekly","Sensor-based"]),"fertilizer_plan":random.choice(["Organic","NPK","Foliar","Slow Release","Integrated"]),"expected_harvest_tons":farm.get("expected_yield_tons"),"platform":platform,"farm":farm,"currency":"SAR","status":status or random.choice(["draft","planned","active","active","growing","harvested","cancelled"]),"notes":random.choice(["","Seed ordered","Fertilizer plan set","Irrigation scheduled","Harvest plan ready"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate AgriTech Sensor Reading")
    def generate_agritech_sensor_reading(self,platform=None,farm=None,sensor_type=None,reading_date=None,reading=None,unit=None,threshold=None,status=None,overrides=None):
        """Generates a sensor reading with value, threshold, alert flag, battery and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``sensor_type`` (default ``None``): Optional sensor type override; a realistic value is chosen when omitted.
        - ``reading_date`` (default ``None``): Optional reading date override (ISO date).
        - ``reading`` (default ``None``): Optional chemical reading dictionary used to link treatment fields.
        - ``unit`` (default ``None``): Optional storage unit dictionary used to link fields.
        - ``threshold`` (default ``None``): Optional threshold value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``reading_id``, ``reading_code``, ``platform_id``, ``farm_id``, ``farm_name``, ``customer_id``, ``sensor_type``, ``sensor_id``, ``date``, ``time``, ``reading``, ``unit``, ``threshold``, ``alert``, ``alert_level``, ``battery_percent``, ``signal_strength``, ``calibrated``, ``platform``, ``farm``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate AgriTech Sensor Reading |
        """
        platform=platform or self.generate_agritech_platform(); farm=farm or self.generate_agritech_farm(platform=platform); stype=sensor_type or random.choice(self.SENSOR_TYPES); day=date.fromisoformat(str(reading_date)) if reading_date else self._date_from_days(0); val=float(reading) if reading is not None else round(random.uniform(5,80),2); units={"Soil Moisture":"%","Soil Temperature":"C","Air Temperature":"C","Humidity":"%","Rainfall":"mm","pH":"pH","EC":"dS/m","Light":"lux","CO2":"ppm"}.get(stype,"unit"); threshold=float(threshold) if threshold is not None else round(random.uniform(20,70),1); alert=val<threshold if stype in ("Soil Moisture","Humidity","pH") else val>threshold; battery=random.randint(5,100)
        record={"reading_id":f"ats_{secrets.token_hex(4)}","reading_code":f"SNS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"farm_id":farm.get("farm_id"),"farm_name":farm.get("name"),"customer_id":farm.get("customer_id"),"sensor_type":stype,"sensor_id":f"SEN-{random.randint(1000,9999)}","date":day.isoformat(),"time":random.choice(["00:15","03:20","06:30","09:45","12:10","15:40","18:55","21:20"]),"reading":val,"unit":unit or units,"threshold":threshold,"alert":alert,"alert_level":"Warning" if alert else "Normal","battery_percent":battery,"signal_strength":random.choice(["Strong","Good","Weak"]),"calibrated":random.choice([True,True,False]),"platform":platform,"farm":farm,"currency":"SAR","status":status or random.choice(["active","active","normal","alert","offline"]),"notes":random.choice(["","Reading received","Threshold exceeded","Battery low","Sensor online"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate AgriTech Subscription")
    def generate_agritech_subscription(self,platform=None,customer_name=None,plan=None,months=None,hectares=None,start_date=None,status=None,overrides=None):
        """Generates an agritech subscription with plan, hectares, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``hectares`` (default ``None``): Optional hectares value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``platform_id``, ``platform_name``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``hectares``, ``price_per_month``, ``modules_included``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``onboarding_included``, ``support_level``, ``auto_renew``, ``paid``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate AgriTech Subscription |
        """
        platform=platform or self.generate_agritech_platform(); customer_name=customer_name or random.choice(["Al Noor Farms","Saudi Agri Group","Gulf Harvest","Crescent Farms","Falcon Agriculture","Oasis Growers","Cedar Farms"]); plan=plan if plan in self.PLANS else random.choice(list(self.PLANS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); area=float(hectares) if hectares is not None else random.choice([10,25,50,100,250,500]); price=float(self.PLANS[plan]); sub=round(price*(area/100.0 if plan in ("Hectare Add-on","Sensor Add-on") else 1)*dur/12.0,2); dp=15 if dur>=12 else (8 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"subscription_id":f"atsub_{secrets.token_hex(4)}","subscription_number":f"SUB-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"customer_name":customer_name,"plan":plan,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"hectares":area,"price_per_month":price,"modules_included":random.sample(platform.get("modules",self.MODULES),k=min(len(platform.get("modules",self.MODULES)),random.randint(5,9))),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"onboarding_included":True,"support_level":random.choice(["Standard","Priority","Dedicated"]),"auto_renew":random.choice([True,True,False]),"paid":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["trial","active","active","pending","paused","expired","cancelled"]),"notes":random.choice(["","Annual discount","Onboarding scheduled","Priority support","Renewal in 30 days"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate AgriTech Yield Forecast")
    def generate_agritech_yield_forecast(self,platform=None,farm=None,crop_type=None,forecast_date=None,area_hectares=None,yield_per_hectare=None,price_per_ton=None,cost_per_hectare=None,status=None,overrides=None):
        """Generates a yield forecast with total yield, revenue, cost, net profit and margin.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``crop_type`` (default ``None``): Optional crop type override; a realistic value is chosen when omitted.
        - ``forecast_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``area_hectares`` (default ``None``): Optional area hectares value; the default or a generated value is used when omitted.
        - ``yield_per_hectare`` (default ``None``): Optional yield per hectare value; the default or a generated value is used when omitted.
        - ``price_per_ton`` (default ``None``): Optional price per ton value; the default or a generated value is used when omitted.
        - ``cost_per_hectare`` (default ``None``): Optional cost per hectare value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``forecast_id``, ``forecast_code``, ``platform_id``, ``farm_id``, ``farm_name``, ``customer_id``, ``crop_type``, ``date``, ``area_hectares``, ``yield_per_hectare``, ``total_yield_tons``, ``price_per_ton``, ``gross_revenue``, ``cost_per_hectare``, ``total_cost``, ``net_profit``, ``profit_margin_percent``, ``profitable``, ``weather_risk``, ``confidence_percent``, ``platform``, ``farm``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate AgriTech Yield Forecast |
        """
        platform=platform or self.generate_agritech_platform(); farm=farm or self.generate_agritech_farm(platform=platform); crop=crop_type or farm.get("crop_type",random.choice(self.CROP_TYPES)); day=date.fromisoformat(str(forecast_date)) if forecast_date else self._date_from_days(0); area=float(area_hectares) if area_hectares is not None else float(farm.get("area_hectares",10.0) or 10.0); yph=float(yield_per_hectare) if yield_per_hectare is not None else round(random.uniform(2,16),1); price=float(price_per_ton) if price_per_ton is not None else round(random.uniform(800,4500),2); cph=float(cost_per_hectare) if cost_per_hectare is not None else round(random.uniform(1500,9000),2); total_yield=round(area*yph,2); revenue=round(total_yield*price,2); cost=round(area*cph,2); profit=round(revenue-cost,2); margin=round(profit/revenue*100.0,1) if revenue else 0.0
        record={"forecast_id":f"aty_{secrets.token_hex(4)}","forecast_code":f"YLD-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"farm_id":farm.get("farm_id"),"farm_name":farm.get("name"),"customer_id":farm.get("customer_id"),"crop_type":crop,"date":day.isoformat(),"area_hectares":area,"yield_per_hectare":yph,"total_yield_tons":total_yield,"price_per_ton":price,"gross_revenue":revenue,"cost_per_hectare":cph,"total_cost":cost,"net_profit":profit,"profit_margin_percent":margin,"profitable":profit>0,"weather_risk":random.choice(["Low","Medium","High"]),"confidence_percent":random.randint(65,95),"platform":platform,"farm":farm,"currency":"SAR","status":status or random.choice(["draft","calculated","calculated","reviewed","published"]),"notes":random.choice(["","Strong margin","Weather risk noted","Price forecast applied","Harvest plan updated"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate AgriTech Quality Inspection")
    def generate_agritech_quality_inspection(self,platform=None,farm=None,inspector=None,inspection_date=None,issues=None,status=None,overrides=None):
        """Generates a produce quality inspection with issues, score, grade, pass status, fee, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``issues`` (default ``None``): Optional issues value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``platform_id``, ``farm_id``, ``farm_name``, ``customer_id``, ``inspector_name``, ``date``, ``inspection_type``, ``crop_type``, ``sample_size_kg``, ``issues_found``, ``findings``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``platform``, ``farm``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate AgriTech Quality Inspection |
        """
        platform=platform or self.generate_agritech_platform(); farm=farm or self.generate_agritech_farm(platform=platform); inspector=inspector or self._person(); day=date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0); count=int(issues) if issues is not None else random.randint(0,8); score=max(0,100-count*random.randint(7,14)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(300,1500),2); vat=round(fee*0.15,2)
        record={"inspection_id":f"ati_{secrets.token_hex(4)}","inspection_code":f"QC-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"farm_id":farm.get("farm_id"),"farm_name":farm.get("name"),"customer_id":farm.get("customer_id"),"inspector_name":inspector,"date":day.isoformat(),"inspection_type":random.choice(["Harvest Quality","Pesticide Residue","Grade Check","Packaging","Organic Compliance","Traceability","Water Quality","Soil Test"]),"crop_type":farm.get("crop_type"),"sample_size_kg":round(random.uniform(1,20),1),"issues_found":count,"findings":random.sample(["Size variation","Discoloration","Pest damage","High moisture","Residue risk","Poor packaging","Foreign matter","Label mismatch"],k=min(count,8)),"score":score,"grade":grade,"passed":score>=80,"corrective_action":"None" if score>=80 else random.choice(["Sort produce","Improve packaging","Pest treatment","Reduce moisture","Re-test sample"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"platform":platform,"farm":farm,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Produce passed","Sorted batch","Pesticide test okay","Re-inspection advised"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate AgriTech Platform Invoice")
    def generate_agritech_platform_invoice(self,platform=None,subscription=None,crop_plan=None,quality_inspection=None,sensor_reading=None,yield_forecast=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled agritech invoice from subscriptions, crop plans, quality inspections, sensors and forecasts.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``crop_plan`` (default ``None``): Optional crop plan value; the default or a generated value is used when omitted.
        - ``quality_inspection`` (default ``None``): Optional quality inspection value; the default or a generated value is used when omitted.
        - ``sensor_reading`` (default ``None``): Optional sensor reading value; the default or a generated value is used when omitted.
        - ``yield_forecast`` (default ``None``): Optional yield forecast value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``platform_id``, ``platform_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``platform``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate AgriTech Platform Invoice |
        """
        platform=platform or self.generate_agritech_platform(); items=[]
        if subscription: items.append({"description":f"{subscription.get('plan','')} ({subscription.get('hectares',0)} ha, {subscription.get('months',1)} months)","quantity":1,"unit_price":float(subscription.get("subtotal",0.0))})
        if crop_plan: items.append({"description":f"Crop plan: {crop_plan.get('crop_type','')} on {crop_plan.get('farm_name','')}","quantity":1,"unit_price":float(crop_plan.get("subtotal",0.0))})
        if quality_inspection: items.append({"description":f"Quality inspection: {quality_inspection.get('inspection_type','')}","quantity":1,"unit_price":float(quality_inspection.get("fee",0.0))})
        if not items and sensor_reading: items.append({"description":f"Sensor service: {sensor_reading.get('sensor_type','')}","quantity":1,"unit_price":float(self.PLANS["Sensor Add-on"])})
        if not items and yield_forecast: items.append({"description":f"Yield forecast: {yield_forecast.get('crop_type','')}","quantity":1,"unit_price":float(self.PLANS["Growth"])})
        if not items: items.append({"description":"AgriTech platform subscription","quantity":1,"unit_price":float(self.PLANS["Starter"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"ati2_{secrets.token_hex(4)}","invoice_number":f"INV-AGR-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=15)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Online","Cheque"]),"platform":platform,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Subscription included","Crop plan included","Quality inspection included"])}
        return self._merge_overrides(record,overrides)
