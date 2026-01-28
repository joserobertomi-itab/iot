"""Calibration setup and load/save for the joystick compass cardinal mapping."""

import ast
import json
import time
from pathlib import Path

import RPi.GPIO as GPIO

from scripts.compass import read_joystick

# Calibration file path: settings/compass_calibration.json under project root
_CALIBRATION_PATH = Path(__file__).resolve().parent.parent / "settings" / "compass_calibration.json"

# Cardinal names as logical coordinates
NORTE = "(0, 1)"
SUL = "(0, -1)"
LESTE = "(1, 0)"
OESTE = "(-1, 0)"
CENTRO = "(0, 0)"


def _gpio_to_int(val: int) -> int:
    """Convert GPIO.LOW/GPIO.HIGH to 0/1 for raw storage."""
    return 1 if val == GPIO.HIGH else 0


def run_setup() -> None:
    """
    Final attempt at calibration: capture ALL 5 states explicitly.
    Mapping them to a coordinate system of -1, 0, 1.
    """
    print("=== Calibração Total (Sistema -1 a 1) ===")
    
    def get_stable_read(prompt: str) -> tuple[int, int]:
        print(f"\n{prompt}")
        print("Pressione Enter quando estiver pronto...")
        input()
        reads_x, reads_y = [], []
        for _ in range(10):
            x, y = read_joystick()
            reads_x.append(1 if x == GPIO.HIGH else 0)
            reads_y.append(1 if y == GPIO.HIGH else 0)
            time.sleep(0.02)
        return max(set(reads_x), key=reads_x.count), max(set(reads_y), key=reads_y.count)

    c_raw = get_stable_read("1. Deixe em REPOUSO (CENTRO).")
    n_raw = get_stable_read("2. Segure para CIMA (NORTE).")
    s_raw = get_stable_read("3. Segure para BAIXO (SUL).")
    e_raw = get_stable_read("4. Segure para DIREITA (LESTE).")
    w_raw = get_stable_read("5. Segure para ESQUERDA (OESTE).")
    
    payload = {
        "schema": 2,
        # Store raw readings by name to avoid silent overwrites when two
        # directions share the same raw GPIO tuple.
        "raw_by_name": {
            "center": [c_raw[0], c_raw[1]],
            "north": [n_raw[0], n_raw[1]],
            "south": [s_raw[0], s_raw[1]],
            "east": [e_raw[0], e_raw[1]],
            "west": [w_raw[0], w_raw[1]],
        },
    }
    
    _CALIBRATION_PATH.parent.mkdir(parents=True, exist_ok=True)
    _CALIBRATION_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("\nCalibração salva com sucesso no sistema de coordenadas (-1 a 1)!")
    print(f"Centro raw : {c_raw}")
    print(f"Norte raw  : {n_raw}")
    print(f"Sul raw    : {s_raw}")
    print(f"Leste raw  : {e_raw}")
    print(f"Oeste raw  : {w_raw}")

    # Warn if the joystick wiring / switches produce identical raw states.
    raw_list = [("center", c_raw), ("north", n_raw), ("south", s_raw), ("east", e_raw), ("west", w_raw)]
    seen: dict[tuple[int, int], list[str]] = {}
    for name, raw in raw_list:
        seen.setdefault(raw, []).append(name)
    collisions = {raw: names for raw, names in seen.items() if len(names) > 1}
    if collisions:
        print("\nATENÇÃO: estados raw repetidos detectados (isso impede distinguir direções):")
        for raw, names in collisions.items():
            print(f"- raw {raw} usado por: {', '.join(names)}")
        print("Se isso acontecer, verifique a fiação/pinos ou se o joystick é realmente digital em 2 pinos.")


def load_calibration() -> dict[tuple[int, int], str] | None:
    """
    Load the raw-to-logical mapping.
    """
    if not _CALIBRATION_PATH.exists():
        return None
    try:
        data = json.loads(_CALIBRATION_PATH.read_text(encoding="utf-8"))
        # New schema (preferred): raw_by_name
        raw_by_name = data.get("raw_by_name")
        if isinstance(raw_by_name, dict):
            name_to_logical = {
                "center": CENTRO,
                "north": NORTE,
                "south": SUL,
                "east": LESTE,
                "west": OESTE,
            }

            mapping: dict[tuple[int, int], str] = {}
            collisions: dict[tuple[int, int], list[str]] = {}
            for name, logical in name_to_logical.items():
                raw = raw_by_name.get(name)
                if not (isinstance(raw, list) and len(raw) == 2):
                    continue
                raw_t = (int(raw[0]), int(raw[1]))
                if raw_t in mapping and mapping[raw_t] != logical:
                    collisions.setdefault(raw_t, []).append(name)
                # Prefer CENTER if there is a collision.
                if raw_t not in mapping or logical == CENTRO:
                    mapping[raw_t] = logical

            if collisions:
                print("Aviso: calibração tem estados raw duplicados; algumas direções podem não aparecer.")
            return mapping

        # Backward compatible schema: raw_map (may be incomplete due to collisions)
        raw_map = data.get("raw_map")
        if isinstance(raw_map, dict):
            mapping: dict[tuple[int, int], str] = {}
            for raw_state_str, logical_coords in raw_map.items():
                raw_state = ast.literal_eval(raw_state_str)
                logical_str = f"({logical_coords[0]}, {logical_coords[1]})"
                mapping[raw_state] = logical_str
            return mapping

        return None
    except Exception:
        return None


def calibration_file_exists() -> bool:
    """Return True if the calibration file exists."""
    return _CALIBRATION_PATH.exists()
