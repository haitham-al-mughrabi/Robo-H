import random
import secrets
from datetime import datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class MediaDataGenerator:
    """
    Robot Framework library for media test data: image/video/audio assets,
    streaming sessions, subtitle tracks and playlists.

    Examples:
    | ${image}= | Generate Image Asset | width=1920 | height=1080 |
    | ${stream}= | Generate Streaming Session |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    IMAGE_FORMATS = ["jpg", "png", "webp", "gif", "svg", "avif"]
    VIDEO_FORMATS = ["mp4", "webm", "mov", "avi", "mkv"]
    AUDIO_FORMATS = ["mp3", "wav", "aac", "flac", "ogg"]
    STREAM_QUALITIES = ["240p", "480p", "720p", "1080p", "4k"]
    PROTOCOLS = ["HLS", "DASH"]
    LANGUAGES = ["ar", "en", "fr", "es", "de"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Image Formats")
    def get_image_formats(self):
        """Returns supported image formats.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Image Formats |
        """
        return list(self.IMAGE_FORMATS)

    @keyword("Get Video Formats")
    def get_video_formats(self):
        """Returns supported video formats.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Video Formats |
        """
        return list(self.VIDEO_FORMATS)

    @keyword("Generate Image Asset")
    def generate_image_asset(self, width=None, height=None, image_format=None):
        """Generates an image asset metadata dictionary.

        Arguments:
        - ``width`` (default ``None``): Target width in pixels or CSS units.
        - ``height`` (default ``None``): Target height in pixels or CSS units.
        - ``image_format`` (default ``None``): Optional image format value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``asset_id``, ``filename``, ``format``, ``width``, ``height``, ``size_bytes``, ``aspect_ratio``, ``color_mode``, ``alt_text``, ``url``, ``created_at``.

        Example:
        | ${result}= | Generate Image Asset |
        """
        width = int(width) if width is not None else random.choice([640, 800, 1080, 1200, 1920, 2560])
        height = int(height) if height is not None else random.choice([480, 600, 720, 800, 1080, 1440])
        fmt = (image_format or random.choice(self.IMAGE_FORMATS)).lower()
        if fmt not in self.IMAGE_FORMATS:
            raise ValueError(f"Unsupported image format '{fmt}'")
        asset_id = f"img_{secrets.token_hex(6)}"
        pixels = width * height
        size_bytes = int(pixels * random.uniform(0.15, 1.2)) if fmt != "svg" else random.randint(2000, 40000)
        return {
            "asset_id": asset_id,
            "filename": f"{asset_id}.{fmt}",
            "format": fmt,
            "width": width,
            "height": height,
            "size_bytes": size_bytes,
            "aspect_ratio": round(width / height, 3) if height else None,
            "color_mode": random.choice(["RGB", "RGBA", "grayscale"]),
            "alt_text": f"Generated test image {random.randint(100, 999)}",
            "url": f"https://cdn.example.com/images/{asset_id}.{fmt}",
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Video Asset")
    def generate_video_asset(
        self,
        duration_seconds=None,
        width=None,
        height=None,
        video_format=None,
        fps=None,
    ):
        """Generates a video asset with computed size estimate from bitrate.

        Arguments:
        - ``duration_seconds`` (default ``None``): Optional duration seconds value; the default or a generated value is used when omitted.
        - ``width`` (default ``None``): Target width in pixels or CSS units.
        - ``height`` (default ``None``): Target height in pixels or CSS units.
        - ``video_format`` (default ``None``): Optional video format value; the default or a generated value is used when omitted.
        - ``fps`` (default ``None``): Optional fps value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``asset_id``, ``filename``, ``format``, ``width``, ``height``, ``resolution``, ``duration_seconds``, ``fps``, ``bitrate_kbps``, ``codec``, ``size_bytes``, ``url``, ``created_at``.

        Example:
        | ${result}= | Generate Video Asset |
        """
        duration = int(duration_seconds) if duration_seconds is not None else random.randint(10, 7200)
        width = int(width) if width is not None else random.choice([640, 1280, 1920, 3840])
        height = int(height) if height is not None else random.choice([360, 720, 1080, 2160])
        fmt = (video_format or random.choice(self.VIDEO_FORMATS)).lower()
        if fmt not in self.VIDEO_FORMATS:
            raise ValueError(f"Unsupported video format '{fmt}'")
        fps = int(fps) if fps is not None else random.choice([24, 30, 60])
        bitrate = random.randint(800, 12000)
        asset_id = f"vid_{secrets.token_hex(6)}"
        return {
            "asset_id": asset_id,
            "filename": f"{asset_id}.{fmt}",
            "format": fmt,
            "width": width,
            "height": height,
            "resolution": f"{width}x{height}",
            "duration_seconds": duration,
            "fps": fps,
            "bitrate_kbps": bitrate,
            "codec": random.choice(["H.264", "H.265", "VP9", "AV1"]),
            "size_bytes": int(bitrate * 1000 / 8 * duration),
            "url": f"https://cdn.example.com/videos/{asset_id}.{fmt}",
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Audio Asset")
    def generate_audio_asset(self, duration_seconds=None, audio_format=None):
        """Generates an audio asset metadata dictionary.

        Arguments:
        - ``duration_seconds`` (default ``None``): Optional duration seconds value; the default or a generated value is used when omitted.
        - ``audio_format`` (default ``None``): Optional audio format value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``asset_id``, ``filename``, ``format``, ``title``, ``artist``, ``duration_seconds``, ``sample_rate_hz``, ``channels``, ``bitrate_kbps``, ``size_bytes``, ``url``.

        Example:
        | ${result}= | Generate Audio Asset |
        """
        duration = int(duration_seconds) if duration_seconds is not None else random.randint(5, 1800)
        fmt = (audio_format or random.choice(self.AUDIO_FORMATS)).lower()
        if fmt not in self.AUDIO_FORMATS:
            raise ValueError(f"Unsupported audio format '{fmt}'")
        bitrate = random.choice([96, 128, 192, 256, 320])
        asset_id = f"aud_{secrets.token_hex(6)}"
        return {
            "asset_id": asset_id,
            "filename": f"{asset_id}.{fmt}",
            "format": fmt,
            "title": f"Track {random.randint(1, 999)}",
            "artist": random.choice(["Desert Echo", "Blue Horizon", "Test Artist", "Studio One"]),
            "duration_seconds": duration,
            "sample_rate_hz": random.choice([22050, 44100, 48000]),
            "channels": random.choice([1, 2]),
            "bitrate_kbps": bitrate,
            "size_bytes": int(bitrate * 1000 / 8 * duration),
            "url": f"https://cdn.example.com/audio/{asset_id}.{fmt}",
        }

    @keyword("Generate Streaming Session")
    def generate_streaming_session(self, asset=None, quality=None):
        """Generates a streaming session record for a video asset.

        Arguments:
        - ``asset`` (default ``None``): Optional asset value; the default or a generated value is used when omitted.
        - ``quality`` (default ``None``): Optional quality value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``asset_id``, ``viewer_id``, ``quality``, ``protocol``, ``started_at``, ``ended_at``, ``duration_seconds``, ``bandwidth_kbps``, ``buffer_events``, ``bytes_transferred``, ``device``, ``country``.

        Example:
        | ${result}= | Generate Streaming Session |
        """
        asset = asset or self.generate_video_asset()
        quality = quality or random.choice(self.STREAM_QUALITIES)
        started = self._now() - timedelta(minutes=random.randint(1, 120))
        asset_duration = max(1, int(asset.get("duration_seconds", 600) or 600))
        duration = random.randint(min(15, asset_duration), asset_duration)
        ended = started + timedelta(seconds=duration)
        bandwidth = random.randint(500, 25000)
        return {
            "session_id": f"str_{secrets.token_hex(6)}",
            "asset_id": asset.get("asset_id"),
            "viewer_id": f"usr_{secrets.token_hex(5)}",
            "quality": quality,
            "protocol": random.choice(self.PROTOCOLS),
            "started_at": self._iso(started),
            "ended_at": self._iso(ended),
            "duration_seconds": duration,
            "bandwidth_kbps": bandwidth,
            "buffer_events": random.randint(0, 5),
            "bytes_transferred": int(bandwidth * 1000 / 8 * duration),
            "device": random.choice(["iOS", "Android", "Smart TV", "Web", "Console"]),
            "country": random.choice(["Saudi Arabia", "UAE", "Egypt", "Jordan", "USA"]),
        }

    @keyword("Generate Subtitle Track")
    def generate_subtitle_track(self, asset_id=None, language=None, fmt=None):
        """Generates a subtitle/caption track record.

        Arguments:
        - ``asset_id`` (default ``None``): Optional asset identifier; generated when omitted.
        - ``language`` (default ``None``): Optional movie language override.
        - ``fmt`` (default ``None``): Optional fmt value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``track_id``, ``asset_id``, ``language``, ``format``, ``label``, ``cue_count``, ``is_default``, ``url``.

        Example:
        | ${result}= | Generate Subtitle Track |
        """
        language = language or random.choice(self.LANGUAGES)
        fmt = (fmt or random.choice(["srt", "vtt"])).lower()
        return {
            "track_id": f"trk_{secrets.token_hex(5)}",
            "asset_id": asset_id or f"vid_{secrets.token_hex(6)}",
            "language": language,
            "format": fmt,
            "label": f"{language.upper()} subtitles",
            "cue_count": random.randint(20, 1200),
            "is_default": random.random() < 0.3,
            "url": f"https://cdn.example.com/subtitles/{language}.{fmt}",
        }

    @keyword("Generate Media Playlist")
    def generate_media_playlist(self, name=None, asset_count=None):
        """Generates a media playlist with ordered video assets.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``asset_count`` (default ``None``): Optional number of asset items; randomized when omitted.

        Returns:
        Dictionary with keys: ``playlist_id``, ``name``, ``items``, ``item_count``, ``total_duration_seconds``, ``created_at``.

        Example:
        | ${result}= | Generate Media Playlist |
        """
        count = int(asset_count) if asset_count is not None else random.randint(2, 8)
        assets = [self.generate_video_asset() for _ in range(count)]
        items = []
        total_duration = 0
        for index, asset in enumerate(assets, start=1):
            items.append(
                {
                    "position": index,
                    "asset_id": asset["asset_id"],
                    "title": f"Episode {index}",
                    "duration_seconds": asset["duration_seconds"],
                }
            )
            total_duration += int(asset["duration_seconds"])
        return {
            "playlist_id": f"pls_{secrets.token_hex(5)}",
            "name": name or f"Playlist {random.randint(100, 999)}",
            "items": items,
            "item_count": len(items),
            "total_duration_seconds": total_duration,
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Media Asset Batch")
    def generate_media_asset_batch(self, count=2):
        """Generates a mixed list of image and video assets.

        Arguments:
        - ``count`` (default ``2``): Number of items to generate or process.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Media Asset Batch |
        """
        assets = []
        for _ in range(int(count)):
            assets.append(self.generate_image_asset() if random.random() < 0.5 else self.generate_video_asset())
        return assets
