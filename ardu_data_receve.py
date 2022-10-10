
import serial
#import time

# 'COM3' 부분에 환경에 맞는 포트 입력
ser = serial.Serial('COM3', 9600)

while True:
    if ser.readable():
        val = ser.read()
 #         print("data receved")
          print(val)

# try:
#     ff = open("d:/pyson.txt", "a")
#          ff.write(val)
#          ff.write(￦n)
#
#
#
#
#
#
#
#
#         ff=open ("d:/pyson.txt","a")
# for line in range(1,24):
# ff.write(f{tim[line]})
# ff.write(￦n)
# time.sleep(3600)
# })
#
#
#
#
#
#
# #   if val == '1':
# #       val = val.encode('utf-8')
# #       ser.write(val)
#
#       # #     time.sleep(10)
#       #
#       #   elif val == '0':
#       #       val = val.encode('utf-8')
#       #       ser.write(val)
#       #       print("LED TURNED OFF")
#       #  #    time.sleep(0.5)
