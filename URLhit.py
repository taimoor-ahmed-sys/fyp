import serial
import RPi.GPIO as GPIO      
import os, time
import json
import I2C_LCD_driver
lcd = I2C_LCD_driver.lcd()

def lcdPrint(message,row,column):
    lcd.lcd_display_string(message,row,column)
    
global myJson

def URLhitClass():
    global ser
    ser = serial.Serial(
    port='/dev/serial0',
    baudrate=9600,
    stopbits=serial.STOPBITS_ONE,
    bytesize=serial.EIGHTBITS,
    timeout=1
    )
    
def GSM_serialComm(command,findUntil):
    global ser
    
    '''
    1- Reset input and output buffer
    2- Encodes the command and writes in Serial
    '''
    try:
        ser.reset_input_buffer()
        ser.reset_output_buffer()
        ser.write(str.encode(command+'\r\n'))
        findUntil = findUntil.encode()
        '''
        Waits for the Response, and waits untill the specific response is received.
        Checks if Specific response is received then return True else returns False.
        '''
        while True:     
            if ser.inWaiting()>0:
                data = ser.read_until(findUntil)
                data = str(data)
                print(data)
                lastIndexes = data[len(data)-5:]

                if(str(lastIndexes) == "\\r\\n'"):
                    return False
                else:
                    return True
    except:
        print("GSM serial Error, Class : postData, Method : GSM_serialComm")
        print(sys.exc_info()[0])

def toJson():
    global myJson
    lcdPrint("                  ",4,1)
    lcdPrint("Transferring Data",4,1)
    start = time.time()
    
    while(time.time() - start < 5):
            
        try:
            file1 = open("/home/pi/Desktop/Arduinofile1.txt","r")
            serverHitData = 0
            serverHitData = file1.readlines()
            
            if(len(serverHitData)>0):
                serverHitData = [x.strip() for x in serverHitData]
                print(serverHitData)
                v1 = serverHitData[0]
                c1 = serverHitData[1]
                c2 = serverHitData[2]
                c3 = serverHitData[3]
                c4 = serverHitData[4]
                c5 = serverHitData[5]
                obj = MeterData(v1,c1,c2,c3,c4,c5)
                myJson = json.dumps(obj.to_dic())
                return dataHit(myJson)
                break
        except:
            print("file clash")

def dataHit(data):

    commandResponse = GSM_serialComm("At+HTTPPARA=\"CID\",1","OK")
    print("CID PARA ")
    if(commandResponse == True):
        
        commandResponse = GSM_serialComm("AT+HTTPPARA=\"CONTENT\",\"application/json\"","OK")
        commandResponse = GSM_serialComm("AT+HTTPPARA=\"URL\",\""+"http://"+"1921c0ff.ngrok.io/api/values\"","OK")
        print("URL HIT ")
        
        commandResponse = GSM_serialComm("AT+HTTPDATA="+str(len(data))+",120000","DOWNLOAD")
        GSM_serialComm(data,"OK")
        if(commandResponse == True):
                commandResponse = GSM_serialComm("AT+HTTPACTION=1","OK")
                print("HTTP ACTION ")
                if(commandResponse == True):
                    

                    start = time.time()
                    while True:
                        

                        data = ser.readline()
                        data = str(data)
                        print(data)
                        

                        if("200" in data):
                            lcdPrint("                  ",4,1)
                            lcdPrint("Data Posted",4,4)
                            return True
                        
                        
                        if(time.time() - start > 30):
                            lcdPrint("                  ",4,1)
                            lcdPrint("Failed",4,7)
                            time.sleep(2)
                            return False
                else:
                    print("HTTP ACTION Error")
                    return False
        else:
            print("URL Error")
            return False
    else:
        print("HTTP PARA CID Error")
        GSM_serialComm("AT+HTTPTERM","OK")
        GSM_serialComm("AT+SAPBR=0,1","OK")
        return False

class MeterData():
    def __init__(self,v1,c1,c2,c3,c4,c5):
        self.V1 = v1
        self.C1 = c1
        self.C2 = c2
        self.C3 = c3
        self.C4 = c4
        self.C5 = c5
        
    def to_dic(self):
        return{"V1":self.V1, "C1":self.C1,"C2":self.C2,"C3":self.C3,"C4":self.C4,"C5":self.C5}
    
#toJson()
