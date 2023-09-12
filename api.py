
import requests 
url = 'http://apis.data.go.kr/1360000/VilageFcstInfoService_2.0/getUltraSrtNcst' 

params ={'serviceKey' : '서비스키', 'pageNo' : '1', 'numOfRows' : '1000', 'dataType' : 'XML', 'base_date' : '20210628', 'base_time' : '0600', 'nx' : '55', 'ny' : '127' } 
response = requests.get(url, params=params) 

print(response.content)


ㅡㅡㅡㅡㅡㅡ
url = "https://apis.data.go.kr/1360000/VilageFcstInfoService_2.0/getUltraSrtFcst"

    serviceKey = "서비스키" # 공공데이터 포털에서 생성된 본인의 서비스 키를 복사 / 붙여넣기
    serviceKeyDecoded = unquote(serviceKey, "UTF-8") # 공데이터 포털에서 제공하는 서비스키는 이미 인코딩된 상태이므로, 디코딩하여 사용해야 함

    now = datetime.now()
    today = datetime.today().strftime("%Y%m%d")
    y = date.today() - timedelta(days=1)
    yesterday = y.strftime("%Y%m%d")
    nx = 60 # 위도와 경도를 x,y좌표로 변경
    ny = 127
    
        if now.minute<45: # base_time와 base_date 구하는 함수
        if now.hour==0:
            base_time = "2330"
            base_date = yesterday
        else:
            pre_hour = now.hour-1
            if pre_hour<10:
                base_time = "0" + str(pre_hour) + "30"
            else:
                base_time = str(pre_hour) + "30"
            base_date = today
    else:
        if now.hour < 10:
            base_time = "0" + str(now.hour) + "30"
        else:
            base_time = str(now.hour) + "30"
        base_date = today

ㅡㅡㅡㅡㅡㅡㅡㅡfor  case

queryParams = "?" + urlencode({ quote_plus("serviceKey") : serviceKeyDecoded, quote_plus("base_date") : base_date,
                                    quote_plus("base_time") : base_time, quote_plus("nx") : nx, quote_plus("ny") : ny,
                                    quote_plus("dataType") : "json", quote_plus("numOfRows") : "60"}) #페이지로 안나누고 한번에 받아오기 위해 numOfRows=60으로 설정해주었다
                                   

    # 값 요청 (웹 브라우저 서버에서 요청 - url주소와 파라미터)
    res = requests.get(url + queryParams, verify=False) # verify=False이거 안 넣으면 에러남ㅜㅜ
    items = res.json().get("response").get("body").get("items") #데이터들 아이템에 저장
    #print(items)# 테스트

    weather_data = dict()

    for item in items["item"]:
        # 기온
        if item["category"] == "T1H":
            weather_data["tmp"] = item["fcstValue"]
        # 습도
        if item["category"] == "REH":
            weather_data["hum"] = item["fcstValue"]
        # 하늘상태: 맑음(1) 구름많은(3) 흐림(4)
        if item["category"] == "SKY":
            weather_data["sky"] = item["fcstValue"]
        # 1시간 동안 강수량
        if item["category"] == "RN1":
            weather_data["rain"] = item["fcstValue"]

    print("response: ", weather_data)






ㅡㅡㅡㅡㅡㅡㅡㅡㅡ
RSdKP2O8BVN%2BcjhuH%2BTnWlpkk%2F1COGImHqF9uoINpMEHu%2BOu6vL1VijLD3tsn7MnUjGQyfrhkeSWouWI4Znccg%3D%3D