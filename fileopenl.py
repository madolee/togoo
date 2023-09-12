import time
A=0
while True:
#   client_socket.send(message.encode())
  A=A+1
  print ("echo do now sleep",A)
  time.sleep(3600)

# try:
#   ff=open ("my.txt","a")
#   ff.write(matrix)
#   ff.close()
#
# except FileNotFoundError:{
#  print("file not found")}
# ----------------------------------------
# import numpy as np
#
# a = np.array([1, 3, 5, 7])
#
# np.save('test3.npy', a)
#
# a2 = np.load('test3.npy')
# print(a == a2)
#
#
# true  true  true
# ----------------------------------
# #np.savetxt('my.txt',matrix)
#
# import pickle
# my_dict={'name':"harry",'age':21,'friends':['hon','hermion']}
# with open('my_dict.pk1','wb') as f: pickle.dump(my_dict,f)
# with open('my_dict.pk1','wb') as f: loaded_dict=pickle.load(f)
# print(loaded_dict)
# >>{'name':"harry",'age':21,'friends':['hon','hermion']}
#
# np.savetxt('my.txt',x)
# imsi=np.loadtxt('my.txt')
# print(imsi)
# imsi2=n.loadtxt('my.txt',delimiter=',')   > 분리기호 , 넣기
