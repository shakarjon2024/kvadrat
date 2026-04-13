from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def kvadrat():
    natija = None

    if request.method == "POST":
        son = int(request.form.get("son"))
        natija = son ** 2

    return render_template("kvadrat.html", natija=natija)

if __name__ == "__main__":
    app.run(debug=True)
