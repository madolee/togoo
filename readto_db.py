import pickle
db={}

   print("enter p or g or l or q")
   file=input('file name to read')
   ff=open(file,'r')
ff_list=[]
while True: 
   db(k)=ff.read()
   d=ff.readline()
   if not d:
      break
   ff_list.append(d)
   
   db[k]=d
      with open('db.pickle','rb') as f:
           pickle.dump(db.f)
   
   ff.close()
 
   
   
   
   
   action= input()
   if action=='p' or 'P':
      k=input('enter key')
      d=input('enter data')
      db[k]=d
      with open('db.pickle','rb') as f:
           pickle.dump(db.f)
    elif action=='g' or 'G':
      with open('db.pickle','rb') as f:
      k=input('enter key')
      if not k in db:
         print ('no key')
      else :
         print ('your data %s' %db[k])
    elif  action=='l' or 'L':
        with open('db.pickle','rb') as f:
         print('db contents')
         db=pickle.load(f)
        for k,d in db.items():
         print (k,d)
    elif action=='q' or 'Q':
         print ('bye')
         break
         
         -----------
         아래것은 원본: 화일에서 읽어서 db에 저장하는 것을 짜보려고 한다
         
         -----------------
         import pickle
db={}
while True:
   print("enter p or g or l or q")
   action= input()
   if action=='p' or 'P':
      k=input('enter key')
      d=input('enter data')
      db[k]=d
      with open('db.pickle','rb') as f:
           pickle.dump(db.f)
    elif action=='g' or 'G':
      with open('db.pickle','rb') as f:
      k=input('enter key')
      if not k in db:
         print ('no key')
      else :
         print ('your data %s' %db[k])
    elif  action=='l' or 'L':
        with open('db.pickle','rb') as f:
         print('db contents')
         db=pickle.load(f)
        for k,d in db.items():
         print (k,d)
    elif action=='q' or 'Q':
         print ('bye')
         break
         
         
         
        
    