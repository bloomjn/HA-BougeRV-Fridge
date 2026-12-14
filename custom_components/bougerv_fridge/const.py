"""Constants for the BougeRV integration."""

from __future__ import annotations

DOMAIN = "bougerv_fridge"
MANUFACTURER = "BougeRV"

# GATT: one characteristic carries writes and notifications.
SERVICE_UUID = "00001234-0000-1000-8000-00805f9b34fb"
DATA_CHAR_UUID = "00001237-0000-1000-8000-00805f9b34fb"
# R50 only: status requests are written here (write without response); the
# reply arrives as a notification on DATA_CHAR_UUID (and on 00001236-...).
REQUEST_CHAR_UUID = "00001235-0000-1000-8000-00805f9b34fb"

# Supported models, recognised by their advertised Bluetooth name.
MODEL_CRD2 = "crd2"
MODEL_R50 = "r50"
LOCAL_NAME_PREFIXES = {"SYZ-CRD": MODEL_CRD2, "SYZ-R50": MODEL_R50}
MODEL_NAMES = {MODEL_CRD2: "CRD2 2.0", MODEL_R50: "R50"}


def model_for_name(name: str | None) -> str | None:
    """Return the model for an advertised name, or None if it is not a BougeRV."""
    upper = (name or "").upper()
    for prefix, model in LOCAL_NAME_PREFIXES.items():
        if upper.startswith(prefix):
            return model
    return None


CONF_MODEL = "model"
CONF_HAS_BATTERY = "has_battery"
CONF_SCAN_INTERVAL = "scan_interval"
CONF_INITIAL_UNIT = "initial_unit"
CONF_TEST_TOOLS = "test_tools"

# Unique-ID suffixes of the test tools, which only exist with CONF_TEST_TOOLS.
TEST_TOOL_KEYS = ("live_capture", "marker", "capture_note", "test_command")

DEFAULT_SCAN_INTERVAL = 30  # seconds
MIN_SCAN_INTERVAL = 15
MAX_SCAN_INTERVAL = 600

# How long to listen for the fridge's reply after asking for its state.
POLL_TIMEOUT = 4.0
# After a write, wait this long for the acknowledgement before re-reading.
WRITE_SETTLE = 0.5
# Battery entities go unavailable if no battery telemetry for this many polls.
BATTERY_STALE_POLLS = 3
# Missed reads in a row that keep the last values before going unavailable.
# Bluetooth drops the odd read, especially at a weak signal; 2 at the default
# 30 s interval means unavailable after about 90 s of no contact.
MISSED_READS_TOLERATED = 2

# Recent raw frames, markers and notes kept for the diagnostics download.
RAW_HISTORY = 2000

# Live capture switches itself off after this long (it blocks the phone app).
LIVE_CAPTURE_LIMIT = 30 * 60  # seconds
