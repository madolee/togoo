from gtts import gTTS
import os
import sys
import pathlib
input_data = sys.argv[1] if len(sys.argv) > 1 else "안녕하세요"
speed = sys.argv[2] if len(sys.argv) > 2 else "1.0"
if pathlib.Path(input_data).is_file():
    with open(input_data, "r", encoding="utf-8") as f:
        text = f.read()
else:
    text = input_data
tts = gTTS(text=text, lang="ja")
tts.save("/home/matee/output.mp3")
factor = int(float(speed) * 32768)
os.system(f"mpg123 -q -f {factor} /home/matee/output.mp3")
