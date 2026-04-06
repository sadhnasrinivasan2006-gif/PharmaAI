from src.model import suggest_diagnosis
from src.drug_checker import check_interactions

def analyze(symptoms, drugs):
    diagnosis = suggest_diagnosis(symptoms)
    interactions = check_interactions(drugs) if drugs else []

    return diagnosis, interactions