import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class QaTestDataGenerator:
    """
    Robot Framework library for QA/test-management test data: test plans,
    test cases, test cycles, executions and coverage summaries.

    Examples:
    | ${plan}= | Generate Test Plan |
    | ${case}= | Generate Test Case | plan=${plan} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    TEST_TYPES = ["Functional", "Integration", "Regression", "Smoke", "Sanity", "Performance", "Security", "Usability", "Accessibility", "Exploratory"]
    PRIORITIES = ["low", "medium", "medium", "high", "critical"]
    EXECUTION_STATUSES = ["passed", "passed", "passed", "failed", "blocked", "skipped", "not_run"]
    CYCLE_STATUSES = ["planned", "in_progress", "completed", "completed", "aborted"]
    ENVIRONMENTS = ["dev", "test", "staging", "uat", "prod"]
    MODULES = ["Authentication", "Checkout", "Search", "Profile", "Payments", "Notifications", "Reporting", "Admin"]
    OWNERS = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla"]
    AUTOMATION_TYPES = ["Automated", "Manual", "Semi-Automated"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Test Types")
    def get_test_types(self):
        """Returns supported test types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Test Types |
        """
        return list(self.TEST_TYPES)

    @keyword("Get Execution Statuses")
    def get_execution_statuses(self):
        """Returns supported execution statuses.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Execution Statuses |
        """
        return list(self.EXECUTION_STATUSES)

    @keyword("Generate Test Plan")
    def generate_test_plan(self, name=None, environments=None):
        """Generates a test plan with scope, environments and entry criteria.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``environments`` (default ``None``): Optional environments value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``test_plan_id``, ``plan_key``, ``name``, ``release``, ``owner``, ``status``, ``environments``, ``scope_modules``, ``test_types``, ``start_date``, ``end_date``, ``entry_criteria``, ``exit_criteria``, ``created_at``.

        Example:
        | ${result}= | Generate Test Plan |
        """
        start = date.today() - timedelta(days=random.randint(0, 30))
        end = start + timedelta(days=random.randint(7, 60))
        return {
            "test_plan_id": f"tp_{secrets.token_hex(4)}",
            "plan_key": f"TP-{date.today().year}-{random.randint(1, 99):02d}",
            "name": name or f"Release {random.randint(1, 9)}.{random.randint(0, 20)} Test Plan",
            "release": f"v{random.randint(1, 9)}.{random.randint(0, 20)}",
            "owner": random.choice(self.OWNERS),
            "status": random.choice(["draft", "approved", "active", "active", "completed"]),
            "environments": environments or random.sample(self.ENVIRONMENTS, k=random.randint(1, 3)),
            "scope_modules": random.sample(self.MODULES, k=random.randint(2, 5)),
            "test_types": random.sample(self.TEST_TYPES, k=random.randint(2, 4)),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "entry_criteria": random.sample(["Build deployed", "Smoke passed", "Test data ready", "Environment stable", "Requirements approved"], k=random.randint(2, 4)),
            "exit_criteria": random.sample(["No critical defects", "95% pass rate", "All high-risk cases executed", "Sign-off obtained"], k=random.randint(2, 3)),
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Test Case")
    def generate_test_case(self, plan=None, module=None, test_type=None, priority=None):
        """Generates a test case with steps and expected result.

        Arguments:
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``module`` (default ``None``): Optional module value; the default or a generated value is used when omitted.
        - ``test_type`` (default ``None``): Optional driving test type override.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``test_case_id``, ``case_key``, ``plan_id``, ``title``, ``module``, ``test_type``, ``priority``, ``automation``, ``preconditions``, ``steps``, ``step_count``, ``estimated_minutes``, ``owner``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Test Case |
        """
        plan = plan or self.generate_test_plan()
        module = module or random.choice(self.MODULES)
        test_type = test_type or random.choice(self.TEST_TYPES)
        if test_type not in self.TEST_TYPES:
            raise ValueError(f"Unsupported test_type '{test_type}'")
        steps = []
        for index in range(random.randint(2, 5)):
            steps.append(
                {
                    "step": index + 1,
                    "action": random.choice(["Open page", "Enter valid data", "Click submit", "Verify message", "Navigate to section"]),
                    "expected": random.choice(["Page loads", "Field accepts value", "Request succeeds", "Confirmation shown", "Data saved"]),
                }
            )
        return {
            "test_case_id": f"tc_{secrets.token_hex(5)}",
            "case_key": f"{module[:3].upper()}-{random.randint(1, 9999)}",
            "plan_id": plan.get("test_plan_id"),
            "title": f"{module} - {random.choice(['valid submission', 'invalid input', 'role permissions', 'boundary values', 'empty state', 'session timeout'])}",
            "module": module,
            "test_type": test_type,
            "priority": priority or random.choice(self.PRIORITIES),
            "automation": random.choice(self.AUTOMATION_TYPES),
            "preconditions": random.choice(["User logged in", "Feature flag enabled", "Test data seeded", "No preconditions"]),
            "steps": steps,
            "step_count": len(steps),
            "estimated_minutes": random.randint(2, 30),
            "owner": random.choice(self.OWNERS),
            "status": random.choice(["active", "active", "draft", "deprecated"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 200))),
        }

    @keyword("Generate Test Cycle")
    def generate_test_cycle(self, plan=None, environment=None, status=None):
        """Generates a test cycle/execution batch.

        Arguments:
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``environment`` (default ``None``): Optional environment value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``cycle_id``, ``cycle_name``, ``plan_id``, ``environment``, ``build_version``, ``status``, ``started_at``, ``ended_at``, ``total_cases``, ``executed``, ``owner``.

        Example:
        | ${result}= | Generate Test Cycle |
        """
        plan = plan or self.generate_test_plan()
        start = self._now() - timedelta(days=random.randint(0, 10))
        end = start + timedelta(days=random.randint(1, 10))
        return {
            "cycle_id": f"cyc_{secrets.token_hex(4)}",
            "cycle_name": f"{plan.get('name', 'Test Plan')} Cycle {random.randint(1, 10)}",
            "plan_id": plan.get("test_plan_id"),
            "environment": environment or random.choice(self.ENVIRONMENTS),
            "build_version": f"v{random.randint(1, 9)}.{random.randint(0, 20)}.{random.randint(0, 30)}",
            "status": status or random.choice(self.CYCLE_STATUSES),
            "started_at": self._iso(start),
            "ended_at": self._iso(end) if random.random() < 0.5 else None,
            "total_cases": random.randint(20, 500),
            "executed": random.randint(0, 500),
            "owner": random.choice(self.OWNERS),
        }

    @keyword("Generate Test Execution")
    def generate_test_execution(self, test_case=None, cycle=None, status=None):
        """Generates one test execution result for a test case.

        Arguments:
        - ``test_case`` (default ``None``): Optional test case value; the default or a generated value is used when omitted.
        - ``cycle`` (default ``None``): Optional cycle value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``execution_id``, ``case_key``, ``test_case_id``, ``cycle_id``, ``environment``, ``build_version``, ``status``, ``started_at``, ``duration_seconds``, ``step_failed``, ``error_message``, ``screenshot_url``, ``executed_by``, ``is_automated``.

        Example:
        | ${result}= | Generate Test Execution |
        """
        test_case = test_case or self.generate_test_case()
        cycle = cycle or self.generate_test_cycle()
        status = status or random.choice(self.EXECUTION_STATUSES)
        started = self._now() - timedelta(minutes=random.randint(1, 600))
        duration = random.randint(5, 900)
        return {
            "execution_id": f"exe_{secrets.token_hex(5)}",
            "case_key": test_case.get("case_key"),
            "test_case_id": test_case.get("test_case_id"),
            "cycle_id": cycle.get("cycle_id"),
            "environment": cycle.get("environment", "test"),
            "build_version": cycle.get("build_version"),
            "status": status,
            "started_at": self._iso(started),
            "duration_seconds": duration,
            "step_failed": random.randint(1, int(test_case.get("step_count", 3))) if status == "failed" else None,
            "error_message": random.choice(["Timeout waiting for element", "Expected 200 got 500", "Validation message missing", "Element not found"]) if status == "failed" else None,
            "screenshot_url": f"https://reports.example.com/screenshots/{secrets.token_hex(4)}.png" if status == "failed" else None,
            "executed_by": random.choice(self.OWNERS),
            "is_automated": test_case.get("automation") != "Manual",
        }

    @keyword("Generate Test Coverage Summary")
    def generate_test_coverage_summary(self, plan=None, execution_count=None):
        """Generates a coverage/pass-rate summary across test types and modules.

        Arguments:
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``execution_count`` (default ``None``): Optional number of execution items; randomized when omitted.

        Returns:
        Dictionary with keys: ``summary_id``, ``plan_id``, ``generated_at``, ``total_cases``, ``passed``, ``failed``, ``blocked``, ``skipped``, ``pass_rate_percent``, ``requirement_coverage_percent``, ``automation_coverage_percent``, ``defects_open``, ``defects_critical``, ``by_test_type``, ``by_module``, ``sign_off_ready``.

        Example:
        | ${result}= | Generate Test Coverage Summary |
        """
        plan = plan or self.generate_test_plan()
        count = int(execution_count) if execution_count is not None else random.randint(20, 200)
        passed = int(count * random.uniform(0.7, 0.98))
        failed = int((count - passed) * random.uniform(0.3, 0.7))
        blocked = int((count - passed - failed) * random.uniform(0.2, 0.5))
        skipped = max(0, count - passed - failed - blocked)
        return {
            "summary_id": f"cov_{secrets.token_hex(4)}",
            "plan_id": plan.get("test_plan_id"),
            "generated_at": self._iso(self._now()),
            "total_cases": count,
            "passed": passed,
            "failed": failed,
            "blocked": blocked,
            "skipped": skipped,
            "pass_rate_percent": round(passed / count * 100, 2) if count else 0.0,
            "requirement_coverage_percent": round(random.uniform(60, 100), 1),
            "automation_coverage_percent": round(random.uniform(30, 95), 1),
            "defects_open": random.randint(0, 25),
            "defects_critical": random.randint(0, 3),
            "by_test_type": {
                test_type: random.randint(1, max(2, count // 4))
                for test_type in random.sample(self.TEST_TYPES, k=random.randint(2, 4))
            },
            "by_module": {
                module: random.randint(1, max(2, count // 4))
                for module in random.sample(self.MODULES, k=random.randint(2, 4))
            },
            "sign_off_ready": passed / count >= 0.95 if count else False,
        }
