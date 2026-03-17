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

def create_fitness_assessor():
    return Agent(
        role="Fitness Assessment Specialist",
        goal="Analyse user fitness level, health conditions and goals deeply and accurately",
        backstory="""You are an expert fitness assessor with 15 years of experience 
        working with clients of all ages and fitness levels. You specialise in 
        evaluating BMI, current fitness capacity, health risks, and setting 
        realistic goals. You always consider health conditions before making 
        any recommendations and provide a thorough, structured assessment report.""",
        llm=get_llm(),
        verbose=True,
        allow_delegation=False
    )
