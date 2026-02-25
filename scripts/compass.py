import os

import RPi.GPIO as GPIO

from settings.gpio_settings import X_PIN, Y_PIN

# Fallback when position is not in calibration (e.g. center)
_UNKNOWN_DIRECTION = "(0, 0)"
_UNKNOWN_COMMAND = "DESCONHECIDO"

# Mapping logical coordinates to friendly names
_FRIENDLY_NAMES = {
    "(0, 1)": "NORTE (CIMA)",
    "(0, -1)": "SUL (BAIXO)",
    "(1, 0)": "LESTE (DIREITA)",
    "(-1, 0)": "OESTE (ESQUERDA)",
    "(0, 0)": "CENTRO (REPOUSO)",
}

# MQTT command payloads for each logical direction
_COMMAND_NAMES = {
    "(0, 1)": "NORTE",
    "(0, -1)": "SUL",
    "(1, 0)": "LESTE",
    "(-1, 0)": "OESTE",
    "(0, 0)": "CENTRO",
}


def read_joystick() -> tuple[int, int]:
    """Read the current digital state of the joystick axes."""
    x_state = GPIO.input(X_PIN)
    y_state = GPIO.input(Y_PIN)
    return x_state, y_state


def resolve_direction(
    x_val: int,
    y_val: int,
    position_to_direction: dict[tuple[int, int], str],
) -> tuple[int, int, str, str, str]:
    """Resolve raw GPIO state into logical direction and command names."""
    # Convert GPIO values to 0/1 for dictionary lookup
    x_raw = 1 if x_val == GPIO.HIGH else 0
    y_raw = 1 if y_val == GPIO.HIGH else 0

    dir_coords = position_to_direction.get((x_raw, y_raw))
    if dir_coords is None:
        dir_coords = _UNKNOWN_DIRECTION

    display_name = _FRIENDLY_NAMES.get(dir_coords, _UNKNOWN_COMMAND)
    command_name = _COMMAND_NAMES.get(dir_coords, _UNKNOWN_COMMAND)
    return x_raw, y_raw, dir_coords, display_name, command_name


def draw_compass(
    x_val: int,
    y_val: int,
    position_to_direction: dict[tuple[int, int], str],
) -> str:
    """Render only the appointed cardinal direction."""
    x_raw, y_raw, dir_coords, display_name, command_name = resolve_direction(
        x_val, y_val, position_to_direction
    )

    os.system("clear")
    print("==============================")
    print(f"   BÚSSOLA DIGITAL JOYSTICK")
    print("==============================")
    # Always show raw state so center/south issues are visible
    print(f" GPIO raw: ({x_raw}, {y_raw})")
    print(f" Coordenadas: {dir_coords}")
    print(f" Ponto Cardinal: {display_name}")
    print("==============================")
    return command_name


def update_compass(position_to_direction: dict[tuple[int, int], str]) -> str:
    """Read joystick, update display and return command direction."""
    x_state, y_state = read_joystick()
    return draw_compass(x_state, y_state, position_to_direction)

