import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class DevOpsDataGenerator:
    """
    Robot Framework library for DevOps/SRE test data: feature flags, on-call
    schedules, SLOs, incidents, error budgets and runbooks.

    Examples:
    | ${flag}= | Generate Feature Flag |
    | ${incident}= | Generate DevOps Incident | severity=sev2 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    ENVIRONMENTS = ["dev", "staging", "prod"]
    SERVICES = ["api-gateway", "auth-service", "billing", "notifications", "search", "frontend", "payments", "data-pipeline"]
    OWNERS = ["platform", "payments", "growth", "identity", "data", "web"]
    INCIDENT_SEVERITIES = ["sev1", "sev2", "sev3", "sev4"]
    INCIDENT_STATUSES = ["open", "mitigating", "monitoring", "resolved", "resolved"]
    INCIDENT_TYPES = ["Outage", "Degradation", "Latency", "Error Spike", "Data Issue", "Security", "Deployment Failure"]
    SLO_TYPES = ["availability", "latency", "error_rate", "throughput", "freshness"]
    WINDOWS = ["7d", "28d", "30d", "90d"]
    TEAMS = ["Platform", "Payments", "Identity", "Growth", "Data", "Web", "SRE"]
    FLAG_TYPES = ["release", "experiment", "ops", "permission"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get DevOps Services")
    def get_devops_services(self):
        """Returns sample service names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get DevOps Services |
        """
        return list(self.SERVICES)

    @keyword("Get Incident Severities")
    def get_incident_severities(self):
        """Returns supported incident severities.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Incident Severities |
        """
        return list(self.INCIDENT_SEVERITIES)

    @keyword("Generate Feature Flag")
    def generate_feature_flag(self, key=None, flag_type=None, environment=None):
        """Generates a feature-flag definition with rollout rules.

        Arguments:
        - ``key`` (default ``None``): Key or identifier value.
        - ``flag_type`` (default ``None``): Optional flag type override; a realistic value is chosen when omitted.
        - ``environment`` (default ``None``): Optional environment value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``flag_id``, ``key``, ``name``, ``type``, ``environment``, ``enabled``, ``rollout_percent``, ``target_segments``, ``owner_team``, ``created_at``, ``expires_at``, ``tags``.

        Example:
        | ${result}= | Generate Feature Flag |
        """
        flag_type = flag_type or random.choice(self.FLAG_TYPES)
        environment = environment or random.choice(self.ENVIRONMENTS)
        rollout = random.choice([0, 5, 10, 25, 50, 75, 100])
        return {
            "flag_id": f"flg_{secrets.token_hex(4)}",
            "key": key or f"{environment}.{random.choice(['new_checkout', 'dark_mode', 'search_v2', 'ai_assist', 'loyalty_v2'])}",
            "name": f"{random.choice(['New Checkout', 'Dark Mode', 'Search V2', 'AI Assistant', 'Loyalty V2'])}",
            "type": flag_type,
            "environment": environment,
            "enabled": rollout > 0,
            "rollout_percent": rollout,
            "target_segments": random.sample(["internal", "beta_users", "saudi_users", "mobile", "returning_users"], k=random.randint(0, 3)),
            "owner_team": random.choice(self.OWNERS),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 90))),
            "expires_at": (date.today() + timedelta(days=random.randint(14, 180))).isoformat(),
            "tags": random.sample(["release", "ops", "experiment", "kill-switch"], k=random.randint(1, 2)),
        }

    @keyword("Generate On Call Schedule")
    def generate_on_call_schedule(self, team=None, start_date=None):
        """Generates a weekly primary/secondary on-call rotation.

        Arguments:
        - ``team`` (default ``None``): Optional team value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).

        Returns:
        Dictionary with keys: ``schedule_id``, ``team``, ``week_start``, ``week_end``, ``primary``, ``secondary``, ``rotation_type``, ``escalation_policy``, ``pager_number``, ``timezone``, ``created_at``.

        Example:
        | ${result}= | Generate On Call Schedule |
        """
        team = team or random.choice(self.TEAMS)
        start = date.fromisoformat(str(start_date)) if start_date else date.today()
        primary = f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}"
        secondary = f"{random.choice(['Faisal', 'Huda', 'Layla', 'Yasser'])} {random.choice(['Al-Dosari', 'Al-Ghamdi'])}"
        return {
            "schedule_id": f"oncall_{secrets.token_hex(4)}",
            "team": team,
            "week_start": start.isoformat(),
            "week_end": (start + timedelta(days=6)).isoformat(),
            "primary": primary,
            "secondary": secondary,
            "rotation_type": random.choice(["weekly", "daily", "follow_the_sun"]),
            "escalation_policy": f"{team.lower()}-pager",
            "pager_number": f"+9665{''.join(random.choices('0123456789', k=8))}",
            "timezone": "Asia/Riyadh",
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate SLO")
    def generate_slo(self, service=None, slo_type=None):
        """Generates an SLO with target, current performance and error budget.

        Arguments:
        - ``service`` (default ``None``): Optional service value; the default or a generated value is used when omitted.
        - ``slo_type`` (default ``None``): Optional slo type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``slo_id``, ``service``, ``name``, ``type``, ``window``, ``target_percent``, ``current_percent``, ``error_budget_total_percent``, ``error_budget_consumed_percent``, ``error_budget_remaining_percent``, ``burn_rate``, ``status``, ``owner_team``, ``evaluated_at``.

        Example:
        | ${result}= | Generate SLO |
        """
        service = service or random.choice(self.SERVICES)
        slo_type = slo_type or random.choice(self.SLO_TYPES)
        if slo_type not in self.SLO_TYPES:
            raise ValueError(f"Unsupported slo_type '{slo_type}'")
        target = round(random.choice([99.0, 99.5, 99.9, 99.95, 99.99]), 2)
        current = round(min(100.0, target + random.uniform(-1.2, 0.4)), 2)
        allowed_bad = round(100.0 - target, 2)
        consumed_bad = round(min(allowed_bad, max(0.0, 100.0 - current)), 2)
        budget_remaining = round(max(0.0, (allowed_bad - consumed_bad) / allowed_bad * 100), 1) if allowed_bad else 100.0
        return {
            "slo_id": f"slo_{secrets.token_hex(4)}",
            "service": service,
            "name": f"{service} {slo_type} SLO",
            "type": slo_type,
            "window": random.choice(self.WINDOWS),
            "target_percent": target,
            "current_percent": current,
            "error_budget_total_percent": allowed_bad,
            "error_budget_consumed_percent": consumed_bad,
            "error_budget_remaining_percent": budget_remaining,
            "burn_rate": round(random.uniform(0.2, 4.5), 2),
            "status": "healthy" if budget_remaining > 30 else ("warning" if budget_remaining > 0 else "exhausted"),
            "owner_team": random.choice(self.OWNERS),
            "evaluated_at": self._iso(self._now()),
        }

    @keyword("Generate DevOps Incident")
    def generate_devops_incident(self, service=None, severity=None, status=None):
        """Generates an incident with detection/ack/mitigation timestamps.

        Arguments:
        - ``service`` (default ``None``): Optional service value; the default or a generated value is used when omitted.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``incident_id``, ``title``, ``service``, ``severity``, ``type``, ``status``, ``started_at``, ``acknowledged_at``, ``mitigated_at``, ``resolved_at``, ``time_to_ack_minutes``, ``time_to_mitigate_minutes``, ``error_budget_impact_percent``, ``customer_impact``, ``commander``, ``postmortem_required``.

        Example:
        | ${result}= | Generate DevOps Incident |
        """
        service = service or random.choice(self.SERVICES)
        severity = severity or random.choice(self.INCIDENT_SEVERITIES)
        if severity not in self.INCIDENT_SEVERITIES:
            raise ValueError(f"Unsupported severity '{severity}'")
        started = self._now() - timedelta(minutes=random.randint(5, 720))
        ack = started + timedelta(minutes=random.randint(1, 15))
        mitigate = ack + timedelta(minutes=random.randint(5, 180))
        resolved = mitigate + timedelta(minutes=random.randint(5, 240)) if random.random() < 0.75 else None
        return {
            "incident_id": f"devinc_{secrets.token_hex(5)}",
            "title": f"{random.choice(self.INCIDENT_TYPES)} in {service}",
            "service": service,
            "severity": severity,
            "type": random.choice(self.INCIDENT_TYPES),
            "status": status or random.choice(self.INCIDENT_STATUSES),
            "started_at": self._iso(started),
            "acknowledged_at": self._iso(ack),
            "mitigated_at": self._iso(mitigate),
            "resolved_at": self._iso(resolved) if resolved else None,
            "time_to_ack_minutes": int((ack - started).total_seconds() / 60),
            "time_to_mitigate_minutes": int((mitigate - started).total_seconds() / 60),
            "error_budget_impact_percent": round(random.uniform(1, 35), 1),
            "customer_impact": random.choice(["none", "minor", "partial", "major"]),
            "commander": f"oncall_{secrets.token_hex(3)}",
            "postmortem_required": severity in ("sev1", "sev2"),
        }

    @keyword("Generate Runbook")
    def generate_runbook(self, service=None, title=None):
        """Generates an operational runbook with steps and owner.

        Arguments:
        - ``service`` (default ``None``): Optional service value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.

        Returns:
        Dictionary with keys: ``runbook_id``, ``title``, ``service``, ``owner_team``, ``version``, ``last_reviewed``, ``steps``, ``automated``, ``status``.

        Example:
        | ${result}= | Generate Runbook |
        """
        service = service or random.choice(self.SERVICES)
        return {
            "runbook_id": f"rbk_{secrets.token_hex(4)}",
            "title": title or f"{service} {random.choice(['Restart Procedure', 'Failover Procedure', 'Incident Triage', 'Database Recovery', 'Rollback Guide'])}",
            "service": service,
            "owner_team": random.choice(self.OWNERS),
            "version": f"{random.randint(1, 5)}.{random.randint(0, 9)}",
            "last_reviewed": (date.today() - timedelta(days=random.randint(1, 180))).isoformat(),
            "steps": random.sample([
                "Check dashboards", "Verify alert", "Restart service", "Scale replicas",
                "Fail over database", "Roll back deployment", "Notify stakeholders", "Update incident channel",
            ], k=random.randint(3, 6)),
            "automated": random.choice([True, False]),
            "status": random.choice(["active", "active", "draft", "outdated"]),
        }

    @keyword("Generate Deployment Approval")
    def generate_deployment_approval(self, service=None, environment=None):
        """Generates a change/deployment approval record.

        Arguments:
        - ``service`` (default ``None``): Optional service value; the default or a generated value is used when omitted.
        - ``environment`` (default ``None``): Optional environment value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``approval_id``, ``change_id``, ``service``, ``environment``, ``version``, ``requested_by``, ``approvers``, ``status``, ``risk_level``, ``scheduled_at``, ``created_at``.

        Example:
        | ${result}= | Generate Deployment Approval |
        """
        service = service or random.choice(self.SERVICES)
        environment = environment or random.choice(self.ENVIRONMENTS)
        return {
            "approval_id": f"apv_{secrets.token_hex(4)}",
            "change_id": f"CHG-{random.randint(100000, 999999)}",
            "service": service,
            "environment": environment,
            "version": f"v{random.randint(1, 9)}.{random.randint(0, 20)}.{random.randint(0, 30)}",
            "requested_by": f"dev_{secrets.token_hex(3)}",
            "approvers": random.sample(self.TEAMS, k=random.randint(1, 3)),
            "status": random.choice(["pending", "approved", "approved", "rejected", "expired"]),
            "risk_level": random.choice(["low", "medium", "high"]),
            "scheduled_at": self._iso(self._now() + timedelta(hours=random.randint(1, 72))),
            "created_at": self._iso(self._now()),
        }
