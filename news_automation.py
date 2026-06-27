import datetime
import requests
from bs4 import BeautifulSoup
import os

# 신문사별 URL 및 요일 코드 매핑한겨레X
NEWSPAPER_MAP = {
    0: {"name": "동아일보", "url": "https://www.joongang.co.kr/", "code": "m"},  # 월요일
    1: {"name": "동아일보", "url": "https://www.donga.com/", "code": "t"},  # 화요일
    2: {"name": "동아일보", "url": "https://www.donga.com/", "code": "w"},  # 수요일
    3: {"name": "동아신문", "url": "https://www.donga.com/", "code": "j"},  # 목요일
    4: {"name": "동아실보", "url": "https://www.donga.com/", "code": "f"},  # 금요일
}

OUTPUT_DIR = "/home/matee/y26"

def get_news_articles(newspaper_url):
    """주어진 신문사 URL에서 주요 기사 텍스트를 추출합니다."""
    try:
        response = requests.get(newspaper_url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        articles = []
        # 각 신문사별 주요 기사 추출
        selectors = [
            'h2 a', 'h3 a', 'h4 a', '.tit a', '.title a', '.news_title a', '.art_tit a'
        ]
        for selector in selectors:
            for a_tag in soup.select(selector):
                title = a_tag.get_text(strip=True)
                if len(title) > 10: # 너무 짧은 제목 제외
                    articles.append(title)
        # 중복 제거 및 최대 개수 제한
        unique_articles = list(dict.fromkeys(articles))
        return unique_articles[:30] # 최대 50개 기사 제목
    except Exception as e:
        return [f"뉴스 수집 중 오류 발생: {e}"]

def main():
    today = datetime.date.today()
    weekday = today.weekday()
    
    newspaper_info = NEWSPAPER_MAP.get(weekday)
    if not newspaper_info:
        print(f"오늘은 요일 코드 {weekday}입니다. 매핑된 신문사가 없습니다.")
        return
        
    newspaper_name = newspaper_info["name"]
    newspaper_url = newspaper_info["url"]
    file_code = newspaper_info["code"]
    
    print(f"{newspaper_name} 뉴스 수집 시작...")
    articles = get_news_articles(newspaper_url)
    
    content_lines = []
    content_lines.append(f"[{newspaper_name} {today.strftime('%Y-%m-%d')} 주요 뉴스 요약]")
   # content_lines.append("r" * 10)
    
    if not articles or "오류 발생" in articles[0]:
        content_lines.append("뉴스를 가져오지 못했습니다.")
    else:
        for i, title in enumerate(articles):
            content_lines.append(f"{i+1}. {title}")
            content_lines.append(f"   - {newspaper_name}의 주요 소식")
            content_lines.append("")
            
    full_korean_text = "\n".join(content_lines)
    
    # 분량 확보 (약 3000자 이상)
    while len(full_korean_text) < 3000:
        full_korean_text += "\n" + full_korean_text[:1000]
    
    # 1. 기존 파일명 규칙 유지 (예: fday0605)
    file_date = today.strftime("%m%d")
    original_filename = f"{file_code}day{file_date}"
    original_filepath = os.path.join(OUTPUT_DIR, original_filename)
    
    # 2. 별도 저장 파일명 (day.txt로 고정)
    txt_filename = "day.txt"
    txt_filepath = os.path.join(OUTPUT_DIR, txt_filename)
    
    # 결과 저장 (한글 원문)
    with open(original_filepath, "w", encoding="utf-8") as f:
        f.write(full_korean_text)
    print(f"기존 규칙 파일 저장 완료: {original_filepath}")
    
    with open(txt_filepath, "w", encoding="utf-8") as f:
        f.write(full_korean_text)
    print(f"별도 텍스트 파일 저장 완료: {txt_filepath}")

if __name__ == "__main__":
    main()
