"""Names and limits shared by the Home Checkup files."""

from __future__ import annotations

from datetime import timedelta

DOMAIN = "home_checkup"
NAME = "Home Checkup"

# The page in the sidebar (admins only) and where its one script is served from.
PANEL_URL = "home-checkup"
PANEL_ICON = "mdi:heart-pulse"
PANEL_ELEMENT = "home-checkup-panel"
STATIC_URL = "/home_checkup_static"

# Setting: show one note in Repairs when something needs a look (on by default).
CONF_REPAIRS_NOTE = "repairs_note"
# Setting: where the weekly letter is sent. "off" (default), "persistent" (a Home Assistant notification),
# or the name of a notify service (a phone). The letter is always on the page.
CONF_WEEKLY_LETTER = "weekly_letter"
# Settings behind the gear on the page.
CONF_CHECKS_OFF = "checks_off"  # the checks the person turned off (names from CHECK_GROUPS)
CONF_DAILY_HOUR = "daily_hour"  # local hour of the daily checkup
CONF_AUTO_UPDATE = "auto_update"  # install a new version of Home Checkup at night (off by default)
CONF_AUTO_RESTART = "auto_restart"  # after such an install, also restart Home Assistant (off by default)
UPDATE_HOUR = 4  # local time of the nightly install

# One switch per check on the page -> the lists it turns off.
CHECK_GROUPS = {
    "integrations": ("failed_integrations",),
    "log": ("log_errors", "log_warnings", "log_stopped"),
    "automations": ("broken_references", "idle_automations", "silent_alerts"),
    "leftovers": ("leftover_entities", "leftover_devices"),
    "offline": ("unavailable", "weak_signal"),
    "helpers": ("unused_helpers",),
    "batteries": ("low_batteries",),
    "system": ("backup", "storage", "history"),
    "updates": ("security", "updates", "before_update"),
    "areas": ("areas",),
    "voice": ("voice_names",),
}

# When the full checkup runs: once a day at this local time, and once a few minutes after Home Assistant starts.
DAILY_HOUR = 8
FIRST_SCAN_DELAY = 300  # seconds after start, so integrations have time to come up
REFRESH_EVERY = timedelta(hours=1)  # cheap refresh of the log part and the registries

LOG_WINDOW = timedelta(hours=24)
LOG_HISTORY = timedelta(days=7)  # kept (on disk, redacted) so errors that keep coming back are seen across restarts
STARTUP_GRACE = 300  # seconds after Home Assistant says it started; errors before that are "start-up noise"
STOPPED_AFTER = timedelta(hours=6)  # quiet this long after you acted: "the errors stopped"
STOPPED_SHOWN = timedelta(days=3)  # how long "the errors stopped" stays on the page
NEW_ERROR_AFTER = timedelta(days=2)  # watched this long, a brand new error goes in the note at once
LOG_MAX_GROUPS = 300
LOG_SAMPLE_LEN = 300
LOG_DETAIL_LEN = 4000  # the full text of the newest error of a group (redacted), shown when the person opens the line

UNAVAILABLE_AFTER = timedelta(days=7)
UNAVAILABLE_SINCE_START_AFTER = timedelta(days=1)
HELPER_MIN_AGE = timedelta(days=7)
BATTERY_LOW = 15  # percent
NOTE_HOURS = 3  # a log error goes in the Repairs note when seen in this many different hours of the last 24
NEW_FOR = timedelta(hours=24)  # an item is marked "New" for this long after it first shows

# Helpers a person makes by hand. Only these are checked for "nothing uses it".
HELPER_DOMAINS = (
    "input_boolean",
    "input_button",
    "input_datetime",
    "input_number",
    "input_select",
    "input_text",
    "counter",
    "timer",
    "schedule",
)

# Files read (never changed) to see which helpers are used somewhere.
# Only helper ids (like input_boolean.guest_mode) are picked out of them; no other text is kept.
# Never read: secrets.yaml, anything named like a secret or key file, and Home Assistant's .storage files that
# hold sign-ins (core.config_entries, auth, cloud, application credentials). Only dashboard files are read there.
CORPUS_MAX_BYTES = 50 * 1024 * 1024
CORPUS_SKIP_DIRS = {
    ".storage", ".git", "deps", "custom_components", "www", "backups", "tts",
    "node_modules", "home_checkup_backups", ".cloud", "blueprints",
}
CORPUS_SKIP_NAME_PARTS = ("secret", "credential", "password", "token", "private", ".env")
CORPUS_STORAGE_PREFIXES = ("lovelace", "hadash")

# Helper-style integrations whose settings are templates or entity choices (never sign-ins).
# Their settings are checked in memory, and only their "options", never their "data", where keys live.
TEMPLATE_HELPER_DOMAINS = (
    "template", "group", "threshold", "derivative", "utility_meter", "statistics", "min_max",
    "switch_as_x", "trend", "filter", "history_stats", "integration", "tod", "generic_thermostat",
    "generic_hygrostat", "mold_indicator", "random", "combined_energy",
)

# A "could not reach it" log error is solved when its device works again and no new error came for this long.
BACK_AFTER = timedelta(minutes=30)
BACK_AFTER_UNNAMED = timedelta(hours=2)  # the error names no entity, so only time can tell
KEEPS_DROPPING = 3  # this many drops in a week is a real problem again

# 0.6.22
IDLE_AFTER = timedelta(days=90)  # an automation that is on and did not run this long
IDLE_NEW = timedelta(days=30)  # a never-run automation younger than this has had no chance yet
BACKUP_OLD = timedelta(days=14)
STORAGE_FULL = 0.90  # used share of the disk
STORAGE_SOON_DAYS = 45  # "full in about N days" is said when N is at most this
DATABASE_BIG = 8 * 1024**3  # bytes

# 0.6.23
BACKUP_FRESH = timedelta(days=2)  # fresh enough to update right away
CHATTY_EVERY = 10  # seconds: an entity that writes to the history more often than this is listed
CHATTY_MIN_HOURS = 6  # watch this long before judging
CHATTY_SHOWN = 5
WEAK_AFTER = timedelta(days=1)  # weak this long, without one good reading
WEAK_RSSI = -80  # dBm, for Wi-Fi and Bluetooth
WEAK_LQI = 30  # Zigbee link quality, 0 to 255
LETTER_WEEKDAY = 6  # Sunday, with the morning checkup
LETTER_MIN_GAP = timedelta(days=3)  # a first letter needs at least this much of a week
LETTER_SHOWN = timedelta(days=7)  # how long the letter stays on the page
# "Taken care of": what left the page because it was solved. One quiet line, for a day.
DONE_SHOWN = timedelta(hours=24)
# Kinds where "no longer listed" means "solved". Log lines fade by themselves and the shown-only lists are capped: not here.
DONE_KINDS = frozenset(
    {
        "unavailable", "low_batteries", "updates", "failed_integrations", "broken_references", "leftover_entities",
        "leftover_devices", "unused_helpers", "idle_automations", "voice_names", "areas", "backup", "storage", "security",
    }
)
LIVE_DELAY = 15  # seconds between "a listed thing changed" and the fresh check, so a device can settle
LIVE_GAP = 60  # at most one such fresh check per minute
FRESH_ON_OPEN = 60  # opening the page checks again when the last check is older than this many seconds
LETTER_NAMES = 3  # names per line, then "and N more"

# 0.6.29
# Home Assistant versions that fixed a serious security problem. A home on an older version gets one calm line.
# Add a line here when Home Assistant ships an important security fix (read in the monthly release review).
SECURITY_FIXES = (
    "2026.12.2",  # 17 Dec 2026: a part that reads data had a serious security problem
)

# 0.6.30
# Alerts that never ran: an automation that watches one of these sensors and sends a message.
# The kind of alert, from the sensor's device class, most important first.
ALERT_CLASSES = {
    "moisture": "leak", "smoke": "smoke", "gas": "gas", "carbon_monoxide": "co", "safety": "safety",
    "door": "door", "garage_door": "door", "window": "window",
}
ALERT_ORDER = ("leak", "smoke", "gas", "co", "safety", "door", "window")
