import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ResearchDataGenerator:
    """
    Robot Framework library for research/academic test data: research projects,
    studies, datasets, citations and peer reviews.

    Examples:
    | ${project}= | Generate Research Project |
    | ${study}= | Generate Study | project=${project} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    FIELDS = ["Computer Science", "Medicine", "Biology", "Physics", "Chemistry", "Economics", "Engineering", "Environmental Science", "Social Sciences"]
    STUDY_TYPES = ["Experimental", "Observational", "Clinical Trial", "Survey", "Case Study", "Meta-Analysis", "Simulation"]
    PROJECT_STATUSES = ["proposed", "approved", "active", "active", "completed", "suspended", "terminated"]
    STUDY_STATUSES = ["planned", "recruiting", "active", "analysis", "completed", "withdrawn"]
    DATASET_FORMATS = ["CSV", "JSON", "Parquet", "NetCDF", "GeoTIFF", "FASTQ", "DICOM"]
    ACCESS_LEVELS = ["open", "restricted", "embargoed", "private"]
    REVIEW_RECOMMENDATIONS = ["accept", "minor_revision", "major_revision", "reject"]
    COUNTRIES = ["Saudi Arabia", "UAE", "USA", "UK", "Germany", "Japan", "Egypt", "Jordan"]
    INSTITUTIONS = [
        "King Saud University", "King Abdullah University of Science and Technology",
        "King Fahd University of Petroleum and Minerals", "Harvard University",
        "University of Oxford", "KAIMRC", "Saudi Data and AI Authority",
    ]
    TOPICS = [
        "AI for Healthcare", "Renewable Energy Storage", "Water Desalination",
        "Genomics of Rare Diseases", "Smart City Mobility", "Cybersecurity in IoT",
        "Clinical Outcomes of Diabetes", "Climate-Resilient Agriculture",
    ]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _author_name():
        return f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla', 'James', 'Emily'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi', 'Smith', 'Chen', 'Kumar'])}"

    @keyword("Get Research Fields")
    def get_research_fields(self):
        """Returns supported research fields.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Research Fields |
        """
        return list(self.FIELDS)

    @keyword("Get Study Types")
    def get_study_types(self):
        """Returns supported study designs.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Study Types |
        """
        return list(self.STUDY_TYPES)

    @keyword("Generate Research Project")
    def generate_research_project(self, title=None, field=None, status=None):
        """Generates a research project with funding and team details.

        Arguments:
        - ``title`` (default ``None``): Optional title override.
        - ``field`` (default ``None``): Optional field value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``project_id``, ``grant_number``, ``title``, ``field``, ``principal_investigator``, ``institution``, ``co_investigators``, ``status``, ``funding_amount``, ``currency``, ``funding_agency``, ``start_date``, ``end_date``, ``ethics_approved``, ``created_at``.

        Example:
        | ${result}= | Generate Research Project |
        """
        field = field or random.choice(self.FIELDS)
        if field not in self.FIELDS:
            raise ValueError(f"Unsupported field '{field}'")
        start = date.today() - timedelta(days=random.randint(0, 500))
        return {
            "project_id": f"rpr_{secrets.token_hex(5)}",
            "grant_number": f"GR-{date.today().year}-{random.randint(10000, 99999)}",
            "title": title or f"Investigation of {random.choice(self.TOPICS)}",
            "field": field,
            "principal_investigator": self._author_name(),
            "institution": random.choice(self.INSTITUTIONS),
            "co_investigators": [self._author_name() for _ in range(random.randint(0, 4))],
            "status": status or random.choice(self.PROJECT_STATUSES),
            "funding_amount": round(random.uniform(50000, 5000000), 2),
            "currency": "SAR",
            "funding_agency": random.choice(["Saudi National Science Foundation", "Ministry of Education", "KAUST", "Horizon Europe", "National Institutes of Health"]),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=random.randint(180, 1460))).isoformat(),
            "ethics_approved": random.choice([True, True, False]),
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Study")
    def generate_study(self, project=None, study_type=None, status=None):
        """Generates a study/protocol linked to a research project.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``study_type`` (default ``None``): Optional study type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``study_id``, ``project_id``, ``title``, ``study_type``, ``status``, ``protocol_version``, ``sample_size``, ``enrolled``, ``control_group``, ``duration_months``, ``start_date``, ``registration_number``, ``primary_outcome``.

        Example:
        | ${result}= | Generate Study |
        """
        project = project or self.generate_research_project()
        study_type = study_type or random.choice(self.STUDY_TYPES)
        if study_type not in self.STUDY_TYPES:
            raise ValueError(f"Unsupported study_type '{study_type}'")
        return {
            "study_id": f"std_{secrets.token_hex(5)}",
            "project_id": project.get("project_id"),
            "title": f"{study_type} study: {project.get('title', 'Research')}",
            "study_type": study_type,
            "status": status or random.choice(self.STUDY_STATUSES),
            "protocol_version": f"v{random.randint(1, 4)}.{random.randint(0, 9)}",
            "sample_size": random.randint(20, 5000),
            "enrolled": random.randint(0, 5000),
            "control_group": random.choice([True, False]),
            "duration_months": random.choice([6, 12, 18, 24, 36, 60]),
            "start_date": (date.today() - timedelta(days=random.randint(0, 300))).isoformat(),
            "registration_number": f"NCT{random.randint(10000000, 99999999)}" if study_type == "Clinical Trial" else None,
            "primary_outcome": random.choice(["Survival rate", "Accuracy", "Biomarker level", "Cost effectiveness", "User satisfaction", "Energy efficiency"]),
        }

    @keyword("Generate Dataset")
    def generate_dataset(self, project=None, study=None, file_format=None, access_level=None):
        """Generates a research dataset metadata record.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``study`` (default ``None``): Optional study value; the default or a generated value is used when omitted.
        - ``file_format`` (default ``None``): Optional file format value; the default or a generated value is used when omitted.
        - ``access_level`` (default ``None``): Optional access level value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``dataset_id``, ``project_id``, ``study_id``, ``title``, ``format``, ``size_gb``, ``record_count``, ``version``, ``access_level``, ``license``, ``doi``, ``repository``, ``checksum_sha256``, ``published_at``.

        Example:
        | ${result}= | Generate Dataset |
        """
        project = project or self.generate_research_project()
        study = study or self.generate_study(project=project)
        file_format = file_format or random.choice(self.DATASET_FORMATS)
        if file_format not in self.DATASET_FORMATS:
            raise ValueError(f"Unsupported file_format '{file_format}'")
        return {
            "dataset_id": f"ds_{secrets.token_hex(5)}",
            "project_id": project.get("project_id"),
            "study_id": study.get("study_id"),
            "title": f"Dataset for {study.get('title', 'study')}",
            "format": file_format,
            "size_gb": round(random.uniform(0.01, 500), 2),
            "record_count": random.randint(50, 50000000),
            "version": f"{random.randint(1, 3)}.{random.randint(0, 9)}",
            "access_level": access_level or random.choice(self.ACCESS_LEVELS),
            "license": random.choice(["CC BY 4.0", "CC BY-NC 4.0", "MIT", "Restricted", "Internal Use"]),
            "doi": f"10.{random.randint(1000, 9999)}/zenodo.{random.randint(100000, 999999)}",
            "repository": random.choice(["Zenodo", "Figshare", "Dryad", "Mendeley Data", "Institutional Repository"]),
            "checksum_sha256": secrets.token_hex(32),
            "published_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }

    @keyword("Generate Citation")
    def generate_citation(self, project=None, study=None, citation_style=None):
        """Generates a citation record in a selected style.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``study`` (default ``None``): Optional study value; the default or a generated value is used when omitted.
        - ``citation_style`` (default ``None``): Optional citation style value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``citation_id``, ``project_id``, ``study_id``, ``style``, ``formatted``, ``doi``, ``journal``, ``year``, ``volume``, ``issue``, ``pages``, ``citations_count``, ``url``.

        Example:
        | ${result}= | Generate Citation |
        """
        project = project or self.generate_research_project()
        study = study or self.generate_study(project=project)
        authors = [project.get("principal_investigator", self._author_name())] + list(project.get("co_investigators", []))
        year = date.today().year - random.randint(0, 3)
        style = citation_style or random.choice(["APA", "IEEE", "MLA", "Chicago"])
        if style == "IEEE":
            formatted = f"{authors[0]}, et al., \"{project.get('title')},\" {project.get('institution')}, {year}."
        else:
            formatted = f"{', '.join(authors[:3])} ({year}). {project.get('title')}. {project.get('institution')}."
        return {
            "citation_id": f"cit_{secrets.token_hex(5)}",
            "project_id": project.get("project_id"),
            "study_id": study.get("study_id"),
            "style": style,
            "formatted": formatted,
            "doi": f"10.{random.randint(1000, 9999)}/journal.{random.randint(100000, 999999)}",
            "journal": random.choice(["Nature", "Science", "The Lancet", "IEEE Access", "PLOS ONE", "Arabian Journal of Science"]),
            "year": year,
            "volume": random.randint(1, 400),
            "issue": random.randint(1, 52),
            "pages": f"{random.randint(1, 200)}-{random.randint(201, 500)}",
            "citations_count": random.randint(0, 5000),
            "url": f"https://doi.org/10.1000/journal.{random.randint(100000, 999999)}",
        }

    @keyword("Generate Peer Review")
    def generate_peer_review(self, manuscript_title=None, recommendation=None):
        """Generates a peer-review report summary.

        Arguments:
        - ``manuscript_title`` (default ``None``): Optional manuscript title override; generated when omitted.
        - ``recommendation`` (default ``None``): Optional recommendation value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``review_id``, ``manuscript_id``, ``manuscript_title``, ``reviewer``, ``reviewer_type``, ``recommendation``, ``score_methodology``, ``score_novelty``, ``score_clarity``, ``score_impact``, ``confidence``, ``comments``, ``submitted_at``.

        Example:
        | ${result}= | Generate Peer Review |
        """
        recommendation = recommendation or random.choice(self.REVIEW_RECOMMENDATIONS)
        if recommendation not in self.REVIEW_RECOMMENDATIONS:
            raise ValueError(f"Unsupported recommendation '{recommendation}'")
        return {
            "review_id": f"rev_{secrets.token_hex(5)}",
            "manuscript_id": f"ms_{secrets.token_hex(4)}",
            "manuscript_title": manuscript_title or f"A Study on {random.choice(self.TOPICS)}",
            "reviewer": self._author_name(),
            "reviewer_type": random.choice(["Single-blind", "Double-blind", "Open"]),
            "recommendation": recommendation,
            "score_methodology": random.randint(1, 10),
            "score_novelty": random.randint(1, 10),
            "score_clarity": random.randint(1, 10),
            "score_impact": random.randint(1, 10),
            "confidence": random.choice(["low", "medium", "high"]),
            "comments": "The manuscript is well structured but requires clarification of methodology.",
            "submitted_at": self._iso(self._now() - timedelta(days=random.randint(0, 60))),
        }
