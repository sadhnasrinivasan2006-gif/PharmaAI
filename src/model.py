def suggest_diagnosis(symptoms):
    symptoms = symptoms.lower()

    conditions = []

    if "fever" in symptoms and "cough" in symptoms:
        conditions.append("Flu / Viral Infection")

    if "headache" in symptoms and "nausea" in symptoms:
        conditions.append("Migraine")

    if "chest pain" in symptoms:
        conditions.append("Possible Cardiac Issue (Seek medical attention)")

    if "sore throat" in symptoms:
        conditions.append("Throat Infection")

    if "fatigue" in symptoms and "fever" in symptoms:
        conditions.append("Viral Fever")

    if not conditions:
        conditions.append("General checkup recommended")

    return conditions