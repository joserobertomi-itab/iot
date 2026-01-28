import os
import time

import RPi.GPIO as GPIO

from settings.gpio_settings import X_PIN, Y_PIN


def read_joystick() -> tuple[int, int]:
    """Read the current digital state of the joystick axes."""
    x_state = GPIO.input(X_PIN)
    y_state = GPIO.input(Y_PIN)
    return x_state, y_state


def draw_compass(x_val: int, y_val: int) -> None:
    """Render a simple compass based on joystick direction."""
    os.system("clear")
    print("=== BÚSSOLA DIGITAL RPi4 ===")
    print("Mova o joystick para testar\n")

    if x_val == GPIO.HIGH and y_val == GPIO.LOW:
        dir_name = "NORDESTE"
        art = "      N \n      ^ \n      | \n      +---> E"
    elif x_val == GPIO.LOW and y_val == GPIO.HIGH:
        dir_name = "SUDOESTE"
        art = "W <---+ \n      | \n      v \n      S"
    elif x_val == GPIO.HIGH:
        dir_name = "LESTE"
        art = "      +---> E"
    elif x_val == GPIO.LOW:
        dir_name = "OESTE"
        art = "W <---+"
    elif y_val == GPIO.HIGH:
        dir_name = "NORTE"
        art = "      N \n      ^ \n      |"
    else:
        dir_name = "CENTRO / SUL"
        art = "      +\n    ( O )"

    print(f"Direção: {dir_name}")
    print("\n" + art + "\n")
    print("Pressione Ctrl+C para sair")


def update_compass() -> None:
    """Read joystick and update the compass display once."""
    x_state, y_state = read_joystick()
    draw_compass(x_state, y_state)

