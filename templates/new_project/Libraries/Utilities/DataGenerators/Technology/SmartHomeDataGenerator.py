import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SmartHomeDataGenerator:
    """
    Robot Framework library for smart-home test data: homes, rooms, devices,
    installers, installation jobs, automations, scenes, energy reports, service
    plans and invoices.

    Generators are dynamic, derive power, energy cost and totals from device and
    job records and accept explicit optional arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${home}= | Generate Smart Home | city=Riyadh |
    | ${device}= | Generate Smart Home Device | device_type=Smart Lock |
    | ${job}= | Generate Smart Home Installation Job | duration_hours=2 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    DEVICE_TYPES = ["Smart Light", "Smart Lock", "Thermostat", "Smart Plug", "Security Camera", "Video Doorbell", "Motion Sensor", "Door Sensor", "Smart Curtain", "Smart Speaker", "Robot Vacuum", "Smart TV", "Water Leak Sensor", "Smoke Detector", "Smart AC Controller"]
    PROTOCOLS = ["Wi-Fi", "Zigbee", "Z-Wave", "Matter", "Thread", "Bluetooth", "LoRa"]
    AUTOMATION_TRIGGERS = ["Time", "Sunrise", "Sunset", "Motion detected", "Door opened", "Temperature above", "Voice command", "Geofence", "Smart button", "Water leak", "Manual"]
    SCENES = ["Morning", "Away", "Home", "Movie Night", "Good Night", "Vacation", "Party", "Energy Saving", "Guest Mode"]
    TIERS = {"Basic": 49.0, "Plus": 99.0, "Premium": 179.0, "Business": 349.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Diplomatic Quarter"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(SmartHomeDataGenerator.FIRST_NAMES)} {random.choice(SmartHomeDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict):
                raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record

    def _date_from_days(self, days_from_now):
        base = self._now().date()
        return base + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 21)))

    @keyword("Get Smart Home Device Types")
    def get_smart_home_device_types(self):
        """Returns supported smart-home device types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Smart Home Device Types |
        """
        return list(self.DEVICE_TYPES)

    @keyword("Get Smart Home Protocols")
    def get_smart_home_protocols(self):
        """Returns supported smart-home connectivity protocols.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Smart Home Protocols |
        """
        return list(self.PROTOCOLS)

    @keyword("Generate Smart Home")
    def generate_smart_home(self, name=None, city=None, property_type=None, status=None, overrides=None):
        """Generates a smart home with rooms, devices, hub, network, automations and subscription.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``home_id``, ``home_code``, ``name``, ``owner_name``, ``city``, ``district``, ``address``, ``property_type``, ``size_sqm``, ``floors``, ``rooms_count``, ``devices_count``, ``protocols``, ``hub``, ``internet_speed_mbps``, ``router_model``, ``automations_count``, ``scenes_count``, ``voice_control``, ``security_system``, ``cctv_cameras``, ``smart_locks``, ``energy_monitoring``, ``solar_panels``, ``battery_backup``, ``installer_company``, ``install_date``, ``warranty_expiry``, ``monthly_energy_kwh``, ``energy_tariff_sar_per_kwh``, ``service_plan``, ``rating``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Smart Home |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(['Al Noor', 'Modern', 'Family', 'Sunset', 'Green', 'Smart', 'Elite', 'Oasis'])} Home {random.randint(1, 999)}"
        rooms = random.randint(3, 16)
        devices = random.randint(rooms * 2, rooms * 12)
        record = {
            "home_id": f"smh_{secrets.token_hex(4)}",
            "home_code": f"HOME-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"Building {random.randint(1, 500)}, {random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "property_type": property_type or random.choice(["Apartment", "Villa", "Townhouse", "Duplex", "Penthouse", "Farmhouse", "Office"]),
            "size_sqm": round(random.uniform(80, 850), 1),
            "floors": random.randint(1, 4),
            "rooms_count": rooms,
            "devices_count": devices,
            "protocols": random.sample(self.PROTOCOLS, k=random.randint(1, 4)),
            "hub": random.choice(["Home Assistant", "SmartThings", "Apple Home", "Google Home", "Alexa", "Tuya", "Custom Hub"]),
            "internet_speed_mbps": random.choice([50, 100, 200, 300, 500, 1000]),
            "router_model": random.choice(["Mesh Wi-Fi 6", "Wi-Fi 6E", "Wi-Fi 7", "Fiber Gateway", "Enterprise AP"]),
            "automations_count": random.randint(1, 40),
            "scenes_count": random.randint(1, 12),
            "voice_control": random.choice([True, True, False]),
            "security_system": random.choice([True, True, False]),
            "cctv_cameras": random.randint(0, 16),
            "smart_locks": random.randint(0, 6),
            "energy_monitoring": random.choice([True, True, False]),
            "solar_panels": random.choice([False, False, True]),
            "battery_backup": random.choice([False, True]),
            "installer_company": random.choice(["SmartTech Solutions", "Home Connect", "Future Living", "TechNest", "Green Home Systems"]),
            "install_date": self._date_from_days(-random.randint(10, 900)).isoformat(),
            "warranty_expiry": self._date_from_days(random.randint(30, 900)).isoformat(),
            "monthly_energy_kwh": 0.0,
            "energy_tariff_sar_per_kwh": 0.18,
            "service_plan": random.choice(list(self.TIERS.keys())),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "installing", "upgrading", "vacation", "offline"]),
            "notes": random.choice(["", "Voice controlled", "Energy-saving setup", "Security integrated", "Pet-friendly automations"]),
        }
        record["monthly_energy_kwh"] = round(devices * random.uniform(2.0, 9.5), 1)
        return self._merge_overrides(record, overrides)

    @keyword("Generate Smart Home Room")
    def generate_smart_home_room(self, home=None, room_name=None, floor=None, status=None, overrides=None):
        """Generates a room with floor, area, devices count, climate and occupancy.

        Arguments:
        - ``home`` (default ``None``): Optional existing smart-home record to link or reuse.
        - ``room_name`` (default ``None``): Optional room name override; a realistic value is chosen when omitted.
        - ``floor`` (default ``None``): Optional floor value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``room_id``, ``room_code``, ``home_id``, ``home_name``, ``room_name``, ``floor``, ``area_sqm``, ``devices_count``, ``device_types``, ``lights_count``, ``sensors_count``, ``smart_switch``, ``thermostat``, ``occupancy_sensor``, ``occupancy_detected``, ``temperature_c``, ``light_level_percent``, ``curtains_open_percent``, ``home``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Smart Home Room |
        """
        home = home or self.generate_smart_home()
        room_name = room_name or random.choice(["Living Room", "Master Bedroom", "Kitchen", "Bathroom", "Office", "Kids Room", "Guest Room", "Dining Room", "Garage", "Garden"])
        record = {
            "room_id": f"smr_{secrets.token_hex(4)}",
            "room_code": f"ROM-{random.randint(100, 999)}",
            "home_id": home.get("home_id"),
            "home_name": home.get("name"),
            "room_name": room_name,
            "floor": int(floor) if floor is not None else random.randint(0, int(home.get("floors", 1) or 1)),
            "area_sqm": round(random.uniform(6, 60), 1),
            "devices_count": random.randint(1, 14),
            "device_types": random.sample(self.DEVICE_TYPES, k=random.randint(2, 6)),
            "lights_count": random.randint(1, 8),
            "sensors_count": random.randint(0, 8),
            "smart_switch": random.choice([True, True, False]),
            "thermostat": random.choice([True, False]),
            "occupancy_sensor": random.choice([True, True, False]),
            "occupancy_detected": random.choice([True, False]),
            "temperature_c": round(random.uniform(18, 29), 1),
            "light_level_percent": random.randint(0, 100),
            "curtains_open_percent": random.randint(0, 100),
            "home": home,
            "status": status or random.choice(["active", "active", "occupied", "vacant", "sleeping", "vacation", "offline"]),
            "notes": random.choice(["", "Motion lighting", "Climate controlled", "Night scene", "High usage room"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Smart Home Device")
    def generate_smart_home_device(self, home=None, room=None, device_type=None, protocol=None, status=None, overrides=None):
        """Generates a smart-home device with type, brand, protocol, firmware, power and status.

        Arguments:
        - ``home`` (default ``None``): Optional existing smart-home record to link or reuse.
        - ``room`` (default ``None``): Optional room/space name override.
        - ``device_type`` (default ``None``): Optional device type override; a realistic value is chosen when omitted.
        - ``protocol`` (default ``None``): Optional protocol value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``device_id``, ``device_code``, ``home_id``, ``home_name``, ``room_id``, ``room_name``, ``device_type``, ``name``, ``brand``, ``model``, ``protocol``, ``firmware_version``, ``serial_number``, ``mac_address``, ``ip_address``, ``power_watts``, ``standby_watts``, ``purchase_date``, ``purchase_price``, ``warranty_expiry``, ``battery_powered``, ``battery_percent``, ``online``, ``firmware_up_to_date``, ``matter_compatible``, ``home``, ``room``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Smart Home Device |
        """
        home = home or self.generate_smart_home()
        room = room or self.generate_smart_home_room(home=home)
        device_type = device_type or random.choice(room.get("device_types", self.DEVICE_TYPES))
        protocol = protocol or random.choice(home.get("protocols", self.PROTOCOLS))
        power_map = {"Smart Light": 9.0, "Smart Lock": 2.0, "Thermostat": 3.0, "Smart Plug": 5.0, "Security Camera": 8.0, "Video Doorbell": 6.0, "Motion Sensor": 0.5, "Door Sensor": 0.2, "Smart Curtain": 12.0, "Smart Speaker": 6.0, "Robot Vacuum": 40.0, "Smart TV": 95.0, "Water Leak Sensor": 0.4, "Smoke Detector": 1.0, "Smart AC Controller": 4.0}
        power_w = power_map.get(device_type, 6.0)
        price = round(random.uniform(60, 3500), 2)
        purchase = self._now().date() - timedelta(days=random.randint(10, 1500))
        record = {
            "device_id": f"smd_{secrets.token_hex(4)}",
            "device_code": f"DEV-{random.randint(1000, 9999)}",
            "home_id": home.get("home_id"),
            "home_name": home.get("name"),
            "room_id": room.get("room_id"),
            "room_name": room.get("room_name"),
            "device_type": device_type,
            "name": f"{room.get('room_name', 'Room')} {device_type}",
            "brand": random.choice(["Samsung", "Philips Hue", "Google", "Amazon", "Xiaomi", "Aqara", "Shelly", "Tapo", "Eufy", "Bosch"]),
            "model": f"{device_type.split()[0][:3].upper()}-{random.randint(100, 999)}",
            "protocol": protocol,
            "firmware_version": f"{random.randint(1, 5)}.{random.randint(0, 12)}.{random.randint(0, 20)}",
            "serial_number": f"SN-{secrets.token_hex(4).upper()}",
            "mac_address": ":".join(f"{random.randint(0, 255):02X}" for _ in range(6)),
            "ip_address": f"192.168.{random.randint(0, 20)}.{random.randint(2, 254)}",
            "power_watts": power_w,
            "standby_watts": round(power_w * random.uniform(0.05, 0.25), 2),
            "purchase_date": purchase.isoformat(),
            "purchase_price": price,
            "warranty_expiry": (purchase + timedelta(days=365 * random.choice([1, 2, 3, 3]))).isoformat(),
            "battery_powered": device_type in ("Smart Lock", "Motion Sensor", "Door Sensor", "Water Leak Sensor", "Smoke Detector"),
            "battery_percent": random.randint(15, 100),
            "online": random.choice([True, True, True, False]),
            "firmware_up_to_date": random.choice([True, True, False]),
            "matter_compatible": random.choice([True, True, False]),
            "home": home,
            "room": room,
            "status": status or random.choice(["online", "online", "online", "idle", "active", "offline", "needs_attention", "retired"]),
            "notes": random.choice(["", "Runs on schedule", "Low battery soon", "Firmware update available", "Energy monitor enabled"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Smart Home Installer")
    def generate_smart_home_installer(self, name=None, specialty=None, status=None, overrides=None):
        """Generates a smart-home installer with specialty, certifications, experience and rating.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``installer_id``, ``installer_code``, ``name``, ``company``, ``email``, ``phone``, ``city``, ``specialty``, ``certifications``, ``experience_years``, ``jobs_completed``, ``inventory_owned``, ``languages``, ``hourly_rate``, ``rating``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Smart Home Installer |
        """
        name = name or self._person()
        record = {
            "installer_id": f"smi_{secrets.token_hex(4)}",
            "installer_code": f"INST-{random.randint(10000, 99999)}",
            "name": name,
            "company": random.choice(["SmartTech Solutions", "Home Connect", "Future Living", "TechNest", "Green Home Systems", "Independent"]),
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@installer.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "city": random.choice(self.CITIES),
            "specialty": specialty or random.choice(["Home Automation", "Security Systems", "Networking", "Lighting Control", "HVAC Controls", "Smart Locks", "Energy Systems", "Audio/Visual"]),
            "certifications": random.sample(["Smart Home Certified", "Network+", "CCTV Installation", "Electrical Safety", "Crestron Certified", "KNX Partner", "First Aid"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 20),
            "jobs_completed": random.randint(20, 2000),
            "inventory_owned": random.choice([True, True, False]),
            "languages": random.sample(["Arabic", "English", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "hourly_rate": round(random.uniform(100, 350), 2),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "status": status or random.choice(["active", "active", "active", "on_job", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Networking expert", "Security specialist", "Premium brands certified", "Weekend availability"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Smart Home Installation Job")
    def generate_smart_home_installation_job(self, home=None, device=None, installer=None, job_type=None, start_date=None, duration_hours=None, status=None, overrides=None):
        """Generates an installation job with schedule, duration, labor, materials, VAT and total.

        Arguments:
        - ``home`` (default ``None``): Optional existing smart-home record to link or reuse.
        - ``device`` (default ``None``): Optional existing device record to link or reuse.
        - ``installer`` (default ``None``): Optional existing installer record to link or reuse.
        - ``job_type`` (default ``None``): Optional installation job type override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``duration_hours`` (default ``None``): Optional duration in hours.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``job_id``, ``job_code``, ``home_id``, ``home_name``, ``device_id``, ``device_type``, ``installer_id``, ``installer_name``, ``job_type``, ``date``, ``time_slot``, ``duration_hours``, ``hourly_rate``, ``labor_cost``, ``materials_cost``, ``materials_used``, ``subtotal``, ``vat_amount``, ``total``, ``configured_app``, ``customer_trained``, ``network_required``, ``follow_up_required``, ``home``, ``device``, ``installer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Smart Home Installation Job |
        """
        home = home or self.generate_smart_home()
        device = device or self.generate_smart_home_device(home=home)
        installer = installer or self.generate_smart_home_installer()
        job_type = job_type or random.choice(["New Installation", "Device Replacement", "System Upgrade", "Relocation", "Troubleshooting", "Network Setup", "Security Setup"])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = float(duration_hours) if duration_hours is not None else round(random.uniform(0.5, 8.0), 1)
        hourly = float(installer.get("hourly_rate", 200.0))
        materials = round(random.uniform(0, 900), 2)
        labor = round(duration * hourly, 2)
        if job_type == "New Installation":
            materials = round(materials + float(device.get("purchase_price", 200.0)), 2)
        subtotal = round(labor + materials, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "job_id": f"smj_{secrets.token_hex(4)}",
            "job_code": f"JOB-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "home_id": home.get("home_id"),
            "home_name": home.get("name"),
            "device_id": device.get("device_id"),
            "device_type": device.get("device_type"),
            "installer_id": installer.get("installer_id"),
            "installer_name": installer.get("name"),
            "job_type": job_type,
            "date": day.isoformat(),
            "time_slot": random.choice(["08:00-10:00", "10:00-12:00", "13:00-15:00", "15:00-17:00", "17:00-19:00"]),
            "duration_hours": duration,
            "hourly_rate": hourly,
            "labor_cost": labor,
            "materials_cost": materials,
            "materials_used": random.sample(["Mounting bracket", "Power supply", "Ethernet cable", "Back box", "Hub", "Relay", "Sensor bracket"], k=random.randint(0, 3)),
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "configured_app": True,
            "customer_trained": random.choice([True, True, False]),
            "network_required": True,
            "follow_up_required": job_type == "Troubleshooting" or random.choice([False, False, False, True]),
            "home": home,
            "device": device,
            "installer": installer,
            "currency": home.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "confirmed", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "App setup completed", "Customer trained", "Additional parts needed", "All tests passed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Smart Home Automation")
    def generate_smart_home_automation(self, home=None, room=None, name=None, trigger_type=None, schedule=None, status=None, overrides=None):
        """Generates a home automation rule with trigger, conditions, actions, schedule and state.

        Arguments:
        - ``home`` (default ``None``): Optional existing smart-home record to link or reuse.
        - ``room`` (default ``None``): Optional room/space name override.
        - ``name`` (default ``None``): Optional display name override.
        - ``trigger_type`` (default ``None``): Optional trigger type override; a realistic value is chosen when omitted.
        - ``schedule`` (default ``None``): Optional schedule value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``automation_id``, ``automation_code``, ``home_id``, ``room_id``, ``room_name``, ``name``, ``trigger_type``, ``trigger_value``, ``conditions``, ``actions``, ``devices_involved``, ``schedule``, ``enabled``, ``runs_this_week``, ``last_run_at``, ``home``, ``room``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Smart Home Automation |
        """
        home = home or self.generate_smart_home()
        room = room or self.generate_smart_home_room(home=home)
        trigger_type = trigger_type or random.choice(self.AUTOMATION_TRIGGERS)
        name = name or f"{room.get('room_name', 'Home')} {trigger_type}"
        schedule = schedule or random.choice(["Daily", "Weekdays", "Weekends", "Once", "Always", "Sunrise/Sunset"])
        record = {
            "automation_id": f"sma_{secrets.token_hex(4)}",
            "automation_code": f"AUTO-{random.randint(1000, 9999)}",
            "home_id": home.get("home_id"),
            "room_id": room.get("room_id"),
            "room_name": room.get("room_name"),
            "name": name,
            "trigger_type": trigger_type,
            "trigger_value": random.choice(["18:30", "22:00", "06:30", "Motion", "Door open", "24 C", "Voice", "Away"]),
            "conditions": random.sample(["Home mode", "Sunset passed", "Occupancy detected", "Temperature above 25", "Door closed", "Weekday"], k=random.randint(1, 3)),
            "actions": random.sample(["Turn on lights", "Turn off lights", "Lock doors", "Set thermostat 22", "Open curtains", "Play music", "Start vacuum", "Send notification", "Arm security"], k=random.randint(1, 4)),
            "devices_involved": random.randint(1, int(room.get("devices_count", 3) or 3)),
            "schedule": schedule,
            "enabled": random.choice([True, True, True, False]),
            "runs_this_week": random.randint(0, 60),
            "last_run_at": self._iso(self._now() - timedelta(hours=random.randint(1, 72))),
            "home": home,
            "room": room,
            "status": status or random.choice(["active", "active", "paused", "draft", "error", "disabled"]),
            "notes": random.choice(["", "Energy saving rule", "Night routine", "Away security", "Seasonal schedule"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Smart Home Scene")
    def generate_smart_home_scene(self, home=None, scene_name=None, status=None, overrides=None):
        """Generates a smart-home scene with trigger, actions, devices and activation count.

        Arguments:
        - ``home`` (default ``None``): Optional existing smart-home record to link or reuse.
        - ``scene_name`` (default ``None``): Optional scene name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``scene_id``, ``scene_code``, ``home_id``, ``home_name``, ``scene_name``, ``icon``, ``trigger``, ``actions_count``, ``devices_count``, ``actions``, ``brightness_percent``, ``temperature_c``, ``favorite``, ``activated_count``, ``last_activated_at``, ``home``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Smart Home Scene |
        """
        home = home or self.generate_smart_home()
        scene_name = scene_name or random.choice(self.SCENES)
        record = {
            "scene_id": f"sms_{secrets.token_hex(4)}",
            "scene_code": f"SCENE-{random.randint(1000, 9999)}",
            "home_id": home.get("home_id"),
            "home_name": home.get("name"),
            "scene_name": scene_name,
            "icon": random.choice(["sun", "moon", "movie", "home", "away", "party", "leaf", "star"]),
            "trigger": random.choice(["Voice", "App", "Schedule", "Button", "Automation", "Geofence"]),
            "actions_count": random.randint(2, 14),
            "devices_count": random.randint(2, 20),
            "actions": random.sample(["Lights dim 30%", "Curtains close", "Thermostat 22 C", "TV on", "Music on", "Security arm", "Lights off", "AC off"], k=random.randint(3, 6)),
            "brightness_percent": random.randint(10, 100),
            "temperature_c": random.randint(19, 25),
            "favorite": random.choice([True, True, False]),
            "activated_count": random.randint(0, 800),
            "last_activated_at": self._iso(self._now() - timedelta(hours=random.randint(1, 200))),
            "home": home,
            "status": status or random.choice(["active", "active", "active", "draft", "disabled"]),
            "notes": random.choice(["", "Family favorite", "Evening routine", "Energy-saving mode", "Movie setup"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Smart Home Energy Report")
    def generate_smart_home_energy_report(self, home=None, report_date=None, total_kwh=None, tariff=None, status=None, overrides=None):
        """Generates a home energy report with consumption, cost, savings and device breakdown.

        Arguments:
        - ``home`` (default ``None``): Optional existing smart-home record to link or reuse.
        - ``report_date`` (default ``None``): Optional report date override (ISO date).
        - ``total_kwh`` (default ``None``): Optional total kwh value; the default or a generated value is used when omitted.
        - ``tariff`` (default ``None``): Optional tariff value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``report_id``, ``report_code``, ``home_id``, ``home_name``, ``date``, ``period``, ``total_kwh``, ``off_peak_kwh``, ``peak_kwh``, ``solar_generated_kwh``, ``battery_stored_kwh``, ``saved_kwh``, ``tariff_sar_per_kwh``, ``total_cost_sar``, ``savings_sar``, ``co2_kg``, ``device_breakdown``, ``peak_hour``, ``home``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Smart Home Energy Report |
        """
        home = home or self.generate_smart_home()
        day = date.fromisoformat(str(report_date)) if report_date else self._date_from_days(-random.randint(0, 30))
        base = float(home.get("monthly_energy_kwh", 300.0) or 300.0)
        kwh = round(float(total_kwh) if total_kwh is not None else base * random.uniform(0.75, 1.25), 2)
        rate = float(tariff) if tariff is not None else float(home.get("energy_tariff_sar_per_kwh", 0.18))
        saved = round(kwh * random.uniform(0.05, 0.22), 2)
        record = {
            "report_id": f"smer_{secrets.token_hex(4)}",
            "report_code": f"NRG-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "home_id": home.get("home_id"),
            "home_name": home.get("name"),
            "date": day.isoformat(),
            "period": random.choice(["Daily", "Weekly", "Monthly", "Billing Cycle"]),
            "total_kwh": kwh,
            "off_peak_kwh": round(kwh * random.uniform(0.3, 0.6), 2),
            "peak_kwh": 0.0,
            "solar_generated_kwh": round(kwh * random.uniform(0.1, 0.4), 2) if home.get("solar_panels") else 0.0,
            "battery_stored_kwh": round(random.uniform(0, 12), 2) if home.get("battery_backup") else 0.0,
            "saved_kwh": saved,
            "tariff_sar_per_kwh": rate,
            "total_cost_sar": round(kwh * rate, 2),
            "savings_sar": round(saved * rate, 2),
            "co2_kg": round(kwh * 0.62, 2),
            "device_breakdown": [
                {"device": "HVAC", "kwh": round(kwh * 0.42, 2)},
                {"device": "Lighting", "kwh": round(kwh * 0.18, 2)},
                {"device": "Entertainment", "kwh": round(kwh * 0.15, 2)},
                {"device": "Kitchen", "kwh": round(kwh * 0.15, 2)},
                {"device": "Other", "kwh": round(kwh * 0.10, 2)},
            ],
            "peak_hour": random.randint(0, 23),
            "home": home,
            "currency": home.get("currency", "SAR"),
            "status": status or random.choice(["preliminary", "final", "final", "final", "archived"]),
            "notes": random.choice(["", "Below monthly average", "High AC usage", "Solar contribution", "Savings target met"]),
        }
        record["peak_kwh"] = round(max(0.0, kwh - record["off_peak_kwh"]), 2)
        return self._merge_overrides(record, overrides)

    @keyword("Generate Smart Home Service Plan")
    def generate_smart_home_service_plan(self, home=None, tier=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a smart-home service plan with tier, visits, fees, VAT and validity dates.

        Arguments:
        - ``home`` (default ``None``): Optional existing smart-home record to link or reuse.
        - ``tier`` (default ``None``): Optional membership or subscription tier override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_number``, ``home_id``, ``home_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``vat_amount``, ``total``, ``visits_per_year``, ``visits_used``, ``remote_support``, ``priority_response_hours``, ``hardware_discount_percent``, ``firmware_management``, ``auto_renew``, ``home``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Smart Home Service Plan |
        """
        home = home or self.generate_smart_home()
        tier = tier if tier in self.TIERS else random.choice(list(self.TIERS.keys()))
        duration = int(months) if months is not None else random.choice([3, 6, 12, 24])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        monthly = self.TIERS[tier]
        subtotal = round(monthly * duration, 2)
        visits = {"Basic": 1, "Plus": 2, "Premium": 4, "Business": 6}.get(tier, 1)
        vat = round(subtotal * 0.15, 2)
        record = {
            "plan_id": f"smp_{secrets.token_hex(4)}",
            "plan_number": f"PLAN-SM-{random.randint(100000, 999999)}",
            "home_id": home.get("home_id"),
            "home_name": home.get("name"),
            "tier": tier,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration * 30)).isoformat(),
            "months": duration,
            "monthly_fee": monthly,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "visits_per_year": visits,
            "visits_used": random.randint(0, max(1, visits)),
            "remote_support": True,
            "priority_response_hours": {"Basic": 48, "Plus": 24, "Premium": 8, "Business": 4}.get(tier, 48),
            "hardware_discount_percent": {"Basic": 5, "Plus": 10, "Premium": 15, "Business": 20}.get(tier, 5),
            "firmware_management": tier != "Basic",
            "auto_renew": random.choice([True, True, False]),
            "home": home,
            "currency": home.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Includes annual audit", "Priority support", "Remote diagnostics", "Renewal reminder sent"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Smart Home Invoice")
    def generate_smart_home_invoice(self, home=None, installation_job=None, service_plan=None, device=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled smart-home invoice from installation jobs, service plans and devices.

        Arguments:
        - ``home`` (default ``None``): Optional existing smart-home record to link or reuse.
        - ``installation_job`` (default ``None``): Optional installation job value; the default or a generated value is used when omitted.
        - ``service_plan`` (default ``None``): Optional service plan value; the default or a generated value is used when omitted.
        - ``device`` (default ``None``): Optional existing device record to link or reuse.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``home_id``, ``home_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``home``, ``installation_job``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Smart Home Invoice |
        """
        home = home or self.generate_smart_home()
        items = []
        if installation_job:
            items.append({"description": f"{installation_job.get('job_type', 'Installation')} ({installation_job.get('duration_hours', 1)} h)", "quantity": 1, "unit_price": float(installation_job.get("subtotal", 0.0))})
        if service_plan:
            items.append({"description": f"{service_plan.get('tier', '')} service plan ({service_plan.get('months', 1)} months)", "quantity": 1, "unit_price": float(service_plan.get("subtotal", 0.0))})
        if device:
            items.append({"description": f"{device.get('brand', '')} {device.get('device_type', 'Device')}", "quantity": 1, "unit_price": float(device.get("purchase_price", 0.0))})
        if not items:
            items.append({"description": "Smart home consultation", "quantity": 1, "unit_price": 350.0})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"smi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-SMH-{random.randint(100000, 999999)}",
            "home_id": home.get("home_id"),
            "home_name": home.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": home.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "home": home,
            "installation_job": installation_job,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Installation included", "Service plan active", "Hardware warranty attached"]),
        }
        return self._merge_overrides(record, overrides)
