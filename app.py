from flask import Flask, render_template, request
import joblib
from utils.plan_2d import generate_2d_plan
from utils.plan_3d import generate_3d_plan

app = Flask(__name__)

model = joblib.load("model/house_model.pkl")

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        area = int(request.form["area"])
        bedrooms = int(request.form["bedrooms"])
        bathrooms = int(request.form["bathrooms"])

        prediction = model.predict([[area, bedrooms, bathrooms]])
        bedroom_size, hall_size, kitchen_size = prediction[0]

        generate_2d_plan(bedroom_size, hall_size, kitchen_size)
        generate_3d_plan(bedroom_size, hall_size, kitchen_size)

        return render_template("result.html",
                               bedroom=round(bedroom_size),
                               hall=round(hall_size),
                               kitchen=round(kitchen_size))

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
