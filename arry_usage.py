
a = [1,"aa",3,4,5]
b = ( 1, "aa", [3, 4, 5], 6, 7)
print b[2] > [3,4,5]
print b[2][0] > 3

a = [3, b, 'aaa']
print a
[3, (1, 'aa', [3, 4, 5], 6, 7), 'aaa']
b[2][0]='test'
print a
[3, (1, 'aa', ['test', 4, 5], 6, 7), 'aaa']
A.append(obj)  > 배열 민뒤요소로 obj를 추가
A+B
배열 2개를 연결 샐운 배열을 리턴 (동일 LIST &TUPLE TYPE)

A *i
배열 A를 i회 반복하여 새로운 배열 리턴 *= 연산자 사용가능
A.insert(index,obj)	index로 지정한 위치에 새로운 원소로 obj를 삽입하고 나머지는 우측으로 이동시킵니다. None type.
del A[index]		index로 지정한 위치의 원소를 제거하고 나머지를 좌측으로 이동시킵니다.
del A[i:j]와 같이 범위를 지정해서 삭제할 수도 있습니다.
A.pop(index)		index로 지정한 위치의 원소를 삭제하며 리턴하고 나머지를 좌측으로 이동 시킵니다.
>>> a[1, 2, 3, 4, 9, 8, 7]
>>> print a.pop(3)4
>>> a[1, 2, 3, 9, 8, 7]
>>> a.remove(9)
>>> a[1, 2, 3, 8, 7]
A.remove(obj)		배열에서 obj로 지정한 내용과 동일한 첫 항목을 찾아 삭제하고 나머지를 좌측으로 이동시킵니다.  None type.
A.reverse()		배열의 순서를 뒤집습니다. A = A[::-1]과 동일한 효과.  None type.
A.sort()			배열을 오름차순으로 정렬 합니다. 내림차순 정렬은 t.sort(reverse=True) 로 수행합니다.  None type.
A.index(obj)		배열에서 obj로 지정한 내용과 동일한 첫 항목을 찾아 그 인덱스를 리턴 합니다. 찾지 못하면 오류 출력.
A.count(obj)		배열에서 obj로 지정한 내용과 동일한 항목을 찾아 그 개수를 리턴 합니다.len(A)			배열의 항목 개수 리턴
range(i, j)		i 부터 j 까지(j는 제외)의 정수 등을 list 타입으로 리턴 합니다.
range(j)는 range(0, j)의 의미로 사용합니다.
range(i,j,k) 형태로도 사용할 수 있습니다.
A[i:j:k]		배열의 i 위치 부터 j위치까지(j위치는 제외. 직전 위치의 항목까지만) k만큼씩 움직이며 각 원소를 추출하여 새로운 배열을 리턴 합니다. k가 음수면 역방향 진행을 의미 합니다. i를 생략하면 맨앞이란 의미이고, j를 생략하면 i의 반대편 맨끝을 의미하고 k를 생략하면 1을 의미 합니다. 스트링에 대한 처리와 유사 합니다.
''.join(A)			배열 A의 모든 원소를 하나의 스트링으로 합쳐서 리턴합니다. 단, 배열의 모든 원소가 스트링일때만 가능하고 다른 타입이 섞여있으면 오류를 발생시킵니다. join 앞에 널 스트링이 아닌 값을 지정하면 해당 스트링으로 각 항목들을 붙인다. join 앞의 스트링이 연결자 역할을 합니다.
>>> a = ('a','b','c')
>>> ''.join(a)'abc'
>>> '=='.join(a)'a==b==c'
a.split('sep')	스트링 a를 sep 기준으로 분리한 리스트를 리턴 합니다. 'sep'를 생략하면 White space를 제외한 단어들만으로 리스트를 생성 합니다.
list(a), tuple(a)	스트링 a에 있는 모든 문자를 각각 분리한 list 또는 tuple을 리턴 합니다. list(), tuple()는 빈 배열 리턴.
obj in A			obj로 지정한 항목이 배열에 존재하면 True를 리턴 합니다.
sum(A)			배열 A의 모든 항목을 더한 결과를 리턴 합니다. 단, 모든 항목이 숫자 항목이어야 합니다.
max(A), min(A)	배열중에서 가장 큰, 가장 작은 항목을 리턴 합니다.
all(A)			배열내 모든 원소가 True이면 True 리턴
any(A)			배열 A가 빈 배열이 아니면 Truedivmod(a, b)		a를 b로 나눈 몫과 나머지로 구성된 tuple을 리턴 합니다.
>>> print divmod(10,3)(3, 1)
>>> type(divmod(10,3))<type
'tuple'>zip(A, B,...)		인수로 지정된 배열 또는 스트링(문자가 개별 항목으로 취급됨)의 각 원소들을 원소개수가 가장 작은 것을 기준으로 동일 인덱스로 묶어 새로운 배열을 리턴 합니다.
>>> zip([1,2,3],('a','b','c'),['qqq','rrr'],"222222")[(1, 'a', 'qqq', '2'), (2, 'b', 'rrr', '2')]

https://yaraba.tistory.com/1225
배열 마스타






a = np.array([1, 3, 5, 7])

np.savetxt('test1.txt', a, fmt='%d')

a2 = np.loadtxt('test1.txt', dtype=int)
print(a == a2)


# var = tim[24]
#

# //While True:
#
# for (i;i<=23;i++){
# if  serial.readable(){
# tim[i]=serial.read()}}
#
# try:
#
# ff=open ("d:/pyson.txt","a")
# for line in range(1,24):
# ff.write(f{tim[line]})
# ff.write(￦n)
# time.sleep(3600)
# })
#
# except FileNotFoundError:{
# print("file not found")}
#
# //file.write(f"{line}번짜줄.\n")
#
#
# ________
# #include random
#
#
#
# val=random(1,100);
#
# serial.begin();
# serial.write(val);
# print(" val= ",val);


#
# ff.seek(0,0)
# rr=ff.read()
#
# ff.seek(0,0)
# rls=ff.readlines()
#
# ff.seek(0,0)
# rl=ff.readlindd()
#
#
# while(true):
# contents.append(file.readline())
# if (file.readlind()==null) break;
#
#
