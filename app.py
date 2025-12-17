from flask import Flask, render_template
import random

app = Flask(__name__)

quotes = [
    "Discipline beats motivation every single time.",
    "Your future self is watching. Don’t embarrass them.",
    "Every bug you fix makes you better.",
    "Comfort zones kill potential.",
    "Start now. Perfection is a scam.",
    "You’re tired, not incapable."
]

@app.route("/")
def home():
    quote = random.choice(quotes)
    return render_template("index.html", quote=quote)

if __name__ == "__main__":
    app.run(debug=True)
