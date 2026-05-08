import requests
import base64

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "gemma3:4b"

SYSTEM_PROMPT = """أنت مساعد طبي متخصص للمراكز الصحية في المناطق النائية.
مهمتك مساعدة الممرض على تقييم حالة المريض وتحديد مستوى الخطورة.
يجب أن ترد دائماً باللغة العربية فقط.
يجب أن تنهي ردك دائماً بهذا السطر: SEVERITY: [EMERGENCY/MODERATE/SIMPLE]
EMERGENCY = طارئ يحتاج إحالة فورية
MODERATE = متوسط يحتاج متابعة
SIMPLE = بسيط يمكن علاجه محلياً"""

def analyze_symptoms(symptoms: str, age: int, gender: str, vitals: dict) -> str:
    prompt = f"""Patient Info:
- Age: {age} | Gender: {gender}
- Symptoms: {symptoms}
- Blood Pressure: {vitals.get('bp', 'not measured')}
- Pulse: {vitals.get('pulse', 'not measured')}
- Temperature: {vitals.get('temp', 'not measured')}

Assess this case and recommend next steps."""

    response = requests.post(OLLAMA_URL, json={
        "model": MODEL,
        "system": SYSTEM_PROMPT,
        "prompt": prompt,
        "stream": False
    })
    return response.json()["response"]

def analyze_image(image_bytes: bytes, description: str) -> str:
    img_b64 = base64.b64encode(image_bytes).decode()
    response = requests.post(OLLAMA_URL, json={
        "model": MODEL,
        "prompt": f"Analyze this medical image and describe what you see: {description}",
        "images": [img_b64],
        "stream": False
    })
    return response.json()["response"]