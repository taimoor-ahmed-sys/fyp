import serial
import time, sys
global line
line = ""
global file1
global values
global data
data = ""
def readArduino():
    global line
    global file1
    global values
    global data
    
    ser = serial.Serial('/dev/ttyACM0', 9600)
    ser.reset_input_buffer()
    ser.reset_output_buffer()
    ser.flushInput()
    ser.flushOutput()
    while 1:
        if(ser.in_waiting >0):
            byteData = ser.read_until("end@".encode())
            line = str(byteData.decode())
            data += line
            data = line.split(',')
            file1=open("/home/pi/Desktop/Arduinofile1.txt","w").close()
            file1=open("/home/pi/Desktop/Arduinofile1.txt","a+")
            lenght = len(data)-1
            for x in range(lenght):
                #print(x)
                a = data[x][3:len(data[x])]
                file1.write(str(a)+"\n")
            
            file1.close()
            #string = line
            #print(line[0:6])

#readArduino()
