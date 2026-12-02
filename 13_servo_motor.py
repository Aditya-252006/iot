import time
import RPi.GPIO as GPIO

GPIO.setmode(GPIO.BOARD)
GPIO.setup(22, GPIO.OUT)

pwm = GPIO.PWM(22, 100)
pwm.start(5)

angle1 = 10
duty1 = float(angle1) / 10 + 2.5
angle2 = 160
duty2 = float(angle2) / 10 + 2.5

try:
    ck = 0
    while ck <= 5:
        pwm.ChangeDutyCycle(duty1)
        time.sleep(0.8)
        pwm.ChangeDutyCycle(duty2)
        time.sleep(0.8)
        ck += 1
    time.sleep(1)
finally:
    pwm.stop()
    GPIO.cleanup()
