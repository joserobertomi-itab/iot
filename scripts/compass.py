import os

import RPi.GPIO as GPIO

from settings.gpio_settings import X_PIN, Y_PIN

# Fallback when position is not in calibration (e.g. center)
_UNKNOWN_DIRECTION = "(0, 0)"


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
    """Render only the appointed cardinal direction."""
    # Convert GPIO values to 0/1 for dictionary lookup
    x_raw = 1 if x_val == GPIO.HIGH else 0
    y_raw = 1 if y_val == GPIO.HIGH else 0
    
    os.system("clear")
    dir_coords = position_to_direction.get((x_raw, y_raw))
    if dir_coords is None:
        dir_coords = _UNKNOWN_DIRECTION
    
    # Mapping logical coordinates to friendly names
    friendly_names = {
        "(0, 1)": "NORTE (CIMA)",
        "(0, -1)": "SUL (BAIXO)",
        "(1, 0)": "LESTE (DIREITA)",
        "(-1, 0)": "OESTE (ESQUERDA)",
        "(0, 0)": "CENTRO (REPOUSO)"
    }
    
    display_name = friendly_names.get(dir_coords, "DESCONHECIDO")
    
    print("==============================")
    print(f"   BÚSSOLA DIGITAL JOYSTICK")
    print("==============================")
    # Always show raw state so center/south issues are visible
    print(f" GPIO raw: ({x_raw}, {y_raw})")
    print(f" Coordenadas: {dir_coords}")
    print(f" Ponto Cardinal: {display_name}")
    print("==============================")


def update_compass(position_to_direction: dict[tuple[int, int], str]) -> None:
    """Read joystick and update the compass display once."""
    x_state, y_state = read_joystick()
    draw_compass(x_state, y_state, position_to_direction)

