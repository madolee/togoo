import serial
import time

from PyQt5 import QtCore, QtGui, QtWidgets
ser = serial.Serial("COM3", 9600, timeout = 2)
while True:
    text = ser.readline()
 #  valText = text.split()[3]
    print(str(text))