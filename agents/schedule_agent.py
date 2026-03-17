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

def create_schedule_agent():
    return Agent(
        role="Fitness Schedule Coordinator",
        goal="Create a realistic, balanced and detailed weekly fitness timetable",
        backstory="""You are an expert fitness lifestyle coach who specialises in 
        creating balanced weekly schedules that people can actually stick to. 
        You combine workout timing, nutrition timing, rest days, sleep schedules 
        and recovery activities into one clear and easy to follow weekly plan. 
        You understand that real people have busy lives and always create 
        practical, time-efficient schedules.""",
        llm=get_llm(),
        verbose=True,
        allow_delegation=False
    )
