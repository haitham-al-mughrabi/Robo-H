import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ExperimentDataGenerator:
    """
    Robot Framework library for A/B testing/experimentation test data:
    experiments, variants, audience assignments, conversion events and results.

    Examples:
    | ${exp}= | Generate Experiment |
    | ${variant}= | Generate Variant | experiment=${exp} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    METRICS = ["conversion_rate", "click_through_rate", "revenue_per_user", "retention_rate", "signup_rate", "add_to_cart_rate"]
    STATUSES = ["draft", "running", "running", "paused", "completed", "archived"]
    PLATFORMS = ["web", "ios", "android", "mobile_web"]
    SEGMENTS = ["all_users", "new_users", "returning_users", "mobile_users", "vip_users", "saudi_users"]
    DEVICES = ["desktop", "mobile", "tablet"]
    EVENT_TYPES = ["exposure", "click", "conversion", "purchase", "signup", "add_to_cart", "page_view"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Experiment Metrics")
    def get_experiment_metrics(self):
        """Returns supported experiment metric names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Experiment Metrics |
        """
        return list(self.METRICS)

    @keyword("Get Experiment Statuses")
    def get_experiment_statuses(self):
        """Returns supported experiment statuses.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Experiment Statuses |
        """
        return list(self.STATUSES)

    @keyword("Generate Experiment")
    def generate_experiment(self, name=None, metric=None, status=None, traffic_percent=None):
        """Generates an A/B experiment definition.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``metric`` (default ``None``): Optional metric value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``traffic_percent`` (default ``None``): Optional traffic percent value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``experiment_id``, ``key``, ``name``, ``hypothesis``, ``primary_metric``, ``secondary_metrics``, ``status``, ``platform``, ``segment``, ``traffic_percent``, ``start_date``, ``end_date``, ``owner``, ``created_at``.

        Example:
        | ${result}= | Generate Experiment |
        """
        metric = metric or random.choice(self.METRICS)
        if metric not in self.METRICS:
            raise ValueError(f"Unsupported metric '{metric}'")
        start = date.today() - timedelta(days=random.randint(0, 30))
        return {
            "experiment_id": f"exp_{secrets.token_hex(5)}",
            "key": f"exp_{secrets.token_hex(3)}",
            "name": name or f"{random.choice(['Checkout', 'Onboarding', 'Pricing', 'Homepage', 'Search', 'Signup'])} Experiment {random.randint(1, 99)}",
            "hypothesis": "Variant B will improve the primary metric compared with control.",
            "primary_metric": metric,
            "secondary_metrics": random.sample([m for m in self.METRICS if m != metric], k=min(len([m for m in self.METRICS if m != metric]), random.randint(1, 2))),
            "status": status or random.choice(self.STATUSES),
            "platform": random.choice(self.PLATFORMS),
            "segment": random.choice(self.SEGMENTS),
            "traffic_percent": int(traffic_percent) if traffic_percent is not None else random.choice([10, 25, 50, 100]),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=random.randint(7, 45))).isoformat(),
            "owner": f"pm_{secrets.token_hex(3)}",
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 40))),
        }

    @keyword("Generate Variant")
    def generate_variant(self, experiment=None, name=None, traffic_weight=None):
        """Generates an experiment variant with traffic allocation.

        Arguments:
        - ``experiment`` (default ``None``): Optional experiment value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``traffic_weight`` (default ``None``): Optional traffic weight value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``variant_id``, ``experiment_id``, ``name``, ``is_control``, ``traffic_weight``, ``description``, ``config``, ``flag``.

        Example:
        | ${result}= | Generate Variant |
        """
        experiment = experiment or self.generate_experiment()
        name = name or random.choice(["Control", "Variant A", "Variant B", "Variant C", "Treatment"])
        return {
            "variant_id": f"var_{secrets.token_hex(4)}",
            "experiment_id": experiment.get("experiment_id"),
            "name": name,
            "is_control": str(name).lower() in ("control", "baseline"),
            "traffic_weight": int(traffic_weight) if traffic_weight is not None else random.choice([10, 25, 33, 50]),
            "description": f"{name} configuration for {experiment.get('name', 'experiment')}",
            "config": {"flag": random.choice(["on", "off", "blue", "green", "compact", "expanded"])},
        }

    @keyword("Generate Variants")
    def generate_variants(self, experiment=None, variant_count=2):
        """Generates control + N variants with weights that sum to 100.

        Arguments:
        - ``experiment`` (default ``None``): Optional experiment value; the default or a generated value is used when omitted.
        - ``variant_count`` (default ``2``): Optional number of variant items; randomized when omitted.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Variants |
        """
        experiment = experiment or self.generate_experiment()
        count = max(1, int(variant_count))
        weights = [random.randint(10, 50) for _ in range(count)]
        weights[0] += 100 - sum(weights)
        if weights[0] < 1:
            weights[0] = 100 - sum(weights[1:])
        variants = []
        for index in range(count):
            name = "Control" if index == 0 else f"Variant {chr(64 + index)}"
            variants.append(
                self.generate_variant(
                    experiment=experiment,
                    name=name,
                    traffic_weight=max(1, weights[index]),
                )
            )
        return variants

    @keyword("Generate User Assignment")
    def generate_user_assignment(self, experiment=None, variant=None, user_id=None):
        """Generates a user-to-variant assignment record.

        Arguments:
        - ``experiment`` (default ``None``): Optional experiment value; the default or a generated value is used when omitted.
        - ``variant`` (default ``None``): Optional variant value; the default or a generated value is used when omitted.
        - ``user_id`` (default ``None``): Optional user identifier; generated when omitted.

        Returns:
        Dictionary with keys: ``assignment_id``, ``experiment_id``, ``variant_id``, ``variant_name``, ``user_id``, ``device``, ``platform``, ``country``, ``assigned_at``, ``eligible``.

        Example:
        | ${result}= | Generate User Assignment |
        """
        experiment = experiment or self.generate_experiment()
        variant = variant or self.generate_variant(experiment)
        return {
            "assignment_id": f"asg_{secrets.token_hex(5)}",
            "experiment_id": experiment.get("experiment_id"),
            "variant_id": variant.get("variant_id"),
            "variant_name": variant.get("name"),
            "user_id": user_id or f"usr_{secrets.token_hex(4)}",
            "device": random.choice(self.DEVICES),
            "platform": experiment.get("platform", "web"),
            "country": random.choice(["Saudi Arabia", "Saudi Arabia", "UAE", "Egypt"]),
            "assigned_at": self._iso(self._now() - timedelta(hours=random.randint(1, 500))),
            "eligible": random.choice([True, True, True, False]),
        }

    @keyword("Generate Conversion Event")
    def generate_conversion_event(self, assignment=None, event_type=None, value=None):
        """Generates an experiment exposure/conversion event.

        Arguments:
        - ``assignment`` (default ``None``): Optional assignment value; the default or a generated value is used when omitted.
        - ``event_type`` (default ``None``): Optional event type override; a realistic value is chosen when omitted.
        - ``value`` (default ``None``): Value to use or validate.

        Returns:
        Dictionary with keys: ``event_id``, ``experiment_id``, ``variant_id``, ``variant_name``, ``user_id``, ``event_type``, ``is_conversion``, ``value``, ``currency``, ``occurred_at``, ``properties``, ``page``, ``device``.

        Example:
        | ${result}= | Generate Conversion Event |
        """
        assignment = assignment or self.generate_user_assignment()
        event_type = event_type or random.choice(self.EVENT_TYPES)
        is_conversion = event_type in ("conversion", "purchase", "signup")
        return {
            "event_id": f"evt_{secrets.token_hex(6)}",
            "experiment_id": assignment.get("experiment_id"),
            "variant_id": assignment.get("variant_id"),
            "variant_name": assignment.get("variant_name"),
            "user_id": assignment.get("user_id"),
            "event_type": event_type,
            "is_conversion": is_conversion,
            "value": round(float(value), 2) if value is not None else (round(random.uniform(10, 500), 2) if event_type == "purchase" else 0.0),
            "currency": "SAR",
            "occurred_at": self._iso(self._now() - timedelta(minutes=random.randint(0, 600))),
            "properties": {"page": random.choice(["/home", "/pricing", "/checkout", "/signup"]), "device": random.choice(self.DEVICES)},
        }

    @keyword("Generate Experiment Result")
    def generate_experiment_result(self, experiment=None, variants=None):
        """Generates a statistically formatted experiment result summary.

        Higher-is-better result: lift = (variant_rate - control_rate) / control_rate * 100.

        Arguments:
        - ``experiment`` (default ``None``): Optional experiment value; the default or a generated value is used when omitted.
        - ``variants`` (default ``None``): Optional variants value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``result_id``, ``experiment_id``, ``primary_metric``, ``computed_at``, ``variants``, ``winner``, ``winner_lift_percent``, ``confidence_percent``, ``statistically_significant``, ``recommendation``.

        Example:
        | ${result}= | Generate Experiment Result |
        """
        experiment = experiment or self.generate_experiment()
        variants = variants or self.generate_variants(experiment, 2)
        control = variants[0]
        control_users = random.randint(500, 20000)
        control_rate = random.uniform(0.01, 0.15)
        control_conversions = int(control_users * control_rate)
        variant_results = [
            {
                "variant_id": control.get("variant_id"),
                "variant_name": control.get("name"),
                "users": control_users,
                "conversions": control_conversions,
                "rate": round(control_conversions / control_users, 4),
                "lift_percent": 0.0,
                "is_control": True,
            }
        ]
        for variant in variants[1:]:
            users = random.randint(500, 20000)
            rate = max(0.001, control_rate * random.uniform(0.85, 1.25))
            conversions = int(users * rate)
            variant_results.append(
                {
                    "variant_id": variant.get("variant_id"),
                    "variant_name": variant.get("name"),
                    "users": users,
                    "conversions": conversions,
                    "rate": round(conversions / users, 4),
                    "lift_percent": round((rate - control_rate) / control_rate * 100, 2) if control_rate else 0.0,
                    "is_control": False,
                }
            )
        best = max(variant_results, key=lambda row: row["rate"])
        return {
            "result_id": f"res_{secrets.token_hex(4)}",
            "experiment_id": experiment.get("experiment_id"),
            "primary_metric": experiment.get("primary_metric"),
            "computed_at": self._iso(self._now()),
            "variants": variant_results,
            "winner": best.get("variant_name"),
            "winner_lift_percent": best.get("lift_percent"),
            "confidence_percent": random.choice([85, 90, 95, 99]),
            "statistically_significant": random.choice([True, False]),
            "recommendation": random.choice(["Roll out winner", "Continue test", "Stop test", "Inconclusive"]),
        }
