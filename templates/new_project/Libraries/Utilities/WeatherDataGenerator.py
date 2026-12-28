import random
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class WeatherDataGenerator:
    """
    Robot Framework library for weather test data: observations, forecasts,
    AQI, temperature/humidity/wind values and alerts.

    Examples:
    | ${weather}= | Generate Weather Observation | city=Riyadh |
    | ${forecast}= | Generate Weather Forecast | days=5 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CONDITIONS = ["Clear", "Partly Cloudy", "Cloudy", "Rain", "Thunderstorm", "Fog", "Haze", "Sandstorm", "Snow"]
    WIND_DIRECTIONS = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
    SAUDI_CITIES = ["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina", "Abha", "Tabuk", "AlUla", "Khobar"]

    def _now_iso(self):
        return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")

    @keyword("Get Weather Conditions")
    def get_weather_conditions(self):
        """Returns the supported weather condition names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Weather Conditions |
        """
        return list(self.CONDITIONS)

    @keyword("Get Saudi Cities")
    def get_saudi_cities(self):
        """Returns a list of Saudi cities used by the weather generator.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Saudi Cities |
        """
        return list(self.SAUDI_CITIES)

    @keyword("Generate Weather Condition")
    def generate_weather_condition(self):
        """Returns a random weather condition.

        Arguments:
        No arguments.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Weather Condition |
        """
        return random.choice(self.CONDITIONS)

    @keyword("Generate Temperature C")
    def generate_temperature_c(self, min_c=-5, max_c=50):
        """Generates a random temperature in Celsius.

        Arguments:
        - ``min_c`` (default ``-5``): Minimum allowed value for min c.
        - ``max_c`` (default ``50``): Maximum allowed value for max c.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Temperature C |
        """
        return round(random.uniform(float(min_c), float(max_c)), 1)

    @keyword("Generate Humidity Percent")
    def generate_humidity_percent(self, min_percent=5, max_percent=100):
        """Generates a random relative humidity percentage.

        Arguments:
        - ``min_percent`` (default ``5``): Minimum allowed value for min percent.
        - ``max_percent`` (default ``100``): Maximum allowed value for max percent.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Humidity Percent |
        """
        return round(random.uniform(float(min_percent), float(max_percent)), 1)

    @keyword("Generate Wind Speed Kmh")
    def generate_wind_speed_kmh(self, max_kmh=80):
        """Generates a random wind speed in km/h.

        Arguments:
        - ``max_kmh`` (default ``80``): Maximum allowed value for max kmh.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Wind Speed Kmh |
        """
        return round(random.uniform(0, float(max_kmh)), 1)

    @keyword("Generate Wind Direction")
    def generate_wind_direction(self):
        """Returns a random compass wind direction.

        Arguments:
        No arguments.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Wind Direction |
        """
        return random.choice(self.WIND_DIRECTIONS)

    @keyword("Generate Air Quality Index")
    def generate_air_quality_index(self, max_aqi=300):
        """Generates a random AQI value (0-500).

        Arguments:
        - ``max_aqi`` (default ``300``): Maximum allowed value for max aqi.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Air Quality Index |
        """
        return random.randint(0, min(500, int(max_aqi)))

    @keyword("Get AQI Category")
    def get_aqi_category(self, aqi):
        """Maps an AQI value to its category label.

        Arguments:
        - ``aqi`` (required): Aqi value.

        Returns:
        Supported value(s) returned by the keyword.

        Example:
        | ${values}= | Get AQI Category | ${AQI} |
        """
        value = int(aqi)
        if value <= 50:
            return "Good"
        if value <= 100:
            return "Moderate"
        if value <= 150:
            return "Unhealthy for Sensitive Groups"
        if value <= 200:
            return "Unhealthy"
        if value <= 300:
            return "Very Unhealthy"
        return "Hazardous"

    @keyword("Generate Weather Observation")
    def generate_weather_observation(self, city=None, country="Saudi Arabia"):
        """Generates a current weather observation dictionary.

        Returns keys: city, country, timestamp, temperature_c, feels_like_c,
        condition, humidity_percent, wind_speed_kmh, wind_direction,
        pressure_hpa, visibility_km, precipitation_mm, aqi, aqi_category.

        Arguments:
        - ``city`` (default ``None``): Optional city name override.
        - ``country`` (default ``'Saudi Arabia'``): Country name override.

        Returns:
        Dictionary with keys: ``city``, ``country``, ``timestamp``, ``temperature_c``, ``feels_like_c``, ``condition``, ``humidity_percent``, ``wind_speed_kmh``, ``wind_direction``, ``pressure_hpa``, ``visibility_km``, ``precipitation_mm``, ``aqi``, ``aqi_category``.

        Example:
        | ${result}= | Generate Weather Observation |
        """
        city = city or random.choice(self.SAUDI_CITIES)
        temp = self.generate_temperature_c(8, 46)
        humidity = self.generate_humidity_percent(10, 90)
        feels = round(temp + (1.5 if humidity > 65 else -1.0), 1)
        condition = random.choice(self.CONDITIONS)
        precipitation = 0.0
        if condition in ("Rain", "Thunderstorm", "Snow"):
            precipitation = round(random.uniform(0.1, 25.0), 1)
        aqi = self.generate_air_quality_index(250)
        return {
            "city": city,
            "country": country,
            "timestamp": self._now_iso(),
            "temperature_c": temp,
            "feels_like_c": feels,
            "condition": condition,
            "humidity_percent": humidity,
            "wind_speed_kmh": self.generate_wind_speed_kmh(),
            "wind_direction": self.generate_wind_direction(),
            "pressure_hpa": random.randint(985, 1025),
            "visibility_km": round(random.uniform(1, 20), 1),
            "precipitation_mm": precipitation,
            "aqi": aqi,
            "aqi_category": self.get_aqi_category(aqi),
        }

    @keyword("Generate Weather Forecast")
    def generate_weather_forecast(self, days=5, city=None):
        """Generates a daily forecast list for the given number of days.

        Each item contains date, city, high_c, low_c, condition,
        humidity_percent, wind_speed_kmh, precipitation_mm.

        Arguments:
        - ``days`` (default ``5``): Optional days value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Weather Forecast |
        """
        city = city or random.choice(self.SAUDI_CITIES)
        start = date.today()
        forecast = []
        for offset in range(int(days)):
            day = start + timedelta(days=offset + 1)
            high = self.generate_temperature_c(20, 45)
            low = round(high - random.uniform(4, 14), 1)
            condition = random.choice(self.CONDITIONS)
            precipitation = round(random.uniform(0.1, 15.0), 1) if condition in ("Rain", "Thunderstorm", "Snow") else 0.0
            forecast.append(
                {
                    "date": day.isoformat(),
                    "city": city,
                    "high_c": high,
                    "low_c": low,
                    "condition": condition,
                    "humidity_percent": self.generate_humidity_percent(10, 95),
                    "wind_speed_kmh": self.generate_wind_speed_kmh(),
                    "precipitation_mm": precipitation,
                }
            )
        return forecast

    @keyword("Generate Weather Alert")
    def generate_weather_alert(self, city=None, severity=None):
        """Generates a weather alert payload for heavy weather conditions.

        Arguments:
        - ``city`` (default ``None``): Optional city name override.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``alert_id``, ``city``, ``condition``, ``severity``, ``issued_at``, ``headline``, ``description``.

        Example:
        | ${result}= | Generate Weather Alert |
        """
        city = city or random.choice(self.SAUDI_CITIES)
        condition = random.choice(["Thunderstorm", "Sandstorm", "Heavy Rain", "Extreme Heat", "Dense Fog"])
        return {
            "alert_id": f"WX-{random.randint(100000, 999999)}",
            "city": city,
            "condition": condition,
            "severity": severity or random.choice(["Advisory", "Watch", "Warning", "Severe"]),
            "issued_at": self._now_iso(),
            "headline": f"{condition} expected in {city}",
            "description": f"{condition} conditions may affect travel and outdoor activities in {city}.",
        }
