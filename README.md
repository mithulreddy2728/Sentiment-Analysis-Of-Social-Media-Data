# 🚀 Social Media Sentiment Analysis System

## 📌 Overview

A full-stack application that analyzes social media text and classifies sentiment using NLP models, with real-time visualization.

## 🧠 Features

* Sentiment analysis (Positive / Negative / Neutral)
* Transformer-based NLP model (HuggingFace)
* REST API using FastAPI
* Interactive dashboard (React + Tailwind)
* Real-time data visualization

## 🏗️ Tech Stack

* **Backend:** FastAPI, Python, Transformers
* **Frontend:** React, TypeScript, Tailwind
* **Database:** (optional: MongoDB)

## ⚙️ Setup Instructions

### Backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## 📊 Example API

`GET /analyze?text=I love this`

Response:

```json
{
  "label": "POSITIVE",
  "score": 0.99
}
```

## 💡 Future Enhancements

* Real-time Twitter/Reddit integration
* Emotion detection
* Trend analytics dashboard

---

## 👨‍💻 Author

Mithilesh Reddy
