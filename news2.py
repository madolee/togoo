#!/usr/bin/env python3


import feedparser

import time

from flask import Flask


RSS_URL = "http://www.aljazeera.com/xml/rss/all.xml"


latest_news = []


app = Flask(__name__)


@app.route("/")

def index():

    html = "<meta charset='utf-8'>"

    html += "<h2>실시간 뉴스</h2><ul>"

    for item in latest_news:

        html += f"<li>{item}</li>"

    html += "</ul>"

    return html


def update_news():

    global latest_news


    feed = feedparser.parse(RSS_URL)


    news = []

    for entry in feed.entries[:40]:

        news.append(entry.title)


    latest_news = news


try: with open("/dev/tty1", "w") as tty: tty.write("\033[2J\033[H") 

tty.write("실시간 뉴스\n\n")

for n in news[:10]: tty.write(n + "\n") with open("iiya", "a", encoding="utf-8") as f: for n in news: f.write(n + "\n") f.write("\n") 

except Exception as e: print("TTY 출력 실패:", e)

​

if __name__ == "__main__":

    import threading


    def worker():

        while True:

            update_news()

            time.sleep(600)


    threading.Thread(target=worker, daemon=True).start()


    app.run(host="0.0.0.0", port=5500)


