from ontology import onto
def get_knowledge_level(percentage):
    if percentage >= 80:
        return "Advanced"
    elif percentage >= 50:
        return "Intermediate"
    else:
        return "Beginner"
def recommended_exercises(level):
    recommended = []
    for exercise in onto.Exercise.instances():
        if level in exercise.difficultyLevel:
            recommended.append(exercise)
    return recommended
def get_recommendation(level): 
    if level == "Advanced":
        return "Practice advanced grammar exercises."
    elif level == "Intermediate":
        return "practice intermediate grammar exercises."
    else:
        return "Review basic grammar rules and examples."
if __name__ == "__main__":
    percentage = 65
    level = get_knowledge_level(percentage)
    print("Knowledge Level:", level)
    print("Recommendation:", get_recommendation(level))
    print("\nRecommended Exercises:")
    for exercise in recommended_exercises(level):
        print(exercise.name)
        print(exercise.questionText)