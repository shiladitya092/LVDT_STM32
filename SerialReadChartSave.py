import datetime as dt
import time
from typing import List, Any
import csv

import matplotlib.pyplot as plt
import matplotlib.animation as animation
#import tmp102
import serial
import threading

#Serial Setup
Port="COM7"
Baudrate=115200
start_time = int(time.time())
firsttimeheader=False


# Create figure for plotting
fig = plt.figure()
ax = fig.add_subplot(1, 1, 1)
xs: list[Any] = []
ys = []



# initialize serial port
ser = serial.Serial()
ser.port = Port # Arduino serial port
ser.baudrate = Baudrate
ser.timeout = 10  # specify timeout when using readline()
ser.open()



# Initialize communication with TMP102
# tmp102.init()

# This function is called periodically from FuncAnimation
def animate(i, xs, ys):
    global firsttimeheader
    line = ser.readline()  # ascii
    line_as_list = line.split(b',')
    num = int(line_as_list[0])
    # Read temperature (Celsius) from TMP102
    temp_c =num # round(tmp102.read_temp(), 2)
    time=dt.datetime.now().strftime('%H:%M:%S')

    # Add x and y to lists
    xs.append(time)
    ys.append(temp_c)

    # Limit x and y lists to 20 items
    xs = xs[-20:]
    ys = ys[-20:]

    # Draw x and y lists
    ax.clear()
    ax.set_ylim(0, 40)
    ax.plot(xs, ys)

    # Format plot
    plt.xticks(rotation=45, ha='right')
   # plt.subplots_adjust(bottom=0.30)
    plt.title('value over Time')
    plt.ylabel('value')
   # plt.show()
    with open('SensorValues_{}.csv'.format(start_time), 'a', encoding='UTF8',newline="") as f:
        writer = csv.writer(f)
        if not firsttimeheader:
            firsttimeheader = True
            writer.writerow(['Time', 'Value'])
        print(time,temp_c)
        writer.writerow([time,temp_c])
       # writer.writerow([time,110])
# def main():
#     while 1:
#         print("A")
#         time.sleep(1)


# Set up plot to call animate() function periodically
ani = animation.FuncAnimation(fig, animate, fargs=(xs, ys), interval=1000)
plt.show()
# x=threading.Thread(target=main(),args=(1,), daemon=True)
# x.start()






    # print (xs[xs.count()])
