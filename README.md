# 🏥 Rural Medical AI Assistant

An offline-first medical assistant for rural health clinics, powered by **Gemma 4** running locally via Ollama. Designed for areas with no internet connectivity, helping nurses assess patients and determine urgency levels.

## 🌍 The Problem

In rural areas across Jordan and the Middle East, health clinics often have:
- No doctor on-site — only a nurse
- Unreliable or no internet connection
- Patients traveling hours to reach a hospital

## 💡 The Solution

A local AI assistant that runs **100% offline** on a standard laptop, giving nurses an intelligent second opinion for patient assessment.

## ✨ Features

- 🔍 Symptom analysis with urgency classification (Emergency / Moderate / Simple)
- 🖼️ Medical image analysis (wounds, rashes, injuries)
- 📋 Patient consultation history
- 🌐 Full Arabic language support
- 💾 Local encrypted database — no data leaves the device
- ⚡ Works without internet — powered by Gemma 4 via Ollama

## 🛠️ Tech Stack

- **AI Model**: Gemma 4 (4B/12B) via Ollama
- **Backend**: Python + FastAPI
- **Database**: SQLite via SQLAlchemy
- **Frontend**: HTML + CSS + JavaScript (Arabic RTL)
- **Image Processing**: Pillow

## 🚀 Getting Started

### Requirements
- Python 3.11+
- Ollama installed
- 8GB+ RAM (16GB recommended for 12B model)

### Installation

1. Clone the repository
git clone https://github.com/your-username/rural-medical-ai.git
cd rural-medical-ai

2. Pull Gemma 4 model
ollama pull gemma3:4b

3. Create virtual environment
python -m venv venv
venv\Scripts\activate

4. Install dependencies
pip install fastapi uvicorn python-multipart requests pillow sqlalchemy

5. Run the application
ollama serve
uvicorn main:app --reload --port 8000

6. Open in browser
http://localhost:8000

## 📁 Project Structure
rural-medical-ai/
├── main.py          # FastAPI backend
├── gemma_client.py  # Ollama/Gemma 4 integration
├── database.py      # SQLite database models
├── index.html       # Arabic web interface
└── README.md

## 🏆 Submission

Built for the **Gemma 4 Impact Challenge** on Kaggle.
- Track: Health & Sciences
- Special Tech: Ollama

## ⚠️ Disclaimer

This tool is designed to assist healthcare workers, not replace medical professionals. Always consult a qualified doctor for medical decisions.

## 📄 License

MIT License