import RPi.GPIO as GPIO

import time

GPIO.setwarnings(False)

GPIO.setmode(GPIO.BOARD)

m1=40
m2=38
m3=36
m4=32
irr=13
irm=12
irl=11
irc=29

GPIO.setup(irr,GPIO.IN) #GPGPIO irr -> Left IR out

GPIO.setup(irl,GPIO.IN) #GPGPIO irl -> Right IR out


GPIO.setup(m1,GPIO.OUT) #GPGPIO m1 -> Motor 1 terminal A

GPIO.setup(m2,GPIO.OUT) #GPGPIO m2 -> Motor 1 terminal B


GPIO.setup(m3,GPIO.OUT) #GPGPIO m3 -> Motor Left terminal A

GPIO.setup(m4,GPIO.OUT) #GPGPIO m4 -> Motor Left terminal B


while 1:
    print(GPIO.input(irr) )
    print(GPIO.input(irl) )
    if (GPIO.input(irr)==0 and GPIO.input(irl)==0):
        GPIO.output(m1,0)
        GPIO.output(m2,1)
        GPIO.output(m3,0)
        GPIO.output(m4,1)
    elif (GPIO.input(irr)==1 and GPIO.input(irl)==0):
        GPIO.output(m1,0)
        GPIO.output(m2,1)
        GPIO.output(m3,0)
        GPIO.output(m4,0)
    elif (GPIO.input(irr)==0 and GPIO.input(irl)==1):
        GPIO.output(m1,0)
        GPIO.output(m2,0)
        GPIO.output(m3,0)
        GPIO.output(m4,1)
    
    else:
        GPIO.output(m1,0)
        GPIO.output(m2,0)
        GPIO.output(m3,0)
        GPIO.output(m4,0)

