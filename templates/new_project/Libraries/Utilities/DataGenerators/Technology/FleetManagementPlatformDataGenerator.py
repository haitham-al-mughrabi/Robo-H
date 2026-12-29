import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class FleetManagementPlatformDataGenerator:
    """Robot Framework library for fleet-management test data: platforms, managers, vehicles, drivers, trips, maintenance records, fuel logs, subscriptions, inspections and invoices.

    Generators are dynamic, derive trip fuel and total costs from distance and consumption, maintenance and fuel totals, subscription discounts, inspection grades and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${platform}= | Generate Fleet Platform | city=Riyadh |
    | ${trip}= | Generate Fleet Trip | distance_km=120 |
    | ${maintenance}= | Generate Fleet Maintenance Record | labor_hours=2 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    MODULES=["Vehicle Tracking","Driver Management","Trip Logs","Fuel Management","Maintenance","Insurance","Inspections","Route Planning","Alerts","Reports","Tire Management","Compliance"]
    PLANS={"Starter":199.0,"Growth":499.0,"Professional":999.0,"Enterprise":1999.0,"GPS Add-on":299.0,"Fuel Add-on":399.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    PLATFORMS=["FleetNova","Al Noor Fleet","TrackHub","RoutePro","FleetSphere","Crescent Fleet","Falcon Fleet","FleetLink"]
    VEHICLE_TYPES=["Sedan","SUV","Pickup","Van","Box Truck","Flatbed Truck","Bus","Refrigerated Truck","Motorcycle"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(FleetManagementPlatformDataGenerator.NAMES)} {random.choice(FleetManagementPlatformDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Fleet Platform Modules")
    def get_fleet_platform_modules(self):
        """Returns supported fleet platform modules.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Fleet Platform Modules |
        """
        return list(self.MODULES)
    @keyword("Get Fleet Plans")
    def get_fleet_plans(self):
        """Returns supported fleet platform subscription plans.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Fleet Plans |
        """
        return list(self.PLANS.keys())
    @keyword("Generate Fleet Platform")
    def generate_fleet_platform(self,name=None,city=None,status=None,overrides=None):
        """Generates a fleet management platform with modules, plans, features, integrations and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``platform_id``, ``platform_code``, ``name``, ``founder_name``, ``ceo_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``employees_count``, ``customers_count``, ``modules``, ``plans``, ``languages``, ``gps_tracking``, ``fuel_cards``, ``driver_mobile_app``, ``route_optimization``, ``maintenance_scheduling``, ``dashcam_support``, ``temperature_monitoring``, ``api_access``, ``alert_engine``, ``geofencing``, ``asset_tracking``, ``driver_scoring``, ``currency``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fleet Platform |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.PLATFORMS)} {city}"
        record={"platform_id":f"flp_{secrets.token_hex(4)}","platform_code":f"FLEET-{city[:3].upper()}-{random.randint(10,99)}","name":name,"founder_name":self._person(),"ceo_name":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Digital City'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"support_{secrets.token_hex(3)}@fleetplatform.example.sa","website":f"https://www.fleetplatform_{secrets.token_hex(2)}.example.sa","employees_count":random.randint(5,300),"customers_count":random.randint(10,2000),"modules":random.sample(self.MODULES,k=random.randint(5,10)),"plans":list(self.PLANS.keys()),"languages":random.sample(["Arabic","English","Urdu"],k=random.randint(1,3)),"gps_tracking":random.choice([True,True,True]),"fuel_cards":random.choice([True,True,False]),"driver_mobile_app":random.choice([True,True,False]),"route_optimization":random.choice([True,True,False]),"maintenance_scheduling":random.choice([True,True,False]),"dashcam_support":random.choice([True,True,False]),"temperature_monitoring":random.choice([True,True,False]),"api_access":random.choice([True,True,False]),"alert_engine":random.choice([True,True,False]),"geofencing":random.choice([True,True,False]),"asset_tracking":random.choice([True,True,False]),"driver_scoring":random.choice([True,True,False]),"currency":"SAR","rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1800),"status":status or random.choice(["active","active","growing","maintenance","inactive"]),"notes":random.choice(["","GPS tracking","Fuel cards","Driver app","Route optimization"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fleet Manager")
    def generate_fleet_manager(self,platform=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a fleet manager with specialty, certifications, experience, languages and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``manager_id``, ``manager_code``, ``platform_id``, ``platform_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``fleets_managed``, ``vehicles_managed``, ``languages``, ``monthly_salary``, ``rating``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fleet Manager |
        """
        platform=platform or self.generate_fleet_platform(); name=name or self._person()
        record={"manager_id":f"flmgr_{secrets.token_hex(4)}","manager_code":f"MGR-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@manager.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Fleet Operations","Maintenance","Fuel Management","Compliance","Driver Safety","Route Planning","Cost Control","Procurement","Insurance"]),"certifications":random.sample(["Fleet Management Certificate","Logistics Certification","Safety Management","First Aid","Fuel Systems","GPS Systems"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"fleets_managed":random.randint(1,30),"vehicles_managed":random.randint(5,500),"languages":random.sample(["Arabic","English","Urdu","Hindi","Tagalog"],k=random.randint(1,3)),"monthly_salary":round(random.uniform(8000,35000),2),"rating":round(random.uniform(4.1,5.0),1),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","on_site","on_leave","training","inactive"]),"notes":random.choice(["","Cost reduction expert","Compliance focused","Bilingual","Large fleet experience"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fleet Platform Vehicle")
    def generate_fleet_platform_vehicle(self,platform=None,plate_number=None,vehicle_type=None,status=None,overrides=None):
        """Generates a fleet vehicle with type, plate, odometer, fuel type, capacity and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``plate_number`` (default ``None``): Optional plate number value; the default or a generated value is used when omitted.
        - ``vehicle_type`` (default ``None``): Optional vehicle type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``vehicle_id``, ``vehicle_code``, ``platform_id``, ``plate_number``, ``vehicle_type``, ``make``, ``model``, ``year``, ``color``, ``fuel_type``, ``tank_capacity_liters``, ``fuel_consumption_l_per_100km``, ``odometer_km``, ``capacity_kg``, ``seats``, ``gps_installed``, ``dashcam_installed``, ``insurance_expiry``, ``registration_expiry``, ``last_maintenance_date``, ``next_maintenance_km``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fleet Platform Vehicle |
        """
        platform=platform or self.generate_fleet_platform(); vtype=vehicle_type or random.choice(self.VEHICLE_TYPES); plate=plate_number or f"{random.choice(['ABC','DEF','GHI','JKL','MNO'])}-{random.randint(1000,9999)}"; odometer=random.randint(100,250000)
        record={"vehicle_id":f"flv_{secrets.token_hex(4)}","vehicle_code":f"VEH-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"plate_number":plate,"vehicle_type":vtype,"make":random.choice(["Toyota","Ford","Nissan","Hyundai","Isuzu","Mercedes","MAN","Chevrolet"]),"model":random.choice(["Hilux","Land Cruiser","Camry","Navara","Accent","Sprinter","Boxer","F-150"]),"year":random.randint(2015,self._now().year),"color":random.choice(["White","White","Silver","Black","Blue","Red"]),"fuel_type":random.choice(["Petrol","Diesel","Hybrid","Electric"]),"tank_capacity_liters":random.choice([40,50,60,80,120,200]),"fuel_consumption_l_per_100km":round(random.uniform(6.0,22.0),1),"odometer_km":odometer,"capacity_kg":random.choice([500,1000,1500,3000,8000,15000]),"seats":random.choice([2,3,5,7,15,30]),"gps_installed":random.choice([True,True,True]),"dashcam_installed":random.choice([True,True,False]),"insurance_expiry":self._date_from_days(random.randint(10,365)).isoformat(),"registration_expiry":self._date_from_days(random.randint(10,365)).isoformat(),"last_maintenance_date":self._date_from_days(-random.randint(0,180)).isoformat(),"next_maintenance_km":odometer+random.randint(1000,15000),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","active","on_trip","maintenance","out_of_service"]),"notes":random.choice(["","GPS active","New vehicle","High mileage","Needs inspection"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fleet Driver")
    def generate_fleet_driver(self,platform=None,vehicle=None,name=None,license_class=None,status=None,overrides=None):
        """Generates a fleet driver with license, experience, safety rating, salary and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``name`` (default ``None``): Optional display name override.
        - ``license_class`` (default ``None``): Optional license class value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``driver_id``, ``driver_code``, ``platform_id``, ``platform_name``, ``name``, ``email``, ``phone``, ``license_number``, ``license_class``, ``license_expiry``, ``experience_years``, ``assigned_vehicle_id``, ``assigned_plate``, ``safety_score``, ``safety_rating``, ``trips_completed``, ``accidents_count``, ``violations_count``, ``monthly_salary``, ``languages``, ``platform``, ``vehicle``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fleet Driver |
        """
        platform=platform or self.generate_fleet_platform(); vehicle=vehicle or self.generate_fleet_platform_vehicle(platform=platform); name=name or self._person(); lic=license_class or random.choice(["Light Vehicle","Heavy Vehicle","Bus","Motorcycle","Forklift"]); safety=round(random.uniform(60,100),1)
        record={"driver_id":f"fld_{secrets.token_hex(4)}","driver_code":f"DRV-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@driver.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","license_number":f"DL-{random.randint(1000000,9999999)}","license_class":lic,"license_expiry":self._date_from_days(random.randint(10,900)).isoformat(),"experience_years":random.randint(1,25),"assigned_vehicle_id":vehicle.get("vehicle_id"),"assigned_plate":vehicle.get("plate_number"),"safety_score":safety,"safety_rating":"Excellent" if safety>=90 else ("Good" if safety>=80 else ("Fair" if safety>=70 else "Needs Training")),"trips_completed":random.randint(10,5000),"accidents_count":random.randint(0,3),"violations_count":random.randint(0,8),"monthly_salary":round(random.uniform(4000,12000),2),"languages":random.sample(["Arabic","English","Urdu","Hindi","Tagalog"],k=random.randint(1,3)),"platform":platform,"vehicle":vehicle,"currency":"SAR","status":status or random.choice(["active","active","on_trip","on_leave","training","suspended","inactive"]),"notes":random.choice(["","Safe driver","Night shift","Heavy license","Needs refresher"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fleet Trip")
    def generate_fleet_trip(self,platform=None,vehicle=None,driver=None,trip_date=None,distance_km=None,status=None,overrides=None):
        """Generates a fleet trip with distance, fuel liters, fuel cost, driver fee, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``trip_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``distance_km`` (default ``None``): Optional distance km value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``trip_id``, ``trip_code``, ``platform_id``, ``vehicle_id``, ``plate_number``, ``driver_id``, ``driver_name``, ``date``, ``start_time``, ``origin``, ``destination``, ``distance_km``, ``duration_minutes``, ``fuel_consumption_l_per_100km``, ``fuel_price_per_liter``, ``fuel_liters``, ``fuel_cost``, ``driver_rate_per_km``, ``driver_fee``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``cargo_weight_kg``, ``stops_count``, ``speeding_events``, ``harsh_braking_events``, ``route_geofence_ok``, ``platform``, ``vehicle``, ``driver``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fleet Trip |
        """
        platform=platform or self.generate_fleet_platform(); vehicle=vehicle or self.generate_fleet_platform_vehicle(platform=platform); driver=driver or self.generate_fleet_driver(platform=platform,vehicle=vehicle); day=date.fromisoformat(str(trip_date)) if trip_date else self._date_from_days(0); dist=float(distance_km) if distance_km is not None else round(random.uniform(10,400),1); consumption=float(vehicle.get("fuel_consumption_l_per_100km",12.0)); fuel_price=round(random.uniform(1.2,2.5),2); liters=round(dist*consumption/100.0,2); fuel_cost=round(liters*fuel_price,2); driver_rate=round(random.uniform(0.4,1.2),2); driver_fee=round(dist*driver_rate,2); sub=round(fuel_cost+driver_fee,2); vat=round(sub*0.15,2)
        record={"trip_id":f"fltr_{secrets.token_hex(4)}","trip_code":f"TRIP-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","platform_id":platform.get("platform_id"),"vehicle_id":vehicle.get("vehicle_id"),"plate_number":vehicle.get("plate_number"),"driver_id":driver.get("driver_id"),"driver_name":driver.get("name"),"date":day.isoformat(),"start_time":random.choice(["06:00","07:00","08:00","09:00","10:00","13:00","16:00"]),"origin":random.choice(self.CITIES),"destination":random.choice(self.CITIES),"distance_km":dist,"duration_minutes":int(dist*random.uniform(1.2,2.5))+10,"fuel_consumption_l_per_100km":consumption,"fuel_price_per_liter":fuel_price,"fuel_liters":liters,"fuel_cost":fuel_cost,"driver_rate_per_km":driver_rate,"driver_fee":driver_fee,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"cargo_weight_kg":random.randint(0,5000),"stops_count":random.randint(0,6),"speeding_events":random.randint(0,4),"harsh_braking_events":random.randint(0,3),"route_geofence_ok":random.choice([True,True,True,False]),"platform":platform,"vehicle":vehicle,"driver":driver,"currency":"SAR","status":status or random.choice(["planned","in_progress","completed","completed","completed","delayed","cancelled"]),"notes":random.choice(["","On time","Fuel efficient","Heavy load","Driver alerted"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fleet Maintenance Record")
    def generate_fleet_maintenance_record(self,platform=None,vehicle=None,garage=None,maintenance_date=None,labor_hours=None,parts_cost=None,status=None,overrides=None):
        """Generates a maintenance record with labor, parts, subtotal, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``garage`` (default ``None``): Optional garage value; the default or a generated value is used when omitted.
        - ``maintenance_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``labor_hours`` (default ``None``): Optional duration/value for labor hours; generated when omitted.
        - ``parts_cost`` (default ``None``): Optional parts cost override; calculated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``maintenance_id``, ``maintenance_code``, ``platform_id``, ``vehicle_id``, ``plate_number``, ``garage_name``, ``date``, ``maintenance_type``, ``odometer_km``, ``labor_hours``, ``labor_rate``, ``labor_cost``, ``parts_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``parts_replaced``, ``vehicle_out_of_service_days``, ``warranty_months``, ``platform``, ``vehicle``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fleet Maintenance Record |
        """
        platform=platform or self.generate_fleet_platform(); vehicle=vehicle or self.generate_fleet_platform_vehicle(platform=platform); garage=garage or random.choice(["Al Noor Garage","FastFix","Fleet Service Center","Desert Auto","Prime Motors","Official Dealer"]); day=date.fromisoformat(str(maintenance_date)) if maintenance_date else self._date_from_days(0); hours=float(labor_hours) if labor_hours is not None else random.choice([1,1.5,2,3,4,6,8]); hourly=round(random.uniform(80,280),2); parts=float(parts_cost) if parts_cost is not None else round(random.choice([150,300,500,800,1200,2500,4500]),2); sub=round(hours*hourly+parts,2); vat=round(sub*0.15,2)
        record={"maintenance_id":f"flmt_{secrets.token_hex(4)}","maintenance_code":f"MAINT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"vehicle_id":vehicle.get("vehicle_id"),"plate_number":vehicle.get("plate_number"),"garage_name":garage,"date":day.isoformat(),"maintenance_type":random.choice(["Oil Change","Brake Service","Tire Rotation","Engine Repair","Transmission Service","AC Service","Battery Replacement","Annual Service","Accident Repair"]),"odometer_km":int(vehicle.get("odometer_km",10000) or 10000)+random.randint(0,2000),"labor_hours":hours,"labor_rate":hourly,"labor_cost":round(hours*hourly,2),"parts_cost":parts,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"parts_replaced":random.sample(["Oil filter","Brake pads","Tires","Battery","Spark plugs","Belts","Coolant"],k=random.randint(1,4)),"vehicle_out_of_service_days":random.randint(0,5),"warranty_months":random.choice([3,6,12,24]),"platform":platform,"vehicle":vehicle,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Service completed","Parts replaced","Road test passed","Follow-up advised"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fleet Fuel Log")
    def generate_fleet_fuel_log(self,platform=None,vehicle=None,driver=None,fuel_date=None,liters=None,price_per_liter=None,status=None,overrides=None):
        """Generates a fuel log with liters, price per liter, subtotal, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``fuel_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``liters`` (default ``None``): Optional liters value; the default or a generated value is used when omitted.
        - ``price_per_liter`` (default ``None``): Optional price per liter value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``fuel_log_id``, ``fuel_code``, ``platform_id``, ``vehicle_id``, ``plate_number``, ``driver_id``, ``driver_name``, ``date``, ``station``, ``fuel_type``, ``liters``, ``price_per_liter``, ``odometer_km``, ``full_tank``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``fuel_card_used``, ``receipt_uploaded``, ``platform``, ``vehicle``, ``driver``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fleet Fuel Log |
        """
        platform=platform or self.generate_fleet_platform(); vehicle=vehicle or self.generate_fleet_platform_vehicle(platform=platform); driver=driver or self.generate_fleet_driver(platform=platform,vehicle=vehicle); day=date.fromisoformat(str(fuel_date)) if fuel_date else self._date_from_days(0); qty=float(liters) if liters is not None else round(random.uniform(15,180),1); ppl=float(price_per_liter) if price_per_liter is not None else round(random.uniform(1.2,2.5),2); sub=round(qty*ppl,2); vat=round(sub*0.15,2)
        record={"fuel_log_id":f"flfl_{secrets.token_hex(4)}","fuel_code":f"FUEL-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"vehicle_id":vehicle.get("vehicle_id"),"plate_number":vehicle.get("plate_number"),"driver_id":driver.get("driver_id"),"driver_name":driver.get("name"),"date":day.isoformat(),"station":random.choice(["Al Noor Station","SASCO","Petromin","Aramco Station","ADNOC","Dallah"]),"fuel_type":vehicle.get("fuel_type"),"liters":qty,"price_per_liter":ppl,"odometer_km":int(vehicle.get("odometer_km",10000) or 10000)+random.randint(0,500),"full_tank":random.choice([True,True,False]),"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"fuel_card_used":random.choice([True,True,False]),"receipt_uploaded":random.choice([True,True,False]),"platform":platform,"vehicle":vehicle,"driver":driver,"currency":"SAR","status":status or random.choice(["recorded","recorded","verified","flagged","reconciled"]),"notes":random.choice(["","Full tank","Card used","Odometer recorded","Mileage flagged"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fleet Subscription")
    def generate_fleet_subscription(self,platform=None,customer_name=None,plan=None,months=None,vehicles_count=None,start_date=None,status=None,overrides=None):
        """Generates a fleet platform subscription with plan, vehicles, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``vehicles_count`` (default ``None``): Optional number of vehicles items; randomized when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``platform_id``, ``platform_name``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``vehicles_count``, ``price_per_month``, ``modules_included``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``gps_devices_included``, ``training_included``, ``support_level``, ``auto_renew``, ``paid``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fleet Subscription |
        """
        platform=platform or self.generate_fleet_platform(); customer_name=customer_name or random.choice(["Al Noor Logistics","Saudi Delivery","Gulf Transport","Crescent Foods","Falcon Cargo","Oasis Retail","Cedar Distribution"]); plan=plan if plan in self.PLANS else random.choice(list(self.PLANS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); vehicles=int(vehicles_count) if vehicles_count is not None else random.choice([5,10,25,50,100]); price=float(self.PLANS[plan]); sub=round(price*(vehicles if plan in ("Enterprise","GPS Add-on","Fuel Add-on") else 1)*dur/12.0,2); dp=15 if dur>=12 else (8 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"subscription_id":f"flsub_{secrets.token_hex(4)}","subscription_number":f"SUB-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"customer_name":customer_name,"plan":plan,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"vehicles_count":vehicles,"price_per_month":price,"modules_included":random.sample(platform.get("modules",self.MODULES),k=min(len(platform.get("modules",self.MODULES)), random.randint(4,8))),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"gps_devices_included":random.choice([True,True,False]),"training_included":random.choice([True,True,False]),"support_level":random.choice(["Standard","Priority","Dedicated"]),"auto_renew":random.choice([True,True,False]),"paid":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["trial","active","active","pending","paused","expired","cancelled"]),"notes":random.choice(["","Annual discount","GPS devices included","Training scheduled","Renewal in 30 days"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fleet Inspection")
    def generate_fleet_inspection(self,platform=None,vehicle=None,driver=None,inspection_date=None,status=None,overrides=None):
        """Generates a vehicle inspection with issues, score, grade, pass status, fee, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``platform_id``, ``vehicle_id``, ``plate_number``, ``driver_id``, ``driver_name``, ``date``, ``inspection_type``, ``tire_tread_mm``, ``brake_score``, ``lights_ok``, ``fluids_ok``, ``issues_found``, ``findings``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``next_inspection_date``, ``platform``, ``vehicle``, ``driver``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fleet Inspection |
        """
        platform=platform or self.generate_fleet_platform(); vehicle=vehicle or self.generate_fleet_platform_vehicle(platform=platform); driver=driver or self.generate_fleet_driver(platform=platform,vehicle=vehicle); day=date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0); issues=random.randint(0,6); score=max(0,100-issues*random.randint(8,15)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(80,300),2); vat=round(fee*0.15,2)
        record={"inspection_id":f"flin_{secrets.token_hex(4)}","inspection_code":f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"vehicle_id":vehicle.get("vehicle_id"),"plate_number":vehicle.get("plate_number"),"driver_id":driver.get("driver_id"),"driver_name":driver.get("name"),"date":day.isoformat(),"inspection_type":random.choice(["Pre-Trip","Post-Trip","Annual","Safety","Tire Check","Brake Check","Emissions"]),"tire_tread_mm":round(random.uniform(1.2,8.0),1),"brake_score":random.randint(50,100),"lights_ok":random.choice([True,True,False]),"fluids_ok":random.choice([True,True,False]),"issues_found":issues,"findings":random.sample(["Low tire tread","Worn brake pads","Faulty light","Low oil","Cracked windshield","Loose mirror"],k=min(issues,6)),"score":score,"grade":grade,"passed":score>=80,"corrective_action":"None" if score>=80 else random.choice(["Replace tires","Service brakes","Replace light","Top up fluids","Repair windshield"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"next_inspection_date":(day+timedelta(days=random.choice([30,90,180,365]))).isoformat(),"platform":platform,"vehicle":vehicle,"driver":driver,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Passed safety","Tires checked","Repair advised","Ready for trips"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fleet Platform Invoice")
    def generate_fleet_platform_invoice(self,platform=None,subscription=None,maintenance=None,fuel_logs=None,inspection=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled fleet platform invoice from subscriptions, maintenance, fuel logs and inspections.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``maintenance`` (default ``None``): Optional maintenance value; the default or a generated value is used when omitted.
        - ``fuel_logs`` (default ``None``): Optional fuel logs value; the default or a generated value is used when omitted.
        - ``inspection`` (default ``None``): Optional inspection dictionary used to link findings.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``platform_id``, ``platform_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``platform``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fleet Platform Invoice |
        """
        platform=platform or self.generate_fleet_platform(); logs=list(fuel_logs or []); items=[]
        if subscription: items.append({"description":f"{subscription.get('plan','')} ({subscription.get('vehicles_count',0)} vehicles, {subscription.get('months',1)} months)","quantity":1,"unit_price":float(subscription.get("subtotal",0.0))})
        if maintenance: items.append({"description":f"Maintenance: {maintenance.get('maintenance_type','')}","quantity":1,"unit_price":float(maintenance.get("subtotal",0.0))})
        for log in logs: items.append({"description":f"Fuel: {log.get('liters',0)} L ({log.get('plate_number','')})","quantity":1,"unit_price":float(log.get("subtotal",0.0))})
        if inspection: items.append({"description":f"Inspection: {inspection.get('inspection_type','')}","quantity":1,"unit_price":float(inspection.get("fee",0.0))})
        if not items: items.append({"description":"Fleet platform subscription","quantity":1,"unit_price":float(self.PLANS["Starter"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"fli_{secrets.token_hex(4)}","invoice_number":f"INV-FLEET-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=15)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Online","Cheque"]),"platform":platform,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Subscription included","Maintenance included","Fuel included"])}
        return self._merge_overrides(record,overrides)
