# 18.144.100.147
#13.124.225.226
import ftplib

session = ftplib.FTP()
session.connect('13.124.225.226', 21)  # 두 번째 인자는 port number
session.login("ftper", "")  # FTP 서버에 접속

uploadfile = open('d:\tgo\t2.c', mode='rb')  # 업로드할 파일 open

session.encoding = 'utf-8'
session.storbinary('STOR ' + '/img/CodingMooMin.jpg', uploadfile)  # 파일 업로드

uploadfile.close()  # 파일 닫기

session.quit()  # 서버 나가기
print('파일전송함')
