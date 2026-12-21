from sklearn.naive_bayes import GaussianNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
X=[[1,20],[2,21],[3,22],[7,35],[8,36],[9,38],[2,19],[8,34]]
y=['No','No','No','Yes','Yes','Yes','No','Yes']
model=GaussianNB().fit(X,y)
sample=[[6,32]]
print("Prediction for [study_hours, attendance_percent]:",model.predict(sample)[0])
print("Training accuracy:",accuracy_score(y,model.predict(X)))
