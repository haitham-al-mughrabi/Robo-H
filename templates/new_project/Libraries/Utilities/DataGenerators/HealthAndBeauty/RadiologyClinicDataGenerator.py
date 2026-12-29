import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class RadiologyClinicDataGenerator:
    """Robot Framework library for radiology-clinic test data: clinics, radiologists, patients, orders, scans, reports, procedures, prescriptions, appointments and invoices.

    Generators are dynamic, derive scan scores, critical findings, report and procedure totals, prescription totals, appointment fees and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${clinic}= | Generate Radiology Clinic | city=Riyadh |
    | ${scan}= | Generate Radiology Scan | modality=MRI | body_part=Brain |
    | ${report}= | Generate Radiology Report | critical=True |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    MODALITIES=["X-Ray","CT","MRI","Ultrasound","Mammography","PET Scan","Fluoroscopy","DEXA"]
    PROCEDURES=["Biopsy","Drainage","Angiography","Interventional Radiology","Contrast Injection","Bone Densitometry","Nuclear Medicine","Echo Study"]
    BODY_PARTS=["Brain","Chest","Abdomen","Pelvis","Spine","Knee","Shoulder","Liver","Kidney","Heart","Breast","Wrist"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLINICS=["Radiology Center","Al Noor Imaging","ClearScan","Crescent Radiology","Prime Imaging Center","Oasis Diagnostics","Falcon Imaging","BrightScan"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(RadiologyClinicDataGenerator.NAMES)} {random.choice(RadiologyClinicDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Radiology Modalities")
    def get_radiology_modalities(self):
        """Returns supported radiology imaging modalities.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Radiology Modalities |
        """
        return list(self.MODALITIES)
    @keyword("Get Radiology Procedures")
    def get_radiology_procedures(self):
        """Returns supported radiology and interventional procedures.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Radiology Procedures |
        """
        return list(self.PROCEDURES)
    @keyword("Generate Radiology Clinic")
    def generate_radiology_clinic(self,name=None,city=None,status=None,overrides=None):
        """Generates a radiology clinic with radiologists, modalities, scanners, services and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``radiologists_count``, ``scan_rooms``, ``modalities``, ``procedures_available``, ``xray_service``, ``ct_service``, ``mri_service``, ``ultrasound_service``, ``mammography_service``, ``pet_service``, ``interventional_service``, ``cardiac_imaging``, ``contrast_available``, ``mobile_service``, ``insurance_accepted``, ``report_hours``, ``scan_from``, ``report_fee``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Radiology Clinic |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLINICS)} {city}"
        record={"clinic_id":f"rad_{secrets.token_hex(4)}","clinic_code":f"RAD-{city[:3].upper()}-{random.randint(10,99)}","name":name,"medical_director":self._person(),"clinic_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"scan_{secrets.token_hex(3)}@radiology.example.sa","website":f"https://www.radiology_{secrets.token_hex(2)}.example.sa","radiologists_count":random.randint(1,15),"scan_rooms":random.randint(2,12),"modalities":random.sample(self.MODALITIES,k=random.randint(4,7)),"procedures_available":random.sample(self.PROCEDURES,k=random.randint(4,7)),"xray_service":random.choice([True,True,True]),"ct_service":random.choice([True,True,False]),"mri_service":random.choice([True,True,False]),"ultrasound_service":random.choice([True,True,False]),"mammography_service":random.choice([True,True,False]),"pet_service":random.choice([True,False]),"interventional_service":random.choice([True,True,False]),"cardiac_imaging":random.choice([True,True,False]),"contrast_available":random.choice([True,True,False]),"mobile_service":random.choice([True,False]),"insurance_accepted":random.choice([True,True,False]),"report_hours":random.choice([2,4,6,12,24]),"scan_from":round(random.uniform(150,600),2),"report_fee":round(random.uniform(50,200),2),"opening_hours":random.choice(["08:00-22:00","07:00-23:00","24 hours","Sun-Thu 08:00-20:00"]),"staff_count":random.randint(10,160),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1800),"currency":"SAR","status":status or random.choice(["open","open","busy","maintenance","closed"]),"notes":random.choice(["","MRI and CT","Fast reports","Interventional radiology","Cardiac imaging"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Radiologist")
    def generate_radiologist(self,clinic=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a radiologist with specialty, certifications, languages, experience and fee.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``radiologist_id``, ``doctor_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``experience_years``, ``scans_read``, ``languages``, ``consultation_fee``, ``rating``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Radiologist |
        """
        clinic=clinic or self.generate_radiology_clinic(); name=name or self._person()
        record={"radiologist_id":f"radd_{secrets.token_hex(4)}","doctor_code":f"DR-{random.randint(10000,99999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@doctor.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Neuroradiology","Musculoskeletal","Body Imaging","Cardiothoracic","Breast Imaging","Pediatric Radiology","Interventional Radiology","Nuclear Medicine"]),"license_number":f"MED-{random.randint(10000,99999)}","certifications":random.sample(["Saudi Board","Arab Board","Radiology Fellowship","MRI Certification","CT Certification","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,30),"scans_read":random.randint(100,12000),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"consultation_fee":round(random.uniform(200,750),2),"rating":round(random.uniform(4.1,5.0),1),"clinic":clinic,"currency":"SAR","status":status or random.choice(["active","on_duty","reading","in_procedure","on_leave","training","inactive"]),"notes":random.choice(["","MRI expert","Interventional specialist","Bilingual","Fast report turnaround"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Radiology Patient")
    def generate_radiology_patient(self,clinic=None,name=None,condition=None,severity_score=None,status=None,overrides=None):
        """Generates a radiology patient with condition, severity level, body area, contrast flags and contacts.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``severity_score`` (default ``None``): Optional severity score value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age``, ``gender``, ``primary_condition``, ``conditions``, ``severity_score``, ``severity_level``, ``body_part``, ``pregnant``, ``kidney_function_ok``, ``metal_implants``, ``allergies``, ``previous_surgeries``, ``mobility_aid``, ``insurance_provider``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Radiology Patient |
        """
        clinic=clinic or self.generate_radiology_clinic(); name=name or self._person(); cond=condition or random.choice(["Fracture","Tumor","Inflammation","Stenosis","Lesion","Infection","Trauma","Degenerative Disease"]); sev=float(severity_score) if severity_score is not None else round(random.uniform(1,10),1); level="Mild" if sev<=3 else ("Moderate" if sev<=6 else ("Severe" if sev<=8 else "Critical"))
        record={"patient_id":f"radp_{secrets.token_hex(4)}","patient_code":f"PAT-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@patient.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","age":random.randint(1,90),"gender":random.choice(["Male","Female"]),"primary_condition":cond,"conditions":random.sample(["Fracture","Tumor","Inflammation","Stenosis","Lesion","Infection","Trauma","Degenerative Disease"],k=random.randint(1,3)),"severity_score":sev,"severity_level":level,"body_part":random.choice(self.BODY_PARTS),"pregnant":random.choice([False,False,False,True]),"kidney_function_ok":random.choice([True,True,False]),"metal_implants":random.choice([False,False,True]),"allergies":random.sample(["Contrast","Iodine","Penicillin","Latex","None"],k=random.randint(1,2)),"previous_surgeries":random.choice([False,False,True]),"mobility_aid":random.choice([True,False]),"insurance_provider":random.choice(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Self-pay"]),"clinic":clinic,"currency":"SAR","status":status or random.choice(["new","active","scheduled","scanned","reported","follow_up","discharged"]),"notes":random.choice(["","Contrast allergy noted","MRI safety checked","Report pending","Follow-up imaging advised"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Radiology Order")
    def generate_radiology_order(self,clinic=None,patient=None,radiologist=None,modality=None,body_part=None,order_date=None,priority=None,status=None,overrides=None):
        """Generates a radiology order with modality, body part, priority, clinical notes and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``radiologist`` (default ``None``): Optional radiologist value; the default or a generated value is used when omitted.
        - ``modality`` (default ``None``): Optional modality value; the default or a generated value is used when omitted.
        - ``body_part`` (default ``None``): Optional body part value; the default or a generated value is used when omitted.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``clinic_id``, ``patient_id``, ``patient_name``, ``radiologist_id``, ``radiologist_name``, ``date``, ``modality``, ``body_part``, ``priority``, ``clinical_indication``, ``contrast_required``, ``with_and_without_contrast``, ``pregnancy_check_required``, ``renal_function_check_required``, ``ordering_physician``, ``clinic``, ``patient``, ``radiologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Radiology Order |
        """
        clinic=clinic or self.generate_radiology_clinic(); patient=patient or self.generate_radiology_patient(clinic=clinic); doc=radiologist or self.generate_radiologist(clinic=clinic); modality=modality or random.choice(clinic.get("modalities",self.MODALITIES)); body=body_part or patient.get("body_part") or random.choice(self.BODY_PARTS); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); prio=priority or random.choice(["Routine","Urgent","STAT"])
        record={"order_id":f"rado_{secrets.token_hex(4)}","order_number":f"ORD-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"radiologist_id":doc.get("radiologist_id"),"radiologist_name":doc.get("name"),"date":day.isoformat(),"modality":modality,"body_part":body,"priority":prio,"clinical_indication":random.choice(["Pain evaluation","Trauma","Tumor staging","Infection workup","Post-op review","Screening","Follow-up"]),"contrast_required":modality in ("CT","MRI","PET Scan") and random.choice([True,True,False]),"with_and_without_contrast":random.choice([True,False]),"pregnancy_check_required":patient.get("pregnant",False),"renal_function_check_required":not patient.get("kidney_function_ok",True),"ordering_physician":self._person(),"clinic":clinic,"patient":patient,"radiologist":doc,"currency":"SAR","status":status or random.choice(["ordered","scheduled","scheduled","in_progress","completed","cancelled"]),"notes":random.choice(["","STAT priority","Contrast requested","Safety checklist required","Scheduled"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Radiology Scan")
    def generate_radiology_scan(self,clinic=None,order=None,patient=None,radiologist=None,modality=None,body_part=None,scan_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a radiology scan with modality, findings score, critical flag, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``radiologist`` (default ``None``): Optional radiologist value; the default or a generated value is used when omitted.
        - ``modality`` (default ``None``): Optional modality value; the default or a generated value is used when omitted.
        - ``body_part`` (default ``None``): Optional body part value; the default or a generated value is used when omitted.
        - ``scan_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``scan_id``, ``scan_code``, ``clinic_id``, ``order_id``, ``patient_id``, ``patient_name``, ``radiologist_id``, ``radiologist_name``, ``modality``, ``body_part``, ``date``, ``start_time``, ``duration_minutes``, ``contrast_used``, ``findings_count``, ``findings``, ``score``, ``critical``, ``notified_doctor``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``images_count``, ``clinic``, ``order``, ``patient``, ``radiologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Radiology Scan |
        """
        clinic=clinic or self.generate_radiology_clinic(); order=order or self.generate_radiology_order(clinic=clinic); patient=patient or order.get("patient") or self.generate_radiology_patient(clinic=clinic); doc=radiologist or self.generate_radiologist(clinic=clinic); modality=modality or order.get("modality",random.choice(self.MODALITIES)); body=body_part or order.get("body_part",random.choice(self.BODY_PARTS)); day=date.fromisoformat(str(scan_date)) if scan_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([10,15,20,30,45,60]); findings=random.randint(0,6); score=max(0,100-findings*random.randint(8,15)); critical=findings>=5; cost=round(float(clinic.get("scan_from",300.0))*random.uniform(0.8,2.2),2); vat=round(cost*0.15,2)
        record={"scan_id":f"rads_{secrets.token_hex(4)}","scan_code":f"SCAN-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"order_id":order.get("order_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"radiologist_id":doc.get("radiologist_id"),"radiologist_name":doc.get("name"),"modality":modality,"body_part":body,"date":day.isoformat(),"start_time":random.choice(["08:00","09:00","10:00","11:30","13:00","14:30","16:00"]),"duration_minutes":dur,"contrast_used":order.get("contrast_required",False),"findings_count":findings,"findings":random.sample(["Normal","Nodule","Fracture","Inflammation","Mass","Fluid","Stenosis","Lesion"],k=min(max(1,findings),8)),"score":score,"critical":critical,"notified_doctor":random.choice([True,True,False]) if critical else False,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"images_count":random.randint(10,500),"clinic":clinic,"order":order,"patient":patient,"radiologist":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Scan completed","Critical finding flagged","Images uploaded","Report pending"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Radiology Report")
    def generate_radiology_report(self,clinic=None,scan=None,radiologist=None,report_date=None,critical=None,status=None,overrides=None):
        """Generates a radiology report with findings, impression, critical flag, fee, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``scan`` (default ``None``): Optional scan value; the default or a generated value is used when omitted.
        - ``radiologist`` (default ``None``): Optional radiologist value; the default or a generated value is used when omitted.
        - ``report_date`` (default ``None``): Optional report date override (ISO date).
        - ``critical`` (default ``None``): Optional critical value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``report_id``, ``report_code``, ``clinic_id``, ``scan_id``, ``patient_id``, ``patient_name``, ``radiologist_id``, ``radiologist_name``, ``date``, ``modality``, ``body_part``, ``findings``, ``impression``, ``critical``, ``notified_doctor``, ``signed``, ``signed_at``, ``follow_up_days``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``scan``, ``radiologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Radiology Report |
        """
        clinic=clinic or self.generate_radiology_clinic(); scan=scan or self.generate_radiology_scan(clinic=clinic); doc=radiologist or scan.get("radiologist") or self.generate_radiologist(clinic=clinic); day=date.fromisoformat(str(report_date)) if report_date else self._date_from_days(0); crit=bool(critical) if critical is not None else bool(scan.get("critical",False)); fee=float(clinic.get("report_fee",120.0)); vat=round(fee*0.15,2)
        signed=random.choice([True,True,False])
        record={"report_id":f"radr_{secrets.token_hex(4)}","report_code":f"RPT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"scan_id":scan.get("scan_id"),"patient_id":scan.get("patient_id"),"patient_name":scan.get("patient_name"),"radiologist_id":doc.get("radiologist_id"),"radiologist_name":doc.get("name"),"date":day.isoformat(),"modality":scan.get("modality"),"body_part":scan.get("body_part"),"findings":scan.get("findings",["Normal"]),"impression":random.choice(["No acute abnormality","Findings consistent with inflammation","Mass identified","Fracture identified","Further follow-up advised","Stable appearance"]),"critical":crit,"notified_doctor":random.choice([True,True,False]) if crit else False,"signed":signed,"signed_at":self._iso(self._now()) if signed else "","follow_up_days":random.choice([0,7,14,30,90]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"clinic":clinic,"scan":scan,"radiologist":doc,"currency":"SAR","status":status or random.choice(["draft","preliminary","final","final","amended"]),"notes":random.choice(["","Report signed","Critical finding communicated","Follow-up recommended","Final report issued"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Radiology Procedure")
    def generate_radiology_procedure(self,clinic=None,patient=None,radiologist=None,procedure_type=None,procedure_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a radiology procedure with type, duration, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``radiologist`` (default ``None``): Optional radiologist value; the default or a generated value is used when omitted.
        - ``procedure_type`` (default ``None``): Optional procedure type override; a realistic value is chosen when omitted.
        - ``procedure_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``procedure_id``, ``procedure_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``radiologist_id``, ``radiologist_name``, ``procedure_type``, ``date``, ``start_time``, ``duration_minutes``, ``body_part``, ``image_guidance``, ``sedation``, ``contrast_used``, ``post_procedure_ok``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``radiologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Radiology Procedure |
        """
        clinic=clinic or self.generate_radiology_clinic(); patient=patient or self.generate_radiology_patient(clinic=clinic); doc=radiologist or self.generate_radiologist(clinic=clinic); ptype=procedure_type or random.choice(self.PROCEDURES); day=date.fromisoformat(str(procedure_date)) if procedure_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([15,20,30,45,60,90]); cost=round(random.uniform(500,5500),2); vat=round(cost*0.15,2)
        record={"procedure_id":f"radpr_{secrets.token_hex(4)}","procedure_code":f"PROC-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"radiologist_id":doc.get("radiologist_id"),"radiologist_name":doc.get("name"),"procedure_type":ptype,"date":day.isoformat(),"start_time":random.choice(["08:00","09:00","10:00","11:30","13:00","14:30","16:00"]),"duration_minutes":dur,"body_part":random.choice(self.BODY_PARTS),"image_guidance":random.choice(["Ultrasound","CT","Fluoroscopy","None"]),"sedation":random.choice(["None","Local","Moderate"]),"contrast_used":random.choice([True,True,False]),"post_procedure_ok":random.choice([True,True,False]),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"radiologist":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Procedure completed","Image guidance used","Recovery stable","Follow-up advised"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Radiology Prescription")
    def generate_radiology_prescription(self,clinic=None,patient=None,radiologist=None,medication=None,start_date=None,quantity=None,status=None,overrides=None):
        """Generates a radiology-related prescription with medication, dosage, quantity, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``radiologist`` (default ``None``): Optional radiologist value; the default or a generated value is used when omitted.
        - ``medication`` (default ``None``): Optional medication value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``prescription_id``, ``prescription_number``, ``clinic_id``, ``patient_id``, ``patient_name``, ``radiologist_id``, ``radiologist_name``, ``medication``, ``start_date``, ``dosage``, ``route``, ``duration_days``, ``quantity``, ``unit_price``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``allergy_check_done``, ``renal_check_done``, ``take_with_food``, ``review_days``, ``clinic``, ``patient``, ``radiologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Radiology Prescription |
        """
        clinic=clinic or self.generate_radiology_clinic(); patient=patient or self.generate_radiology_patient(clinic=clinic); doc=radiologist or self.generate_radiologist(clinic=clinic); med=medication or random.choice(["Contrast Media","Prednisolone","Antihistamine","Paracetamol","Antibiotic Prophylaxis","Lidocaine Gel","Saline","Pain Relief"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); qty=int(quantity) if quantity is not None else random.randint(1,3); unit=round(random.uniform(35,520),2); cost=round(unit*qty,2); vat=round(cost*0.15,2)
        record={"prescription_id":f"radrx_{secrets.token_hex(4)}","prescription_number":f"RX-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"radiologist_id":doc.get("radiologist_id"),"radiologist_name":doc.get("name"),"medication":med,"start_date":day.isoformat(),"dosage":random.choice(["Once daily","Twice daily","Before scan","After scan","As needed"]),"route":random.choice(["Oral","IV","Topical","IM"]),"duration_days":random.choice([1,3,5,7,14]),"quantity":qty,"unit_price":unit,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"allergy_check_done":True,"renal_check_done":random.choice([True,True,False]),"take_with_food":random.choice([True,True,False]),"review_days":random.choice([1,3,7,14]),"clinic":clinic,"patient":patient,"radiologist":doc,"currency":"SAR","status":status or random.choice(["prescribed","prescribed","dispensed","in_use","completed","cancelled"]),"notes":random.choice(["","Allergy check completed","Renal function checked","Take with food","Review in 3 days"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Radiology Appointment")
    def generate_radiology_appointment(self,clinic=None,patient=None,radiologist=None,appointment_type=None,start_date=None,status=None,overrides=None):
        """Generates a radiology appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``radiologist`` (default ``None``): Optional radiologist value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``radiologist_id``, ``radiologist_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``reminder_sent``, ``fasting_required``, ``remove_metal``, ``bring_previous_images``, ``clinic``, ``patient``, ``radiologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Radiology Appointment |
        """
        clinic=clinic or self.generate_radiology_clinic(); patient=patient or self.generate_radiology_patient(clinic=clinic); doc=radiologist or self.generate_radiologist(clinic=clinic); apt=appointment_type or random.choice(["Scan","Report Review","Consultation","Procedure","Follow-up","Contrast Check","Pre-Scan Assessment"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); st=random.choice(["08:30","09:30","10:30","11:30","13:00","14:30","16:00"]); h,m=(int(x) for x in st.split(":")[:2]); starts=datetime(day.year,day.month,day.day,h,m,tzinfo=timezone.utc); dur=random.choice([15,20,30,45,60]); fee=float(clinic.get("scan_from",300.0)) if apt in ("Scan","Procedure") else float(clinic.get("report_fee",120.0)); vat=round(fee*0.15,2)
        record={"appointment_id":f"rada_{secrets.token_hex(4)}","appointment_code":f"APT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"radiologist_id":doc.get("radiologist_id"),"radiologist_name":doc.get("name"),"appointment_type":apt,"date":day.isoformat(),"start_time":st,"start_at":self._iso(starts),"end_at":self._iso(starts+timedelta(minutes=dur)),"duration_minutes":dur,"room":random.choice(["X-Ray Room","CT Room","MRI Room","Ultrasound Room","Procedure Room"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"reminder_sent":random.choice([True,True,False]),"fasting_required":apt in ("Scan","Procedure") and random.choice([True,False]),"remove_metal":apt in ("Scan","Procedure"),"bring_previous_images":random.choice([True,True,False]),"clinic":clinic,"patient":patient,"radiologist":doc,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Bring previous images","Remove metal objects","Fasting advised","Report review"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Radiology Clinic Invoice")
    def generate_radiology_clinic_invoice(self,clinic=None,order=None,scan=None,report=None,procedure=None,prescription=None,appointment=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled radiology invoice from orders, scans, reports, procedures, prescriptions and appointments.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``scan`` (default ``None``): Optional scan value; the default or a generated value is used when omitted.
        - ``report`` (default ``None``): Optional report value; the default or a generated value is used when omitted.
        - ``procedure`` (default ``None``): Optional procedure value; the default or a generated value is used when omitted.
        - ``prescription`` (default ``None``): Optional prescription value; the default or a generated value is used when omitted.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``clinic_id``, ``clinic_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``insurance_covered_percent``, ``payment_method``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Radiology Clinic Invoice |
        """
        clinic=clinic or self.generate_radiology_clinic(); items=[]
        if scan: items.append({"description":f"{scan.get('modality','')} {scan.get('body_part','')} scan","quantity":1,"unit_price":float(scan.get("cost",0.0))})
        elif order: items.append({"description":f"{order.get('modality','')} {order.get('body_part','')} order","quantity":1,"unit_price":float(clinic.get("scan_from",300.0))})
        if report: items.append({"description":f"Radiology report: {report.get('body_part','')}","quantity":1,"unit_price":float(report.get("fee",0.0))})
        if procedure: items.append({"description":f"Procedure: {procedure.get('procedure_type','')}","quantity":1,"unit_price":float(procedure.get("cost",0.0))})
        if prescription: items.append({"description":f"Prescription: {prescription.get('medication','')}","quantity":1,"unit_price":float(prescription.get("cost",0.0))})
        if appointment: items.append({"description":f"{appointment.get('appointment_type','Appointment')}","quantity":1,"unit_price":float(appointment.get("fee",0.0))})
        if not items: items.append({"description":"Radiology scan","quantity":1,"unit_price":float(clinic.get("scan_from",300.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"radi_{secrets.token_hex(4)}","invoice_number":f"INV-RAD-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=14)).isoformat(),"insurance_covered_percent":random.choice([0,20,40,60,80]),"payment_method":random.choice(["Card","Apple Pay","Bank Transfer","Insurance","Cash"]),"clinic":clinic,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Insurance claim ready","Scan included","Report included"])}
        return self._merge_overrides(record,overrides)
