import pickle
db = {}

#open("c:\soke\inpu.txt", 'rt', encoding='UTF8', errors='ignore')
print('Welcome to the simplest key-value database')
while True:
    print('What do you want to do?')
    print('Enter P to [P]ut, G to [G]et or L to [L]ist')
    print('Or enter Q to [Q]uit')
    action = input()
    if action == 'P':
        k = input('Enter key: ')
        d = input('Enter data: ')
        db[k] = d

        with open('db.pickle', 'wb') as f:
            pickle.dump(db, f)
    elif action == 'G':

        with open('db.pickle', 'rb') as f:
            db = pickle.load(f)
        k = input('Enter key: ')
        if not k in db:
            print('No such key')
        else:
            print('Your data: %s' % db[k])
    elif action == 'L':

        with open('db.pickle', 'rb') as f:
            db = pickle.load(f)
        print('DB contents:')
        print(db)
    elif action == 'Q':
        with open('db.pickle', 'wb') as f:
            pickle.dump(db, f)
        print('Bye')
        break
#
# --------------------# 딕셔너리를 파일로 저장
# with open('db.pickle', 'wb') as f:
#     pickle.dump(db, f)
#
# # 파일에서 딕셔너리 읽어오기
# with open('db.pickle', 'rb') as f:
#     db = pickle.load(f)


