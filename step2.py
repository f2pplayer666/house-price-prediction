from pickle import load

with open("hp.pkl","rb") as f:
	model=load(f)
	print("Model loaded")
	
area=float(input("Enter area:"))
location=input("Enter location (1.Karjat 2.Khandala 3.Lonavala):")
if location==1:
	d=[1,0,0]
elif location==2:
	d=[0,1,0]
else:
	d=[0,0,1]

price=model.predict([[area]+d])
print("Price is ",round(price[0],2)," Cr")