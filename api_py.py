
import requests 
url = 'http://apis.data.go.kr/1360000/VilageFcstInfoService_2.0/getUltraSrtNcst' 

params ={'serviceKey' : '서비스키', 'pageNo' : '1', 'numOfRows' : '1000', 'dataType' : 'XML', 'base_date' : '20210628', 'base_time' : '0600', 'nx' : '55', 'ny' : '127' } 
response = requests.get(url, params=params) 

print(response.content)


ㅡㅡㅡㅡㅡㅡ
url="https://apis.data.go.kr/1360000/VilageFcstInfoService_2.0/getUltraSrtFcst"

serviceKey="서비스키"#공공데이터포털에서생성된본인의서비스키를복사/붙여넣기
serviceKeyDecoded=unquote(serviceKey,"UTF-8")#공데이터포털에서제공하는서비스키는이미인코딩된상태이므로,디코딩하여사용해야함

now=datetime.now()
today=datetime.today().strftime("%Y%m%d")
y=date.today()-timedelta(days=1)
yesterday=y.strftime("%Y%m%d")
nx=60#위도와경도를x,y좌표로변경
ny=127

ifnow.minute<45:#base_time와base_date구하는함수
ifnow.hour==0:
base_time="2330"
base_date=yesterday
else:
pre_hour=now.hour-1
ifpre_hour<10:
base_time="0"+str(pre_hour)+"30"
else:
base_time=str(pre_hour)+"30"
base_date=today
else:
ifnow.hour<10:
base_time="0"+str(now.hour)+"30"
else:
base_time=str(now.hour)+"30"
base_date=today

ㅡㅡㅡㅡㅡㅡㅡㅡfor  case

queryParams="?"+urlencode({quote_plus("serviceKey"):serviceKeyDecoded,quote_plus("base_date"):base_date,
quote_plus("base_time"):base_time,quote_plus("nx"):nx,quote_plus("ny"):ny,
quote_plus("dataType"):"json",quote_plus("numOfRows"):"60"})#페이지로안나누고한번에받아오기위해numOfRows=60으로설정해주었다


#값요청(웹브라우저서버에서요청-url주소와파라미터)
res=requests.get(url+queryParams,verify=False)#verify=False이거안넣으면에러남ㅜㅜ
items=res.json().get("response").get("body").get("items")#데이터들아이템에저장
#print(items)#테스트

weather_data=dict()

foriteminitems["item"]:
#기온
ifitem["category"]=="T1H":
weather_data["tmp"]=item["fcstValue"]
#습도
ifitem["category"]=="REH":
weather_data["hum"]=item["fcstValue"]
#하늘상태:맑음(1)구름많은(3)흐림(4)
ifitem["category"]=="SKY":
weather_data["sky"]=item["fcstValue"]
#1시간동안강수량
ifitem["category"]=="RN1":
weather_data["rain"]=item["fcstValue"]

print("response:",weather_data)

