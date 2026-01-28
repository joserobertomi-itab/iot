# Joystick Compass (Raspberry Pi 4)

This project reads a 2-axis joystick on a Raspberry Pi 4 and renders a simple ASCII compass in the terminal.

## Project layout

- `main.py` – application entrypoint
- `settings/gpio_settings.py` – GPIO pin configuration and setup
- `scripts/compass.py` – compass drawing and joystick reading logic
- `scripts/runtime.py` – main runtime loop
- `docs/README.md` – this documentation

## Hardware

- Raspberry Pi 4
- 2-axis joystick (digital outputs for X and Y)

Pins (BCM numbering):

- `X_PIN = 17`
- `Y_PIN = 27`

Wire your joystick so that its X and Y digital outputs connect to these pins, with appropriate ground and VCC according to the joystick datasheet.

## Software requirements

- Python 3.13+
- `RPi.GPIO` Python package

Install `RPi.GPIO` with:

```bash
pip install RPi.GPIO
```

## Running

From the `joystick_task` directory:

```bash
python -m joystick_task.main
```

or, if called directly:

```bash
python main.py
```

Move the joystick to see the compass update in the terminal. Press `Ctrl+C` to exit.

