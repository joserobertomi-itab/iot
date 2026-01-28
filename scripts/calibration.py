"""Calibration setup and load/save for the joystick compass cardinal mapping."""

import json
import time
from pathlib import Path

import RPi.GPIO as GPIO

from scripts.compass import read_joystick

# Calibration file path: settings/compass_calibration.json under project root
_CALIBRATION_PATH = Path(__file__).resolve().parent.parent / "settings" / "compass_calibration.json"

# Cardinal names (Portuguese, matching compass UI)
NORTE = "NORTE"
SUL = "SUL"
LESTE = "LESTE"
OESTE = "OESTE"
CENTRO = "CENTRO / DESCONHECIDO"


def _gpio_to_int(val: int) -> int:
    """Convert GPIO.LOW/GPIO.HIGH to 0/1 for JSON storage."""
    return 1 if val == GPIO.HIGH else 0


def build_mapping_from_north(north_x: int, north_y: int) -> dict[tuple[int, int], str]:
    """
    Build position -> direction mapping from the North reference position.
    North = (north_x, north_y), South = opposite, East/West = remaining two by convention.
    """
    nx = north_x
    ny = north_y
    # South = invert both axes
    south_x = 1 - nx if nx in (0, 1) else nx
    south_y = 1 - ny if ny in (0, 1) else ny
    # East = (1-nx, ny), West = (nx, 1-ny) for coherent compass layout
    east_x = 1 - nx if nx in (0, 1) else nx
    east_y = ny
    west_x = nx
    west_y = 1 - ny if ny in (0, 1) else ny

    # Keys must be (int, int) matching GPIO input: use raw 0/1 since GPIO.HIGH==1, GPIO.LOW==0
    mapping: dict[tuple[int, int], str] = {}
    mapping[(nx, ny)] = NORTE
    mapping[(south_x, south_y)] = SUL
    mapping[(east_x, east_y)] = LESTE
    mapping[(west_x, west_y)] = OESTE
    return mapping


def run_setup() -> None:
    """
    Interactive setup: prompt user to hold joystick at North, read position,
    compute full mapping, and save to calibration file.
    """
    print("=== Calibração da bússola ===")
    print("Mova o joystick para a posição NORTE (ou o cardinal de referência),")
    print("depois pressione Enter.")
    input()
    # Small debounce: take 3 reads and use majority per axis for stability
    reads_x: list[int] = []
    reads_y: list[int] = []
    for _ in range(3):
        x, y = read_joystick()
        reads_x.append(_gpio_to_int(x))
        reads_y.append(_gpio_to_int(y))
        time.sleep(0.05)
    north_x = max(set(reads_x), key=reads_x.count)
    north_y = max(set(reads_y), key=reads_y.count)
    mapping = build_mapping_from_north(north_x, north_y)
    payload = {
        "north_position": [north_x, north_y],
    }
    _CALIBRATION_PATH.parent.mkdir(parents=True, exist_ok=True)
    _CALIBRATION_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("Calibração salva.")


def load_calibration() -> dict[tuple[int, int], str] | None:
    """
    Load calibration file and return position -> direction_name mapping.
    Returns None if file is missing or invalid (caller should run setup).
    """
    if not _CALIBRATION_PATH.exists():
        return None
    try:
        data = json.loads(_CALIBRATION_PATH.read_text(encoding="utf-8"))
        north = data.get("north_position")
        if not isinstance(north, list) or len(north) != 2:
            return None
        nx, ny = int(north[0]), int(north[1])
        return build_mapping_from_north(nx, ny)
    except (json.JSONDecodeError, OSError, ValueError):
        return None


def calibration_file_exists() -> bool:
    """Return True if the calibration file exists."""
    return _CALIBRATION_PATH.exists()
