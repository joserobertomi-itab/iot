import time
from collections.abc import Callable

import RPi.GPIO as GPIO

from scripts.compass import update_compass


def run_loop(
    position_to_direction: dict[tuple[int, int], str],
    publish_direction: Callable[[str], None] | None = None,
    update_interval: float = 0.1,
) -> None:
    """Main runtime loop for the joystick compass."""
    last_direction: str | None = None
    try:
        while True:
            direction = update_compass(position_to_direction)
            if (
                publish_direction is not None
                and direction != "DESCONHECIDO"
                and direction != last_direction
            ):
                publish_direction(direction)
                last_direction = direction
            time.sleep(update_interval)
    except KeyboardInterrupt:
        print("\nEncerrando...")
    finally:
        GPIO.cleanup()

