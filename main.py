import argparse
import sys

from settings.gpio_settings import setup_gpio
from scripts.calibration import load_calibration, calibration_file_exists, run_setup
from scripts.runtime import run_loop


def main() -> None:
    """Entrypoint for the joystick compass application."""
    parser = argparse.ArgumentParser(description="Joystick compass with cardinal calibration.")
    parser.add_argument(
        "--setup",
        "--calibrate",
        dest="run_setup",
        action="store_true",
        help="Force run calibration setup (recalibrate).",
    )
    args = parser.parse_args()

    setup_gpio()

    if args.run_setup or not calibration_file_exists():
        run_setup()

    mapping = load_calibration()
    if mapping is None:
        print("Erro: não foi possível carregar a calibração. Execute com --setup.", file=sys.stderr)
        sys.exit(1)

    run_loop(mapping)


if __name__ == "__main__":
    main()
