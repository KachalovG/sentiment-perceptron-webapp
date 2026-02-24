from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from app.model import load_model, text_to_vector

app = FastAPI()

# подключаем static и templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# загружаем модель один раз при старте
model = load_model()


# -------- Главная страница --------
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/training-info")
def training_info():
    return {
        "errors_per_epoch": model.errors_
    }

# -------- Модель запроса --------
class ReviewRequest(BaseModel):
    text: str


# -------- Предсказание --------
@app.post("/predict")
def predict(review: ReviewRequest):
    vector = text_to_vector(review.text)
    prediction = model.predict(vector)

    return {
        "prediction": int(prediction),
        "label": "Положительный" if prediction == 1 else "Отрицательный"
    }