import RPi.GPIO as GPIO
import time

class R2R_ADC:
    def __init__(self, dynamic_range, compare_time = 0.01, verbose = False):
        self.dynamic_range = dynamic_range
        self.verbose = verbose
        self.compare_time = compare_time
        
        self.bits_gpio = [26, 20, 19, 16, 13, 12, 25, 11]
        self.comp_gpio = 21

        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.bits_gpio, GPIO.OUT, initial = 0)
        GPIO.setup(self.comp_gpio, GPIO.IN)

    def deinit(self):
        GPIO.output(self.bits_gpio, 0)
        GPIO.cleanup()
    
    def number_to_dac(self, value):
        GPIO.output(self.bits_gpio, [int(element) for element in bin(value)[2:].zfill(8)])

    def sequential_counting_adc(self):
        i=0
        while(not GPIO.input(self.comp_gpio) and i<256):
            self.number_to_dac(i)
            i = i + 1
            time.sleep(self.compare_time)
        self.number_to_dac(0)
        return i-1 if i-1>0 else 0

    def get_sc_voltage(self):
        return self.dynamic_range * self.sequential_counting_adc() / 256

    def successive_approximation_adc(self):
        i = 7
        rez = 0
        while (i>=0):
            self.number_to_dac(rez + 2**i)
            time.sleep(self.compare_time)
            rez = rez + (2**i if not GPIO.input(self.comp_gpio) else 0)
            i = i - 1
        self.number_to_dac(0)
        return rez

    def get_sar_voltage(self):
        return self.dynamic_range * self.successive_approximation_adc() / 256

if __name__ == "__main__":
    try:
        adc = R2R_ADC(3.183, 0.01, True)
        while True:
                print("Вольтаж с помощью ПС: ", adc.get_sc_voltage())
                print("Вольтаж с помощью ПП: ", adc.get_sar_voltage())

    finally:
        adc.deinit()
