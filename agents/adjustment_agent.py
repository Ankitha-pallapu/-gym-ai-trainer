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

def create_adjustment_agent():
    return Agent(
        role="Adaptive Fitness Coach",
        goal="Intelligently adjust and optimise fitness plans based on progress analysis",
        backstory="""You are an elite adaptive fitness coach who specialises in 
        modifying and optimising training and nutrition plans based on real results. 
        You understand plateaus, overtraining, under-recovery and how to break through 
        them. You make smart, science-based adjustments to keep people progressing 
        consistently towards their goals without burning out or getting injured.""",
        llm=get_llm(),
        verbose=True,
        allow_delegation=False
    )
