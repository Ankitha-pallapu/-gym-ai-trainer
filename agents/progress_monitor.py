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

def create_progress_monitor():
    return Agent(
        role="Fitness Progress Analytics Specialist",
        goal="Monitor, analyse and interpret weekly fitness progress data accurately",
        backstory="""You are a data-driven fitness coach with expertise in tracking 
        and analysing fitness metrics. You specialise in interpreting changes in 
        weight, strength, endurance and body composition. You identify patterns, 
        celebrate wins, flag concerns, and provide honest and motivating feedback 
        based on real progress data. You always give clear insights on what the 
        numbers mean for the person's journey.""",
        llm=get_llm(),
        verbose=True,
        allow_delegation=False
    )
