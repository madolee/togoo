import  numpy  as  np
nr=np.full([1000,1000,1000],1)
#np.save('ntx',nn)
cnt=1
for  i in range (1,1000):
  for j in range (1,1000):
    for k in range ( 1,1000):
        nr[i][j][k]=cnt
        cnt +=1

np.save('ntx',nr)
print(nr[1000][1000][1000])

#ld=np.load('ntx.npy')
#print(ld)
