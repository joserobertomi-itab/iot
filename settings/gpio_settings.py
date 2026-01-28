import RPi.GPIO as GPIO

# GPIO pin configuration for joystick axes
X_PIN = 17
Y_PIN = 27


def setup_gpio() -> None:
    """Configure GPIO for the joystick compass."""
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(X_PIN, GPIO.IN)
    GPIO.setup(Y_PIN, GPIO.IN)

