from flask import Flask, render_template, request, redirect
import csv

app = Flask(__name__)

@app.route("/")
def home():
    shifts = []
    total_pay = 0
    total_hours = 0

    with open("shifts.csv") as file:
        reader = csv.DictReader(file)
        for row in reader:
            hours = int(row["hours"])
            rate = float(row["rate"])
            pay = hours * rate
            shifts.append({
                "worker": row["worker"],
                "hours": hours,
                "rate": rate,
                "place": row["place"],
                "pay": pay
            })
            total_pay = total_pay + pay
            total_hours = total_hours + hours

    return render_template("index.html", shifts=shifts, total_pay=total_pay, total_hours=total_hours, total_shifts=len(shifts))
@app.route("/add", methods=["POST"])
def add_shift():
    worker = request.form["worker"]
    hours = request.form["hours"]
    rate = request.form["rate"]
    place = request.form["place"]

    with open("shifts.csv", "a") as file:
        writer = csv.writer(file)
        writer.writerow([worker, hours, rate, place])

    return redirect("/")
if __name__ == "__main__":
    app.run(debug=True)