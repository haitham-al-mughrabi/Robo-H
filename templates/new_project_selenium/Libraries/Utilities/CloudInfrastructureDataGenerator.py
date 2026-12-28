import random
import secrets
from datetime import date, datetime, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CloudInfrastructureDataGenerator:
    """
    Robot Framework library for cloud/DevOps test data: compute instances,
    storage buckets, IAM roles, deployments, cloud events and cost reports.

    Examples:
    | ${vm}= | Generate Compute Instance |
    | ${deploy}= | Generate Deployment |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PROVIDERS = ["aws", "azure", "gcp", "oci", "alibaba"]
    REGIONS = {
        "aws": ["me-central-1", "me-south-1", "eu-west-1", "us-east-1"],
        "azure": ["uaenorth", "uaecentral", "westeurope", "eastus"],
        "gcp": ["me-central1", "me-west1", "europe-west1", "us-central1"],
        "oci": ["me-jeddah-1", "me-riyadh-1", "eu-frankfurt-1"],
        "alibaba": ["me-central-1", "me-east-1", "eu-central-1"],
    }
    INSTANCE_TYPES = ["small", "medium", "large", "xlarge", "2xlarge", "gpu"]
    BASE_HOURLY = {"small": 0.02, "medium": 0.05, "large": 0.10, "xlarge": 0.20, "2xlarge": 0.38, "gpu": 1.20}
    RESOURCE_TYPES = ["compute", "storage", "database", "iam", "network", "serverless"]
    ENVIRONMENTS = ["dev", "test", "staging", "prod"]
    DEPLOY_STATUSES = ["pending", "running", "success", "success", "failed", "rolled_back"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Cloud Providers")
    def get_cloud_providers(self):
        """Returns supported cloud providers.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cloud Providers |
        """
        return list(self.PROVIDERS)

    @keyword("Get Cloud Regions")
    def get_cloud_regions(self, provider=None):
        """Returns regions for a provider (or all regions).

        Arguments:
        - ``provider`` (default ``None``): Optional provider value; the default or a generated value is used when omitted.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cloud Regions |
        """
        if provider:
            return list(self.REGIONS.get(str(provider).lower(), []))
        return sorted({region for values in self.REGIONS.values() for region in values})

    @keyword("Get Instance Types")
    def get_instance_types(self):
        """Returns supported compute instance sizes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Instance Types |
        """
        return list(self.INSTANCE_TYPES)

    @keyword("Generate Compute Instance")
    def generate_compute_instance(
        self,
        provider=None,
        instance_type=None,
        environment=None,
        region=None,
    ):
        """Generates a compute instance with a consistent monthly cost estimate.

        Arguments:
        - ``provider`` (default ``None``): Optional provider value; the default or a generated value is used when omitted.
        - ``instance_type`` (default ``None``): Optional instance type override; a realistic value is chosen when omitted.
        - ``environment`` (default ``None``): Optional environment value; the default or a generated value is used when omitted.
        - ``region`` (default ``None``): Optional region value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``resource_id``, ``provider``, ``resource_type``, ``instance_type``, ``region``, ``availability_zone``, ``environment``, ``state``, ``hourly_rate_usd``, ``monthly_cost_usd``, ``private_ip``, ``tags``, ``created_at``, ``env``, ``owner``.

        Example:
        | ${result}= | Generate Compute Instance |
        """
        provider = (provider or random.choice(self.PROVIDERS)).lower()
        if provider not in self.PROVIDERS:
            raise ValueError(f"Unsupported provider '{provider}'")
        instance_type = instance_type or random.choice(self.INSTANCE_TYPES)
        if instance_type not in self.BASE_HOURLY:
            raise ValueError(f"Unsupported instance_type '{instance_type}'")
        environment = environment or random.choice(self.ENVIRONMENTS)
        region = region or random.choice(self.REGIONS[provider])
        hourly = self.BASE_HOURLY[instance_type] * random.uniform(0.85, 1.2)
        return {
            "resource_id": f"i-{secrets.token_hex(6)}",
            "provider": provider,
            "resource_type": "compute",
            "instance_type": instance_type,
            "region": region,
            "availability_zone": f"{region}-{random.choice(['a', 'b', 'c'])}",
            "environment": environment,
            "state": random.choice(["running", "running", "running", "stopped", "terminated"]),
            "hourly_rate_usd": round(hourly, 4),
            "monthly_cost_usd": round(hourly * 730, 2),
            "private_ip": f"10.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(1, 254)}",
            "tags": {"env": environment, "owner": random.choice(["platform", "data", "web", "qa"])},
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Storage Bucket")
    def generate_storage_bucket(self, provider=None, environment=None):
        """Generates an object-storage bucket resource.

        Arguments:
        - ``provider`` (default ``None``): Optional provider value; the default or a generated value is used when omitted.
        - ``environment`` (default ``None``): Optional environment value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``resource_id``, ``provider``, ``resource_type``, ``name``, ``region``, ``environment``, ``versioning``, ``encryption``, ``public_access``, ``size_gb``, ``object_count``, ``monthly_cost_usd``, ``tags``, ``env``.

        Example:
        | ${result}= | Generate Storage Bucket |
        """
        provider = (provider or random.choice(self.PROVIDERS)).lower()
        env = environment or random.choice(self.ENVIRONMENTS)
        bucket = f"{env}-{random.choice(['assets', 'logs', 'backups', 'uploads', 'reports'])}-{secrets.token_hex(3)}"
        return {
            "resource_id": f"bkt-{secrets.token_hex(5)}",
            "provider": provider,
            "resource_type": "storage",
            "name": bucket,
            "region": random.choice(self.REGIONS.get(provider, ["me-central-1"])),
            "environment": env,
            "versioning": random.choice([True, False]),
            "encryption": random.choice(["AES256", "aws:kms", "customer-managed"]),
            "public_access": False,
            "size_gb": round(random.uniform(0.5, 5000), 2),
            "object_count": random.randint(10, 500000),
            "monthly_cost_usd": round(random.uniform(0.5, 250), 2),
            "tags": {"env": env},
        }

    @keyword("Generate IAM Role")
    def generate_iam_role(self, provider=None, environment=None):
        """Generates an IAM role with attached policy names.

        Arguments:
        - ``provider`` (default ``None``): Optional provider value; the default or a generated value is used when omitted.
        - ``environment`` (default ``None``): Optional environment value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``resource_id``, ``provider``, ``resource_type``, ``name``, ``environment``, ``trusted_principal``, ``policies``, ``max_session_duration``, ``created_at``.

        Example:
        | ${result}= | Generate IAM Role |
        """
        provider = (provider or random.choice(self.PROVIDERS)).lower()
        env = environment or random.choice(self.ENVIRONMENTS)
        role_name = f"{env}-{random.choice(['app', 'deploy', 'readonly', 'admin', 'ci'])}-{secrets.token_hex(2)}"
        policies = random.sample(
            ["S3ReadOnly", "CloudWatchWrite", "EC2Full", "RDSConnect", "SecretsRead", "DeployRole"],
            k=random.randint(1, 3),
        )
        return {
            "resource_id": f"role-{secrets.token_hex(5)}",
            "provider": provider,
            "resource_type": "iam",
            "name": role_name,
            "environment": env,
            "trusted_principal": random.choice(["ec2.amazonaws.com", "lambda.amazonaws.com", "eks.amazonaws.com", "user"]),
            "policies": policies,
            "max_session_duration": random.choice([3600, 7200, 14400]),
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Deployment")
    def generate_deployment(self, service=None, environment=None, version=None):
        """Generates a deployment record with stages and rollback info.

        Arguments:
        - ``service`` (default ``None``): Optional service value; the default or a generated value is used when omitted.
        - ``environment`` (default ``None``): Optional environment value; the default or a generated value is used when omitted.
        - ``version`` (default ``None``): Optional version value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``deployment_id``, ``service``, ``environment``, ``version``, ``previous_version``, ``status``, ``commit_sha``, ``triggered_by``, ``started_at``, ``duration_seconds``, ``rollback_available``, ``stages``, ``stage``.

        Example:
        | ${result}= | Generate Deployment |
        """
        env = environment or random.choice(self.ENVIRONMENTS)
        service = service or random.choice(["web-api", "auth-service", "billing", "notifications", "frontend"])
        version = version or f"v{random.randint(1, 9)}.{random.randint(0, 20)}.{random.randint(0, 30)}"
        status = random.choice(self.DEPLOY_STATUSES)
        started = self._now()
        duration = random.randint(30, 1800)
        return {
            "deployment_id": f"dep-{secrets.token_hex(5)}",
            "service": service,
            "environment": env,
            "version": version,
            "previous_version": f"v{random.randint(1, 9)}.{random.randint(0, 20)}.{random.randint(0, 20)}",
            "status": status,
            "commit_sha": secrets.token_hex(20),
            "triggered_by": f"user_{secrets.token_hex(3)}",
            "started_at": self._iso(started),
            "duration_seconds": duration,
            "rollback_available": status in ("success", "running"),
            "stages": [
                {"stage": "build", "status": "success"},
                {"stage": "test", "status": "success"},
                {"stage": "deploy", "status": status},
            ],
        }

    @keyword("Generate Cloud Event")
    def generate_cloud_event(self, resource=None, event_type=None):
        """Generates a cloud audit/event record for a resource.

        Arguments:
        - ``resource`` (default ``None``): Optional resource value; the default or a generated value is used when omitted.
        - ``event_type`` (default ``None``): Optional event type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``event_id``, ``timestamp``, ``provider``, ``resource_id``, ``resource_type``, ``event_type``, ``actor``, ``source_ip``, ``region``, ``status``.

        Example:
        | ${result}= | Generate Cloud Event |
        """
        resource = resource or self.generate_compute_instance()
        return {
            "event_id": f"evt-{secrets.token_hex(6)}",
            "timestamp": self._iso(self._now()),
            "provider": resource.get("provider", "aws"),
            "resource_id": resource.get("resource_id"),
            "resource_type": resource.get("resource_type", "compute"),
            "event_type": event_type or random.choice(
                ["CreateResource", "StartInstance", "StopInstance", "UpdateTags", "DeleteResource", "AttachPolicy"]
            ),
            "actor": f"arn:iam::{random.randint(100000000000, 999999999999)}:user/{secrets.token_hex(3)}",
            "source_ip": f"10.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(1, 254)}",
            "region": resource.get("region", "me-central-1"),
            "status": random.choice(["Success", "Success", "Success", "Failed"]),
        }

    @keyword("Generate Cost Report")
    def generate_cost_report(self, provider=None, month=None, resource_count=None):
        """Generates a monthly cloud cost report with provider breakdown.

        Arguments:
        - ``provider`` (default ``None``): Optional provider value; the default or a generated value is used when omitted.
        - ``month`` (default ``None``): Optional month value; the default or a generated value is used when omitted.
        - ``resource_count`` (default ``None``): Optional number of resource items; randomized when omitted.

        Returns:
        Dictionary with keys: ``report_id``, ``provider``, ``month``, ``resource_count``, ``currency``, ``breakdown``, ``total_usd``, ``generated_at``, ``compute``, ``storage``, ``network``, ``support``.

        Example:
        | ${result}= | Generate Cost Report |
        """
        provider = (provider or random.choice(self.PROVIDERS)).lower()
        count = int(resource_count) if resource_count is not None else random.randint(5, 200)
        compute = round(count * random.uniform(15, 180), 2)
        storage = round(count * random.uniform(0.5, 20), 2)
        network = round(count * random.uniform(1, 12), 2)
        support = round((compute + storage + network) * random.uniform(0.03, 0.10), 2)
        total = round(compute + storage + network + support, 2)
        today = date.today()
        return {
            "report_id": f"cst-{secrets.token_hex(5)}",
            "provider": provider,
            "month": month or f"{today.year}-{today.month:02d}",
            "resource_count": count,
            "currency": "USD",
            "breakdown": {
                "compute": compute,
                "storage": storage,
                "network": network,
                "support": support,
            },
            "total_usd": total,
            "generated_at": self._iso(self._now()),
        }

    @keyword("Generate Cloud Resource Batch")
    def generate_cloud_resource_batch(self, count=3, provider=None, environment=None):
        """Generates a mixed batch of compute instances, buckets and IAM roles.

        Arguments:
        - ``count`` (default ``3``): Number of items to generate or process.
        - ``provider`` (default ``None``): Optional provider value; the default or a generated value is used when omitted.
        - ``environment`` (default ``None``): Optional environment value; the default or a generated value is used when omitted.

        Returns:
        List of generated values.

        Example:
        | ${result}= | Generate Cloud Resource Batch |
        """
        provider = (provider or random.choice(self.PROVIDERS)).lower()
        env = environment or random.choice(self.ENVIRONMENTS)
        makers = [
            lambda: self.generate_compute_instance(provider=provider, environment=env),
            lambda: self.generate_storage_bucket(provider=provider, environment=env),
            lambda: self.generate_iam_role(provider=provider, environment=env),
        ]
        return [random.choice(makers)() for _ in range(int(count))]
