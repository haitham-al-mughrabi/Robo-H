import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ArchitectureDataGenerator:
    """
    Robot Framework library for architecture/design-office test data: projects,
    drawings, revisions, RFIs, submittals, change orders, site visits and fee
    invoices.

    Examples:
    | ${project}= | Generate Architecture Project | project_type="Residential Villa" |
    | ${drawing}= | Generate Architectural Drawing | project=${project} |
    | ${rfi}= | Generate RFI | project=${project} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PROJECT_TYPES = ["Residential Villa", "Apartment Building", "Office Tower", "Retail Store", "Hotel", "Hospital", "School", "Mosque", "Industrial", "Mixed-Use", "Landscape", "Interior", "Cultural Center", "Sports Facility"]
    PHASES = ["Concept", "Schematic Design", "Design Development", "Construction Documents", "Tender", "Construction Administration", "Handover", "Post-Occupancy"]
    SHEET_TYPES = ["Cover Sheet", "Floor Plan", "Site Plan", "Elevation", "Section", "Detail", "Schedule", "Reflected Ceiling Plan", "Roof Plan", "Electrical Plan", "Mechanical Plan", "Plumbing Plan", "Structural Plan", "Landscape Plan", "Interior Elevation"]
    DISCIPLINES = ["Architecture", "Structure", "MEP", "Civil", "Landscape", "Interior", "Façade", "Acoustics", "Fire Safety", "Lighting"]
    SCALES = ["1:1", "1:5", "1:10", "1:20", "1:50", "1:100", "1:200", "1:500", "1:1000", "NTS"]
    SUBMITTAL_TYPES = ["Shop Drawing", "Material Sample", "Product Data", "Mock-up", "Calculations", "Test Report", "Method Statement", "Coordination Drawing"]
    RFI_REASONS = ["Insufficient detail in drawings", "Conflict between disciplines", "Site condition differs", "Authority comment", "Product substitution request", "Missing dimension", "Ambiguity in specification"]
    CHANGE_REASONS = ["Client request", "Authority requirement", "Design development", "Site condition", "Value engineering", "Construction error", "Scope change"]
    SITE_VISIT_TYPES = ["Progress Inspection", "Coordination Meeting", "Site Measurement", "Snagging", "Handover", "Design Verification", "Contractor Workshop"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "AlUla", "Khobar", "NEOM"]
    STYLES = ["Modern", "Contemporary", "Neo-Classical", "Traditional Saudi", "Minimalist", "Brutalist", "Islamic", "Industrial", "Parametric", "Sustainable"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(ArchitectureDataGenerator.FIRST_NAMES)} {random.choice(ArchitectureDataGenerator.LAST_NAMES)}"

    @keyword("Get Architecture Project Types")
    def get_architecture_project_types(self):
        """Returns supported architecture project types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Architecture Project Types |
        """
        return list(self.PROJECT_TYPES)

    @keyword("Get Design Phases")
    def get_design_phases(self):
        """Returns architecture design phases in order.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Design Phases |
        """
        return list(self.PHASES)

    @keyword("Generate Architecture Project")
    def generate_architecture_project(self, name=None, project_type=None, client_name=None, area_sqm=None, city=None, status=None):
        """Generates an architecture project with area, floors, budget, phase and progress.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``project_type`` (default ``None``): Optional project type override; a realistic value is chosen when omitted.
        - ``client_name`` (default ``None``): Optional client name override; a realistic value is chosen when omitted.
        - ``area_sqm`` (default ``None``): Optional area in square metres.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``project_id``, ``project_code``, ``name``, ``project_type``, ``client_name``, ``city``, ``site_address``, ``plot_area_sqm``, ``built_up_area_sqm``, ``floors_above_ground``, ``basement_floors``, ``building_height_m``, ``units_count``, ``capacity_people``, ``design_style``, ``lead_architect``, ``project_manager``, ``consultants``, ``contractor``, ``start_date``, ``end_date``, ``duration_days``, ``phase``, ``progress_percent``, ``budget``, ``fee_percent``, ``design_fee``, ``currency``, ``bim_level``, ``sustainability_rating``, ``sustainability_features``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Architecture Project |
        """
        project_type = project_type or random.choice(self.PROJECT_TYPES)
        if project_type not in self.PROJECT_TYPES:
            raise ValueError(f"Unsupported project_type '{project_type}'")
        city = city or random.choice(self.CITIES)
        area = float(area_sqm) if area_sqm is not None else round(random.uniform(150, 120000), 1)
        floors = random.randint(1, 60) if area > 2000 else random.randint(1, 4)
        height = round(floors * random.uniform(3.2, 4.2), 1)
        budget = round(area * random.uniform(1800, 9500), 2)
        phase = random.choice(self.PHASES)
        start = date.today() - timedelta(days=random.randint(0, 500))
        duration = random.randint(60, 1200)
        return {
            "project_id": f"arc_{secrets.token_hex(5)}",
            "project_code": f"AP-{start.year}-{random.randint(100, 999)}",
            "name": name or f"{city} {project_type} - {random.choice(['Al Noor', 'Oasis', 'Horizon', 'Pearl', 'Green', 'Crown', 'Heritage', 'Falcon'])}",
            "project_type": project_type,
            "client_name": client_name or random.choice(["Al Noor Group", "Riyadh Holdings", "Ministry of Education", "Gulf Hotels", "Private Client", "Saudi Health Co.", "Retail Ventures"]),
            "city": city,
            "site_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Corniche Road', 'New Development Area'])}, {city}",
            "plot_area_sqm": round(area * random.uniform(1.1, 3.0), 1),
            "built_up_area_sqm": area,
            "floors_above_ground": floors,
            "basement_floors": random.randint(0, 3),
            "building_height_m": height,
            "units_count": random.randint(1, 300) if project_type in ("Residential Villa", "Apartment Building", "Hotel", "Mixed-Use") else None,
            "capacity_people": random.randint(20, 5000) if project_type in ("School", "Hospital", "Mosque", "Sports Facility", "Cultural Center") else None,
            "design_style": random.choice(self.STYLES),
            "lead_architect": self._person(),
            "project_manager": self._person(),
            "consultants": random.sample(["Structural Consultant", "MEP Consultant", "Landscape Consultant", "Façade Consultant", "Acoustic Consultant"], k=random.randint(1, 4)),
            "contractor": random.choice(["To be appointed", "Al Noor Contracting", "Saudi Build Co.", "Gulf Construction", "Modern Contracting"]),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=duration)).isoformat(),
            "duration_days": duration,
            "phase": phase,
            "progress_percent": random.choice([0, 0, 10, 25, 40, 55, 70, 85, 95, 100]),
            "budget": budget,
            "fee_percent": random.choice([4, 5, 6, 7.5, 8, 10, 12]),
            "design_fee": round(budget * random.uniform(0.04, 0.12), 2),
            "currency": "SAR",
            "bim_level": random.choice(["LOD 200", "LOD 300", "LOD 350", "LOD 400", "LOD 500", "2D CAD"]),
            "sustainability_rating": random.choice(["None", "LEED Silver", "LEED Gold", "LEED Platinum", "Mostadam", "Saudi Green Building Code"]),
            "sustainability_features": random.sample(["Solar PV", "Greywater reuse", "Low-E glazing", "Green roof", "Passive cooling", "Rainwater harvesting", "EV charging", "High-performance façade"], k=random.randint(0, 4)),
            "status": status or random.choice(["active", "active", "active", "concept", "on_hold", "in_construction", "completed", "cancelled"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 300))),
        }

    @keyword("Generate Architectural Drawing")
    def generate_architectural_drawing(self, project=None, sheet_type=None, sheet_number=None, discipline=None, status=None):
        """Generates an architectural drawing sheet with number, scale, revision and issue info.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``sheet_type`` (default ``None``): Optional sheet type override; a realistic value is chosen when omitted.
        - ``sheet_number`` (default ``None``): Optional sheet number value; the default or a generated value is used when omitted.
        - ``discipline`` (default ``None``): Optional discipline value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``drawing_id``, ``drawing_number``, ``project_id``, ``project_code``, ``project_name``, ``title``, ``sheet_type``, ``discipline``, ``scale``, ``sheet_size``, ``revision``, ``revision_number``, ``status``, ``issued_for``, ``drawn_by``, ``checked_by``, ``approved_by``, ``issue_date``, ``last_modified``, ``file_name``, ``file_format``, ``model_reference``, ``cloud_marks_count``, ``comments_count``, ``transmittal_number``, ``notes``.

        Example:
        | ${result}= | Generate Architectural Drawing |
        """
        project = project or self.generate_architecture_project()
        sheet_type = sheet_type or random.choice(self.SHEET_TYPES)
        if sheet_type not in self.SHEET_TYPES:
            sheet_type = random.choice(self.SHEET_TYPES)
        discipline = discipline or random.choice(self.DISCIPLINES)
        if discipline not in self.DISCIPLINES:
            discipline = "Architecture"
        prefix = {"Architecture": "A", "Structure": "S", "MEP": "M", "Civil": "C", "Landscape": "L", "Interior": "ID", "Façade": "F", "Acoustics": "AC", "Fire Safety": "FP", "Lighting": "EL"}.get(discipline, "A")
        number = sheet_number or f"{prefix}-{random.randint(101, 999)}"
        issued = date.today() - timedelta(days=random.randint(0, 90))
        return {
            "drawing_id": f"drw_{secrets.token_hex(4)}",
            "drawing_number": number,
            "project_id": project.get("project_id"),
            "project_code": project.get("project_code"),
            "project_name": project.get("name"),
            "title": f"{sheet_type} - {random.choice(['Level 1', 'Level 2', 'Ground Floor', 'Roof', 'Typical Floor', 'Overall', 'Zone A', 'Zone B', 'Core', 'Lobby'])}",
            "sheet_type": sheet_type,
            "discipline": discipline,
            "scale": random.choice(self.SCALES),
            "sheet_size": random.choice(["A0", "A1", "A1", "A2", "A3", "A4"]),
            "revision": f"Rev {random.choice(['A', 'B', 'C', 'D', 'E', '01', '02', '03'])}",
            "revision_number": random.randint(0, 8),
            "status": status or random.choice(["draft", "in_progress", "checked", "issued", "issued", "superseded", "void"]),
            "issued_for": random.choice(["Coordination", "Client Review", "Authority Submission", "Tender", "Construction", "As-Built", "Not Issued"]),
            "drawn_by": self._person(),
            "checked_by": self._person(),
            "approved_by": self._person(),
            "issue_date": issued.isoformat(),
            "last_modified": self._iso(self._now() - timedelta(hours=random.randint(1, 200))),
            "file_name": f"{number}_{sheet_type.replace(' ', '_')}.pdf",
            "file_format": random.choice(["PDF", "DWG", "RVT", "IFC"]),
            "model_reference": f"BIM-{random.randint(1000, 9999)}" if project.get("bim_level") != "2D CAD" else None,
            "cloud_marks_count": random.randint(0, 12),
            "comments_count": random.randint(0, 20),
            "transmittal_number": f"TR-{random.randint(10000, 99999)}" if random.random() < 0.6 else None,
            "notes": random.choice(["", "For construction", "Preliminary - not for construction", "Reviewed by authority", "Hold for coordination"]),
        }

    @keyword("Generate Drawing Revision")
    def generate_drawing_revision(self, project=None, drawing=None, reason=None, days_ago=None, status=None):
        """Generates a drawing revision record with old/new revision, reason, issue and transmittal.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``drawing`` (default ``None``): Optional drawing value; the default or a generated value is used when omitted.
        - ``reason`` (default ``None``): Optional reason value; the default or a generated value is used when omitted.
        - ``days_ago`` (default ``None``): Optional days ago value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``revision_id``, ``revision_number``, ``project_id``, ``project_name``, ``drawing_id``, ``drawing_number``, ``drawing_title``, ``from_revision``, ``to_revision``, ``reason``, ``description``, ``changes_summary``, ``issued_date``, ``issued_by``, ``issued_to``, ``transmittal_number``, ``response_required_by``, ``cloud_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Drawing Revision |
        """
        drawing = drawing or self.generate_architectural_drawing(project=project)
        project = project or {"project_id": drawing.get("project_id"), "name": drawing.get("project_name")}
        reason = reason or random.choice(["Client Change Request", "Authority Comment", "Design Development", "Coordination Clash", "Site Condition", "Value Engineering", "Quality Review", "Contractor RFI"])
        if reason not in ["Client Change Request", "Authority Comment", "Design Development", "Coordination Clash", "Site Condition", "Value Engineering", "Quality Review", "Contractor RFI"]:
            reason = random.choice(["Client Change Request", "Authority Comment", "Design Development", "Coordination Clash", "Site Condition", "Value Engineering", "Quality Review", "Contractor RFI"])
        issued = date.today() - timedelta(days=int(days_ago) if days_ago is not None else random.randint(0, 30))
        old_rev = f"Rev {random.choice(['A', 'B', 'C', 'D', '01', '02'])}"
        new_rev = f"Rev {random.choice(['B', 'C', 'D', 'E', '02', '03', '04'])}"
        return {
            "revision_id": f"rev_{secrets.token_hex(4)}",
            "revision_number": f"REV-{random.randint(10000, 99999)}",
            "project_id": project.get("project_id"),
            "project_name": project.get("name"),
            "drawing_id": drawing.get("drawing_id"),
            "drawing_number": drawing.get("drawing_number"),
            "drawing_title": drawing.get("title"),
            "from_revision": old_rev,
            "to_revision": new_rev,
            "reason": reason,
            "description": f"{reason}: updated drawing per comments and coordination.",
            "changes_summary": random.sample(["Updated dimensions", "Adjusted wall layout", "Added door schedule", "Changed material spec", "Moved MEP shafts", "Revised façade detail", "Updated levels", "Added fire rating notes"], k=random.randint(2, 4)),
            "issued_date": issued.isoformat(),
            "issued_by": self._person(),
            "issued_to": random.sample(["Contractor", "Client", "MEP Consultant", "Structural Consultant", "Authority", "Site Team", "Interior Designer"], k=random.randint(1, 3)),
            "transmittal_number": f"TR-{random.randint(100000, 999999)}",
            "response_required_by": (issued + timedelta(days=random.choice([3, 5, 7, 14]))).isoformat() if random.random() < 0.5 else None,
            "cloud_count": random.randint(1, 15),
            "status": status or random.choice(["draft", "issued", "issued", "acknowledged", "superseded", "rejected"]),
            "notes": random.choice(["", "Urgent issue", "Includes authority comments", "Coordination with structure", "Supersedes previous revision"]),
        }

    @keyword("Generate RFI")
    def generate_rfi(self, project=None, subject=None, days_ago=None, status=None, cost_impact=None):
        """Generates a Request for Information with question, due date, response and impacts.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``subject`` (default ``None``): Optional subject value; the default or a generated value is used when omitted.
        - ``days_ago`` (default ``None``): Optional days ago value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``cost_impact`` (default ``None``): Optional cost impact value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``rfi_id``, ``rfi_number``, ``project_id``, ``project_code``, ``project_name``, ``subject``, ``question``, ``reference_drawings``, ``specification_section``, ``discipline``, ``raised_by``, ``raised_at``, ``date_raised``, ``due_date``, ``days_until_due``, ``priority``, ``status``, ``responded``, ``responded_by``, ``response_date``, ``response``, ``cost_impact``, ``schedule_impact_days``, ``currency``, ``attachments_count``, ``notes``.

        Example:
        | ${result}= | Generate RFI |
        """
        project = project or self.generate_architecture_project()
        reason = random.choice(self.RFI_REASONS)
        raised = date.today() - timedelta(days=int(days_ago) if days_ago is not None else random.randint(0, 20))
        due = raised + timedelta(days=random.choice([3, 5, 7, 10]))
        responded = random.choice([True, True, False])
        return {
            "rfi_id": f"rfi_{secrets.token_hex(4)}",
            "rfi_number": f"RFI-{raised.year}-{random.randint(1000, 9999)}",
            "project_id": project.get("project_id"),
            "project_code": project.get("project_code"),
            "project_name": project.get("name"),
            "subject": subject or f"Clarification required - {random.choice(['Wall detail at grid', 'Door schedule level', 'Ceiling height conflict', 'Façade material junction', 'MEP shaft dimension', 'Foundation level', 'Window spec', 'Fire rating'])}, {random.choice(['Grid A1', 'Grid B4', 'Level 1', 'Zone C', 'Core Wall', 'Entrance Area'])}",
            "question": f"{reason}. Please clarify the intended design and provide updated details.",
            "reference_drawings": random.sample(["A-101", "A-205", "S-301", "M-102", "ID-401", "L-201"], k=random.randint(1, 3)),
            "specification_section": f"{random.randint(3, 9)}{random.randint(10, 99)} {random.choice(['Concrete', 'Masonry', 'Metals', 'Wood', 'Thermal', 'Doors', 'Finishes', 'Fire'])}",
            "discipline": random.choice(self.DISCIPLINES),
            "raised_by": random.choice(["Contractor", "Site Engineer", "Subcontractor", "Supplier", "Client Representative"]),
            "raised_at": self._iso(self._now() - timedelta(days=(date.today() - raised).days)),
            "date_raised": raised.isoformat(),
            "due_date": due.isoformat(),
            "days_until_due": (due - date.today()).days,
            "priority": random.choice(["normal", "normal", "high", "urgent"]),
            "status": status or ("closed" if responded else random.choice(["open", "open", "under_review", "open"])),
            "responded": responded,
            "responded_by": self._person() if responded else None,
            "response_date": (raised + timedelta(days=random.randint(1, 7))).isoformat() if responded else None,
            "response": random.choice(["Refer to detail on A-305", "Use specified material as per spec", "Proceed with revised level shown", "Coordination required with MEP", "Clarification issued via bulletin"]) if responded else None,
            "cost_impact": round(float(cost_impact), 2) if cost_impact is not None else round(random.uniform(0, 50000), 2) if random.random() < 0.3 else 0.0,
            "schedule_impact_days": random.choice([0, 0, 0, 1, 2, 5, 10]),
            "currency": "SAR",
            "attachments_count": random.randint(0, 5),
            "notes": random.choice(["", "Follow up with consultant", "Response required before next pour", "Included in monthly report"]),
        }

    @keyword("Generate Submittal")
    def generate_submittal(self, project=None, submittal_type=None, contractor_name=None, days_ago=None, status=None):
        """Generates a contractor submittal with spec section, review action and resubmission.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``submittal_type`` (default ``None``): Optional submittal type override; a realistic value is chosen when omitted.
        - ``contractor_name`` (default ``None``): Optional contractor name override; a realistic value is chosen when omitted.
        - ``days_ago`` (default ``None``): Optional days ago value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``submittal_id``, ``submittal_number``, ``project_id``, ``project_name``, ``contractor_name``, ``submittal_type``, ``description``, ``spec_section``, ``discipline``, ``submitted_by``, ``submitted_date``, ``review_due_date``, ``days_until_due``, ``reviewer``, ``action``, ``reviewed_date``, ``comments``, ``resubmission_required``, ``resubmission_count``, ``copies_required``, ``attachments_count``, ``lead_time_weeks``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Submittal |
        """
        project = project or self.generate_architecture_project()
        submittal_type = submittal_type or random.choice(self.SUBMITTAL_TYPES)
        if submittal_type not in self.SUBMITTAL_TYPES:
            submittal_type = random.choice(self.SUBMITTAL_TYPES)
        submitted = date.today() - timedelta(days=int(days_ago) if days_ago is not None else random.randint(0, 30))
        review_due = submitted + timedelta(days=random.choice([7, 14, 21]))
        action = random.choice(["Approved", "Approved", "Approved as Noted", "Revise and Resubmit", "Rejected", "Pending", "Pending"])
        reviewed = action not in ("Pending",)
        return {
            "submittal_id": f"sub_{secrets.token_hex(4)}",
            "submittal_number": f"SUB-{submitted.year}-{random.randint(1000, 9999)}",
            "project_id": project.get("project_id"),
            "project_name": project.get("name"),
            "contractor_name": contractor_name or project.get("contractor") or random.choice(["Al Noor Contracting", "Saudi Build Co.", "Gulf Construction", "Modern Contracting"]),
            "submittal_type": submittal_type,
            "description": random.choice(["Marble flooring sample", "Aluminum window shop drawings", "HVAC unit product data", "Concrete mix design", "Lighting fixture schedule", "Door hardware set", "Waterproofing method statement", "Steel connection calculations", "Paint color samples"]),
            "spec_section": f"{random.randint(3, 9)}{random.randint(10, 99)} {random.choice(['Concrete', 'Masonry', 'Metals', 'Wood', 'Thermal', 'Openings', 'Finishes', 'HVAC'])}",
            "discipline": random.choice(self.DISCIPLINES),
            "submitted_by": self._person(),
            "submitted_date": submitted.isoformat(),
            "review_due_date": review_due.isoformat(),
            "days_until_due": (review_due - date.today()).days,
            "reviewer": self._person(),
            "action": action,
            "reviewed_date": (submitted + timedelta(days=random.randint(1, 10))).isoformat() if reviewed else None,
            "comments": random.choice(["", "Provide additional samples", "Comply with fire rating", "Revise dimensions", "Approved for use", "Check compatibility with membrane"]) if reviewed else None,
            "resubmission_required": action in ("Revise and Resubmit", "Rejected"),
            "resubmission_count": random.randint(0, 3) if action in ("Revise and Resubmit", "Rejected") else 0,
            "copies_required": random.choice([1, 2, 3, 4, 6]),
            "attachments_count": random.randint(1, 10),
            "lead_time_weeks": random.randint(1, 16),
            "status": status or ("closed" if action == "Approved" else ("open" if action == "Pending" else random.choice(["under_review", "returned", "resubmitted"]))),
            "notes": random.choice(["", "Long lead item", "Sample on site", "Awaiting consultant review", "Expedite review requested"]),
        }

    @keyword("Generate Design Change Order")
    def generate_design_change_order(self, project=None, reason=None, cost_impact=None, days_from_now=None, status=None):
        """Generates a design change order with reason, cost/time impacts and approval.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``reason`` (default ``None``): Optional reason value; the default or a generated value is used when omitted.
        - ``cost_impact`` (default ``None``): Optional cost impact value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``change_id``, ``change_number``, ``project_id``, ``project_code``, ``project_name``, ``title``, ``reason``, ``description``, ``requested_by``, ``request_date``, ``status``, ``cost_impact``, ``cost_impact_type``, ``schedule_impact_days``, ``design_hours_required``, ``affected_disciplines``, ``affected_drawings``, ``approved``, ``approval_date``, ``approved_by``, ``rejection_reason``, ``currency``, ``notes``.

        Example:
        | ${result}= | Generate Design Change Order |
        """
        project = project or self.generate_architecture_project()
        reason = reason or random.choice(self.CHANGE_REASONS)
        if reason not in self.CHANGE_REASONS:
            reason = random.choice(self.CHANGE_REASONS)
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-30, -7, 0, 1, 7, 14, 30]))
        cost = round(float(cost_impact), 2) if cost_impact is not None else round(random.uniform(0, 250000), 2)
        time_days = random.choice([0, 0, 1, 3, 7, 14, 30])
        approved = random.choice([True, False, None])
        return {
            "change_id": f"dco_{secrets.token_hex(4)}",
            "change_number": f"DCO-{day.year}-{random.randint(1000, 9999)}",
            "project_id": project.get("project_id"),
            "project_code": project.get("project_code"),
            "project_name": project.get("name"),
            "title": random.choice(["Relocate lobby entrance", "Upgrade façade cladding", "Add rooftop solar", "Change floor finish", "Add basement storage", "Revise MEP layout", "Expand parking", "Modify curtain wall"]),
            "reason": reason,
            "description": f"{reason}: scope adjustment requiring design update.",
            "requested_by": random.choice(["Client", "Architect", "Contractor", "Authority", "MEP Consultant", "Interior Designer"]),
            "request_date": day.isoformat(),
            "status": status or random.choice(["draft", "submitted", "under_review", "approved", "approved", "rejected", "implemented", "cancelled"]),
            "cost_impact": cost,
            "cost_impact_type": "Increase" if cost > 0 else "None",
            "schedule_impact_days": time_days,
            "design_hours_required": random.choice([4, 8, 16, 40, 80, 160, 320]),
            "affected_disciplines": random.sample(self.DISCIPLINES, k=random.randint(1, 4)),
            "affected_drawings": random.sample(["A-101", "A-201", "A-305", "S-301", "M-102", "ID-401"], k=random.randint(1, 4)),
            "approved": approved is True,
            "approval_date": (day + timedelta(days=random.randint(1, 10))).isoformat() if approved is True else None,
            "approved_by": self._person() if approved is True else None,
            "rejection_reason": random.choice(["Over budget", "Not required", "Deferred to future phase", "Conflicts with authority requirement"]) if approved is False else None,
            "currency": "SAR",
            "notes": random.choice(["", "Client reviewing cost", "Pending authority approval", "Included in next bulletin", "Requires fast-track review"]),
        }

    @keyword("Generate Site Visit Report")
    def generate_site_visit_report(self, project=None, visit_type=None, days_offset=None, supervisor_name=None, status=None):
        """Generates a site visit report with attendees, progress, observations and issues.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``visit_type`` (default ``None``): Optional visit type override; a realistic value is chosen when omitted.
        - ``days_offset`` (default ``None``): Optional days offset value; the default or a generated value is used when omitted.
        - ``supervisor_name`` (default ``None``): Optional supervisor name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``report_id``, ``report_number``, ``project_id``, ``project_code``, ``project_name``, ``visit_type``, ``visit_date``, ``visit_time``, ``duration_hours``, ``weather``, ``temperature_c``, ``supervisor_name``, ``attendees``, ``contractor_present``, ``overall_progress_percent``, ``manpower_count``, ``equipment_on_site``, ``observations``, ``issues``, ``actions_required``, ``rfis_raised``, ``non_conformance_reports``, ``photos_count``, ``next_visit_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Site Visit Report |
        """
        project = project or self.generate_architecture_project()
        visit_type = visit_type or random.choice(self.SITE_VISIT_TYPES)
        if visit_type not in self.SITE_VISIT_TYPES:
            visit_type = "Progress Inspection"
        day = date.today() + timedelta(days=int(days_offset) if days_offset is not None else random.choice([-14, -7, 0, 1, 3, 7, 14]))
        hour = random.randint(7, 15)
        observations = random.sample(["Formwork in progress", "Concrete pour completed", "MEP first fix ongoing", "Blockwork level 1 started", "Façade mock-up installed", "Waterproofing completed", "Finishes sample flat ready", "Site clean and organized"], k=random.randint(2, 4))
        issues = random.sample(["None", "None", "Delay in material delivery", "MEP clash at corridor", "Safety handrail missing", "Dimension mismatch on site", "Rework required at entrance", "Wet area waterproofing not inspected"], k=random.randint(1, 2))
        return {
            "report_id": f"svr_{secrets.token_hex(4)}",
            "report_number": f"SV-{day.year}-{random.randint(1000, 9999)}",
            "project_id": project.get("project_id"),
            "project_code": project.get("project_code"),
            "project_name": project.get("name"),
            "visit_type": visit_type,
            "visit_date": day.isoformat(),
            "visit_time": f"{hour:02d}:{random.choice(['00', '30'])}",
            "duration_hours": random.choice([1, 1.5, 2, 3, 4]),
            "weather": random.choice(["Sunny", "Hot", "Cloudy", "Windy", "Dusty", "Clear"]),
            "temperature_c": random.randint(18, 46),
            "supervisor_name": supervisor_name or self._person(),
            "attendees": random.sample(["Client Representative", "Architect", "Project Manager", "Site Engineer", "MEP Consultant", "Structural Consultant", "Contractor", "Safety Officer", "Interior Designer"], k=random.randint(2, 6)),
            "contractor_present": random.choice(["Yes", "Yes", "No"]),
            "overall_progress_percent": random.choice([0, 5, 15, 30, 45, 60, 75, 90, 100]),
            "manpower_count": random.randint(0, 250),
            "equipment_on_site": random.sample(["Excavator", "Crane", "Concrete pump", "Scaffolding", "Generator", "Forklift"], k=random.randint(0, 4)),
            "observations": observations,
            "issues": issues,
            "actions_required": random.sample(["Submit updated shop drawing", "Complete safety briefing", "Coordinate MEP route", "Approve material sample", "Reinspect wet areas", "Maintain progress photos"], k=random.randint(1, 4)),
            "rfis_raised": random.randint(0, 5),
            "non_conformance_reports": random.randint(0, 3),
            "photos_count": random.randint(0, 40),
            "next_visit_date": (day + timedelta(days=random.choice([3, 7, 14, 21]))).isoformat(),
            "status": status or random.choice(["draft", "draft", "issued", "issued", "approved", "closed"]),
            "notes": random.choice(["", "Follow up by email", "Client satisfied with progress", "Contractor to submit recovery plan"]),
        }

    @keyword("Generate Architecture Fee Invoice")
    def generate_architecture_fee_invoice(self, project=None, phase=None, issue_date=None, status=None):
        """Generates a design fee invoice for a project phase with VAT and payment status.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``phase`` (default ``None``): Optional phase value; the default or a generated value is used when omitted.
        - ``issue_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``project_id``, ``project_code``, ``project_name``, ``client_name``, ``phase``, ``phase_completion_percent``, ``contract_fee``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``issue_date``, ``due_date``, ``payment_terms``, ``payment_method``, ``payment_status``, ``amount_paid``, ``retention_percent``, ``lead_architect``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Architecture Fee Invoice |
        """
        project = project or self.generate_architecture_project()
        phase = phase or project.get("phase") or random.choice(self.PHASES)
        if phase not in self.PHASES:
            phase = random.choice(self.PHASES)
        issued = date.fromisoformat(str(issue_date)[:10]) if issue_date else date.today() - timedelta(days=random.randint(0, 20))
        total_fee = float(project.get("design_fee", 100000))
        phase_share = {"Concept": 15, "Schematic Design": 20, "Design Development": 20, "Construction Documents": 25, "Tender": 5, "Construction Administration": 10, "Handover": 5, "Post-Occupancy": 0}.get(phase, 10)
        subtotal = round(total_fee * phase_share / 100.0, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        due = issued + timedelta(days=random.choice([14, 30, 45]))
        return {
            "invoice_id": f"afinv_{secrets.token_hex(5)}",
            "invoice_number": f"AF-{issued.year}-{random.randint(10000, 99999)}",
            "project_id": project.get("project_id"),
            "project_code": project.get("project_code"),
            "project_name": project.get("name"),
            "client_name": project.get("client_name"),
            "phase": phase,
            "phase_completion_percent": phase_share,
            "contract_fee": total_fee,
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "issue_date": issued.isoformat(),
            "due_date": due.isoformat(),
            "payment_terms": random.choice(["Net 30", "Net 14", "Net 45", "Due on receipt", "30% on approval"]),
            "payment_method": random.choice(["Bank Transfer", "Cheque", "Mada", "Online Transfer"]),
            "payment_status": random.choice(["paid", "paid", "pending", "partial", "overdue"]),
            "amount_paid": round(total * random.choice([0, 0, 0.5, 1.0]), 2),
            "retention_percent": random.choice([0, 5, 10]),
            "lead_architect": project.get("lead_architect"),
            "status": status or random.choice(["draft", "issued", "sent", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Payable within 30 days", "Phase deliverables attached", "Includes reimbursable expenses"]),
        }
