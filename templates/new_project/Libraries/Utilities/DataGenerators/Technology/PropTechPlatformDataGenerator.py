import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class PropTechPlatformDataGenerator:
    """Robot Framework library for property-technology test data: platforms, consultants, customers, properties, leases, maintenance requests, rent invoices, subscriptions, property inspections and invoices.

    Generators are dynamic, derive potential and occupied rents from units, lease values and deposits, maintenance totals, rent invoice totals, subscription discounts and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${platform}= | Generate PropTech Platform | city=Riyadh |
    | ${property}= | Generate Property | units=20 | rent_per_unit=3500 |
    | ${lease}= | Generate Lease | months=12 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    MODULES=["Property Listings","Tenant Management","Lease Management","Rent Collection","Maintenance Requests","Property Accounting","Smart Access","Facility Booking","Inspection","Analytics","Owner Portal","Compliance"]
    PLANS={"Starter":299.0,"Growth":799.0,"Professional":1699.0,"Enterprise":3499.0,"Tenant Add-on":599.0,"Maintenance Add-on":499.0}
    PROPERTY_TYPES=["Apartment","Villa","Office","Retail","Warehouse","Mixed-Use","Hotel","Land","Residential Building"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    PLATFORMS=["PropNova","Al Noor PropTech","AssetHub","PropertyBridge","EstateIQ","Crescent PropTech","Falcon Estates","BrightProperty"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(PropTechPlatformDataGenerator.NAMES)} {random.choice(PropTechPlatformDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get PropTech Modules")
    def get_proptech_modules(self):
        """Returns supported property technology platform modules.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get PropTech Modules |
        """
        return list(self.MODULES)
    @keyword("Get PropTech Plans")
    def get_proptech_plans(self):
        """Returns supported property technology subscription plans.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get PropTech Plans |
        """
        return list(self.PLANS.keys())
    @keyword("Generate PropTech Platform")
    def generate_proptech_platform(self,name=None,city=None,status=None,overrides=None):
        """Generates a prop-tech platform with modules, plans, features, integrations and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``platform_id``, ``platform_code``, ``name``, ``founder_name``, ``ceo_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``employees_count``, ``customers_count``, ``modules``, ``plans``, ``languages``, ``property_types``, ``tenant_portal``, ``owner_portal``, ``smart_access``, ``rent_collection``, ``maintenance_workflow``, ``accounting_sync``, ``inspection_app``, ``analytics_dashboard``, ``compliance_tracking``, ``mobile_app``, ``api_access``, ``currency``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate PropTech Platform |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.PLATFORMS)} {city}"
        record={"platform_id":f"ptp_{secrets.token_hex(4)}","platform_code":f"PROP-{city[:3].upper()}-{random.randint(10,99)}","name":name,"founder_name":self._person(),"ceo_name":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Financial District'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"support_{secrets.token_hex(3)}@proptech.example.sa","website":f"https://www.proptech_{secrets.token_hex(2)}.example.sa","employees_count":random.randint(5,300),"customers_count":random.randint(5,1500),"modules":random.sample(self.MODULES,k=random.randint(5,10)),"plans":list(self.PLANS.keys()),"languages":random.sample(["Arabic","English","French","Urdu"],k=random.randint(1,3)),"property_types":random.sample(self.PROPERTY_TYPES,k=random.randint(4,8)),"tenant_portal":random.choice([True,True,True]),"owner_portal":random.choice([True,True,False]),"smart_access":random.choice([True,True,False]),"rent_collection":random.choice([True,True,True]),"maintenance_workflow":random.choice([True,True,False]),"accounting_sync":random.choice([True,True,False]),"inspection_app":random.choice([True,True,False]),"analytics_dashboard":random.choice([True,True,False]),"compliance_tracking":random.choice([True,True,False]),"mobile_app":random.choice([True,True,False]),"api_access":random.choice([True,True,False]),"currency":"SAR","rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1600),"status":status or random.choice(["active","active","growing","maintenance","inactive"]),"notes":random.choice(["","Tenant portal","Rent collection","Maintenance workflow","Smart access"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate PropTech Consultant")
    def generate_proptech_consultant(self,platform=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a prop-tech consultant with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultant_id``, ``consultant_code``, ``platform_id``, ``platform_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``clients_served``, ``languages``, ``hourly_rate``, ``rating``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate PropTech Consultant |
        """
        platform=platform or self.generate_proptech_platform(); name=name or self._person()
        record={"consultant_id":f"ptco_{secrets.token_hex(4)}","consultant_code":f"CONS-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@consultant.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Lease Management","Rent Collection","Property Accounting","Tenant Experience","Maintenance Operations","Smart Access","Property Analytics","Compliance"]),"certifications":random.sample(["Property Management","Lease Administration","Accounting Certification","Facility Management","Compliance Certification","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"clients_served":random.randint(5,300),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(160,650),2),"rating":round(random.uniform(4.1,5.0),1),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","on_project","on_leave","training","inactive"]),"notes":random.choice(["","Rent collection expert","Lease specialist","Bilingual","Compliance focused"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate PropTech Customer")
    def generate_proptech_customer(self,platform=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates a property-management customer with business details, portfolio size, units and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``platform_id``, ``platform_name``, ``name``, ``contact_name``, ``contact_email``, ``phone``, ``customer_type``, ``city``, ``district``, ``address``, ``portfolio_size``, ``buildings_count``, ``units_count``, ``occupancy_percent``, ``monthly_rent_roll``, ``maintenance_requests_monthly``, ``tenant_portal_enabled``, ``rent_collection_enabled``, ``onboarding_complete``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate PropTech Customer |
        """
        platform=platform or self.generate_proptech_platform(); name=name or random.choice(["Al Noor Properties","Saudi Estates","Gulf Property Group","Crescent Realty","Falcon Property","Oasis Estates","Cedar Properties","Green Tower"])+" "+self._person(); units=random.randint(5,2000)
        record={"customer_id":f"ptcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"contact_name":self._person(),"contact_email":f"properties_{secrets.token_hex(3)}@customer.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","customer_type":customer_type or random.choice(["Property Manager","Landlord","Real Estate Developer","Family Office","REIT","HOA","Facility Manager","Broker"]),"city":random.choice(self.CITIES),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","portfolio_size":random.choice(["Small","Medium","Large","Enterprise"]),"buildings_count":max(1,units//random.randint(10,80)),"units_count":units,"occupancy_percent":round(random.uniform(70,100),1),"monthly_rent_roll":round(units*random.uniform(1500,6000),2),"maintenance_requests_monthly":random.randint(0,80),"tenant_portal_enabled":random.choice([True,True,False]),"rent_collection_enabled":random.choice([True,True,False]),"onboarding_complete":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Large portfolio","Tenant portal","Rent collection","Smart access rollout"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Property")
    def generate_property(self,platform=None,customer=None,property_type=None,name=None,city=None,units=None,rent_per_unit=None,occupied_units=None,status=None,overrides=None):
        """Generates a property with units, rent, occupancy, gross monthly rent and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``units`` (default ``None``): Optional units value; the default or a generated value is used when omitted.
        - ``rent_per_unit`` (default ``None``): Optional rent per unit value; the default or a generated value is used when omitted.
        - ``occupied_units`` (default ``None``): Optional occupied units value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``property_id``, ``property_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``name``, ``property_type``, ``city``, ``district``, ``address``, ``year_built``, ``floors_count``, ``units_count``, ``occupied_units``, ``vacant_units``, ``occupancy_percent``, ``rent_per_unit``, ``potential_monthly_rent``, ``gross_monthly_rent``, ``annual_gross_rent``, ``furnished``, ``parking_spaces``, ``amenities``, ``managed_by``, ``platform``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Property |
        """
        platform=platform or self.generate_proptech_platform(); customer=customer or self.generate_proptech_customer(platform=platform); ptype=property_type or random.choice(platform.get("property_types",self.PROPERTY_TYPES)); city=city or customer.get("city",random.choice(self.CITIES)); count=int(units) if units is not None else random.randint(1,120); rent=float(rent_per_unit) if rent_per_unit is not None else round(random.uniform(1200,8000),2); occupied=int(occupied_units) if occupied_units is not None else max(0,int(count*random.uniform(0.7,1.0))); gross=round(occupied*rent,2); potential=round(count*rent,2)
        record={"property_id":f"ptpr_{secrets.token_hex(4)}","property_code":f"PROP-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"name":name or f"{city} {ptype} {random.randint(1,99)}","property_type":ptype,"city":city,"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","year_built":random.randint(1990,self._now().year),"floors_count":random.randint(1,30),"units_count":count,"occupied_units":occupied,"vacant_units":max(0,count-occupied),"occupancy_percent":round(occupied/count*100.0,1) if count else 0.0,"rent_per_unit":rent,"potential_monthly_rent":potential,"gross_monthly_rent":gross,"annual_gross_rent":round(gross*12,2),"furnished":random.choice([True,True,False]),"parking_spaces":random.randint(0,200),"amenities":random.sample(["Gym","Pool","Security","Parking","Elevator","Playground","Cafe","Storage"],k=random.randint(1,5)),"managed_by":customer.get("name"),"platform":platform,"customer":customer,"currency":"SAR","status":status or random.choice(["active","active","active","under_maintenance","lease_up","inactive"]),"notes":random.choice(["","High occupancy","New listing","Gym and pool","Commercial property"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Lease")
    def generate_lease(self,platform=None,property=None,tenant_name=None,start_date=None,months=None,monthly_rent=None,deposit_months=None,status=None,overrides=None):
        """Generates a lease with dates, monthly rent, deposit, total lease value and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``property`` (default ``None``): Optional property value; the default or a generated value is used when omitted.
        - ``tenant_name`` (default ``None``): Optional tenant name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``monthly_rent`` (default ``None``): Optional monthly rent value; the default or a generated value is used when omitted.
        - ``deposit_months`` (default ``None``): Optional duration/value for deposit months; generated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``lease_id``, ``lease_number``, ``platform_id``, ``property_id``, ``property_name``, ``customer_id``, ``tenant_name``, ``tenant_contact``, ``tenant_email``, ``start_date``, ``end_date``, ``months``, ``monthly_rent``, ``deposit_months``, ``deposit``, ``total_lease_value``, ``payment_day``, ``billing_frequency``, ``utilities_included``, ``furnished``, ``smart_access_enabled``, ``renewal_option``, ``escalation_percent``, ``platform``, ``property``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Lease |
        """
        platform=platform or self.generate_proptech_platform(); prop=property or self.generate_property(platform=platform); tenant=tenant_name or random.choice(["Al Noor Trading","Saudi Retail","Gulf Services","Crescent Tech","Falcon Logistics","Oasis Café","Private Tenant"])+" "+self._person(); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(months) if months is not None else random.choice([6,12,24,36]); rent=float(monthly_rent) if monthly_rent is not None else float(prop.get("rent_per_unit",3000.0)); dep=int(deposit_months) if deposit_months is not None else random.choice([1,2,3]); deposit=round(rent*dep,2); total=round(rent*dur,2)
        record={"lease_id":f"ptl_{secrets.token_hex(4)}","lease_number":f"LEASE-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"property_id":prop.get("property_id"),"property_name":prop.get("name"),"customer_id":prop.get("customer_id"),"tenant_name":tenant,"tenant_contact":self._person(),"tenant_email":f"tenant_{secrets.token_hex(3)}@tenant.example.sa","start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"monthly_rent":rent,"deposit_months":dep,"deposit":deposit,"total_lease_value":total,"payment_day":random.randint(1,28),"billing_frequency":random.choice(["Monthly","Quarterly","Annual"]),"utilities_included":random.choice([True,True,False]),"furnished":prop.get("furnished",False),"smart_access_enabled":random.choice([True,True,False]),"renewal_option":random.choice([True,True,False]),"escalation_percent":random.choice([0,0,3,5]),"platform":platform,"property":prop,"currency":"SAR","status":status or random.choice(["draft","active","active","active","renewal_due","expired","terminated"]),"notes":random.choice(["","Signed lease","Deposit received","Smart access enabled","Renewal upcoming"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate PropTech Maintenance Request")
    def generate_proptech_maintenance_request(self,platform=None,property=None,tenant_name=None,title=None,reported_date=None,priority=None,cost_estimate=None,status=None,overrides=None):
        """Generates a maintenance request with priority, assigned vendor, cost, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``property`` (default ``None``): Optional property value; the default or a generated value is used when omitted.
        - ``tenant_name`` (default ``None``): Optional tenant name override; a realistic value is chosen when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``reported_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.
        - ``cost_estimate`` (default ``None``): Optional cost estimate value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``request_id``, ``request_number``, ``platform_id``, ``property_id``, ``property_name``, ``customer_id``, ``tenant_name``, ``title``, ``category``, ``date_reported``, ``priority``, ``sla_hours``, ``assigned_vendor``, ``technician_name``, ``cost_estimate``, ``vat_percent``, ``vat_amount``, ``total``, ``parts_required``, ``tenant_access_required``, ``resolution_hours``, ``platform``, ``property``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate PropTech Maintenance Request |
        """
        platform=platform or self.generate_proptech_platform(); prop=property or self.generate_property(platform=platform); tenant=tenant_name or random.choice(["Al Noor Trading","Private Tenant","Oasis Café","Gulf Services"]); title=title or random.choice(["AC not cooling","Water leak","Broken door","Electrical fault","Lift issue","Window repair","Plumbing blockage"]); day=date.fromisoformat(str(reported_date)) if reported_date else self._date_from_days(0); prio=priority or random.choice(["Low","Medium","High","Urgent"]); cost=float(cost_estimate) if cost_estimate is not None else round(random.uniform(100,4500),2); vat=round(cost*0.15,2)
        record={"request_id":f"ptmr_{secrets.token_hex(4)}","request_number":f"REQ-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"property_id":prop.get("property_id"),"property_name":prop.get("name"),"customer_id":prop.get("customer_id"),"tenant_name":tenant,"title":title,"category":random.choice(["HVAC","Plumbing","Electrical","Appliance","Structural","Cleaning","Pest Control","Security"]),"date_reported":day.isoformat(),"priority":prio,"sla_hours":{"Low":72,"Medium":48,"High":24,"Urgent":4}.get(prio,24),"assigned_vendor":random.choice(["Al Noor Maintenance","FastFix","Gulf Services","Crescent FM","Prime Repairs"]),"technician_name":self._person(),"cost_estimate":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"parts_required":random.choice([True,True,False]),"tenant_access_required":random.choice([True,True,False]),"resolution_hours":random.randint(1,72),"platform":platform,"property":prop,"currency":"SAR","status":status or random.choice(["open","assigned","in_progress","resolved","resolved","closed","cancelled"]),"notes":random.choice(["","Vendor assigned","Tenant notified","Parts ordered","Resolved on site"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate PropTech Rent Invoice")
    def generate_proptech_rent_invoice(self,platform=None,lease=None,billing_month=None,discount_percent=None,status=None,overrides=None):
        """Generates a rent invoice with billing month, monthly rent, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``lease`` (default ``None``): Optional lease value; the default or a generated value is used when omitted.
        - ``billing_month`` (default ``None``): Optional billing month value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``rent_invoice_id``, ``invoice_number``, ``platform_id``, ``lease_id``, ``property_name``, ``tenant_name``, ``tenant_email``, ``billing_month``, ``due_date``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``utilities_charge``, ``late_fee``, ``payment_method``, ``paid``, ``platform``, ``lease``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate PropTech Rent Invoice |
        """
        platform=platform or self.generate_proptech_platform(); lease=lease or self.generate_lease(platform=platform); month=billing_month or self._now().strftime("%Y-%m"); sub=round(float(lease.get("monthly_rent",3000.0)),2); dp=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"rent_invoice_id":f"ptri_{secrets.token_hex(4)}","invoice_number":f"RENT-{str(month).replace('-','')}-{random.randint(1000,9999)}","platform_id":platform.get("platform_id"),"lease_id":lease.get("lease_id"),"property_name":lease.get("property_name"),"tenant_name":lease.get("tenant_name"),"tenant_email":lease.get("tenant_email"),"billing_month":month,"due_date":self._date_from_days(random.randint(3,15)).isoformat(),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"utilities_charge":round(random.choice([0,100,200,350]),2),"late_fee":0.0,"payment_method":random.choice(["Bank Transfer","Card","Online","Cheque"]),"paid":random.choice([True,True,False]),"platform":platform,"lease":lease,"currency":"SAR","status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Rent due","Paid on time","Reminder sent","Includes service charge"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate PropTech Subscription")
    def generate_proptech_subscription(self,platform=None,customer_name=None,plan=None,months=None,units=None,start_date=None,status=None,overrides=None):
        """Generates a prop-tech subscription with plan, units, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``units`` (default ``None``): Optional units value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``platform_id``, ``platform_name``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``units``, ``price_per_month``, ``modules_included``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``onboarding_included``, ``support_level``, ``auto_renew``, ``paid``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate PropTech Subscription |
        """
        platform=platform or self.generate_proptech_platform(); customer_name=customer_name or random.choice(["Al Noor Properties","Saudi Estates","Gulf Property Group","Crescent Realty","Falcon Property","Oasis Estates","Cedar Properties"]); plan=plan if plan in self.PLANS else random.choice(list(self.PLANS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); count=int(units) if units is not None else random.choice([5,10,25,50,100]); price=float(self.PLANS[plan]); sub=round(price*(count if plan in ("Enterprise","Tenant Add-on","Maintenance Add-on") else 1)*dur/12.0,2); dp=15 if dur>=12 else (8 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"subscription_id":f"ptsub_{secrets.token_hex(4)}","subscription_number":f"SUB-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"customer_name":customer_name,"plan":plan,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"units":count,"price_per_month":price,"modules_included":random.sample(platform.get("modules",self.MODULES),k=min(len(platform.get("modules",self.MODULES)),random.randint(4,8))),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"onboarding_included":True,"support_level":random.choice(["Standard","Priority","Dedicated"]),"auto_renew":random.choice([True,True,False]),"paid":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["trial","active","active","pending","paused","expired","cancelled"]),"notes":random.choice(["","Annual discount","Onboarding scheduled","Priority support","Renewal in 30 days"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Property Inspection")
    def generate_property_inspection(self,platform=None,property=None,inspector=None,inspection_date=None,status=None,overrides=None):
        """Generates a property inspection with issues, score, grade, pass status, fee, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``property`` (default ``None``): Optional property value; the default or a generated value is used when omitted.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``platform_id``, ``property_id``, ``property_name``, ``customer_id``, ``inspector_name``, ``date``, ``inspection_type``, ``issues_found``, ``findings``, ``photos_count``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``next_inspection_months``, ``platform``, ``property``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Property Inspection |
        """
        platform=platform or self.generate_proptech_platform(); prop=property or self.generate_property(platform=platform); inspector=inspector or self._person(); day=date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0); issues=random.randint(0,6); score=max(0,100-issues*random.randint(8,15)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(300,1800),2); vat=round(fee*0.15,2)
        record={"inspection_id":f"ptin_{secrets.token_hex(4)}","inspection_code":f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"property_id":prop.get("property_id"),"property_name":prop.get("name"),"customer_id":prop.get("customer_id"),"inspector_name":inspector,"date":day.isoformat(),"inspection_type":random.choice(["Move-In","Move-Out","Annual","Safety","Fire","HVAC","Facility"]),"issues_found":issues,"findings":random.sample(["Wall damage","Water leak","Faulty AC","Broken lock","Electrical issue","Dirty unit","Missing keys"],k=min(issues,7)),"photos_count":random.randint(5,80),"score":score,"grade":grade,"passed":score>=80,"corrective_action":"None" if score>=80 else random.choice(["Repair walls","Fix leak","Service AC","Replace lock","Deep clean"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"next_inspection_months":random.choice([6,12,24]),"platform":platform,"property":prop,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Inspection passed","Move-in ready","Repairs advised","Photos uploaded"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate PropTech Platform Invoice")
    def generate_proptech_platform_invoice(self,platform=None,subscription=None,rent_invoice=None,maintenance_request=None,property_inspection=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled prop-tech invoice from subscriptions, rent invoices, maintenance requests and inspections.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``rent_invoice`` (default ``None``): Optional rent invoice value; the default or a generated value is used when omitted.
        - ``maintenance_request`` (default ``None``): Optional maintenance request value; the default or a generated value is used when omitted.
        - ``property_inspection`` (default ``None``): Optional property inspection value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``platform_id``, ``platform_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``platform``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate PropTech Platform Invoice |
        """
        platform=platform or self.generate_proptech_platform(); items=[]
        if subscription: items.append({"description":f"{subscription.get('plan','')} ({subscription.get('units',0)} units, {subscription.get('months',1)} months)","quantity":1,"unit_price":float(subscription.get("subtotal",0.0))})
        if rent_invoice: items.append({"description":f"Rent invoice: {rent_invoice.get('billing_month','')} ({rent_invoice.get('tenant_name','')})","quantity":1,"unit_price":float(rent_invoice.get("subtotal",0.0))})
        if maintenance_request: items.append({"description":f"Maintenance: {maintenance_request.get('title','')}","quantity":1,"unit_price":float(maintenance_request.get("cost_estimate",0.0))})
        if property_inspection: items.append({"description":f"Property inspection: {property_inspection.get('inspection_type','')}","quantity":1,"unit_price":float(property_inspection.get("fee",0.0))})
        if not items: items.append({"description":"PropTech platform subscription","quantity":1,"unit_price":float(self.PLANS["Starter"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"pti_{secrets.token_hex(4)}","invoice_number":f"INV-PROP-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=15)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Online","Cheque"]),"platform":platform,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Subscription included","Rent included","Maintenance included"])}
        return self._merge_overrides(record,overrides)
