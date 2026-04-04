from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from spam import check_spam
import uvicorn

# FastAPI 기반 웹 앱 생성
app = FastAPI(title="SpamCheck Web")

# 정적 파일 설정
app.mount("/static", StaticFiles(directory="static"), name="static")

# 메인 페이지 처리
@app.get("/", response_class=HTMLResponse)
def home():
    with open("static/index.html", encoding="utf-8") as f:
        return f.read()

# 스팸 분류 API
@app.post("/classify")
async def classify(request: Request):
    payload = await request.json()
    text = payload["text"]
    label, score = check_spam(text)
    return {
        "label": label, 
        "score": score
    }

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)