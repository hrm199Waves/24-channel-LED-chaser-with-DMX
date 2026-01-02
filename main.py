import pyb, ure, os
from time import sleep
from pwm import ledpwm

#=LED=Setup===============================================================================
#Each array of LEDs can have their own frequency bar P18 which is LED 3 Red which is fixed

RedF = 55
GreenF = 111
BlueF = 444

# original frequencies = R 42, G 84 and B 432

# This initialises all the pins by setting all the frequencies. The pwm Library makes sure
# the right commands go to the right pins. Note that most of the pins share each others
# clocks and 'P18' has a fixed frequency so setting the frequency has no effect but has to
# be there to not break the class assignment!

LED = {
0:{
  'R':ledpwm('Y8',12,2,RedF),
  'G':ledpwm('Y1',8,1,GreenF),
  'B':ledpwm('Y3',10,1,BlueF)
},
1:{
  'R':ledpwm('Y4',11,1,RedF),
  'G':ledpwm('Y6',1,1,GreenF), #inv
  'B':ledpwm('X9',4,1,BlueF)
},
2:{
  'R':ledpwm('Y7',12,1,RedF),
  'G':ledpwm('Y2',8,2,GreenF),
  'B':ledpwm('X10',4,2,BlueF)
},
3:{
  'R':ledpwm('P18',2,1,RedF),
  'G':ledpwm('Y12',1,3,GreenF),
  'B':ledpwm('X17',2,2,BlueF)
},
4:{
  'R':ledpwm('X2',5,2,RedF),
  'G':ledpwm('X3',9,1,GreenF),
  'B':ledpwm('Y10',2,4,BlueF)
},
5:{
  'R':ledpwm('X4',5,4,RedF),
  'G':ledpwm('X6',0,0,GreenF),
  'B':ledpwm('X8',14,1,BlueF)
},
6:{
  'R':ledpwm('X7',13,1,RedF),
  'G':ledpwm('X5',0,0,GreenF),
  'B':ledpwm('Y9',2,3,BlueF)
},
7:{
'R':ledpwm('X1',5,1,RedF),
'G':ledpwm('Y11',1,2,GreenF), #inv
'B':ledpwm('LED_YELLOW',2,1,BlueF) #inv
}
}




def clear():
  for led in LED:
    for pin in LED[led]:
      LED[led][pin].pwm(0)

clear()

def writeRG(stepstring):
    colors = ['R','G']

    for i, col in enumerate(colors):
        for n in range(8):
            val = int(stepstring[n+(i*8)]) # value is pin number plus color number * 8
            val *= 10
            if val == 90: val = 100
            #val = 100 - val
            LED[n][col].pwm(val)

def writeB(stepstring):
    if len(stepstring) == 24:
        for i, n in enumerate(stepstring[16:]):
            val = int(n)
            val *= 10
            if val == 90: val = 100
            #val = 100 - val
            dimmer.target[i] = val

def strIsInt(string):
    try:
      int(string)
      return True
    except:
      return False

class Bdimmer():
    def __init__(self):
        self.pinval = [100] * 8
        self.target = [100] * 8
        self.rate = [0] * 8
        self.timer = [pyb.micros()] * 8



    def poll(self):

        for i, pin in enumerate(self.pinval):

            if pyb.elapsed_micros(self.timer[i]) > self.rate[i]:
                if pin > self.target[i]:
                    self.pinval[i] -= 1
                elif pin < self.target[i]:
                    self.pinval[i] += 1

                LED[i]['B'].pwm(self.pinval[i])

                self.timer[i] = pyb.micros()

if __name__ == "__main__":


    onloop = False
    loopcount = 0
    loop = 0

    delay_time = 200700
    start = pyb.micros()
    dimmerst =  pyb.micros()
    dimmer = Bdimmer()
    dimmer.rate = [5000, 5000, 5000, 5000, 5000 , 5000, 5000, 5000]
    i = 1

    while True:
        with open('s.txt') as f:
            for line in f:

                while pyb.elapsed_micros(start) <= delay_time:
                    if pyb.elapsed_micros(dimmerst) > 100:
                        dimmer.poll()
                        dimmerst =  pyb.micros()

                step = line.replace(' ','')[:-1]
                i += 1

                if step[:3] == "seq":
                    print(step)

                elif step[:6] == "delay=":
                    delay_time = int(step[6:])

                elif len(step)==0:
                    pass

                elif strIsInt(step[0]):
                    print(i,step)
                    writeRG(step)
                    writeB(step)
                    start = pyb.micros()
            sleep(60)
        clear()
