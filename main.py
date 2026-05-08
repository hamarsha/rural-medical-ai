from fastapi import FastAPI, Form, UploadFile, File
from fastapi.responses import HTMLResponse
from database import SessionLocal, Consultation
from gemma_client import analyze_symptoms, analyze_image

app = FastAPI()

@app.post("/analyze")
async def analyze(
    symptoms: str = Form(...),
    age: int = Form(...),
    gender: str = Form(...),
    bp: str = Form(""),
    pulse: str = Form(""),
    temp: str = Form("")
):
    vitals = {"bp": bp, "pulse": pulse, "temp": temp}
    response = analyze_symptoms(symptoms, age, gender, vitals)

    severity = "MODERATE"
    if "EMERGENCY" in response.upper():
        severity = "EMERGENCY"
    elif "SIMPLE" in response.upper():
        severity = "SIMPLE"

    db = SessionLocal()
    consult = Consultation(
        symptoms=symptoms, age=age, gender=gender,
        bp=bp, pulse=pulse, temp=temp,
        ai_response=response, severity=severity
    )
    db.add(consult)
    db.commit()
    db.close()

    return {"response": response, "severity": severity}

@app.post("/analyze-image")
async def analyze_img(
    file: UploadFile = File(...),
    description: str = Form(...)
):
    image_bytes = await file.read()
    response = analyze_image(image_bytes, description)
    return {"response": response}

@app.get("/")
async def root():
    return HTMLResponse(open("index.html", encoding="utf-8").read())
