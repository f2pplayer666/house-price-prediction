import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from pickle import dump

data=pd.read_csv("house_prices.csv")
#print(data)
#print(data.isnull().sum())

feature=data.drop("Price_Crore",axis="columns")
target=data["Price_Crore"]

nfeature=pd.get_dummies(feature,dtype=int)
#print(nfeature)

x_train,x_test,y_train,y_test=train_test_split(nfeature.values,target)

model=LinearRegression()
model.fit(x_train,y_train)

"""
score=model.score(x_train,y_train)
print(score)
"""

with open("hp.pkl","wb") as f:
	dump(model,f)
	print("Model saved")