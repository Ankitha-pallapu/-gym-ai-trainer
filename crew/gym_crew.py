from crewai import Crew, Process

from agents.fitness_assessor import create_fitness_assessor
from agents.workout_designer import create_workout_designer
from agents.nutrition_agent import create_nutrition_agent
from agents.schedule_agent import create_schedule_agent
from agents.progress_monitor import create_progress_monitor
from agents.adjustment_agent import create_adjustment_agent

from tasks.tasks import create_initial_tasks, create_progress_tasks


def run_initial_plan(user_data):
    """Run the crew to generate the first fitness plan"""

    # Create agents
    agents = {
        'assessor': create_fitness_assessor(),
        'workout': create_workout_designer(),
        'nutrition': create_nutrition_agent(),
        'schedule': create_schedule_agent(),
    }

    # Create tasks
    tasks = create_initial_tasks(agents, user_data)

    # Assemble crew
    crew = Crew(
        agents=list(agents.values()),
        tasks=tasks,
        process=Process.sequential,
        verbose=True
    )

    # Run!
    result = crew.kickoff()
    return result


def run_progress_update(user_data, progress_data):
    """Run the crew to analyse progress and adjust plan"""

    # Create agents
    agents = {
        'monitor': create_progress_monitor(),
        'adjustment': create_adjustment_agent(),
    }

    # Create tasks
    tasks = create_progress_tasks(agents, user_data, progress_data)

    # Assemble crew
    crew = Crew(
        agents=list(agents.values()),
        tasks=tasks,
        process=Process.sequential,
        verbose=True
    )

    # Run!
    result = crew.kickoff()
    return result
