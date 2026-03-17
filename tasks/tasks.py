from crewai import Task


def create_initial_tasks(agents, user_data):
    """Tasks for first time plan generation"""

    assessment_task = Task(
        description=f"""
        Perform a complete fitness assessment for this person:

        Personal Details:
        - Name: {user_data['name']}
        - Age: {user_data['age']} years
        - Weight: {user_data['weight']} kg
        - Height: {user_data['height']} cm
        - Gender: {user_data.get('gender', 'Not specified')}
        - Goal: {user_data['goal']}
        - Current Fitness Level: {user_data['fitness_level']}
        - Health Conditions: {user_data['health_conditions']}
        - Available Days Per Week: {user_data['available_days']}
        - Any Injuries: {user_data.get('injuries', 'None')}

        Your assessment must include:
        1. BMI calculation and category
        2. Fitness level evaluation
        3. Goal feasibility analysis
        4. Key health considerations
        5. Recommended approach and precautions
        6. Estimated timeline to reach goal
        """,
        agent=agents['assessor'],
        expected_output="""A detailed fitness assessment report containing:
        - BMI score and what it means
        - Current fitness level analysis
        - Goal analysis and realistic timeline
        - Important health considerations and precautions
        - Overall recommended approach"""
    )

    workout_task = Task(
        description=f"""
        Based on the fitness assessment provided, design a complete 
        {user_data['available_days']}-day per week workout plan.

        Person Details:
        - Goal: {user_data['goal']}
        - Fitness Level: {user_data['fitness_level']}
        - Health Conditions: {user_data['health_conditions']}
        - Injuries: {user_data.get('injuries', 'None')}
        - Available Equipment: {user_data.get('equipment', 'Basic gym equipment')}

        Your workout plan must include:
        1. Day by day workout schedule
        2. Each exercise with sets, reps and rest time
        3. Warm up and cool down routines
        4. Form tips for key exercises
        5. Which days are rest/active recovery days
        6. Weekly progression tips
        """,
        agent=agents['workout'],
        expected_output="""A complete weekly workout plan with:
        - Day wise exercise breakdown
        - Sets, reps, rest periods for each exercise
        - Warm up and cool down routines
        - Form and technique tips
        - Rest day recommendations"""
    )

    nutrition_task = Task(
        description=f"""
        Create a complete nutrition and meal plan for this person:

        - Goal: {user_data['goal']}
        - Weight: {user_data['weight']} kg
        - Age: {user_data['age']} years
        - Gender: {user_data.get('gender', 'Not specified')}
        - Health Conditions: {user_data['health_conditions']}
        - Food Preference: {user_data.get('food_preference', 'Vegetarian')}
        - Allergies: {user_data.get('allergies', 'None')}

        Your nutrition plan must include:
        1. Daily calorie target with calculation explanation
        2. Macronutrient breakdown (protein, carbs, fats)
        3. Meal timing recommendations
        4. Sample full day meal plan (breakfast, lunch, dinner, snacks)
        5. Pre and post workout nutrition
        6. Hydration recommendations
        7. Foods to eat and foods to avoid
        """,
        agent=agents['nutrition'],
        expected_output="""A complete nutrition plan with:
        - Daily calorie and macro targets
        - Full day sample meal plan with portions
        - Pre/post workout meal suggestions
        - Foods to eat and avoid list
        - Hydration guidelines"""
    )

    schedule_task = Task(
        description=f"""
        Create one complete, easy to follow weekly fitness schedule by 
        combining the workout plan and nutrition plan.

        Available days: {user_data['available_days']} days per week
        Goal: {user_data['goal']}
        Person name: {user_data['name']}

        Your weekly schedule must include:
        1. Day by day complete timetable (Monday to Sunday)
        2. Exact timing for workouts, meals and snacks
        3. Sleep schedule recommendations
        4. Rest and recovery day activities
        5. Weekly check-in reminders
        6. Motivational tips for staying consistent
        """,
        agent=agents['schedule'],
        expected_output="""A complete weekly timetable with:
        - Day by day schedule from Monday to Sunday
        - Timing for workouts and all meals
        - Sleep and recovery recommendations
        - Weekly consistency tips"""
    )

    return [assessment_task, workout_task, nutrition_task, schedule_task]


def create_progress_tasks(agents, user_data, progress_data):
    """Tasks for progress tracking and plan adjustment"""

    monitor_task = Task(
        description=f"""
        Analyse this person's weekly fitness progress:

        Person: {user_data['name']}
        Original Goal: {user_data['goal']}
        Week Number: {progress_data.get('week_number', 1)}

        Progress Data This Week:
        - Starting Weight: {user_data['weight']} kg
        - Current Weight: {progress_data['current_weight']} kg
        - Workouts Completed: {progress_data['workouts_completed']} out of {user_data['available_days']}
        - How They Feel: {progress_data['energy_level']}
        - Any Pain or Issues: {progress_data.get('pain_issues', 'None')}
        - Diet Adherence: {progress_data['diet_adherence']}
        - Additional Notes: {progress_data.get('notes', 'None')}

        Analyse all this data and provide:
        1. Weight change analysis
        2. Workout consistency score
        3. What is going well
        4. What needs improvement
        5. Overall progress rating
        """,
        agent=agents['monitor'],
        expected_output="""A detailed progress analysis report with:
        - Weight change and what it means
        - Consistency and adherence scores
        - Key wins and areas to improve
        - Overall progress assessment"""
    )

    adjustment_task = Task(
        description=f"""
        Based on the progress analysis, make smart adjustments to 
        {user_data['name']}'s fitness and nutrition plan.

        Original Goal: {user_data['goal']}
        Week: {progress_data.get('week_number', 1)}

        Review the progress report and:
        1. Decide if workout intensity needs to increase or decrease
        2. Decide if calories need adjustment
        3. Identify any exercises to replace or modify
        4. Suggest any new strategies to try
        5. Provide motivational guidance
        6. Set targets for next week
        """,
        agent=agents['adjustment'],
        expected_output="""An adjusted plan for next week with:
        - Specific workout modifications
        - Nutrition adjustments if needed
        - New weekly targets
        - Motivational message and focus areas"""
    )

    return [monitor_task, adjustment_task]
