from flask import *
from pickle import load

with open("hp.pkl","rb") as f:
	model=load(f)
	print("Model loaded")

app=Flask(__name__)
@app.route("/",methods=["POST","GET"])
def home():
	if request.method=="POST":
		area=float(request.form.get("area"))
		location=request.form.get("location")
		if location==1:
			d=[1,0,0]
		elif location==2:
			d=[0,1,0]
		else:
			d=[0,0,1]
		price=model.predict([[area]+d])
		msg="Price is "+str(round(price[0],2))+" cr"
		return render_template("home.html",msg=msg)
	else:
		return render_template("home.html")

if __name__==("__main__"):
	app.run(debug=True,use_reloader=True)