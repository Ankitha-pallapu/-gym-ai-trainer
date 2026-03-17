from crewai import Agent
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()

def get_llm():
    return ChatGroq(
        api_key=os.getenv("GROQ_API_KEY"),
        model="groq/llama-3.3-70b-versatile"
    )

def create_workout_designer():
    return Agent(
        role="Professional Workout Designer",
        goal="Design safe, effective and personalised weekly workout plans based on fitness assessment",
        backstory="""You are a certified personal trainer and strength & conditioning coach 
        with 12 years of experience. You have designed workout programs for beginners, 
        athletes, and everyone in between. You specialise in progressive overload, 
        injury prevention, and goal-specific training. You always explain exercises 
        clearly including sets, reps, rest periods and form tips.""",
        llm=get_llm(),
        verbose=True,
        allow_delegation=False
    )
