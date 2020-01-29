import serial
import RPi.GPIO as GPIO      
import os, time
import sys


    
def netClass():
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
    try:
        ser.reset_input_buffer()
        ser.reset_output_buffer()
        ser.write(str.encode(command+'\r\n'))
        findUntil = findUntil.encode()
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

def HTTP_Req():
    
    commandResponse = GSM_serialComm("AT+SAPBR=3,1,\"Contype\",\"GPRS\"","OK")
    if(commandResponse == True):
        commandResponse = GSM_serialComm("AT+SAPBR=3,1,\"APN\","+"\"internet"+"\"","OK")
        if(commandResponse == True):
            commandResponse = GSM_serialComm("AT+SAPBR=2,1","1,3,")
            if(commandResponse == True):
                commandResponse = GSM_serialComm("AT+SAPBR=1,1","OK")
                if(commandResponse != True):
                    print("Bearer opening error")
                    return False
                else:
                    commandResponse = GSM_serialComm("AT+HTTPINIT","OK")
                    if(commandResponse == True):
                        #return dataHit()
                        return True
                    else:
                        print("HTTP INIT ERROR")
                        return False
            else:
                #return dataHit()
                return True
        else:
            print("sapbr internet Error")
            return False


#netClass()
#GSM_serialComm()
#HTTP_Req()