import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ProjectManagementDataGenerator:
    """
    Robot Framework library for software project-management test data:
    projects, sprints, tasks, bugs, milestones and time logs.

    Examples:
    | ${project}= | Generate Software Project |
    | ${task}= | Generate Task | sprint=${sprint} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    METHODOLOGIES = ["Scrum", "Kanban", "Waterfall", "Hybrid"]
    PROJECT_STATUSES = ["planning", "active", "active", "on_hold", "completed", "archived"]
    SPRINT_STATUSES = ["planned", "active", "active", "completed"]
    TASK_STATUSES = ["todo", "in_progress", "in_review", "done", "blocked"]
    PRIORITIES = ["low", "medium", "medium", "high", "critical"]
    TASK_TYPES = ["Feature", "Story", "Task", "Bug", "Spike", "Chore"]
    BUG_SEVERITIES = ["trivial", "minor", "major", "critical", "blocker"]
    BUG_STATUSES = ["new", "triaged", "in_progress", "resolved", "verified", "closed", "wont_fix"]
    ENVIRONMENTS = ["dev", "test", "staging", "prod"]
    TEAM_MEMBERS = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Huda"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Task Statuses")
    def get_task_statuses(self):
        """Returns supported task statuses.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Task Statuses |
        """
        return list(self.TASK_STATUSES)

    @keyword("Get Bug Severities")
    def get_bug_severities(self):
        """Returns supported bug severities.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Bug Severities |
        """
        return list(self.BUG_SEVERITIES)

    @keyword("Generate Software Project")
    def generate_software_project(self, name=None, methodology=None, status=None):
        """Generates a software project with dates and team members.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``methodology`` (default ``None``): Optional methodology value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``project_id``, ``key``, ``name``, ``methodology``, ``status``, ``start_date``, ``planned_end_date``, ``owner``, ``team_members``, ``repository``, ``created_at``.

        Example:
        | ${result}= | Generate Software Project |
        """
        methodology = methodology or random.choice(self.METHODOLOGIES)
        start = date.today() - timedelta(days=random.randint(10, 300))
        end = start + timedelta(days=random.randint(90, 730))
        return {
            "project_id": f"prj_{secrets.token_hex(5)}",
            "key": f"{random.choice(['APP', 'WEB', 'API', 'CORE', 'MOB', 'DATA'])}{random.randint(1, 99)}",
            "name": name or random.choice(["Customer Portal", "Payments Platform", "Mobile App", "Data Warehouse", "Identity Service", "CRM Revamp"]),
            "methodology": methodology,
            "status": status or random.choice(self.PROJECT_STATUSES),
            "start_date": start.isoformat(),
            "planned_end_date": end.isoformat(),
            "owner": random.choice(self.TEAM_MEMBERS),
            "team_members": random.sample(self.TEAM_MEMBERS, k=random.randint(3, 6)),
            "repository": f"https://git.example.com/org/{secrets.token_hex(3)}",
            "created_at": self._iso(self._now() - timedelta(days=random.randint(10, 300))),
        }

    @keyword("Generate Sprint")
    def generate_sprint(self, project=None, sprint_number=None, status=None):
        """Generates a sprint for a software project.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``sprint_number`` (default ``None``): Optional sprint number value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``sprint_id``, ``project_id``, ``name``, ``sprint_number``, ``goal``, ``start_date``, ``end_date``, ``duration_days``, ``status``, ``capacity_points``, ``committed_points``.

        Example:
        | ${result}= | Generate Sprint |
        """
        project = project or self.generate_software_project()
        number = int(sprint_number) if sprint_number is not None else random.randint(1, 30)
        start = date.today() - timedelta(days=random.randint(0, 10))
        duration = random.choice([7, 10, 14, 21])
        status = status or random.choice(self.SPRINT_STATUSES)
        return {
            "sprint_id": f"spr_{secrets.token_hex(1)}",
            "project_id": project.get("project_id"),
            "name": f"{project.get('key', 'PRJ')} Sprint {number}",
            "sprint_number": number,
            "goal": random.choice(["Complete checkout flow", "Improve performance", "Launch beta", "Fix critical bugs", "Integrate payments"]),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=duration)).isoformat(),
            "duration_days": duration,
            "status": status,
            "capacity_points": random.choice([20, 30, 40, 50, 60]),
            "committed_points": random.randint(10, 55),
        }

    @keyword("Generate Task")
    def generate_task(self, project=None, sprint=None, status=None, task_type=None, priority=None):
        """Generates a project task/story with story points and assignee.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``sprint`` (default ``None``): Optional sprint value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``task_type`` (default ``None``): Optional task type override; a realistic value is chosen when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``task_id``, ``project_id``, ``sprint_id``, ``type``, ``title``, ``description``, ``status``, ``priority``, ``story_points``, ``assignee``, ``reporter``, ``labels``, ``created_at``, ``due_date``.

        Example:
        | ${result}= | Generate Task |
        """
        project = project or self.generate_software_project()
        sprint = sprint or self.generate_sprint(project)
        task_type = task_type or random.choice(self.TASK_TYPES)
        priority = priority or random.choice(self.PRIORITIES)
        created = self._now() - timedelta(days=random.randint(1, 60))
        return {
            "task_id": f"{project.get('key', 'TASK')}-{random.randint(1, 9999)}",
            "project_id": project.get("project_id"),
            "sprint_id": sprint.get("sprint_id"),
            "type": task_type,
            "title": random.choice(["Implement login page", "Add payment retry", "Fix date parsing", "Optimize query", "Add audit logging", "Update API docs", "Refactor validator"]),
            "description": f"{task_type} work item for {project.get('name', 'project')}.",
            "status": status or random.choice(self.TASK_STATUSES),
            "priority": priority,
            "story_points": random.choice([1, 2, 3, 5, 8, 13]),
            "assignee": random.choice(self.TEAM_MEMBERS) if random.random() < 0.85 else None,
            "reporter": random.choice(self.TEAM_MEMBERS),
            "labels": random.sample(["backend", "frontend", "api", "ui", "performance", "security", "docs"], k=random.randint(1, 3)),
            "created_at": self._iso(created),
            "due_date": (created + timedelta(days=random.randint(2, 30))).date().isoformat(),
        }

    @keyword("Generate Bug Report")
    def generate_bug_report(self, project=None, severity=None, status=None):
        """Generates a bug report with environment, severity and reproduction details.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``bug_id``, ``project_id``, ``title``, ``description``, ``severity``, ``priority``, ``status``, ``environment``, ``browser``, ``reporter``, ``assignee``, ``steps_to_reproduce``, ``created_at``.

        Example:
        | ${result}= | Generate Bug Report |
        """
        project = project or self.generate_software_project()
        severity = severity or random.choice(self.BUG_SEVERITIES)
        if severity not in self.BUG_SEVERITIES:
            raise ValueError(f"Unsupported severity '{severity}'")
        return {
            "bug_id": f"{project.get('key', 'BUG')}-{random.randint(1, 9999)}",
            "project_id": project.get("project_id"),
            "title": random.choice(["Login button unresponsive", "Payment fails on retry", "Page crashes on Safari", "Wrong total on invoice", "Slow search results", "Session expires too early"]),
            "description": "Steps to reproduce attached in test run log.",
            "severity": severity,
            "priority": random.choice(self.PRIORITIES),
            "status": status or random.choice(self.BUG_STATUSES),
            "environment": random.choice(self.ENVIRONMENTS),
            "browser": random.choice(["Chrome", "Safari", "Firefox", "Edge", "Mobile Safari"]),
            "reporter": random.choice(self.TEAM_MEMBERS),
            "assignee": random.choice(self.TEAM_MEMBERS) if random.random() < 0.7 else None,
            "steps_to_reproduce": ["Open app", "Navigate to page", "Perform action", "Observe issue"],
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 30))),
        }

    @keyword("Generate Milestone")
    def generate_milestone(self, project=None, status=None):
        """Generates a project milestone with due date and completion percentage.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``milestone_id``, ``project_id``, ``name``, ``due_date``, ``status``, ``completion_percent``, ``owner``.

        Example:
        | ${result}= | Generate Milestone |
        """
        project = project or self.generate_software_project()
        due = date.today() + timedelta(days=random.randint(-15, 120))
        return {
            "milestone_id": f"mil_{secrets.token_hex(4)}",
            "project_id": project.get("project_id"),
            "name": random.choice(["MVP Launch", "Beta Release", "GA Release", "Payment Integration", "Security Audit", "Phase 1"]),
            "due_date": due.isoformat(),
            "status": status or random.choice(["planned", "in_progress", "completed", "delayed"]),
            "completion_percent": round(random.uniform(0, 100), 1),
            "owner": random.choice(self.TEAM_MEMBERS),
        }

    @keyword("Generate Time Log")
    def generate_time_log(self, task=None, hours=None, member=None):
        """Generates a time entry logged against a task.

        Arguments:
        - ``task`` (default ``None``): Optional task value; the default or a generated value is used when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.

        Returns:
        Dictionary with keys: ``time_log_id``, ``task_id``, ``project_id``, ``member``, ``hours``, ``work_date``, ``description``, ``billable``, ``created_at``.

        Example:
        | ${result}= | Generate Time Log |
        """
        task = task or self.generate_task()
        logged = self._now() - timedelta(days=random.randint(0, 14))
        return {
            "time_log_id": f"tm_{secrets.token_hex(4)}",
            "task_id": task.get("task_id"),
            "project_id": task.get("project_id"),
            "member": member or task.get("assignee") or random.choice(self.TEAM_MEMBERS),
            "hours": round(float(hours), 2) if hours is not None else round(random.uniform(0.5, 8.0), 2),
            "work_date": logged.date().isoformat(),
            "description": random.choice(["Implementation", "Code review", "Testing", "Bug fixing", "Meeting", "Documentation"]),
            "billable": random.choice([True, True, False]),
            "created_at": self._iso(logged),
        }
