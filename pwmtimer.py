import machine
import utime

class PwmTimer:
    def __init__(self, pin_num):
        self.time_pin=machine.Pin(pin_num,mode=machine.Pin.IN,pull=machine.Pin.PULL_DOWN)
        self.st_time=0
        self.pulse=0
        self.time_pin.irq(trigger=machine.Pin.IRQ_RISING|machine.Pin.IRQ_FALLING,handler=self.pulse_start,hard=True)

    def pulse_start(self, p):
        if p.value():
            self.st_time=utime.ticks_us()
        else:
            self.pulse=utime.ticks_us()-self.st_time
            
