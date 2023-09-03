
import time
#
# while True:
#     a=int(input("number"))
ff = open('./inpu.txt', 'w')
data="hello"
for i in range(1,5):

  print("hello")
  time.sleep(5)
  ff.write(data+\n)
ff.close()