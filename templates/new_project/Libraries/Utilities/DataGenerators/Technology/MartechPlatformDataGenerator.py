import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class MartechPlatformDataGenerator:
    """Robot Framework library for marketing-technology test data: platforms, consultants, customers, campaigns, leads, landing pages, subscriptions, campaign reports, marketing audits and invoices.

    Generators are dynamic, derive campaign budgets and conversions, lead scores and values, landing page conversion rates, subscription discounts, audit grades and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${platform}= | Generate Martech Platform | city=Riyadh |
    | ${campaign}= | Generate Martech Campaign | budget=25000 | channel=Email |
    | ${lead}= | Generate Martech Lead | campaign=${campaign} |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    MODULES=["Campaign Management","Lead Scoring","Email Automation","SMS Marketing","Social Scheduling","Landing Pages","CRM Sync","Analytics","Attribution","Customer Segmentation","A/B Testing","Personalization","WhatsApp Marketing","SEO Tools"]
    PLANS={"Starter":399.0,"Growth":999.0,"Professional":2199.0,"Enterprise":4999.0,"Contacts Add-on":699.0,"Automation Add-on":899.0}
    CHANNELS=["Email","SMS","WhatsApp","Social Media","Search","Display","Influencer","Content","Podcast","Events"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    PLATFORMS=["MartechNova","Al Noor Martech","CampaignHub","GrowthBridge","LeadIQ","Crescent Martech","Falcon Marketing","BrightReach"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(MartechPlatformDataGenerator.NAMES)} {random.choice(MartechPlatformDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Martech Modules")
    def get_martech_modules(self):
        """Returns supported marketing technology platform modules.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Martech Modules |
        """
        return list(self.MODULES)
    @keyword("Get Martech Plans")
    def get_martech_plans(self):
        """Returns supported marketing technology subscription plans.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Martech Plans |
        """
        return list(self.PLANS.keys())
    @keyword("Generate Martech Platform")
    def generate_martech_platform(self,name=None,city=None,status=None,overrides=None):
        """Generates a martech platform with modules, plans, features, integrations and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``platform_id``, ``platform_code``, ``name``, ``founder_name``, ``ceo_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``employees_count``, ``customers_count``, ``modules``, ``plans``, ``languages``, ``channels``, ``email_automation``, ``sms_marketing``, ``whatsapp_marketing``, ``social_scheduler``, ``landing_pages``, ``crm_integration``, ``whatsapp_api``, ``ai_copywriting``, ``ab_testing``, ``attribution``, ``analytics_dashboard``, ``api_access``, ``currency``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Martech Platform |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.PLATFORMS)} {city}"
        record={"platform_id":f"mtp_{secrets.token_hex(4)}","platform_code":f"MAR-{city[:3].upper()}-{random.randint(10,99)}","name":name,"founder_name":self._person(),"ceo_name":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Financial District'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"hello_{secrets.token_hex(3)}@martech.example.sa","website":f"https://www.martech_{secrets.token_hex(2)}.example.sa","employees_count":random.randint(5,350),"customers_count":random.randint(10,2500),"modules":random.sample(self.MODULES,k=random.randint(6,11)),"plans":list(self.PLANS.keys()),"languages":random.sample(["Arabic","English","French","Urdu"],k=random.randint(1,3)),"channels":random.sample(self.CHANNELS,k=random.randint(5,9)),"email_automation":random.choice([True,True,True]),"sms_marketing":random.choice([True,True,False]),"whatsapp_marketing":random.choice([True,True,False]),"social_scheduler":random.choice([True,True,False]),"landing_pages":random.choice([True,True,False]),"crm_integration":random.choice([True,True,False]),"whatsapp_api":random.choice([True,True,True]),"ai_copywriting":random.choice([True,True,False]),"ab_testing":random.choice([True,True,False]),"attribution":random.choice([True,True,False]),"analytics_dashboard":random.choice([True,True,False]),"api_access":random.choice([True,True,False]),"currency":"SAR","rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1800),"status":status or random.choice(["active","active","growing","maintenance","inactive"]),"notes":random.choice(["","Campaign manager","Email automation","WhatsApp API","AI copywriting"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Martech Consultant")
    def generate_martech_consultant(self,platform=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a martech consultant with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultant_id``, ``consultant_code``, ``platform_id``, ``platform_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``clients_served``, ``languages``, ``hourly_rate``, ``rating``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Martech Consultant |
        """
        platform=platform or self.generate_martech_platform(); name=name or self._person()
        record={"consultant_id":f"mtco_{secrets.token_hex(4)}","consultant_code":f"CONS-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@consultant.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Campaign Strategy","Email Automation","Lead Scoring","SEO","Paid Media","Social Media","Analytics","Attribution","CRM Integration"]),"certifications":random.sample(["Google Ads","Meta Blueprint","HubSpot Inbound","Salesforce Marketing Cloud","Google Analytics","SEO Certification","Email Marketing"],k=random.randint(1,4)),"experience_years":random.randint(1,26),"clients_served":random.randint(5,250),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(180,750),2),"rating":round(random.uniform(4.1,5.0),1),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","on_campaign","on_leave","training","inactive"]),"notes":random.choice(["","Campaign expert","Analytics focused","Bilingual","Growth strategist"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Martech Customer")
    def generate_martech_customer(self,platform=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates a marketing technology customer with business details, contacts, channels, spend and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``platform_id``, ``platform_name``, ``name``, ``contact_name``, ``contact_email``, ``phone``, ``customer_type``, ``city``, ``district``, ``address``, ``industry``, ``contacts_count``, ``monthly_spend``, ``email_subscribers``, ``active_campaigns``, ``channels_used``, ``crm_integrated``, ``landing_pages_count``, ``sms_enabled``, ``whatsapp_enabled``, ``analytics_enabled``, ``onboarding_complete``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Martech Customer |
        """
        platform=platform or self.generate_martech_platform(); name=name or random.choice(["Al Noor Retail","Saudi Brands","Gulf Marketing Group","Crescent Retail","Falcon Media","Oasis Brands","Cedar Marketing","Green Valley Group"])+" "+self._person(); contacts=random.randint(100,250000)
        record={"customer_id":f"mtcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"contact_name":self._person(),"contact_email":f"marketing_{secrets.token_hex(3)}@customer.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","customer_type":customer_type or random.choice(["E-commerce","Retail","Agency","SaaS","Real Estate","Healthcare","Education","Hospitality","Banking","Non-Profit"]),"city":random.choice(self.CITIES),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","industry":random.choice(["Retail","E-commerce","SaaS","Real Estate","Healthcare","Education","Hospitality"]),"contacts_count":contacts,"monthly_spend":round(random.uniform(1500,90000),2),"email_subscribers":min(contacts,random.randint(50,200000)),"active_campaigns":random.randint(0,40),"channels_used":random.sample(self.CHANNELS,k=random.randint(2,7)),"crm_integrated":random.choice([True,True,False]),"landing_pages_count":random.randint(0,80),"sms_enabled":random.choice([True,True,False]),"whatsapp_enabled":random.choice([True,True,False]),"analytics_enabled":random.choice([True,True,False]),"onboarding_complete":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","new","trial","vip","inactive"]),"notes":random.choice(["","Growth account","CRM integrated","High email volume","WhatsApp campaigns"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Martech Campaign")
    def generate_martech_campaign(self,platform=None,customer=None,name=None,channel=None,budget=None,start_date=None,duration_days=None,status=None,overrides=None):
        """Generates a marketing campaign with channel, budget, dates, spend, conversions, revenue and ROAS.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``channel`` (default ``None``): Optional channel value; the default or a generated value is used when omitted.
        - ``budget`` (default ``None``): Optional budget value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``duration_days`` (default ``None``): Optional trip or billing duration in days.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``campaign_id``, ``campaign_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``name``, ``channel``, ``start_date``, ``end_date``, ``duration_days``, ``budget``, ``spend``, ``impressions``, ``clicks``, ``click_through_rate_percent``, ``leads``, ``conversions``, ``conversion_rate_percent``, ``cost_per_lead``, ``revenue``, ``roas``, ``ctr_percent``, ``utm_source``, ``utm_campaign``, ``landing_page_url``, ``platform``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Martech Campaign |
        """
        platform=platform or self.generate_martech_platform(); customer=customer or self.generate_martech_customer(platform=platform); channel=channel or random.choice(platform.get("channels",self.CHANNELS)); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(duration_days) if duration_days is not None else random.choice([7,14,30,45,60,90]); budget=float(budget) if budget is not None else round(random.uniform(2500,80000),2); spend=round(budget*random.uniform(0.55,1.0),2); impressions=random.randint(1000,500000); clicks=random.randint(50,min(impressions,50000)); leads=random.randint(1,max(1,clicks//5)); conversions=random.randint(0,max(1,leads//2)); revenue=round(conversions*random.uniform(100,900),2)
        record={"campaign_id":f"mtc_{secrets.token_hex(4)}","campaign_code":f"CMP-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"name":name or f"{channel} {random.choice(['Launch','Promotion','Brand','Retargeting','Lead Gen','Seasonal'])} Campaign","channel":channel,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur-1)).isoformat(),"duration_days":dur,"budget":budget,"spend":spend,"impressions":impressions,"clicks":clicks,"click_through_rate_percent":round(clicks/impressions*100.0,2) if impressions else 0.0,"leads":leads,"conversions":conversions,"conversion_rate_percent":round(conversions/clicks*100.0,2) if clicks else 0.0,"cost_per_lead":round(spend/leads,2) if leads else 0.0,"revenue":revenue,"roas":round(revenue/spend,2) if spend else 0.0,"ctr_percent":round(clicks/impressions*100.0,2) if impressions else 0.0,"utm_source":str(channel).lower().replace(" ","_"),"utm_campaign":f"camp_{random.randint(1000,9999)}","landing_page_url":f"https://campaigns.example.sa/{secrets.token_hex(2)}","platform":platform,"customer":customer,"currency":"SAR","status":status or random.choice(["draft","scheduled","active","active","paused","completed","completed","cancelled"]),"notes":random.choice(["","High ROAS","Retargeting campaign","Lead generation","Seasonal promotion"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Martech Lead")
    def generate_martech_lead(self,platform=None,campaign=None,name=None,channel=None,stage=None,valuation=None,status=None,overrides=None):
        """Generates a marketing lead with source, score, grade, valuation, stage and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``campaign`` (default ``None``): Optional campaign value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``channel`` (default ``None``): Optional channel value; the default or a generated value is used when omitted.
        - ``stage`` (default ``None``): Optional stage value; the default or a generated value is used when omitted.
        - ``valuation`` (default ``None``): Optional valuation value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``lead_id``, ``lead_code``, ``platform_id``, ``campaign_id``, ``campaign_name``, ``customer_id``, ``customer_name``, ``name``, ``email``, ``phone``, ``company``, ``job_title``, ``channel``, ``stage``, ``score``, ``grade``, ``valuation``, ``source``, ``country``, ``city``, ``owner_name``, ``last_activity_days_ago``, ``email_opt_in``, ``whatsapp_opt_in``, ``platform``, ``campaign``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Martech Lead |
        """
        platform=platform or self.generate_martech_platform(); campaign=campaign or self.generate_martech_campaign(platform=platform); channel=channel or campaign.get("channel",random.choice(self.CHANNELS)); name=name or self._person(); stage=stage or random.choice(["New","Contacted","Qualified","Proposal","Negotiation","Won","Lost"]); valuation=float(valuation) if valuation is not None else round(random.uniform(500,25000),2); score=random.randint(1,100); grade="A" if score>=80 else ("B" if score>=60 else ("C" if score>=40 else "D"))
        record={"lead_id":f"mtl_{secrets.token_hex(4)}","lead_code":f"LEAD-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"campaign_id":campaign.get("campaign_id"),"campaign_name":campaign.get("name"),"customer_id":campaign.get("customer_id"),"customer_name":campaign.get("customer_name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@lead.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","company":random.choice(["Al Noor Trading","Gulf Retail","Crescent Tech","Falcon Services","Oasis Group","Prime Solutions"]),"job_title":random.choice(["Marketing Manager","CEO","Operations Manager","Growth Lead","Sales Manager","Founder"]),"channel":channel,"stage":stage,"score":score,"grade":grade,"valuation":valuation,"source":random.choice(["Landing Page","Webinar","Google Ads","Social Ad","Email Campaign","Referral","WhatsApp","Event"]),"country":random.choice(["Saudi Arabia","UAE","Kuwait","Qatar","Bahrain","Oman"]),"city":random.choice(self.CITIES),"owner_name":self._person(),"last_activity_days_ago":random.randint(0,45),"email_opt_in":random.choice([True,True,False]),"whatsapp_opt_in":random.choice([True,True,False]),"platform":platform,"campaign":campaign,"currency":"SAR","status":status or random.choice(["new","assigned","contacted","qualified","opportunity","won","lost"]),"notes":random.choice(["","Hot lead","Requested demo","Downloaded guide","Follow-up next week"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Martech Landing Page")
    def generate_martech_landing_page(self,platform=None,campaign=None,name=None,slug=None,visitors=None,conversions=None,status=None,overrides=None):
        """Generates a landing page with visits, conversions, conversion rate, bounce rate and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``campaign`` (default ``None``): Optional campaign value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``slug`` (default ``None``): Optional slug value; the default or a generated value is used when omitted.
        - ``visitors`` (default ``None``): Optional visitors value; the default or a generated value is used when omitted.
        - ``conversions`` (default ``None``): Optional conversions value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``page_id``, ``page_code``, ``platform_id``, ``campaign_id``, ``campaign_name``, ``customer_id``, ``name``, ``slug``, ``url``, ``headline``, ``template``, ``visitors``, ``conversions``, ``conversion_rate_percent``, ``bounce_rate_percent``, ``average_time_seconds``, ``form_fields``, ``has_video``, ``has_testimonials``, ``has_exit_intent``, ``mobile_optimized``, ``seo_score``, ``a_b_test``, ``published_date``, ``platform``, ``campaign``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Martech Landing Page |
        """
        platform=platform or self.generate_martech_platform(); campaign=campaign or self.generate_martech_campaign(platform=platform); name=name or f"{campaign.get('channel','Marketing')} {random.choice(['Lead Magnet','Free Trial','Demo Request','Webinar Signup','Offer Page'])}"; slug=slug or f"{random.choice(['lead','offer','demo','trial','webinar'])}-{random.randint(100,999)}"; visits=int(visitors) if visitors is not None else random.randint(100,20000); conv=int(conversions) if conversions is not None else random.randint(1,max(1,visits//10)); conv=min(conv,visits); rate=round(conv/visits*100.0,2) if visits else 0.0; bounce=round(random.uniform(20,75),1)
        record={"page_id":f"mtlp_{secrets.token_hex(4)}","page_code":f"PAGE-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"campaign_id":campaign.get("campaign_id"),"campaign_name":campaign.get("name"),"customer_id":campaign.get("customer_id"),"name":name,"slug":slug,"url":f"https://pages.example.sa/{slug}","headline":random.choice(["Get More Leads","Book a Free Demo","Start Your Free Trial","Download the Guide","Limited Offer"]),"template":random.choice(["Hero Form","Split Screen","Video Background","Testimonial","Comparison","Minimal"]),"visitors":visits,"conversions":conv,"conversion_rate_percent":rate,"bounce_rate_percent":bounce,"average_time_seconds":random.randint(15,300),"form_fields":random.randint(2,8),"has_video":random.choice([True,True,False]),"has_testimonials":random.choice([True,True,False]),"has_exit_intent":random.choice([True,False]),"mobile_optimized":random.choice([True,True,True]),"seo_score":random.randint(45,100),"a_b_test":random.choice([True,True,False]),"published_date":(self._now().date()-timedelta(days=random.randint(1,180))).isoformat(),"platform":platform,"campaign":campaign,"status":status or random.choice(["draft","published","published","published","archived"]),"notes":random.choice(["","High converting","A/B test active","Mobile optimized","SEO updated"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Martech Subscription")
    def generate_martech_subscription(self,platform=None,customer_name=None,plan=None,months=None,contacts=None,start_date=None,status=None,overrides=None):
        """Generates a martech subscription with plan, contacts, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``contacts`` (default ``None``): Optional contacts value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``platform_id``, ``platform_name``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``contacts``, ``price_per_month``, ``modules_included``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``onboarding_included``, ``support_level``, ``auto_renew``, ``paid``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Martech Subscription |
        """
        platform=platform or self.generate_martech_platform(); customer_name=customer_name or random.choice(["Al Noor Retail","Saudi Brands","Gulf Marketing Group","Crescent Retail","Falcon Media","Oasis Brands","Cedar Marketing"]); plan=plan if plan in self.PLANS else random.choice(list(self.PLANS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); count=int(contacts) if contacts is not None else random.choice([500,1000,2500,5000,10000,25000]); price=float(self.PLANS[plan]); sub=round(price*(count/1000.0 if plan in ("Contacts Add-on","Automation Add-on") else 1)*dur/12.0,2); dp=15 if dur>=12 else (8 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"subscription_id":f"mtsub_{secrets.token_hex(4)}","subscription_number":f"SUB-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"customer_name":customer_name,"plan":plan,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"contacts":count,"price_per_month":price,"modules_included":random.sample(platform.get("modules",self.MODULES),k=min(len(platform.get("modules",self.MODULES)),random.randint(5,9))),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"onboarding_included":True,"support_level":random.choice(["Standard","Priority","Dedicated"]),"auto_renew":random.choice([True,True,False]),"paid":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["trial","active","active","pending","paused","expired","cancelled"]),"notes":random.choice(["","Annual discount","Onboarding scheduled","Priority support","Renewal in 30 days"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Martech Campaign Report")
    def generate_martech_campaign_report(self,platform=None,campaign=None,report_date=None,status=None,overrides=None):
        """Generates a campaign report with spend, leads, conversions, ROI, grade, pass status and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``campaign`` (default ``None``): Optional campaign value; the default or a generated value is used when omitted.
        - ``report_date`` (default ``None``): Optional report date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``report_id``, ``report_code``, ``platform_id``, ``campaign_id``, ``campaign_name``, ``customer_id``, ``date``, ``spend``, ``revenue``, ``leads``, ``conversions``, ``cost_per_lead``, ``cost_per_conversion``, ``roi_percent``, ``grade``, ``passed``, ``corrective_action``, ``report_period``, ``prepared_by``, ``platform``, ``campaign``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Martech Campaign Report |
        """
        platform=platform or self.generate_martech_platform(); campaign=campaign or self.generate_martech_campaign(platform=platform); day=date.fromisoformat(str(report_date)) if report_date else self._date_from_days(0); spend=float(campaign.get("spend",0.0)); revenue=float(campaign.get("revenue",0.0)); leads=int(campaign.get("leads",0) or 0); conversions=int(campaign.get("conversions",0) or 0); roi=round((revenue-spend)/spend*100.0,2) if spend else 0.0; score=max(0,min(100,int((roi+100)/2))); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); passed=score>=75 and conversions>0
        record={"report_id":f"mtrp_{secrets.token_hex(4)}","report_code":f"RPT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"campaign_id":campaign.get("campaign_id"),"campaign_name":campaign.get("name"),"customer_id":campaign.get("customer_id"),"date":day.isoformat(),"spend":spend,"revenue":revenue,"leads":leads,"conversions":conversions,"cost_per_lead":round(spend/leads,2) if leads else 0.0,"cost_per_conversion":round(spend/conversions,2) if conversions else 0.0,"roi_percent":roi,"score":score,"grade":grade,"passed":passed,"corrective_action":"None" if passed else random.choice(["Optimize targeting","Improve creative","Test new audience","Adjust bid strategy","Retarget visitors"]),"report_period":random.choice(["Weekly","Monthly","Quarterly","Campaign End"]),"prepared_by":self._person(),"platform":platform,"campaign":campaign,"currency":"SAR","status":status or random.choice(["draft","completed","completed","reviewed"]),"notes":random.choice(["","Strong ROI","Creative to optimize","Audience refined","Retargeting recommended"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Martech Marketing Audit")
    def generate_martech_marketing_audit(self,platform=None,customer=None,consultant=None,audit_date=None,focus_area=None,status=None,overrides=None):
        """Generates a marketing audit with issues, score, grade, findings, fee, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``consultant`` (default ``None``): Optional consultant value; the default or a generated value is used when omitted.
        - ``audit_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``focus_area`` (default ``None``): Optional focus area value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``audit_id``, ``audit_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``consultant_id``, ``consultant_name``, ``date``, ``audit_type``, ``focus_area``, ``issues_found``, ``findings``, ``score``, ``grade``, ``passed``, ``recommendations``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``next_audit_months``, ``platform``, ``customer``, ``consultant``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Martech Marketing Audit |
        """
        platform=platform or self.generate_martech_platform(); customer=customer or self.generate_martech_customer(platform=platform); consultant=consultant or self.generate_martech_consultant(platform=platform); day=date.fromisoformat(str(audit_date)) if audit_date else self._date_from_days(0); issues=random.randint(0,6); score=max(0,100-issues*random.randint(8,15)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(300,1800),2); vat=round(fee*0.15,2)
        record={"audit_id":f"mta_{secrets.token_hex(4)}","audit_code":f"AUD-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"consultant_id":consultant.get("consultant_id"),"consultant_name":consultant.get("name"),"date":day.isoformat(),"audit_type":random.choice(["Full Marketing Audit","SEO Audit","Paid Media Audit","Email Audit","Social Media Audit","Analytics Audit","Landing Page Audit"]),"focus_area":focus_area or random.choice(["Campaign strategy","Lead quality","Email automation","SEO","Paid media","Analytics","Social engagement"]),"issues_found":issues,"findings":random.sample(["Landing pages converting low","Lead scoring not configured","Email list inactive","No attribution model","Social posts inconsistent","SEO gaps","Too few A/B tests"],k=min(issues,7)),"score":score,"grade":grade,"passed":score>=80,"recommendations":random.sample(["Improve targeting","Automate email flows","Add A/B testing","Clean email list","Set up attribution","Optimize landing pages","Improve creative"],k=random.randint(2,4)),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"next_audit_months":random.choice([3,6,12]),"platform":platform,"customer":customer,"consultant":consultant,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Audit passed","Automation gaps","Attribution recommended","Clean list advised"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Martech Platform Invoice")
    def generate_martech_platform_invoice(self,platform=None,subscription=None,campaign=None,landing_page=None,marketing_audit=None,campaign_report=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled martech invoice from subscriptions, campaigns, landing pages, audits and reports.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``campaign`` (default ``None``): Optional campaign value; the default or a generated value is used when omitted.
        - ``landing_page`` (default ``None``): Optional landing page value; the default or a generated value is used when omitted.
        - ``marketing_audit`` (default ``None``): Optional marketing audit value; the default or a generated value is used when omitted.
        - ``campaign_report`` (default ``None``): Optional campaign report value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``platform_id``, ``platform_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``platform``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Martech Platform Invoice |
        """
        platform=platform or self.generate_martech_platform(); items=[]
        if subscription: items.append({"description":f"{subscription.get('plan','')} ({subscription.get('contacts',0)} contacts, {subscription.get('months',1)} months)","quantity":1,"unit_price":float(subscription.get("subtotal",0.0))})
        if campaign: items.append({"description":f"Campaign: {campaign.get('name','')} ({campaign.get('channel','')})","quantity":1,"unit_price":float(campaign.get("spend",0.0))})
        if landing_page: items.append({"description":f"Landing page: {landing_page.get('name','')}","quantity":1,"unit_price":float(landing_page.get("visitors",0))*0.05})
        if marketing_audit: items.append({"description":f"Marketing audit: {marketing_audit.get('audit_type','')}","quantity":1,"unit_price":float(marketing_audit.get("fee",0.0))})
        if campaign_report: items.append({"description":f"Campaign report: {campaign_report.get('campaign_name','')}","quantity":1,"unit_price":float(campaign_report.get("spend",0.0))})
        if not items: items.append({"description":"Martech platform subscription","quantity":1,"unit_price":float(self.PLANS["Starter"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"mti_{secrets.token_hex(4)}","invoice_number":f"INV-MAR-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=15)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Online","Cheque"]),"platform":platform,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Subscription included","Campaign included","Audit included"])}
        return self._merge_overrides(record,overrides)
