import pymysql

juso_db = pymysql.connect(
    user='admin',
    passwd='Mynewpass1!',
    host='db18.cqd49zzw831d.ap-northeast-2.rds.amazonaws.com',
    db='gnu',
    charset='utf8'
)
cursor = juso_db.cursor(pymysql.cursors.DictCursor)
sql = "use gnu;"
sql = "SELECT *  FROM member;"
cursor.execute(sql)
result = cursor.fetchall()
#cursor.commit()    - neet to replase fetchall
print (result)
print ('\n')

#-------AND
while true:
action a=input("action?")
if a==="i" or "I" :
Key=input("key")
address=input("content")
sel="insert member valuew ("","+"Key"","","+"address"");
cursor.execute(sql)
cursor.fetchall()


elif a==="g" or "G"
elif a==="l" or "L"
elif a==="q" or "Q"
break:




result = cursor.fetchall()
print (result)
print ('\n')




#INSERT INTO member VALUES (1,"matee", "1234", "dodang24","01027249865");

#seq,id varchar(20),pw varchar(20),address varchar(50),tell varchar(50),)

# 줄 바꾸어서 표현하는 이슈발생

# db = pymysql.connect(host='localhost', port=3306, user='root', passwd='mypass1!', db='mysql', charset='utf8')
# cursor = db.cursor()
#
# db.close()
#

ㅡㅡㅡㅡㅡㅡㅡㅡ

# import pickle
# db = {}
# while True:
#     print('Enter P to [P]ut, G to [G]et or L to [L]ist')
#     print('Or enter Q to [Q]uit')
#     action = input()
#     if action == 'P':
#         k = input('Enter key: ')
#         d = input('Enter data: ')
#         db[k] = d
#         with open('db.pickle', 'wb') as f:
#             pickle.dump(db, f)

#     elif action == 'G':

#         with open('db.pickle', 'rb') as f:
#             db = pickle.load(f)
#         k = input('Enter key: ')
#         if not k in db:
#             print('No such key')
#         else:
#             print('Your data: %s' % db[k])
#     elif action == 'L':

#         with open('db.pickle', 'rb') as f:
#             print('DB contents:')
#             db = pickle.load(f)
#         for k, d in db.items():
#             print(k,d)

#     elif action == 'Q':
#         print('Bye')
#         break





