from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.datasets import make_moons
X,y=make_moons(n_samples=300,noise=.25,random_state=42)
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.3,random_state=42)
for depth in [1,2,3,5,None]:
    model=DecisionTreeClassifier(max_depth=depth,random_state=42).fit(Xtr,ytr)
    print(f"max_depth={depth!s:>4} train={accuracy_score(ytr,model.predict(Xtr)):.3f} test={accuracy_score(yte,model.predict(Xte)):.3f}")
print("Increasing depth often lowers training error but may increase generalization gap (variance).")
