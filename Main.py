import time, sys
sys.path.insert(0,'path/Desktop')
import RPi.GPIO as GPIO
#import NetOpen as netOpen
#import URLhit as URLhit
import arduinoThread as thread
import gsmThread as threadd

GPIO.setmode(GPIO.BOARD)
GPIO.setwarnings(False)
GPIO.setup(11, GPIO.OUT)
GPIO.setup(13, GPIO.OUT)
GPIO.setup(15, GPIO.OUT)
GPIO.setup(16, GPIO.OUT)
GPIO.setup(18, GPIO.OUT)

def relay():
    try:  
      GPIO.output(11, GPIO.HIGH)
      GPIO.output(13, GPIO.HIGH)
      GPIO.output(15, GPIO.HIGH)
      GPIO.output(16, GPIO.HIGH)
      GPIO.output(18, GPIO.LOW) 
    except KeyboardInterrupt:  
      print ("Quit")


thread1 = thread.ardThread()
thread1.start()


time.sleep(1)
thread2 = threadd.gsmThread()
thread2.start()

relay()






