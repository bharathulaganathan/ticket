from flask import Flask, render_template, request

app = Flask(__name__)

bookings = []


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "GET":
        return render_template("booking.html")
    if request.method == "POST":
        human = request.form["person"]
        movie = request.form["movie"]
        bookings.append({"name":human, "movie":movie})
        return render_template("success.html", name=human, movie=movie)

@app.route("/bookings")
def check_bookings():
    return render_template("check_bookings.html", bookings=bookings)