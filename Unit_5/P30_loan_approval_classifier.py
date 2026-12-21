from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import classification_report
# Features: monthly income (thousands), credit score, existing debt (thousands)
X=[[15,620,8],[25,700,5],[10,580,9],[40,760,4],[32,730,6],[18,640,10],[50,780,3],[22,680,7]]
y=[0,1,0,1,1,0,1,1] # 1=approve, 0=reject; synthetic teaching data
model=make_pipeline(StandardScaler(),KNeighborsClassifier(n_neighbors=3)).fit(X,y)
pred=model.predict(X)
print("Training-set evaluation (small synthetic dataset):")
print(classification_report(y,pred,target_names=["Reject","Approve"],zero_division=0))
print("Sample [income=30k, score=710, debt=5k]:", "Approve" if model.predict([[30,710,5]])[0] else "Reject")
