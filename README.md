# 💪 Complete Personal AI Gym Trainer

![Python](https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-ff4b4b?style=for-the-badge&logo=streamlit)
![Groq](https://img.shields.io/badge/Groq-LLaMA_3.3-orange?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**A fully personalised AI-powered fitness system built with Groq + Streamlit**

🚀 Live Demo → https://beenwwxh5fqsztytds3elg.streamlit.app

---

## 📌 About The Project

The Complete Personal AI Gym Trainer is an end-to-end agentic AI application that creates a fully personalised fitness journey for any individual. Instead of generic workout plans, this app uses 6 specialised AI agents that collaborate together to analyse your profile, design your workouts, plan your nutrition, build your schedule, track your progress and adapt your plan — all automatically!

---

## 🤖 Meet The AI Agent Team

| Agent | Role | What It Does |
|-------|------|-------------|
| 🔍 Fitness Assessor | Assessment Specialist | Analyses BMI, fitness level, health conditions and goals |
| 💪 Workout Designer | Personal Trainer | Builds personalised weekly workout plan with sets and reps |
| 🥗 Nutritionist | Sports Nutritionist | Creates calorie targets, macros and full meal plan |
| 📅 Schedule Coordinator | Lifestyle Coach | Builds complete weekly timetable with timings |
| 📊 Progress Monitor | Analytics Specialist | Tracks and analyses weekly results and patterns |
| 🔄 Adaptive Coach | Adjustment Expert | Modifies plan based on progress data |

---

## 🔄 How It Works
```
User Enters Goals & Profile
           ↓
🔍 Fitness Assessment Agent
   → Analyses BMI, health, fitness level
           ↓
💪 Workout Designer Agent
   → Creates personalised weekly workout plan
           ↓
🥗 Nutrition Agent
   → Builds diet plan with calories and macros
           ↓
📅 Schedule Coordinator Agent
   → Combines everything into weekly timetable
           ↓
📊 Progress Monitor Agent  (Week 2 onwards)
   → Tracks and analyses weekly results
           ↓
🔄 Adjustment Agent  (Week 2 onwards)
   → Modifies plan based on progress
           ↓
✅ Complete Personalised Fitness Journey!
```

---

## ✨ Features

- 🎯 Fully Personalised — Plans based on YOUR goals, body and health conditions
- 🤖 6 AI Agents working as a specialist team
- 📊 Progress Tracking — Log weekly results and get updated plans
- 🥗 Indian-friendly Nutrition — Meal plans with practical food options
- 📥 Download Plans — Save your fitness plan as a text file
- ⚡ Powered by Groq — Super fast AI responses using LLaMA 3.3
- 🆓 100% Free — Built entirely with free tools and APIs

---

## 🛠️ Tech Stack

| Technology | Purpose |
|-----------|---------|
| 🐍 Python 3.11+ | Core language |
| ⚡ Groq API | Free LLM (LLaMA 3.3-70b) |
| 🎨 Streamlit | Frontend UI |
| 🔐 Python Dotenv | API key management |
| ☁️ Streamlit Cloud | Free deployment |

---

## 📁 Project Structure
```
gym-ai-trainer/
├── app.py                ← Main app with all 6 AI agents
├── requirements.txt      ← Python dependencies
├── .env.example          ← Environment variable template
├── .gitignore            ← Protects sensitive files
└── README.md             ← You are here!
```

---

## ⚙️ Setup & Installation

### Step 1 — Clone the Repository
```
git clone https://github.com/Ankitha-pallapu/-gym-ai-trainer.git
cd -gym-ai-trainer
```

### Step 2 — Create Virtual Environment
```
python -m venv venv
```

### Step 3 — Activate Virtual Environment
Windows:
```
venv\Scripts\activate
```
Mac/Linux:
```
source venv/bin/activate
```

### Step 4 — Install Dependencies
```
pip install -r requirements.txt
```

### Step 5 — Get FREE Groq API Key
1. Go to https://console.groq.com
2. Sign up for FREE
3. Go to API Keys → Create new key
4. Copy the key

### Step 6 — Setup Environment Variable
Rename .env.example to .env and paste your key:
```
GROQ_API_KEY=your_actual_key_here
```

### Step 7 — Run the App
```
streamlit run app.py
```

### Step 8 — Open in Browser
```
http://localhost:8501
```

---

## 🚀 Deploy FREE on Streamlit Cloud

1. Go to https://share.streamlit.io
2. Sign in with GitHub
3. Click New App
4. Select this repo and app.py
5. Go to Advanced Settings → Secrets and add:
```
GROQ_API_KEY = "your_groq_key_here"
```
6. Click Deploy! 🎉

---

## ⚠️ Common Issues & Fixes

**Error: AuthenticationError**
→ Check your GROQ_API_KEY in Streamlit secrets

**Error: ModuleNotFoundError**
→ Run pip install -r requirements.txt again

**App is slow**
→ Normal! AI agents take 30-60 seconds to generate the plan

---

## 🧠 Concepts Used

- Agentic AI — Autonomous AI agents that plan and act
- Multi-Agent Systems — Multiple specialised agents collaborating
- ReAct Pattern — Reasoning and Acting loop
- LLM Integration — Connecting agents to large language models
- Sequential Processing — Agents working one after another

---

## 🔮 Future Improvements

- Add voice input support
- Integrate real-time fitness tracker data
- Add workout video demonstrations
- Add long-term progress charts
- Add WhatsApp reminder integration
- Support multiple languages

---

## 📄 License

MIT License

---

⭐ If you found this helpful, give it a star on GitHub! ⭐

Built with ❤️ using Groq LLaMA 3.3 + Streamlit
