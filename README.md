# Intelligent English Grammar Tutoring System (ITS)

An ontology-based educational AI prototype developed as part of an MSc Computer Science project. It combines structured English grammar knowledge with rule-based adaptive learning to provide interactive assessment, personalised practice and explainable feedback.

## Features

- 15 grammar exercises covering parts of speech, verb tenses, conditionals and punctuation.
- Student ID validation against the OWL ontology.
- Automated marking and explanations for incorrect answers.
- Adaptive practice based on the latest assessment score.
- Explainable difficulty-level recommendations.
- Assessment and practice histories with performance charts.

## Technologies

Python 3.12, Protégé, OWL (RDF/XML), Owlready2, Streamlit, pandas, Altair and CSV. HermiT is used for offline ontology validation; the application uses deterministic rules rather than a trained machine learning model.

## Project structure

| File | Purpose |
| --- | --- |
| `app.py` | Main Streamlit interface and assessment workflow |
| `GrammarTutorFinal.owl` | Active English grammar ontology |
| `ontology.py` | Loads the ontology and exposes its knowledge |
| `adaptive_learning.py` | Learner classification and exercise recommendations |
| `quiz.py` | Earlier command-line quiz prototype |
| `.streamlit/config.toml` | Streamlit configuration |
| `student_performance.csv` | Local assessment records (generated on use) |
| `practice_performance.csv` | Local practice records (generated on use) |

## Getting started

Install Python 3.12, clone or download the repository, and open a terminal in the project directory.

Create and activate a virtual environment (macOS/Linux):

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

On Windows, activate it with `.venv\Scripts\Activate.ps1` in PowerShell.

Install the dependencies and start the application:

```bash
python -m pip install streamlit owlready2 pandas altair pyarrow
python -m streamlit run app.py
```

Open the local URL displayed in the terminal (normally `http://localhost:8501`). Enter a registered demonstration ID (`ST001` or `ST002`) and complete the Grammar Quiz. Then navigate to Adaptive Learning or My Progress.

## Adaptive learning logic

| Latest assessment score | Recommended level |
| --- | --- |
| Below 50% | Beginner |
| 50% to below 80% | Intermediate |
| 80% and above | Advanced |

The application retrieves exercises from the OWL ontology and selects those matching the recommended level. Feedback and recommendations are based on explicit rules.

## Evaluation and limitations

The prototype has undergone ontology consistency checking and functional and integration testing. It is intended for academic demonstration, not production deployment. Current limitations include a small question bank, unresolved semantic modelling issues, exact-match answer marking, basic ID validation (not secure authentication) and inconsistent historical records when ID formats differ. Educational effectiveness has not been established through a learner study.

## Academic context

MSc Computer Science — Intelligent Tutoring System project (2026).

