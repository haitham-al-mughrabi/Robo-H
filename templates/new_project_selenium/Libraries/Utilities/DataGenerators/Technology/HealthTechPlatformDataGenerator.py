import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class HealthTechPlatformDataGenerator:
    """Robot Framework library for health-tech platform test data: platforms, consultants, provider customers, patient enrollments, remote readings, care plans, appointments, subscriptions, compliance audits and invoices.

    Generators are dynamic, derive risk levels and alerts, care plan visit balances and totals, appointment fees, subscription discounts, audit scores and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${platform}= | Generate HealthTech Platform | city=Riyadh |
    | ${reading}= | Generate HealthTech Remote Reading | metric=Blood Glucose | value=180 |
    | ${plan}= | Generate HealthTech Care Plan | weeks=12 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    MODULES=["Patient Portal","Remote Monitoring","Telehealth","Care Plans","Appointment Scheduling","EHR Integration","Medication Reminders","Lab Results","Secure Messaging","Billing","Analytics","Compliance"]
    PLANS={"Starter":499.0,"Growth":1299.0,"Professional":2799.0,"Enterprise":5999.0,"Patient Add-on":699.0,"Remote Monitoring Add-on":999.0}
    FRAMEWORKS=["HIPAA","GDPR","ISO 27001","SOC 2","NIST","HITRUST"]
    PROGRAMS=["Remote Monitoring","Chronic Care","Diabetes Care","Hypertension Care","Post-Op Care","Maternal Care","Mental Health","Senior Care"]
    METRICS=["Blood Pressure Systolic","Blood Glucose","Heart Rate","SpO2","Weight","Temperature","Steps","Medication Adherence"]
    PROVIDER_TYPES=["Clinic","Hospital","Home Care","Telehealth","Diagnostic Lab","Pharmacy","Insurer","Rehab Center"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    PLATFORMS=["CareNova","Al Noor HealthTech","MedBridge","HealthIQ","Crescent Health","Falcon HealthTech","Oasis Care","BrightCare"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(HealthTechPlatformDataGenerator.NAMES)} {random.choice(HealthTechPlatformDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get HealthTech Modules")
    def get_healthtech_modules(self):
        """Returns supported health-tech platform modules.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get HealthTech Modules |
        """
        return list(self.MODULES)
    @keyword("Get HealthTech Plans")
    def get_healthtech_plans(self):
        """Returns supported health-tech subscription plans.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get HealthTech Plans |
        """
        return list(self.PLANS.keys())
    @keyword("Generate HealthTech Platform")
    def generate_healthtech_platform(self,name=None,city=None,status=None,overrides=None):
        """Generates a health-tech platform with modules, plans, features, integrations and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``platform_id``, ``platform_code``, ``name``, ``founder_name``, ``ceo_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``employees_count``, ``customers_count``, ``modules``, ``plans``, ``languages``, ``frameworks_supported``, ``patient_portal``, ``remote_monitoring``, ``telehealth``, ``care_plans``, ``appointment_scheduling``, ``ehr_integration``, ``medication_reminders``, ``lab_results``, ``secure_messaging``, ``billing``, ``analytics``, ``api_access``, ``currency``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HealthTech Platform |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.PLATFORMS)} {city}"
        record={"platform_id":f"htp_{secrets.token_hex(4)}","platform_code":f"HTH-{city[:3].upper()}-{random.randint(10,99)}","name":name,"founder_name":self._person(),"ceo_name":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Financial District'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"support_{secrets.token_hex(3)}@healthtech.example.sa","website":f"https://www.healthtech_{secrets.token_hex(2)}.example.sa","employees_count":random.randint(5,350),"customers_count":random.randint(10,1800),"modules":random.sample(self.MODULES,k=random.randint(6,11)),"plans":list(self.PLANS.keys()),"languages":random.sample(["Arabic","English","French","Urdu"],k=random.randint(1,3)),"frameworks_supported":random.sample(self.FRAMEWORKS,k=random.randint(3,5)),"patient_portal":random.choice([True,True,True]),"remote_monitoring":random.choice([True,True,True]),"telehealth":random.choice([True,True,False]),"care_plans":random.choice([True,True,False]),"appointment_scheduling":random.choice([True,True,False]),"ehr_integration":random.choice([True,True,False]),"medication_reminders":random.choice([True,True,False]),"lab_results":random.choice([True,True,False]),"secure_messaging":random.choice([True,True,False]),"billing":random.choice([True,True,False]),"analytics":random.choice([True,True,False]),"api_access":random.choice([True,True,False]),"currency":"SAR","rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1600),"status":status or random.choice(["active","active","growing","maintenance","inactive"]),"notes":random.choice(["","Remote monitoring","Telehealth","EHR integration","Care plans"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HealthTech Consultant")
    def generate_healthtech_consultant(self,platform=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a health-tech consultant with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultant_id``, ``consultant_code``, ``platform_id``, ``platform_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``providers_supported``, ``languages``, ``hourly_rate``, ``rating``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HealthTech Consultant |
        """
        platform=platform or self.generate_healthtech_platform(); name=name or self._person()
        record={"consultant_id":f"htco_{secrets.token_hex(4)}","consultant_code":f"CONS-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@consultant.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Telehealth","Remote Monitoring","Care Plans","EHR Integration","Clinical Workflow","Compliance","Health Analytics","Patient Engagement"]),"certifications":random.sample(["Health Informatics","PMP","HIPAA","Clinical Safety","HL7 FHIR","Lean Healthcare"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"providers_supported":random.randint(5,250),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(180,750),2),"rating":round(random.uniform(4.1,5.0),1),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","on_project","on_leave","training","inactive"]),"notes":random.choice(["","Remote monitoring expert","Compliance focused","Bilingual","Care plans specialist"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HealthTech Customer")
    def generate_healthtech_customer(self,platform=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates a health-tech customer with provider type, patients, clinicians, spend and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``platform_id``, ``platform_name``, ``name``, ``contact_name``, ``contact_email``, ``phone``, ``customer_type``, ``city``, ``district``, ``address``, ``patients_count``, ``clinicians_count``, ``monthly_spend``, ``programs``, ``remote_monitoring_enabled``, ``telehealth_enabled``, ``care_plans_enabled``, ``patient_portal_enabled``, ``ehr_integrated``, ``compliance_frameworks``, ``onboarding_complete``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HealthTech Customer |
        """
        platform=platform or self.generate_healthtech_platform(); name=name or random.choice(["Al Noor Hospital","Saudi Clinics","Gulf Medical Group","Crescent Health","Falcon Medical","Oasis Care","Cedar Clinic","Green Valley Hospital"])+" "+self._person(); patients=random.randint(50,50000)
        record={"customer_id":f"htcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"contact_name":self._person(),"contact_email":f"care_{secrets.token_hex(3)}@customer.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","customer_type":customer_type or random.choice(self.PROVIDER_TYPES),"city":random.choice(self.CITIES),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","patients_count":patients,"clinicians_count":random.randint(2,300),"monthly_spend":round(random.uniform(2000,90000),2),"programs":random.sample(self.PROGRAMS,k=random.randint(2,5)),"remote_monitoring_enabled":random.choice([True,True,False]),"telehealth_enabled":random.choice([True,True,False]),"care_plans_enabled":random.choice([True,True,False]),"patient_portal_enabled":random.choice([True,True,False]),"ehr_integrated":random.choice([True,True,False]),"compliance_frameworks":random.sample(self.FRAMEWORKS,k=random.randint(1,3)),"onboarding_complete":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Remote monitoring rollout","Telehealth expansion","EHR integration","Compliance review"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HealthTech Enrollment")
    def generate_healthtech_enrollment(self,platform=None,customer=None,patient_name=None,program=None,start_date=None,risk_score=None,status=None,overrides=None):
        """Generates a patient enrollment with program, risk score, risk level, fee and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``patient_name`` (default ``None``): Optional patient name override.
        - ``program`` (default ``None``): Optional program value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``risk_score`` (default ``None``): Optional risk score value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``enrollment_id``, ``enrollment_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``patient_name``, ``patient_email``, ``program``, ``start_date``, ``risk_score``, ``risk_level``, ``age``, ``gender``, ``primary_condition``, ``devices_assigned``, ``device_installed``, ``consent_signed``, ``care_team_assigned``, ``monitoring_enabled``, ``monthly_fee``, ``platform``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HealthTech Enrollment |
        """
        platform=platform or self.generate_healthtech_platform(); customer=customer or self.generate_healthtech_customer(platform=platform); patient_name=patient_name or self._person(); program=program or random.choice(self.PROGRAMS); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); score=int(risk_score) if risk_score is not None else random.randint(1,100); level="Low" if score<=33 else ("Medium" if score<=66 else "High")
        record={"enrollment_id":f"hte_{secrets.token_hex(4)}","enrollment_code":f"ENR-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"patient_name":patient_name,"patient_email":f"{patient_name.lower().replace(' ','.')}_{random.randint(10,99)}@patient.example.sa","program":program,"start_date":day.isoformat(),"risk_score":score,"risk_level":level,"age":random.randint(1,90),"gender":random.choice(["Male","Female"]),"primary_condition":random.choice(["Diabetes","Hypertension","Heart Disease","COPD","Pregnancy","Post-Surgery","Anxiety","General Wellness"]),"devices_assigned":random.sample(["Blood Pressure Cuff","Glucose Meter","Oximeter","Weight Scale","Thermometer","Wearable","Medication Box"],k=random.randint(1,4)),"device_installed":random.choice([True,True,False]),"consent_signed":random.choice([True,True,True]),"care_team_assigned":True,"monitoring_enabled":random.choice([True,True,False]),"monthly_fee":round(random.uniform(60,250),2),"platform":platform,"customer":customer,"currency":"SAR","status":status or random.choice(["enrolled","active","active","monitoring","paused","completed","inactive"]),"notes":random.choice(["","Device installed","Care team assigned","High-risk monitoring","Consent signed"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HealthTech Remote Reading")
    def generate_healthtech_remote_reading(self,platform=None,enrollment=None,metric=None,reading_date=None,value=None,threshold=None,status=None,overrides=None):
        """Generates a remote monitoring reading with value, threshold, alert flag, unit and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``enrollment`` (default ``None``): Optional enrollment value; the default or a generated value is used when omitted.
        - ``metric`` (default ``None``): Optional metric value; the default or a generated value is used when omitted.
        - ``reading_date`` (default ``None``): Optional reading date override (ISO date).
        - ``value`` (default ``None``): Value to use or validate.
        - ``threshold`` (default ``None``): Optional threshold value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``reading_id``, ``reading_code``, ``platform_id``, ``enrollment_id``, ``customer_id``, ``patient_name``, ``program``, ``metric``, ``date``, ``time``, ``value``, ``unit``, ``threshold``, ``alert``, ``alert_level``, ``reviewed_by``, ``device_id``, ``platform``, ``enrollment``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HealthTech Remote Reading |
        """
        platform=platform or self.generate_healthtech_platform(); enrollment=enrollment or self.generate_healthtech_enrollment(platform=platform); metric=metric or random.choice(self.METRICS); day=date.fromisoformat(str(reading_date)) if reading_date else self._date_from_days(0); val=float(value) if value is not None else round(random.uniform(50,180),1); thresholds={"Blood Pressure Systolic":140,"Blood Glucose":140,"Heart Rate":100,"SpO2":94,"Weight":80,"Temperature":37.5,"Steps":5000,"Medication Adherence":80}; threshold=float(threshold) if threshold is not None else float(thresholds.get(metric,100)); units={"Blood Pressure Systolic":"mmHg","Blood Glucose":"mg/dL","Heart Rate":"bpm","SpO2":"%","Weight":"kg","Temperature":"C","Steps":"steps","Medication Adherence":"%"}; low_alert=metric in ("SpO2","Steps","Medication Adherence"); alert=val<threshold if low_alert else val>threshold
        record={"reading_id":f"htr_{secrets.token_hex(4)}","reading_code":f"RDG-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"enrollment_id":enrollment.get("enrollment_id"),"customer_id":enrollment.get("customer_id"),"patient_name":enrollment.get("patient_name"),"program":enrollment.get("program"),"metric":metric,"date":day.isoformat(),"time":random.choice(["06:15","08:30","10:45","12:20","16:40","19:15","21:30"]),"value":val,"unit":units.get(metric,"unit"),"threshold":threshold,"alert":alert,"alert_level":"Warning" if alert else "Normal","reviewed_by":self._person() if alert else "","device_id":f"DEV-{random.randint(1000,9999)}","platform":platform,"enrollment":enrollment,"currency":"SAR","status":status or random.choice(["received","received","normal","alert","reviewed"]),"notes":random.choice(["","Reading received","Threshold exceeded","Low reading","Care team notified"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HealthTech Care Plan")
    def generate_healthtech_care_plan(self,platform=None,enrollment=None,clinician=None,plan_name=None,start_date=None,weeks=None,status=None,overrides=None):
        """Generates a care plan with visits, goals, cost, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``enrollment`` (default ``None``): Optional enrollment value; the default or a generated value is used when omitted.
        - ``clinician`` (default ``None``): Optional clinician value; the default or a generated value is used when omitted.
        - ``plan_name`` (default ``None``): Optional plan name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``platform_id``, ``enrollment_id``, ``customer_id``, ``patient_name``, ``clinician_name``, ``plan_name``, ``start_date``, ``end_date``, ``weeks``, ``visits_included``, ``visits_completed``, ``visits_remaining``, ``goals``, ``monitoring_metrics``, ``per_visit_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``review_date``, ``platform``, ``enrollment``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HealthTech Care Plan |
        """
        platform=platform or self.generate_healthtech_platform(); enrollment=enrollment or self.generate_healthtech_enrollment(platform=platform); clinician=clinician or self._person(); plan_name=plan_name or random.choice(["Diabetes Care Plan","Hypertension Plan","Remote Monitoring Plan","Post-Op Recovery Plan","Maternal Care Plan","Mental Health Plan","Senior Care Plan","Wellness Plan"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(weeks) if weeks is not None else random.choice([4,8,12,24]); visits=max(1,(dur+1)//2); per=round(random.uniform(100,450),2); sub=round(per*visits,2); dp=10 if dur>=12 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"plan_id":f"htpl_{secrets.token_hex(4)}","plan_code":f"PLAN-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"enrollment_id":enrollment.get("enrollment_id"),"customer_id":enrollment.get("customer_id"),"patient_name":enrollment.get("patient_name"),"clinician_name":clinician,"plan_name":plan_name,"start_date":day.isoformat(),"end_date":(day+timedelta(weeks=dur)).isoformat(),"weeks":dur,"visits_included":visits,"visits_completed":random.randint(0,visits),"visits_remaining":0,"goals":random.sample(["Control blood pressure","Control glucose","Prevent readmission","Improve medication adherence","Increase activity","Improve recovery"],k=random.randint(2,4)),"monitoring_metrics":random.sample(self.METRICS,k=random.randint(2,4)),"per_visit_fee":per,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"review_date":(day+timedelta(weeks=random.choice([1,2,4]))).isoformat(),"platform":platform,"enrollment":enrollment,"currency":"SAR","status":status or random.choice(["draft","active","active","completed","cancelled"]),"notes":random.choice(["","Goals reviewed","Remote monitoring assigned","Goals reviewed","Care team assigned"])}
        record["visits_remaining"]=max(0,visits-int(record["visits_completed"]))
        return self._merge_overrides(record,overrides)
    @keyword("Generate HealthTech Appointment")
    def generate_healthtech_appointment(self,platform=None,customer=None,enrollment=None,provider_name=None,appointment_type=None,start_date=None,status=None,overrides=None):
        """Generates a health-tech appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``enrollment`` (default ``None``): Optional enrollment value; the default or a generated value is used when omitted.
        - ``provider_name`` (default ``None``): Optional provider name override; a realistic value is chosen when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``enrollment_id``, ``patient_name``, ``provider_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``reminder_sent``, ``telehealth_link``, ``platform``, ``customer``, ``enrollment``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HealthTech Appointment |
        """
        platform=platform or self.generate_healthtech_platform(); enrollment=enrollment or self.generate_healthtech_enrollment(platform=platform); customer=customer or enrollment.get("customer") or self.generate_healthtech_customer(platform=platform); provider_name=provider_name or self._person(); apt=appointment_type or random.choice(["Video Visit","In-Person Visit","Remote Review","Annual Check","Follow-up","Care Plan Review","Medication Review"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); st=random.choice(["08:30","09:30","10:30","11:30","13:00","14:30","16:00"]); h,m=(int(x) for x in st.split(":")[:2]); starts=datetime(day.year,day.month,day.day,h,m,tzinfo=timezone.utc); dur=random.choice([15,20,30,45]); fee={"Video Visit":150.0,"In-Person Visit":250.0,"Remote Review":100.0,"Annual Check":350.0,"Follow-up":120.0,"Care Plan Review":130.0,"Medication Review":90.0}.get(apt,150.0); vat=round(fee*0.15,2)
        record={"appointment_id":f"hta_{secrets.token_hex(4)}","appointment_code":f"APT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"enrollment_id":enrollment.get("enrollment_id"),"patient_name":enrollment.get("patient_name"),"provider_name":provider_name,"appointment_type":apt,"date":day.isoformat(),"start_time":st,"start_at":self._iso(starts),"end_at":self._iso(starts+timedelta(minutes=dur)),"duration_minutes":dur,"room":random.choice(["Telehealth","Room 1","Room 2","Clinic","Remote Review"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"reminder_sent":random.choice([True,True,False]),"telehealth_link":f"https://meet.example.sa/{secrets.token_hex(3)}" if apt in ("Video Visit","Remote Review") else "","platform":platform,"customer":customer,"enrollment":enrollment,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Telehealth link sent","Remote review","Patient confirmed","Follow-up visit"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HealthTech Subscription")
    def generate_healthtech_subscription(self,platform=None,customer_name=None,plan=None,months=None,patients=None,start_date=None,status=None,overrides=None):
        """Generates a health-tech subscription with plan, patients, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``patients`` (default ``None``): Optional patients value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``platform_id``, ``platform_name``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``patients``, ``price_per_month``, ``modules_included``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``onboarding_included``, ``support_level``, ``auto_renew``, ``paid``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HealthTech Subscription |
        """
        platform=platform or self.generate_healthtech_platform(); customer_name=customer_name or random.choice(["Al Noor Hospital","Saudi Clinics","Gulf Medical Group","Crescent Health","Falcon Medical","Oasis Care","Cedar Clinic"]); plan=plan if plan in self.PLANS else random.choice(list(self.PLANS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); count=int(patients) if patients is not None else random.choice([50,100,250,500,1000]); price=float(self.PLANS[plan]); sub=round(price*(count/100.0 if plan in ("Patient Add-on","Remote Monitoring Add-on") else 1)*dur/12.0,2); dp=15 if dur>=12 else (8 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"subscription_id":f"htsub_{secrets.token_hex(4)}","subscription_number":f"SUB-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"customer_name":customer_name,"plan":plan,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"patients":count,"price_per_month":price,"modules_included":random.sample(platform.get("modules",self.MODULES),k=min(len(platform.get("modules",self.MODULES)),random.randint(5,9))),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"onboarding_included":True,"support_level":random.choice(["Standard","Priority","24/7","Dedicated"]),"auto_renew":random.choice([True,True,False]),"paid":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["trial","active","active","pending","paused","expired","cancelled"]),"notes":random.choice(["","Annual discount","Onboarding scheduled","24/7 support","Renewal in 30 days"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HealthTech Compliance Audit")
    def generate_healthtech_compliance_audit(self,platform=None,customer=None,consultant=None,framework=None,audit_date=None,controls_failed=None,status=None,overrides=None):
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
        | ${result}= | Generate HealthTech Compliance Audit |
        """
        platform=platform or self.generate_healthtech_platform(); customer=customer or self.generate_healthtech_customer(platform=platform); consultant=consultant or self.generate_healthtech_consultant(platform=platform); fw=framework or random.choice(self.FRAMEWORKS); day=date.fromisoformat(str(audit_date)) if audit_date else self._date_from_days(0); total=max(20,random.choice([40,60,80,100,120,150])); failed=int(controls_failed) if controls_failed is not None else random.randint(0,20); failed=min(failed,total); passed=total-failed; score=round(passed/total*100.0,1); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(2000,12000),2); vat=round(fee*0.15,2)
        record={"audit_id":f"htca_{secrets.token_hex(4)}","audit_code":f"AUD-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"consultant_id":consultant.get("consultant_id"),"consultant_name":consultant.get("name"),"framework":fw,"date":day.isoformat(),"controls_total":total,"controls_passed":passed,"controls_failed":failed,"score":score,"grade":grade,"passed":score>=80,"failed_controls":random.sample(["Access control","Audit logging","Encryption","Consent management","Data retention","Backup","Incident response","Vendor management"],k=min(failed,8)),"corrective_action":"None" if score>=80 else random.choice(["Fix access controls","Enable audit logs","Encrypt data","Update consent workflow","Review retention policy"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"next_audit_months":random.choice([3,6,12]),"certificate_issued":score>=80,"platform":platform,"customer":customer,"consultant":consultant,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","passed","failed"]),"notes":random.choice(["","Audit passed","Controls failed","Remediation plan","Certificate issued"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HealthTech Platform Invoice")
    def generate_healthtech_platform_invoice(self,platform=None,subscription=None,care_plan=None,appointment=None,compliance_audit=None,enrollment=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled health-tech invoice from subscriptions, care plans, appointments and compliance audits.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``care_plan`` (default ``None``): Optional care plan value; the default or a generated value is used when omitted.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``compliance_audit`` (default ``None``): Optional compliance audit value; the default or a generated value is used when omitted.
        - ``enrollment`` (default ``None``): Optional enrollment value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``platform_id``, ``platform_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``platform``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HealthTech Platform Invoice |
        """
        platform=platform or self.generate_healthtech_platform(); items=[]
        if subscription: items.append({"description":f"{subscription.get('plan','')} ({subscription.get('patients',0)} patients, {subscription.get('months',1)} months)","quantity":1,"unit_price":float(subscription.get("subtotal",0.0))})
        if care_plan: items.append({"description":f"Care plan: {care_plan.get('plan_name','')}","quantity":1,"unit_price":float(care_plan.get("subtotal",0.0))})
        if appointment: items.append({"description":f"{appointment.get('appointment_type','Appointment')}","quantity":1,"unit_price":float(appointment.get("fee",0.0))})
        if compliance_audit: items.append({"description":f"Compliance audit: {compliance_audit.get('framework','')}","quantity":1,"unit_price":float(compliance_audit.get("fee",0.0))})
        if not items and enrollment: items.append({"description":f"Remote monitoring enrollment: {enrollment.get('patient_name','')}","quantity":1,"unit_price":float(enrollment.get("monthly_fee",100.0))})
        if not items: items.append({"description":"HealthTech platform subscription","quantity":1,"unit_price":float(self.PLANS["Starter"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"hti_{secrets.token_hex(4)}","invoice_number":f"INV-HTH-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=15)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Online","Cheque"]),"platform":platform,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Subscription included","Care plan included","Compliance audit included"])}
        return self._merge_overrides(record,overrides)
