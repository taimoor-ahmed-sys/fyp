import time, sys
import RPi.GPIO as GPIO
import time
#sys.path.insert(0,'path/Desktop')

def relayyy():
    GPIO.setmode(GPIO.BOARD)
    pinList = [11, 13, 15, 16, 18]
    for i in pinList:
        GPIO.setup(i, GPIO.OUT)
        GPIO.output(i, GPIO.HIGH)
        SleepTimeL = 2  

def relay():
    try:  
      GPIO.output(11, GPIO.HIGH)
      GPIO.output(13, GPIO.HIGH)
      GPIO.output(15, GPIO.HIGH)
      GPIO.output(16, GPIO.HIGH)
      GPIO.output(18, GPIO.LOW)
      GPIO.cleanup()  
    except KeyboardInterrupt:  
      print ("Quit")  
