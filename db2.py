
import pickle
db = {}
while True:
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
            print('DB contents:')
            db = pickle.load(f)
        for k, d in db.items():
            print(k,d)

    elif action == 'Q':
    #     with open('db.pickle', 'wb') as f:
    #         pickle.dump(db, f)
        print('Bye')
        break
















#
# db = {}
#
# # 딕셔너리에 데이터 추가
# db['key1'] = 'value1'
# db['key2'] = 'value2'
#
# # 딕셔너리를 파일로 저장
# with open('db.pickle', 'wb') as f:
#     pickle.dump(db, f)
#
# # 파일에서 딕셔너리 읽어오기
# with open('db.pickle', 'rb') as f:
#     db = pickle.load(f)