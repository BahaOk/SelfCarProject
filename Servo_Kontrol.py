import RPi.GPIO as GPIO
import time

class ServoKontrol:
    def __init__(self , pin_sag=17,pin_sol=27):
        self.pin_sag = pin_sag
        self.pin_sol = pin_sol

        GPIO.setmode(GPIO.BCM)
        GPIO.setwarnings(False)
        GPIO.setup(self.pin_sag,GPIO.OUT)
        GPIO.setup(self.pin_sol,GPIO.OUT)

        self.pwm_sag = GPIO.PWM(self.pin_sag,50)
        self.pwm_sag = GPIO.PWM(self.pin_sol,50)

        self.pwm_sag.start(7.5)
        self.pwm_sol.start(7.5)

    def saga_don(self):
        print("Saga don komutu ")
        self.pwm_sag.ChangeDutyCycle(10)
        self.pwm_sol.ChangeDutyCycle(5)
        time.sleep(0.3)
        self.dur()


    def sola_don(self):
        print("Sola don komutu ")
        self.pwm_sag.ChangeDutyCycle(5)
        self.pwm_sol.ChangeDutyCycle(10)
        time.sleep(0.3)
        self.dur()

    def duz_git(self):
        print("Duz git komutu ")
        self.pwm_sag.ChangeDutyCycle(7.5)
        self.pwm_sol.ChangeDutyCycle(7.5)
        time.sleep(0.3)
    def dur(self):
        self.pwm_sag.ChangeDutyCycle(0)
        self.pwm_sol.ChangeDutyCycle(0)
    
    def temizle(self):
        self.pwm_sag.stop()
        self.pwm_sol.stop()
        GPIO.cleanup()