import os

import RPi.GPIO as GPIO

from settings.gpio_settings import X_PIN, Y_PIN

# Fallback when position is not in calibration (e.g. center)
_UNKNOWN_DIRECTION = "CENTRO / DESCONHECIDO"

# ASCII art per cardinal (Portuguese labels)
_DIRECTION_ART: dict[str, str] = {
    "NORTE": "      N \n      ^ \n      |",
    "SUL": "W <---+ \n      | \n      v \n      S",
    "LESTE": "      +---> E",
    "OESTE": "W <---+",
    _UNKNOWN_DIRECTION: "      +\n    ( O )",
}


def read_joystick() -> tuple[int, int]:
    """Read the current digital state of the joystick axes."""
    x_state = GPIO.input(X_PIN)
    y_state = GPIO.input(Y_PIN)
    return x_state, y_state


def draw_compass(
    x_val: int,
    y_val: int,
    position_to_direction: dict[tuple[int, int], str],
) -> None:
    """Render a simple compass based on joystick direction using the calibration mapping."""
    os.system("clear")
    print("=== BÚSSOLA DIGITAL RPi4 ===")
    print("Mova o joystick para testar\n")

    dir_name = position_to_direction.get((x_val, y_val), _UNKNOWN_DIRECTION)
    art = _DIRECTION_ART.get(dir_name, _DIRECTION_ART[_UNKNOWN_DIRECTION])

    print(f"Direção: {dir_name}")
    print("\n" + art + "\n")
    print("Pressione Ctrl+C para sair")


def update_compass(position_to_direction: dict[tuple[int, int], str]) -> None:
    """Read joystick and update the compass display once."""
    x_state, y_state = read_joystick()
    draw_compass(x_state, y_state, position_to_direction)

