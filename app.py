from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

reminders = []

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/add_reminder", methods=["POST"])
def add_reminder():
    if request.method == "POST":
        time = request.form["time"]
        exercise = request.form["exercise"]
        reminders.append({"time": time, "exercise": exercise})
        return redirect(url_for("show_reminders"))

@app.route("/reminders")
def show_reminders():
    return render_template("reminders.html", reminders=reminders)

if __name__ == "__main__":
    app.run(debug=True)