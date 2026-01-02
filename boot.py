# boot.py -- run on boot-up
# can run arbitrary Python, but best to keep it minimal

import pyb
pyb.main('main.py')
with open("trigger_count.txt", "r+") as f:
    words = len(f.read().split())
    words = words -1

    print('number of trigger ')
    print(words)


    f.write("\n")
    f.write(str(words))
    f.write("\n")
