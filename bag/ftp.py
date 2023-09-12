import ftplib

session = ftplib.FTP()
session.connect('127.0.0.1', 21)  # 두 번째 인자는 port number
session.login("FTP서버_이름", "FTP서버_비밀번호")  # FTP 서버에 접속

uploadfile = open('./파일경로/화난무민.jpg', mode='rb')  # 업로드할 파일 open

session.encoding = 'utf-8'
session.storbinary('STOR ' + '/img/CodingMooMin.jpg', uploadfile)  # 파일 업로드

uploadfile.close()  # 파일 닫기

session.quit()  # 서버 나가기
print('파일전송함')

----------------------------------
import ftplib
ftp = ftplib.FTP("192.168.2.222")
ftp.login("test", "123qwe")
localfile='https://d1ny9casiyy5u5.cloudfront.net/tmp/test.txt'
remotefile='test.txt'
with open(localfile, "rb") as file:
    ftp.storbinary('STOR %s' % remotefile, file)

    ----------------------

import ftplib
ftp = ftplib.FTP("192.168.2.222")
ftp.login("test", "123qwe")
print("Directory: {}".format(ftp.pwd()))
ftp.retrlines("LIST")
ftp.quit()


