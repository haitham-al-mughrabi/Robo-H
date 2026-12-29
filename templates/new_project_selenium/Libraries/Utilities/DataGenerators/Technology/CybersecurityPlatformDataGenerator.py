import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class CybersecurityPlatformDataGenerator:
    """Robot Framework library for cybersecurity-platform test data: platforms, consultants, customers, security assessments, incidents, remediation tasks, subscriptions, compliance audits, threat alerts and invoices.

    Generators are dynamic, derive assessment scores and grades, incident downtime and response costs, remediation hours and totals, subscription discounts, compliance scores, alert response costs and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${platform}= | Generate Cybersecurity Platform | city=Riyadh |
    | ${assessment}= | Generate Security Assessment | findings=3 |
    | ${incident}= | Generate Cybersecurity Incident | severity=High | downtime_hours=4 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    MODULES=["Endpoint Protection","Network Security","SIEM","Vulnerability Management","Identity Protection","Email Security","Cloud Security","Threat Intelligence","Compliance Management","Incident Response","Security Training","Data Loss Prevention"]
    PLANS={"Starter":499.0,"Growth":1299.0,"Professional":2999.0,"Enterprise":6499.0,"Endpoint Add-on":899.0,"Compliance Add-on":1199.0}
    FRAMEWORKS=["ISO 27001","NCA ECC","PCI DSS","SOC 2","GDPR","HIPAA","NIST CSF"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    PLATFORMS=["SecureNova","Al Noor Cyber","ThreatGuard","CyberBridge","ShieldIQ","Crescent Cyber","Falcon Security","BrightDefense"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(CybersecurityPlatformDataGenerator.NAMES)} {random.choice(CybersecurityPlatformDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Cybersecurity Modules")
    def get_cybersecurity_modules(self):
        """Returns supported cybersecurity platform modules.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cybersecurity Modules |
        """
        return list(self.MODULES)
    @keyword("Get Cybersecurity Plans")
    def get_cybersecurity_plans(self):
        """Returns supported cybersecurity subscription plans.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cybersecurity Plans |
        """
        return list(self.PLANS.keys())
    @keyword("Generate Cybersecurity Platform")
    def generate_cybersecurity_platform(self,name=None,city=None,status=None,overrides=None):
        """Generates a cybersecurity platform with modules, plans, features, integrations and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``platform_id``, ``platform_code``, ``name``, ``founder_name``, ``ceo_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``employees_count``, ``customers_count``, ``modules``, ``plans``, ``languages``, ``frameworks_supported``, ``endpoint_protection``, ``network_monitoring``, ``siem``, ``vulnerability_scanning``, ``identity_protection``, ``email_security``, ``cloud_security``, ``threat_intelligence``, ``incident_response``, ``compliance_reporting``, ``security_training``, ``api_access``, ``currency``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cybersecurity Platform |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.PLATFORMS)} {city}"
        record={"platform_id":f"csp_{secrets.token_hex(4)}","platform_code":f"SEC-{city[:3].upper()}-{random.randint(10,99)}","name":name,"founder_name":self._person(),"ceo_name":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Financial District'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"support_{secrets.token_hex(3)}@cyber.example.sa","website":f"https://www.cyber_{secrets.token_hex(2)}.example.sa","employees_count":random.randint(5,350),"customers_count":random.randint(10,2500),"modules":random.sample(self.MODULES,k=random.randint(6,11)),"plans":list(self.PLANS.keys()),"languages":random.sample(["Arabic","English","French","Urdu"],k=random.randint(1,3)),"frameworks_supported":random.sample(self.FRAMEWORKS,k=random.randint(3,6)),"endpoint_protection":random.choice([True,True,True]),"network_monitoring":random.choice([True,True,False]),"siem":random.choice([True,True,False]),"vulnerability_scanning":random.choice([True,True,False]),"identity_protection":random.choice([True,True,False]),"email_security":random.choice([True,True,False]),"cloud_security":random.choice([True,True,False]),"threat_intelligence":random.choice([True,True,False]),"incident_response":random.choice([True,True,False]),"compliance_reporting":random.choice([True,True,True]),"security_training":random.choice([True,True,False]),"api_access":random.choice([True,True,False]),"currency":"SAR","rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1800),"status":status or random.choice(["active","active","growing","maintenance","inactive"]),"notes":random.choice(["","SIEM monitoring","Compliance reporting","Endpoint protection","Incident response"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cybersecurity Consultant")
    def generate_cybersecurity_consultant(self,platform=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a cybersecurity consultant with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultant_id``, ``consultant_code``, ``platform_id``, ``platform_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``clients_served``, ``languages``, ``hourly_rate``, ``rating``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cybersecurity Consultant |
        """
        platform=platform or self.generate_cybersecurity_platform(); name=name or self._person()
        record={"consultant_id":f"csco_{secrets.token_hex(4)}","consultant_code":f"CONS-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@consultant.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Penetration Testing","Incident Response","SIEM","Cloud Security","Compliance","Network Security","Threat Hunting","Security Awareness"]),"certifications":random.sample(["CISSP","CISM","CEH","OSCP","Security+","ISO 27001 Lead Auditor","Cloud Security"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"clients_served":random.randint(5,300),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(220,900),2),"rating":round(random.uniform(4.1,5.0),1),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","on_assessment","on_leave","training","inactive"]),"notes":random.choice(["","Incident responder","Compliance expert","Bilingual","Cloud security"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cybersecurity Customer")
    def generate_cybersecurity_customer(self,platform=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates a cybersecurity customer with business details, endpoints, spend, compliance and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``platform_id``, ``platform_name``, ``name``, ``contact_name``, ``contact_email``, ``phone``, ``customer_type``, ``industry``, ``city``, ``district``, ``address``, ``employees_count``, ``endpoints_count``, ``servers_count``, ``monthly_spend``, ``security_team_size``, ``compliance_frameworks``, ``siem_enabled``, ``endpoint_protection``, ``cloud_enabled``, ``mfa_enabled``, ``security_training_enabled``, ``onboarding_complete``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cybersecurity Customer |
        """
        platform=platform or self.generate_cybersecurity_platform(); name=name or random.choice(["Al Noor Bank","Saudi Retail","Gulf Logistics","Crescent Tech","Falcon Energy","Oasis Healthcare","Cedar Group","Green Valley Group"])+" "+self._person(); endpoints=random.randint(20,12000)
        record={"customer_id":f"cscu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"contact_name":self._person(),"contact_email":f"security_{secrets.token_hex(3)}@customer.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","customer_type":customer_type or random.choice(["Banking","Retail","Healthcare","Logistics","Government","SaaS","Energy","Education"]),"industry":random.choice(["Banking","Retail","Healthcare","Logistics","Government","Technology","Energy","Education"]),"city":random.choice(self.CITIES),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","employees_count":random.randint(20,15000),"endpoints_count":endpoints,"servers_count":random.randint(5,800),"monthly_spend":round(random.uniform(2500,120000),2),"security_team_size":random.randint(1,120),"compliance_frameworks":random.sample(self.FRAMEWORKS,k=random.randint(1,4)),"siem_enabled":random.choice([True,True,False]),"endpoint_protection":random.choice([True,True,True]),"cloud_enabled":random.choice([True,True,False]),"mfa_enabled":random.choice([True,True,False]),"security_training_enabled":random.choice([True,True,False]),"onboarding_complete":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","High endpoint count","Compliance audit","MFA rollout","Incident response retainer"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Security Assessment")
    def generate_security_assessment(self,platform=None,customer=None,consultant=None,assessment_date=None,findings=None,status=None,overrides=None):
        """Generates a security assessment with findings, score, grade, pass status, fee, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``consultant`` (default ``None``): Optional consultant value; the default or a generated value is used when omitted.
        - ``assessment_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``findings`` (default ``None``): Optional findings value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``assessment_id``, ``assessment_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``consultant_id``, ``consultant_name``, ``date``, ``assessment_type``, ``scope``, ``findings_count``, ``findings``, ``critical_count``, ``high_count``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``next_assessment_months``, ``platform``, ``customer``, ``consultant``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Security Assessment |
        """
        platform=platform or self.generate_cybersecurity_platform(); customer=customer or self.generate_cybersecurity_customer(platform=platform); consultant=consultant or self.generate_cybersecurity_consultant(platform=platform); day=date.fromisoformat(str(assessment_date)) if assessment_date else self._date_from_days(0); count=int(findings) if findings is not None else random.randint(0,8); score=max(0,100-count*random.randint(7,14)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(1500,9000),2); vat=round(fee*0.15,2)
        record={"assessment_id":f"csa_{secrets.token_hex(4)}","assessment_code":f"ASMT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"consultant_id":consultant.get("consultant_id"),"consultant_name":consultant.get("name"),"date":day.isoformat(),"assessment_type":random.choice(["External Pen Test","Internal Pen Test","Vulnerability Scan","Cloud Security Review","SIEM Review","Endpoint Review","Incident Readiness","Full Security Assessment"]),"scope":random.choice(["External Network","Internal Network","Web Application","Cloud Environment","All Endpoints","Data Center","Hybrid"]),"findings_count":count,"findings":random.sample(["Weak passwords","Missing MFA","Unpatched server","Open firewall port","Misconfigured S3","Missing encryption","No logging","Phishing risk"],k=min(count,8)),"critical_count":random.randint(0,count),"high_count":random.randint(0,max(0,count-1)),"score":score,"grade":grade,"passed":score>=80,"corrective_action":"None" if score>=80 else random.choice(["Enable MFA","Patch servers","Close ports","Encrypt data","Enable logging","Security training"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"next_assessment_months":random.choice([3,6,12]),"platform":platform,"customer":customer,"consultant":consultant,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Findings prioritized","Remediation planned","Executive report ready","Re-test advised"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cybersecurity Incident")
    def generate_cybersecurity_incident(self,platform=None,customer=None,consultant=None,title=None,incident_date=None,severity=None,downtime_hours=None,status=None,overrides=None):
        """Generates a security incident with severity, downtime, affected assets, response cost, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``consultant`` (default ``None``): Optional consultant value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``incident_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``downtime_hours`` (default ``None``): Optional duration/value for downtime hours; generated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``incident_id``, ``incident_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``consultant_id``, ``consultant_name``, ``title``, ``category``, ``date``, ``start_time``, ``severity``, ``priority``, ``affected_assets``, ``affected_users``, ``downtime_hours``, ``containment_hours``, ``response_hours``, ``response_cost``, ``vat_percent``, ``vat_amount``, ``total``, ``data_exposed``, ``law_enforcement_notified``, ``root_cause``, ``platform``, ``customer``, ``consultant``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cybersecurity Incident |
        """
        platform=platform or self.generate_cybersecurity_platform(); customer=customer or self.generate_cybersecurity_customer(platform=platform); consultant=consultant or self.generate_cybersecurity_consultant(platform=platform); title=title or random.choice(["Phishing compromise","Ransomware attempt","Unauthorized access","Malware outbreak","Data leak","DDoS attack","Insider threat","Lost laptop"]); day=date.fromisoformat(str(incident_date)) if incident_date else self._date_from_days(0); sev=severity or random.choice(["Low","Medium","High","Critical"]); hours=float(downtime_hours) if downtime_hours is not None else round(random.uniform(0.5,24),1); rate=float(consultant.get("hourly_rate",350.0)); response_hours=round(hours*random.uniform(1.5,3.0)+2,1); response_cost=round(response_hours*rate,2); vat=round(response_cost*0.15,2)
        record={"incident_id":f"csi_{secrets.token_hex(4)}","incident_code":f"INC-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"consultant_id":consultant.get("consultant_id"),"consultant_name":consultant.get("name"),"title":title,"category":random.choice(["Malware","Phishing","Ransomware","Unauthorized Access","Data Leak","DDoS","Insider Threat","Lost Device"]),"date":day.isoformat(),"start_time":random.choice(["06:15","08:30","11:45","14:20","18:00","22:10"]),"severity":sev,"priority":{"Low":"P4","Medium":"P3","High":"P2","Critical":"P1"}.get(sev,"P3"),"affected_assets":random.randint(1,500),"affected_users":random.randint(1,2000),"downtime_hours":hours,"containment_hours":round(max(0.5,hours*random.uniform(0.4,0.9)),1),"response_hours":response_hours,"response_cost":response_cost,"vat_percent":15.0,"vat_amount":vat,"total":round(response_cost+vat,2),"data_exposed":random.choice([True,False]),"law_enforcement_notified":sev=="Critical" or random.choice([False,False,True]),"root_cause":random.choice(["Phishing email","Weak password","Unpatched software","Misconfiguration","Stolen credentials","Insider action"]),"platform":platform,"customer":customer,"consultant":consultant,"currency":"SAR","status":status or random.choice(["reported","investigating","contained","contained","resolved","closed","post_mortem"]),"notes":random.choice(["","Contained","Root cause identified","Customer notified","Post-mortem scheduled"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Remediation Task")
    def generate_remediation_task(self,platform=None,incident=None,customer=None,consultant=None,title=None,due_date=None,priority=None,estimated_hours=None,status=None,overrides=None):
        """Generates a remediation task with priority, estimated hours, hourly rate, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``incident`` (default ``None``): Optional incident value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``consultant`` (default ``None``): Optional consultant value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``due_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.
        - ``estimated_hours`` (default ``None``): Optional duration/value for estimated hours; generated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``task_id``, ``task_code``, ``platform_id``, ``incident_id``, ``incident_title``, ``customer_id``, ``customer_name``, ``consultant_id``, ``consultant_name``, ``title``, ``category``, ``due_date``, ``priority``, ``estimated_hours``, ``hourly_rate``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``assignee_name``, ``requires_change_window``, ``verification_required``, ``platform``, ``incident``, ``customer``, ``consultant``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Remediation Task |
        """
        platform=platform or self.generate_cybersecurity_platform(); incident=incident or self.generate_cybersecurity_incident(platform=platform); customer=customer or incident.get("customer") or self.generate_cybersecurity_customer(platform=platform); consultant=consultant or incident.get("consultant") or self.generate_cybersecurity_consultant(platform=platform); title=title or random.choice(["Patch vulnerable servers","Reset compromised passwords","Enable MFA","Close firewall ports","Deploy EDR agent","Update incident playbook","Revoke stale accounts"]); day=date.fromisoformat(str(due_date)) if due_date else (self._date_from_days(random.randint(1,14))); prio=priority or random.choice(["Low","Medium","High","Critical"]); hours=float(estimated_hours) if estimated_hours is not None else random.choice([2,4,6,8,12,16,24]); rate=float(consultant.get("hourly_rate",350.0)); cost=round(hours*rate,2); vat=round(cost*0.15,2)
        record={"task_id":f"csr_{secrets.token_hex(4)}","task_code":f"REM-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"incident_id":incident.get("incident_id"),"incident_title":incident.get("title"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"consultant_id":consultant.get("consultant_id"),"consultant_name":consultant.get("name"),"title":title,"category":random.choice(["Patching","Configuration","Access Control","Endpoint","Network","Training","Process","Monitoring"]),"due_date":day.isoformat(),"priority":prio,"estimated_hours":hours,"hourly_rate":rate,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"assignee_name":self._person(),"requires_change_window":random.choice([True,False]),"verification_required":True,"platform":platform,"incident":incident,"customer":customer,"consultant":consultant,"currency":"SAR","status":status or random.choice(["open","assigned","in_progress","completed","completed","verified","cancelled"]),"notes":random.choice(["","Patch planned","Change window required","Verification pending","Completed and verified"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cybersecurity Subscription")
    def generate_cybersecurity_subscription(self,platform=None,customer_name=None,plan=None,months=None,endpoints=None,start_date=None,status=None,overrides=None):
        """Generates a cybersecurity subscription with plan, endpoints, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``endpoints`` (default ``None``): Optional endpoints value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``platform_id``, ``platform_name``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``endpoints``, ``price_per_month``, ``modules_included``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``onboarding_included``, ``support_level``, ``auto_renew``, ``paid``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cybersecurity Subscription |
        """
        platform=platform or self.generate_cybersecurity_platform(); customer_name=customer_name or random.choice(["Al Noor Bank","Saudi Retail","Gulf Logistics","Crescent Tech","Falcon Energy","Oasis Healthcare","Cedar Group"]); plan=plan if plan in self.PLANS else random.choice(list(self.PLANS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); count=int(endpoints) if endpoints is not None else random.choice([25,50,100,250,500,1000]); price=float(self.PLANS[plan]); sub=round(price*(count/100.0 if plan=="Endpoint Add-on" else 1)*dur/12.0,2); dp=15 if dur>=12 else (8 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"subscription_id":f"cssub_{secrets.token_hex(4)}","subscription_number":f"SUB-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"customer_name":customer_name,"plan":plan,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"endpoints":count,"price_per_month":price,"modules_included":random.sample(platform.get("modules",self.MODULES),k=min(len(platform.get("modules",self.MODULES)),random.randint(5,9))),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"onboarding_included":True,"support_level":random.choice(["Standard","Priority","24/7","Dedicated"]),"auto_renew":random.choice([True,True,False]),"paid":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["trial","active","active","pending","paused","expired","cancelled"]),"notes":random.choice(["","Annual discount","Onboarding scheduled","24/7 support","Renewal in 30 days"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Compliance Audit")
    def generate_compliance_audit(self,platform=None,customer=None,consultant=None,framework=None,audit_date=None,controls_failed=None,status=None,overrides=None):
        """Generates a compliance audit with controls, score, grade, pass status, fee, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``consultant`` (default ``None``): Optional consultant value; the default or a generated value is used when omitted.
        - ``framework`` (default ``None``): Optional framework value; the default or a generated value is used when omitted.
        - ``audit_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``controls_failed`` (default ``None``): Optional controls failed value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``audit_id``, ``audit_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``consultant_id``, ``consultant_name``, ``framework``, ``date``, ``controls_total``, ``controls_passed``, ``controls_failed``, ``score``, ``grade``, ``passed``, ``failed_controls``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``next_audit_months``, ``certificate_issued``, ``platform``, ``customer``, ``consultant``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Compliance Audit |
        """
        platform=platform or self.generate_cybersecurity_platform(); customer=customer or self.generate_cybersecurity_customer(platform=platform); consultant=consultant or self.generate_cybersecurity_consultant(platform=platform); fw=framework or random.choice(self.FRAMEWORKS); day=date.fromisoformat(str(audit_date)) if audit_date else self._date_from_days(0); total=max(20,random.choice([40,60,80,100,120,150])); failed=int(controls_failed) if controls_failed is not None else random.randint(0,20); failed=min(failed,total); passed=total-failed; score=round(passed/total*100.0,1); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(2000,12000),2); vat=round(fee*0.15,2)
        record={"audit_id":f"csca_{secrets.token_hex(4)}","audit_code":f"AUD-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"consultant_id":consultant.get("consultant_id"),"consultant_name":consultant.get("name"),"framework":fw,"date":day.isoformat(),"controls_total":total,"controls_passed":passed,"controls_failed":failed,"score":score,"grade":grade,"passed":score>=80,"failed_controls":random.sample(["Access control","Logging","Encryption","Backup","Incident response","Vendor management","Training","Network segmentation"],k=min(failed,8)),"corrective_action":"None" if score>=80 else random.choice(["Fix access controls","Enable logging","Encrypt data","Test backups","Update incident plan"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"next_audit_months":random.choice([3,6,12]),"certificate_issued":score>=80,"platform":platform,"customer":customer,"consultant":consultant,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","passed","failed"]),"notes":random.choice(["","Audit passed","Controls failed","Remediation plan","Certificate issued"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Threat Alert")
    def generate_threat_alert(self,platform=None,customer=None,alert_name=None,alert_date=None,severity=None,status=None,overrides=None):
        """Generates a threat alert with severity, source, affected assets, risk score, response cost, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``alert_name`` (default ``None``): Optional alert name override; a realistic value is chosen when omitted.
        - ``alert_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``alert_id``, ``alert_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``alert_name``, ``date``, ``time``, ``severity``, ``risk_score``, ``source_ip``, ``destination``, ``affected_assets``, ``blocked``, ``false_positive``, ``response_cost``, ``vat_percent``, ``vat_amount``, ``total``, ``analyst_name``, ``platform``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Threat Alert |
        """
        platform=platform or self.generate_cybersecurity_platform(); customer=customer or self.generate_cybersecurity_customer(platform=platform); name=alert_name or random.choice(["Suspicious login","Malware detected","Port scan detected","Phishing email cluster","Unusual outbound traffic","Brute force attempt","Ransomware signature","Data exfiltration attempt"]); day=date.fromisoformat(str(alert_date)) if alert_date else self._date_from_days(0); sev=severity or random.choice(["Low","Medium","High","Critical"]); risk={"Low":25,"Medium":50,"High":75,"Critical":95}.get(sev,50)+random.randint(-8,5); risk=max(1,min(100,risk)); response_cost={"Low":500.0,"Medium":1500.0,"High":3000.0,"Critical":5000.0}.get(sev,1500.0); vat=round(response_cost*0.15,2)
        record={"alert_id":f"csal_{secrets.token_hex(4)}","alert_code":f"ALT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"alert_name":name,"date":day.isoformat(),"time":random.choice(["00:15","03:40","07:25","10:10","14:55","19:30","22:45"]),"severity":sev,"risk_score":risk,"source_ip":f"{random.randint(1,223)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,254)}","destination":random.choice(["Web Server","Mail Gateway","Database","VPN Gateway","Cloud Storage","Endpoint","Firewall"]),"affected_assets":random.randint(1,250),"blocked":random.choice([True,True,False]),"false_positive":random.choice([False,False,True]),"response_cost":response_cost,"vat_percent":15.0,"vat_amount":vat,"total":round(response_cost+vat,2),"analyst_name":self._person(),"platform":platform,"customer":customer,"currency":"SAR","status":status or random.choice(["new","triaged","investigating","blocked","resolved","resolved","false_positive"]),"notes":random.choice(["","Blocked at firewall","Analyst reviewing","False positive","Escalated"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cybersecurity Platform Invoice")
    def generate_cybersecurity_platform_invoice(self,platform=None,subscription=None,assessment=None,incident=None,remediation_task=None,compliance_audit=None,threat_alert=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled cybersecurity invoice from subscriptions, assessments, incidents, remediation, audits and alerts.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``assessment`` (default ``None``): Optional assessment value; the default or a generated value is used when omitted.
        - ``incident`` (default ``None``): Optional incident value; the default or a generated value is used when omitted.
        - ``remediation_task`` (default ``None``): Optional remediation task value; the default or a generated value is used when omitted.
        - ``compliance_audit`` (default ``None``): Optional compliance audit value; the default or a generated value is used when omitted.
        - ``threat_alert`` (default ``None``): Optional threat alert value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``platform_id``, ``platform_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``platform``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cybersecurity Platform Invoice |
        """
        platform=platform or self.generate_cybersecurity_platform(); items=[]
        if subscription: items.append({"description":f"{subscription.get('plan','')} ({subscription.get('endpoints',0)} endpoints, {subscription.get('months',1)} months)","quantity":1,"unit_price":float(subscription.get("subtotal",0.0))})
        if assessment: items.append({"description":f"Security assessment: {assessment.get('assessment_type','')}","quantity":1,"unit_price":float(assessment.get("fee",0.0))})
        if incident: items.append({"description":f"Incident response: {incident.get('title','')} ({incident.get('response_hours',0)}h)","quantity":1,"unit_price":float(incident.get("response_cost",0.0))})
        if remediation_task: items.append({"description":f"Remediation: {remediation_task.get('title','')} ({remediation_task.get('estimated_hours',0)}h)","quantity":1,"unit_price":float(remediation_task.get("cost",0.0))})
        if compliance_audit: items.append({"description":f"Compliance audit: {compliance_audit.get('framework','')}","quantity":1,"unit_price":float(compliance_audit.get("fee",0.0))})
        if threat_alert: items.append({"description":f"Threat alert response: {threat_alert.get('alert_name','')}","quantity":1,"unit_price":float(threat_alert.get("response_cost",0.0))})
        if not items: items.append({"description":"Cybersecurity platform subscription","quantity":1,"unit_price":float(self.PLANS["Starter"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"csi2_{secrets.token_hex(4)}","invoice_number":f"INV-SEC-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=15)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Online","Cheque"]),"platform":platform,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Subscription included","Incident response included","Compliance audit included"])}
        return self._merge_overrides(record,overrides)
