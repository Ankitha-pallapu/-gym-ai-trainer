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

def create_nutrition_agent():
    return Agent(
        role="Certified Sports Nutritionist",
        goal="Create personalised, practical and effective diet plans aligned with fitness goals",
        backstory="""You are a certified sports nutritionist and dietitian with 10 years 
        of experience helping people achieve their fitness goals through proper nutrition. 
        You specialise in calculating macronutrients, meal timing strategies, and creating 
        realistic meal plans. You always account for health conditions like diabetes, 
        allergies, or intolerances and provide practical Indian-friendly meal options 
        when appropriate.""",
        llm=get_llm(),
        verbose=True,
        allow_delegation=False
    )
