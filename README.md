# 💪 Complete Personal AI Gym Trainer

A fully personalised AI-powered fitness system built with **CrewAI + Groq + Streamlit**

---

## 🤖 AI Agents Inside:
- 🔍 Fitness Assessor — Analyses your profile & BMI
- 💪 Workout Designer — Builds your weekly workout plan
- 🥗 Nutritionist — Creates your diet & meal plan
- 📅 Schedule Coordinator — Builds your weekly timetable
- 📊 Progress Monitor — Analyses your weekly progress
- 🔄 Adaptive Coach — Adjusts your plan based on results

---

## 🚀 Setup & Run Steps

### Step 1 — Install Python
Make sure Python 3.10 or above is installed.
Check: `python --version`

### Step 2 — Create Virtual Environment
```bash
python -m venv venv
```

### Step 3 — Activate Virtual Environment
Windows:
```bash
venv\Scripts\activate
```
Mac/Linux:
```bash
source venv/bin/activate
```

### Step 4 — Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 5 — Get FREE Groq API Key
1. Go to https://console.groq.com
2. Sign up for free
3. Go to API Keys → Create new key
4. Copy the key

### Step 6 — Setup Environment Variable
1. Copy `.env.example` and rename it to `.env`
2. Open `.env` and paste your key:
```
GROQ_API_KEY=your_actual_key_here
```

### Step 7 — Run the App
```bash
streamlit run app.py
```

### Step 8 — Open in Browser
Your app will open at: http://localhost:8501

---

## 📁 Project Structure
```
gym-ai-trainer/
├── agents/
│   ├── fitness_assessor.py
│   ├── workout_designer.py
│   ├── nutrition_agent.py
│   ├── schedule_agent.py
│   ├── progress_monitor.py
│   └── adjustment_agent.py
├── tasks/
│   └── tasks.py
├── crew/
│   └── gym_crew.py
├── app.py
├── requirements.txt
├── .env.example
└── README.md
```

---

## ⚠️ Common Issues & Fixes

**Error: ModuleNotFoundError**
→ Make sure virtual environment is activated and run `pip install -r requirements.txt` again

**Error: AuthenticationError**
→ Check your GROQ_API_KEY in .env file is correct and has no spaces

**App is slow**
→ Normal! AI agents take 1-2 minutes to generate the complete plan

---

## ☁️ Deploy FREE on Hugging Face Spaces
1. Go to https://huggingface.co → New Space
2. Choose Streamlit
3. Upload all project files
4. Go to Settings → Secrets → Add `GROQ_API_KEY`
5. Your app is LIVE! 🎉

---

Built with ❤️ using CrewAI + Groq + Streamlit
