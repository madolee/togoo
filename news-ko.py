import datetime
import requests
from bs4 import BeautifulSoup
import os
import re

# 신문사별 URL 및 요일 코드 매핑
NEWSPAPER_MAP = {
    0: {"name": "조선일보", "url": "https://www.chosun.com/", "code": "m"},  # 월요일
    1: {"name": "동아일보", "url": "https://www.donga.com/", "code": "t"},  # 화요일
    2: {"name": "매일경제", "url": "https://www.mk.co.kr/", "code": "w"},  # 수요일
    3: {"name": "한겨레신문", "url": "https://www.hani.co.kr/", "code": "j"},  # 목요일
    4: {"name": "세계일보", "url": "https://www.segye.com/", "code": "f"},  # 금요일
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
        return unique_articles[:50] # 최대 50개 기사 제목
    except Exception as e:
        return [f"뉴스 수집 중 오류 발생: {e}"]

def main():
    today = datetime.date.today()
    weekday = today.weekday()
    
    if weekday >= 5:
        print("오늘은 주말이므로 뉴스 자동화 작업을 건너뜁니다.")
        return
        
    newspaper_info = NEWSPAPER_MAP.get(weekday)
    if not newspaper_info:
        return
        
    newspaper_name = newspaper_info["name"]
    newspaper_url = newspaper_info["url"]
    file_code = newspaper_info["code"]
    
    print(f"{newspaper_name} 뉴스 수집 시작...")
    articles = get_news_articles(newspaper_url)
    
    # 텍스트 구성 (한글로 저장)
    content_lines = []
    content_lines.append(f"[{newspaper_name} {today.strftime('%Y-%m-%d')} 주요 뉴스 요약]")
    content_lines.append("=" * 50)
    
    for i, title in enumerate(articles):
        content_lines.append(f"{i+1}. {title}")
        content_lines.append(f"   - 해당 기사는 {newspaper_name}의 주요 소식.")
        content_lines.append(f"   - 상세 내용은 {newspaper_name} 공식 홈페이지에서.")
        content_lines.append("")
        
    full_korean_text = "\n".join(content_lines)
    
    # 분량 확보를 위해 필요한 경우 반복 (기존 로직 유지)
    while len(full_korean_text) < 5000:
        full_korean_text += "\n" + full_korean_text[:1000]
    
    # 파일명 생성
    file_date = today.strftime("%m%d")
    output_filename = f"{file_code}day{file_date}"
    output_filepath = os.path.join(OUTPUT_DIR, output_filename)
    
    # 결과 저장 (한글 텍스트 그대로 저장)
    with open(output_filepath, "w", encoding="utf-8") as f:
        f.write(full_korean_text)
        
    print(f"결과가 {output_filepath} 에 한글로 저장되었습니다.")
m_filepath = os.path.join(OUTPUT_DIR, "mday0530")

with open(m_filepath, "w", encoding="utf-8") as f:
    f.write(full_korean_text)

if __name__ == "__main__":
    main()
