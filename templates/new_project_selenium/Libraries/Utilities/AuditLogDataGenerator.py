import random
import secrets
import uuid
from datetime import datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class AuditLogDataGenerator:
    """
    Robot Framework library for generating audit-log and request tracing test data:
    correlation IDs, audit entries, trails and change sets.

    Examples:
    | ${entry}= | Generate Audit Log Entry | action=LOGIN |
    | ${trail}= | Generate Audit Trail | steps=5 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    ACTOR_TYPES = ["USER", "ADMIN", "SYSTEM", "SERVICE_ACCOUNT"]
    ACTIONS = [
        "LOGIN", "LOGOUT", "CREATE", "UPDATE", "DELETE", "VIEW",
        "EXPORT", "IMPORT", "PERMISSION_CHANGE", "PASSWORD_RESET",
        "APPROVE", "REJECT", "ASSIGN", "DOWNLOAD",
    ]
    RESOURCES = ["user", "account", "order", "invoice", "report", "document", "role", "session", "setting"]
    STATUSES = ["SUCCESS", "SUCCESS", "SUCCESS", "SUCCESS", "FAILURE"]

    def _now_iso(self):
        return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")

    @keyword("Generate Request ID")
    def generate_request_id(self):
        """Generates a UUID4 request ID."""
        return str(uuid.uuid4())

    @keyword("Generate Correlation ID")
    def generate_correlation_id(self, prefix="req"):
        """Generates a prefixed correlation ID for tracing across services."""
        return f"{prefix}-{uuid.uuid4().hex}"

    @keyword("Generate Session ID")
    def generate_session_id(self):
        """Generates a session identifier."""
        return f"sess_{secrets.token_hex(16)}"

    @keyword("Get Audit Actions")
    def get_audit_actions(self):
        """Returns the supported audit action names."""
        return list(self.ACTIONS)

    @keyword("Get Audit Actor Types")
    def get_audit_actor_types(self):
        """Returns the supported audit actor types."""
        return list(self.ACTOR_TYPES)

    @keyword("Generate Audit Log Entry")
    def generate_audit_log_entry(
        self,
        action=None,
        actor_id=None,
        actor_type=None,
        resource=None,
        resource_id=None,
        status=None,
        timestamp=None,
    ):
        """
        Generates a structured audit-log entry dictionary.

        Returns keys: event_id, timestamp, correlation_id, request_id, actor_id,
        actor_type, action, resource, resource_id, status, ip_address,
        user_agent, metadata.
        """
        action = (action or random.choice(self.ACTIONS)).upper()
        actor_type = (actor_type or random.choice(self.ACTOR_TYPES)).upper()
        resource = resource or random.choice(self.RESOURCES)
        resource_id = resource_id or f"{resource[:3].upper()}-{''.join(random.choices('0123456789', k=6))}"
        actor_id = actor_id or f"{actor_type[:3].lower()}_{''.join(random.choices('0123456789abcdef', k=8))}"
        ts = timestamp or self._now_iso()
        return {
            "event_id": str(uuid.uuid4()),
            "timestamp": ts,
            "correlation_id": self.generate_correlation_id(),
            "request_id": self.generate_request_id(),
            "actor_id": actor_id,
            "actor_type": actor_type,
            "action": action,
            "resource": resource,
            "resource_id": resource_id,
            "status": status or random.choice(self.STATUSES),
            "ip_address": f"10.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(1, 254)}",
            "user_agent": f"EasyRF-AuditTest/{random.randint(1, 3)}.{random.randint(0, 9)}",
            "metadata": {"environment": "test", "source": "api"},
        }

    @keyword("Generate Audit Log Batch")
    def generate_audit_log_batch(self, count=3, actor_id=None, action=None, resource=None):
        """Generates a list of audit-log entries, optionally sharing actor/action/resource."""
        base = datetime.now(timezone.utc).replace(microsecond=0)
        entries = []
        for index in range(int(count)):
            ts = (base + timedelta(seconds=index * 7)).isoformat().replace("+00:00", "Z")
            entries.append(
                self.generate_audit_log_entry(
                    action=action,
                    actor_id=actor_id,
                    resource=resource,
                    timestamp=ts,
                )
            )
        return entries

    @keyword("Generate Audit Trail")
    def generate_audit_trail(self, actor_id=None, steps=4, resource=None):
        """
        Generates an ordered trail of actions by one actor with increasing timestamps.

        Returns a list of audit-log entries.
        """
        actor = actor_id or f"usr_{secrets.token_hex(4)}"
        base = datetime.now(timezone.utc).replace(microsecond=0)
        resource = resource or random.choice(self.RESOURCES)
        resource_id = f"{resource[:3].upper()}-{''.join(random.choices('0123456789', k=6))}"
        chosen_actions = random.sample(self.ACTIONS, k=min(int(steps), len(self.ACTIONS)))
        trail = []
        for index, action in enumerate(chosen_actions):
            ts = (base + timedelta(seconds=index * 15)).isoformat().replace("+00:00", "Z")
            trail.append(
                self.generate_audit_log_entry(
                    action=action,
                    actor_id=actor,
                    resource=resource,
                    resource_id=resource_id,
                    timestamp=ts,
                )
            )
        return trail

    @keyword("Generate Audit Change Set")
    def generate_audit_change_set(self, resource="user", changed_fields=None):
        """
        Generates a before/after diff dictionary for audit metadata.

        Returns keys: resource, resource_id, before, after, changed_fields.
        """
        resource_id = f"{resource[:3].upper()}-{''.join(random.choices('0123456789', k=6))}"
        catalog = {
            "user": {"status": ["active", "suspended"], "role": ["viewer", "editor", "admin"], "email": ["test1@example.com", "test2@example.com"]},
            "order": {"status": ["pending", "paid", "shipped"], "total": [100.0, 250.0, 499.0]},
            "account": {"tier": ["basic", "pro"], "active": [True, False]},
        }
        pool = catalog.get(resource, {"status": ["active", "inactive"], "value": [1, 2]})
        fields = changed_fields or random.sample(list(pool.keys()), k=min(2, len(pool)))
        before, after = {}, {}
        for field in fields:
            values = pool.get(field, ["old", "new"])
            old_value, new_value = random.sample(values, 2) if len(values) >= 2 else (values[0], values[-1])
            before[field] = old_value
            after[field] = new_value
        return {
            "resource": resource,
            "resource_id": resource_id,
            "before": before,
            "after": after,
            "changed_fields": list(fields),
        }
