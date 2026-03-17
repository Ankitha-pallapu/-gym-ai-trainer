import streamlit as st
from crew.gym_crew import run_initial_plan, run_progress_update

# ─── Page Config ───────────────────────────────────────────────
st.set_page_config(
    page_title="AI Personal Gym Trainer 💪",
    page_icon="💪",
    layout="wide"
)

# ─── Custom CSS ────────────────────────────────────────────────
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 1rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .agent-card {
        background: #f0f2f6;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #667eea;
        margin: 0.5rem 0;
    }
    .success-box {
        background: #d4edda;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #28a745;
    }
</style>
""", unsafe_allow_html=True)

# ─── Header ────────────────────────────────────────────────────
st.markdown("""
<div class="main-header">
    <h1>💪 Complete Personal AI Gym Trainer</h1>
    <p>Your personalised fitness journey powered by AI Agents</p>
</div>
""", unsafe_allow_html=True)

# ─── Tabs ──────────────────────────────────────────────────────
tab1, tab2 = st.tabs(["🚀 Generate My Plan", "📊 Track My Progress"])


# ════════════════════════════════════════════════════════════════
# TAB 1 — GENERATE INITIAL PLAN
# ════════════════════════════════════════════════════════════════
with tab1:

    st.header("📋 Tell Us About Yourself")
    st.write("Fill in your details and our AI agents will build your complete personalised fitness plan!")

    # Show agents working
    with st.expander("🤖 Meet Your AI Agent Team"):
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("**🔍 Fitness Assessor**\nAnalyses your profile & calculates BMI")
            st.markdown("**💪 Workout Designer**\nBuilds your personalised workout plan")
        with col2:
            st.markdown("**🥗 Nutritionist**\nCreates your diet & meal plan")
            st.markdown("**📅 Schedule Coordinator**\nBuilds your weekly timetable")
        with col3:
            st.markdown("**📊 Progress Monitor**\nTracks your weekly results")
            st.markdown("**🔄 Adaptive Coach**\nAdjusts plan based on progress")

    st.markdown("---")

    # ── Input Form ──
    with st.form("user_form"):

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("👤 Personal Info")
            name = st.text_input("Your Name *", placeholder="e.g. Priya")
            age = st.number_input("Age *", min_value=10, max_value=80, value=25)
            gender = st.selectbox("Gender", ["Female", "Male", "Prefer not to say"])
            weight = st.number_input("Weight (kg) *", min_value=30.0, max_value=250.0, value=65.0, step=0.5)
            height = st.number_input("Height (cm) *", min_value=100, max_value=250, value=160)

        with col2:
            st.subheader("🎯 Fitness Details")
            goal = st.selectbox("Your Primary Goal *", [
                "Weight Loss",
                "Muscle Gain",
                "General Fitness & Health",
                "Endurance Building",
                "Body Toning & Flexibility",
                "Stress Relief & Wellness"
            ])
            fitness_level = st.selectbox("Current Fitness Level *", [
                "Beginner (Never worked out or stopped for 6+ months)",
                "Intermediate (Working out 1-2 years consistently)",
                "Advanced (3+ years consistent training)"
            ])
            available_days = st.slider("Days Available Per Week *", 2, 7, 4)
            equipment = st.selectbox("Available Equipment", [
                "Full Gym Access",
                "Home with Dumbbells",
                "Home with No Equipment (Bodyweight only)",
                "Resistance Bands Only"
            ])

        st.subheader("🏥 Health Information")
        col3, col4 = st.columns(2)
        with col3:
            health_conditions = st.text_input(
                "Health Conditions (if any)",
                placeholder="e.g. diabetes, high BP, thyroid, or type None"
            )
            injuries = st.text_input(
                "Any Injuries or Pain",
                placeholder="e.g. knee pain, lower back pain, or type None"
            )
        with col4:
            food_preference = st.selectbox("Food Preference", [
                "Vegetarian",
                "Non-Vegetarian",
                "Vegan",
                "Eggetarian"
            ])
            allergies = st.text_input(
                "Food Allergies (if any)",
                placeholder="e.g. lactose intolerant, nut allergy, or type None"
            )

        submitted = st.form_submit_button("🚀 Generate My Complete Fitness Plan!", use_container_width=True)

    # ── Run Crew ──
    if submitted:
        if not name:
            st.error("⚠️ Please enter your name!")
        else:
            user_data = {
                "name": name,
                "age": age,
                "gender": gender,
                "weight": weight,
                "height": height,
                "goal": goal,
                "fitness_level": fitness_level.split("(")[0].strip(),
                "available_days": available_days,
                "equipment": equipment,
                "health_conditions": health_conditions or "None",
                "injuries": injuries or "None",
                "food_preference": food_preference,
                "allergies": allergies or "None"
            }

            # Save user data to session
            st.session_state['user_data'] = user_data

            st.markdown("---")
            st.subheader("🤖 Your AI Agents are Working...")

            progress_bar = st.progress(0)
            status = st.empty()

            status.info("🔍 Fitness Assessor is analysing your profile...")
            progress_bar.progress(10)

            with st.spinner("⏳ Please wait — AI agents are building your complete plan (this takes 1-2 minutes)..."):
                try:
                    status.info("💪 Workout Designer is creating your exercise plan...")
                    progress_bar.progress(30)

                    result = run_initial_plan(user_data)

                    progress_bar.progress(80)
                    status.info("📅 Schedule Coordinator is building your weekly timetable...")
                    progress_bar.progress(100)
                    status.empty()

                    st.success("✅ Your Complete Personalised Fitness Plan is Ready!")
                    st.balloons()

                    st.markdown("---")
                    st.subheader(f"🎉 {name}'s Complete AI Fitness Plan")

                    st.markdown(str(result))

                    # Download button
                    st.download_button(
                        label="📥 Download My Fitness Plan",
                        data=str(result),
                        file_name=f"{name}_fitness_plan.txt",
                        mime="text/plain"
                    )

                except Exception as e:
                    st.error(f"❌ Error occurred: {str(e)}")
                    st.warning("💡 Make sure your GROQ_API_KEY is set correctly in the .env file!")


# ════════════════════════════════════════════════════════════════
# TAB 2 — PROGRESS TRACKER
# ════════════════════════════════════════════════════════════════
with tab2:

    st.header("📊 Track Your Weekly Progress")
    st.write("Log your weekly results and our AI will analyse and adjust your plan!")

    # Check if user data exists
    if 'user_data' not in st.session_state:
        st.warning("⚠️ Please generate your fitness plan first in the 'Generate My Plan' tab!")
    else:
        user_data = st.session_state['user_data']
        st.success(f"✅ Tracking progress for: **{user_data['name']}** | Goal: **{user_data['goal']}**")

        with st.form("progress_form"):
            st.subheader("📝 This Week's Progress")

            col1, col2 = st.columns(2)

            with col1:
                week_number = st.number_input("Week Number", min_value=1, max_value=52, value=1)
                current_weight = st.number_input(
                    "Current Weight (kg)",
                    min_value=30.0, max_value=250.0,
                    value=float(user_data['weight']),
                    step=0.1
                )
                workouts_completed = st.number_input(
                    "Workouts Completed This Week",
                    min_value=0,
                    max_value=7,
                    value=user_data['available_days']
                )

            with col2:
                energy_level = st.selectbox("How are you feeling overall?", [
                    "Excellent — full of energy!",
                    "Good — feeling positive",
                    "Average — managing okay",
                    "Tired — feeling drained",
                    "Struggling — very low energy"
                ])
                diet_adherence = st.selectbox("How well did you follow your diet?", [
                    "100% — followed perfectly",
                    "75% — mostly followed",
                    "50% — followed half the time",
                    "25% — barely followed",
                    "0% — did not follow at all"
                ])
                pain_issues = st.text_input(
                    "Any Pain or Issues This Week?",
                    placeholder="e.g. sore knees, back pain, or type None"
                )

            notes = st.text_area(
                "Additional Notes",
                placeholder="Any other observations, challenges or wins this week..."
            )

            progress_submitted = st.form_submit_button("📊 Analyse My Progress & Get Updated Plan!", use_container_width=True)

        if progress_submitted:
            progress_data = {
                "week_number": week_number,
                "current_weight": current_weight,
                "workouts_completed": workouts_completed,
                "energy_level": energy_level,
                "diet_adherence": diet_adherence,
                "pain_issues": pain_issues or "None",
                "notes": notes or "None"
            }

            with st.spinner("📊 Progress Monitor and Adaptive Coach are analysing your week..."):
                try:
                    result = run_progress_update(user_data, progress_data)

                    st.success("✅ Progress Analysis & Updated Plan Ready!")
                    st.markdown("---")
                    st.subheader(f"📊 Week {week_number} Analysis for {user_data['name']}")
                    st.markdown(str(result))

                    st.download_button(
                        label="📥 Download Progress Report",
                        data=str(result),
                        file_name=f"{user_data['name']}_week{week_number}_progress.txt",
                        mime="text/plain"
                    )

                except Exception as e:
                    st.error(f"❌ Error occurred: {str(e)}")
                    st.warning("💡 Make sure your GROQ_API_KEY is set correctly in the .env file!")

# ─── Footer ────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:gray;'>Built with ❤️ using CrewAI + Groq + Streamlit</p>",
    unsafe_allow_html=True
)
