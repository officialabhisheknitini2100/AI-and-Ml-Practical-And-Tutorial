def posterior(disease_prior,sensitivity,false_positive):
    numerator=sensitivity*disease_prior
    return numerator/(numerator+false_positive*(1-disease_prior))
if __name__=="__main__":
    p=posterior(0.01,0.95,0.05)
    print(f"P(Disease | Positive) = {p:.4f} ({p*100:.2f}%)")
