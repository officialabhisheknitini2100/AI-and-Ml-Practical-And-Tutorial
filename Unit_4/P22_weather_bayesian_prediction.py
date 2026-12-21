# Illustrative likelihood model; probabilities are example teaching values.
priors={'Rainy':.30,'Sunny':.40,'Cloudy':.30}
likelihood={'Rainy':(.85,.35),'Sunny':(.25,.80),'Cloudy':(.60,.50)} # humid, hot
def predict(humid,hot):
    scores={}
    for w,p in priors.items():
        ph,pt=likelihood[w]
        scores[w]=p*(ph if humid else 1-ph)*(pt if hot else 1-pt)
    total=sum(scores.values())
    return {k:v/total for k,v in scores.items()}
if __name__=="__main__":
    print(predict(humid=True,hot=False))
