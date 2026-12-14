from owlready2 import*
from pathlib import Path
ontology_path = Path(__file__).parent / "GrammarTutorFinal.owl"
with open(ontology_path, "rb") as file:
    onto = get_ontology("https://example.org/english-grammar-tutor").load(fileobj=file)
print("Ontology loaded successfully!")
print("\nOntology classes:")
for cls in onto.classes():
    print(cls.name)
print("\nAll ontology individual:")
for individual in onto.individuals():
    print(individual.name)
print("\nGrammar Questions and Answers:")
for exercise in onto.Exercise.instances():
    print("\nExercise:", exercise.name)
    print("Question:", exercise.questionText)
    print("Correct Answer:", exercise.correctAnswer)
print("\nExercise details:")
for exercise in onto.Exercise.instances():
    print("\nExercise:", exercise.name)
    for prop in exercise.get_properties():
        print(prop.name, ":", prop[exercise])

#print("\nGrammar exercises:")
#for exercise in onto.Exercise.instances():
 #   print(exercise.name)