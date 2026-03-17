import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="AI Personal Gym Trainer 💪", page_icon="💪", layout="wide")

st.markdown("""
<style>
    .main-header {
        text-align: center; padding: 1.5rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white; border-radius: 10px; margin-bottom: 2rem;
    }
    .agent-step {
        background: #1e1e2e; padding: 0.8rem 1rem;
        border-radius: 8px; border-left: 4px solid #667eea;
        margin: 0.4rem 0; color: white;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-header">
    <h1>💪 Complete Personal AI Gym Trainer</h1>
    <p>6 Specialised AI Agents working together for your fitness journey</p>
</div>
""", unsafe_allow_html=True)

def get_client():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        st.error("❌ GROQ_API_KEY not found!")
        st.stop()
    return Groq(api_key=api_key)

def run_agent(client, system_prompt, user_prompt, agent_name):
    with st.spinner(f"🤖 {agent_name} is working..."):
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=1500
        )
    return response.choices[0].message.content

def fitness_assessor_agent(client, user_data):
    system = """You are an expert Fitness Assessment Specialist with 15 years experience.
    Analyse BMI, fitness levels, health conditions and goals.
    Always be encouraging, accurate and safety-focused."""
    user = f"""Perform a complete fitness assessment for:
    - Name: {user_data['name']}
    - Age: {user_data['age']} | Gender: {user_data['gender']}
    - Weight: {user_data['weight']}kg | Height: {user_data['height']}cm
    - Goal: {user_data['goal']}
    - Fitness Level: {user_data['fitness_level']}
    - Health Conditions: {user_data['health_conditions']}
    - Injuries: {user_data['injuries']}
    - Available Days: {user_data['available_days']} days/week
    Provide: BMI calculation, fitness level analysis, goal feasibility,
    health considerations, recommended approach and realistic timeline."""
    return run_agent(client, system, user, "🔍 Fitness Assessor")

def workout_designer_agent(client, user_data, assessment):
    system = """You are a certified Personal Trainer with 12 years experience.
    Design safe, effective, progressive workout programs.
    Always include sets, reps, rest periods and form tips."""
    user = f"""Based on this assessment: {assessment}
    Design a complete {user_data['available_days']}-day/week workout plan for:
    - Goal: {user_data['goal']}
    - Fitness Level: {user_data['fitness_level']}
    - Equipment: {user_data['equipment']}
    - Injuries: {user_data['injuries']}
    Include: day-by-day exercises, sets, reps, rest time, warm-up, cool-down."""
    return run_agent(client, system, user, "💪 Workout Designer")

def nutrition_agent(client, user_data):
    system = """You are a certified Sports Nutritionist with 10 years experience.
    Create practical meal plans with Indian-friendly food options.
    Always consider health conditions and food preferences."""
    user = f"""Create a complete nutrition plan for:
    - Goal: {user_data['goal']}
    - Weight: {user_data['weight']}kg | Age: {user_data['age']}
    - Gender: {user_data['gender']}
    - Health Conditions: {user_data['health_conditions']}
    - Food Preference: {user_data['food_preference']}
    - Allergies: {user_data['allergies']}
    Include: daily calories, macro breakdown, full day meal plan,
    pre/post workout nutrition, hydration and foods to avoid."""
    return run_agent(client, system, user, "🥗 Nutritionist")

def schedule_agent(client, user_data, workout, nutrition):
    system = """You are a Fitness Lifestyle Coach creating balanced weekly schedules.
    Combine workouts, meals, sleep and recovery into practical timetables."""
    user = f"""Create a weekly timetable for {user_data['name']}:
    WORKOUT: {workout[:500]}
    NUTRITION: {nutrition[:500]}
    Available days: {user_data['available_days']}/week | Goal: {user_data['goal']}
    Create Monday-Sunday schedule with timings. Make it practical."""
    return run_agent(client, system, user, "📅 Schedule Coordinator")

def progress_monitor_agent(client, user_data, progress_data):
    system = """You are a Fitness Progress Analytics Specialist.
    Analyse weekly data and provide honest, motivating feedback."""
    user = f"""Analyse progress for {user_data['name']}:
    - Goal: {user_data['goal']}
    - Starting Weight: {user_data['weight']}kg → Current: {progress_data['current_weight']}kg
    - Week: {progress_data['week_number']}
    - Workouts: {progress_data['workouts_completed']}/{user_data['available_days']}
    - Energy: {progress_data['energy_level']}
    - Diet: {progress_data['diet_adherence']}
    - Issues: {progress_data['pain_issues']}
    - Notes: {progress_data['notes']}
    Provide: weight analysis, consistency score, wins, areas to improve."""
    return run_agent(client, system, user, "📊 Progress Monitor")

def adjustment_agent(client, user_data, progress_data, analysis):
    system = """You are an Adaptive Fitness Coach modifying plans based on progress.
    You understand plateaus and keep people progressing safely."""
    user = f"""Based on analysis: {analysis}
    For {user_data['name']} week {progress_data['week_number']}:
    - Goal: {user_data['goal']} | Energy: {progress_data['energy_level']}
    Provide: workout modifications, nutrition adjustments, next week targets."""
    return run_agent(client, system, user, "🔄 Adaptive Coach")


# ── TABS ──────────────────────────────────────────────────────
tab1, tab2 = st.tabs(["🚀 Generate My Plan", "📊 Track My Progress"])

with tab1:
    st.header("📋 Tell Us About Yourself")

    with st.expander("🤖 Meet Your AI Agent Team"):
        cols = st.columns(3)
        agents_info = [
            ("🔍 Fitness Assessor", "Analyses BMI, fitness level & health"),
            ("💪 Workout Designer", "Builds your workout plan"),
            ("🥗 Nutritionist", "Creates your diet & meal plan"),
            ("📅 Schedule Coordinator", "Builds your weekly timetable"),
            ("📊 Progress Monitor", "Tracks your weekly results"),
            ("🔄 Adaptive Coach", "Adjusts plan based on progress"),
        ]
        for i, (n, d) in enumerate(agents_info):
            with cols[i % 3]:
                st.markdown(f"**{n}**\n{d}")

    st.markdown("---")

    with st.form("user_form"):
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("👤 Personal Info")
            name = st.text_input("Your Name *", placeholder="e.g. Priya")
            age = st.number_input("Age *", 10, 80, 25)
            gender = st.selectbox("Gender", ["Female", "Male", "Prefer not to say"])
            weight = st.number_input("Weight (kg) *", 30.0, 250.0, 65.0, step=0.5)
            height = st.number_input("Height (cm) *", 100, 250, 160)
        with col2:
            st.subheader("🎯 Fitness Details")
            goal = st.selectbox("Your Primary Goal *", [
                "Weight Loss", "Muscle Gain", "General Fitness & Health",
                "Endurance Building", "Body Toning & Flexibility", "Stress Relief & Wellness"
            ])
            fitness_level = st.selectbox("Current Fitness Level *", ["Beginner", "Intermediate", "Advanced"])
            available_days = st.slider("Days Available Per Week *", 2, 7, 4)
            equipment = st.selectbox("Available Equipment", [
                "Full Gym Access", "Home with Dumbbells",
                "Home with No Equipment (Bodyweight only)", "Resistance Bands Only"
            ])

        st.subheader("🏥 Health Information")
        col3, col4 = st.columns(2)
        with col3:
            health_conditions = st.text_input("Health Conditions", placeholder="e.g. diabetes, or None")
            injuries = st.text_input("Injuries or Pain", placeholder="e.g. knee pain, or None")
        with col4:
            food_preference = st.selectbox("Food Preference", ["Vegetarian", "Non-Vegetarian", "Vegan", "Eggetarian"])
            allergies = st.text_input("Food Allergies", placeholder="e.g. lactose, or None")

        submitted = st.form_submit_button("🚀 Generate My Complete Fitness Plan!", use_container_width=True)

    if submitted:
        if not name:
            st.error("⚠️ Please enter your name!")
        else:
            user_data = {
                "name": name, "age": age, "gender": gender,
                "weight": weight, "height": height, "goal": goal,
                "fitness_level": fitness_level, "available_days": available_days,
                "equipment": equipment,
                "health_conditions": health_conditions or "None",
                "injuries": injuries or "None",
                "food_preference": food_preference,
                "allergies": allergies or "None"
            }
            st.session_state['user_data'] = user_data
            st.markdown("---")
            st.subheader("🤖 Your AI Agents are Working...")

            try:
                client = get_client()

                st.markdown('<div class="agent-step">🔍 Agent 1/4 — Fitness Assessor analysing your profile...</div>', unsafe_allow_html=True)
                assessment = fitness_assessor_agent(client, user_data)

                st.markdown('<div class="agent-step">💪 Agent 2/4 — Workout Designer creating your plan...</div>', unsafe_allow_html=True)
                workout = workout_designer_agent(client, user_data, assessment)

                st.markdown('<div class="agent-step">🥗 Agent 3/4 — Nutritionist building your diet plan...</div>', unsafe_allow_html=True)
                nutrition = nutrition_agent(client, user_data)

                st.markdown('<div class="agent-step">📅 Agent 4/4 — Schedule Coordinator building timetable...</div>', unsafe_allow_html=True)
                schedule = schedule_agent(client, user_data, workout, nutrition)

                st.success("✅ Your Complete Personalised Fitness Plan is Ready!")
                st.balloons()

                r1, r2, r3, r4 = st.tabs(["🔍 Assessment", "💪 Workout", "🥗 Nutrition", "📅 Schedule"])
                with r1: st.markdown(assessment)
                with r2: st.markdown(workout)
                with r3: st.markdown(nutrition)
                with r4: st.markdown(schedule)

                full_plan = f"""COMPLETE FITNESS PLAN FOR {name.upper()}
{'='*50}
🔍 FITNESS ASSESSMENT\n{assessment}
💪 WORKOUT PLAN\n{workout}
🥗 NUTRITION PLAN\n{nutrition}
📅 WEEKLY SCHEDULE\n{schedule}"""

                st.download_button("📥 Download My Complete Fitness Plan",
                    data=full_plan, file_name=f"{name}_fitness_plan.txt", mime="text/plain")

            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                st.warning("💡 Check your GROQ_API_KEY in Streamlit secrets!")


with tab2:
    st.header("📊 Track Your Weekly Progress")

    if 'user_data' not in st.session_state:
        st.warning("⚠️ Please generate your fitness plan first in Tab 1!")
    else:
        user_data = st.session_state['user_data']
        st.success(f"✅ Tracking: **{user_data['name']}** | Goal: **{user_data['goal']}**")

        with st.form("progress_form"):
            st.subheader("📝 This Week's Results")
            col1, col2 = st.columns(2)
            with col1:
                week_number = st.number_input("Week Number", 1, 52, 1)
                current_weight = st.number_input("Current Weight (kg)", 30.0, 250.0, float(user_data['weight']), 0.1)
                workouts_completed = st.number_input("Workouts Completed", 0, 7, user_data['available_days'])
            with col2:
                energy_level = st.selectbox("How are you feeling?", [
                    "Excellent — full of energy!", "Good — feeling positive",
                    "Average — managing okay", "Tired — feeling drained",
                    "Struggling — very low energy"
                ])
                diet_adherence = st.selectbox("Diet adherence?", [
                    "100% — followed perfectly", "75% — mostly followed",
                    "50% — followed half the time", "25% — barely followed", "0% — did not follow"
                ])
                pain_issues = st.text_input("Any pain/issues?", placeholder="or type None")
            notes = st.text_area("Additional notes", placeholder="Any wins or challenges...")
            progress_submitted = st.form_submit_button("📊 Analyse My Progress!", use_container_width=True)

        if progress_submitted:
            progress_data = {
                "week_number": week_number, "current_weight": current_weight,
                "workouts_completed": workouts_completed, "energy_level": energy_level,
                "diet_adherence": diet_adherence,
                "pain_issues": pain_issues or "None", "notes": notes or "None"
            }
            try:
                client = get_client()

                st.markdown('<div class="agent-step">📊 Agent 5/6 — Progress Monitor analysing your week...</div>', unsafe_allow_html=True)
                analysis = progress_monitor_agent(client, user_data, progress_data)

                st.markdown('<div class="agent-step">🔄 Agent 6/6 — Adaptive Coach adjusting your plan...</div>', unsafe_allow_html=True)
                adjustments = adjustment_agent(client, user_data, progress_data, analysis)

                st.success("✅ Progress Analysis Ready!")
                p1, p2 = st.tabs(["📊 Progress Analysis", "🔄 Updated Plan"])
                with p1: st.markdown(analysis)
                with p2: st.markdown(adjustments)

                report = f"WEEK {week_number} REPORT\n{'='*40}\n\n{analysis}\n\nUPDATED PLAN\n{adjustments}"
                st.download_button("📥 Download Progress Report", data=report,
                    file_name=f"{user_data['name']}_week{week_number}.txt", mime="text/plain")

            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

st.markdown("---")
st.markdown("<p style='text-align:center;color:gray;'>Built with ❤️ using Groq LLaMA 3.3 + Streamlit</p>", unsafe_allow_html=True)