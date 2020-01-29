import threading
import time, sys, os

#import NetOpen as gsm
import URLhit as URLhit
import NetOpen as netOpen
import I2C_LCD_driver
lcd = I2C_LCD_driver.lcd()

def lcdPrint(message,row,column):
    lcd.lcd_display_string(message,row,column)
    
class gsmThread(threading.Thread): 
  
    def __init__(self, *args, **kwargs): 
        super(gsmThread, self).__init__(*args, **kwargs) 
        self._stopper = threading.Event()
        lcdPrint("Bill Monitoring",1,3)
        lcdPrint("System",2,7)
  
    def stop(self):
        self._stopper.set() 
  
    def stopped(self): 
        return self._stopper.isSet() 
  
    def run(self):
        while True:
            if self.stopped():
                return
            

            netOpen.netClass()
            netOpen.HTTP_Req()
            URLhit.URLhitClass()
            URLhit.toJson()
            
            time.sleep(30)
        
    def play(self):
        self._stopper.clear()