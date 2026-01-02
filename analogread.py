import pyb

adc1 = pyb.ADC('X21')

def test(x):
	while True:
		value = adc1.read()
		if value >= x:
			print("yes", value)