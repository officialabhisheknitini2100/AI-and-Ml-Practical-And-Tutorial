rules=[("fever",0.6),("cough",0.7),("body_ache",0.5)]
def combined_confidence(evidence):
    # Noisy-OR combination for illustrative independent support.
    remaining=1.0
    for symptom,cf in rules:
        if symptom in evidence: remaining*=1-cf
    return 1-remaining
if __name__=="__main__":
    observed={'fever','cough'}
    print(f"Combined confidence: {combined_confidence(observed):.2%}")
