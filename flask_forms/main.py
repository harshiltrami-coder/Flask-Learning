from pathlib import Path

from flask import Flask, render_template, request


app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        output_path = Path(__file__).with_name("file.txt")
        with output_path.open("w", encoding="utf-8") as file:
            file.write(
                f"The name is {request.form['name']} "
                f"and the email is {request.form['email']}"
            )

    return render_template("contact.html")


if __name__ == "__main__":
    app.run(debug=True)