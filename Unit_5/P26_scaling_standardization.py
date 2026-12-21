import numpy as np
from sklearn.preprocessing import MinMaxScaler, StandardScaler
data=np.array([[10,100],[20,200],[30,300],[40,400]],dtype=float)
print("Original:\n",data)
print("Min-Max scaled:\n",MinMaxScaler().fit_transform(data))
print("Standardized:\n",StandardScaler().fit_transform(data))
