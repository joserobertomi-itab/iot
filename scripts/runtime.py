import time

import RPi.GPIO as GPIO

from scripts.compass import update_compass


def run_loop(
    position_to_direction: dict[tuple[int, int], str],
    update_interval: float = 0.1,
) -> None:
    """Main runtime loop for the joystick compass."""
    try:
        while True:
            update_compass(position_to_direction)
            time.sleep(update_interval)
    except KeyboardInterrupt:
        print("\nEncerrando...")
    finally:
        GPIO.cleanup()

