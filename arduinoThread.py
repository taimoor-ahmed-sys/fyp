import threading
import time, sys, os

import piA as arduino

class ardThread(threading.Thread): 
  
    def __init__(self, *args, **kwargs): 
        super(ardThread, self).__init__(*args, **kwargs) 
        self._stopper = threading.Event()
  
    def stop(self):
        self._stopper.set() 
  
    def stopped(self): 
        return self._stopper.isSet() 
  
    def run(self):
        while True:
            if self.stopped():
                return
            
            arduino.readArduino()
            print("thread is running")
            
        time.time(1)
        
    def play(self):
        self._stopper.clear()