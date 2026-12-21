def diagnose(symptoms):
    s=set(symptoms)
    if {'engine_wont_start','clicking_sound'}<=s: return "Possible weak/dead battery"
    if {'engine_wont_start','fuel_empty'}<=s: return "Fuel may be empty"
    if {'engine_overheating','coolant_low'}<=s: return "Low coolant / cooling-system issue"
    if {'brake_noise'}<=s: return "Brake inspection required"
    return "Insufficient symptoms; consult a qualified mechanic"
if __name__=="__main__":
    print("Symptoms: engine_wont_start, clicking_sound, fuel_empty, engine_overheating, coolant_low, brake_noise")
    symptoms=input("Enter comma-separated symptoms: ").strip().split(',')
    print("Diagnosis:",diagnose([x.strip() for x in symptoms]))
