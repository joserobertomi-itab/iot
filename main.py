from settings.gpio_settings import setup_gpio
from scripts.runtime import run_loop


def main() -> None:
    """Entrypoint for the joystick compass application."""
    setup_gpio()
    run_loop()


if __name__ == "__main__":
    main()
