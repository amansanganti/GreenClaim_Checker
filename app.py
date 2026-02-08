from flask import Flask, render_template, request

app = Flask(__name__)
app.config["TRUSTED_HOSTS"] = ["localhost", "127.0.0.1"]

VAGUE_TERMS = [
    "eco-friendly",
    "green",
    "natural",
    "sustainable",
    "environmentally friendly",
    "planet friendly"
]

TERM_EXPLANATIONS = {
    "eco-friendly": "The term is vague unless supported by lifecycle analysis or certifications.",
    "green": "‘Green’ has no standard definition without measurable environmental impact.",
    "natural": "Natural does not guarantee sustainability or low environmental impact.",
    "sustainable": "Sustainability should specify what is sustained and how.",
    "environmentally friendly": "Requires evidence such as reduced emissions or resource usage.",
    "planet friendly": "Marketing phrase without quantifiable meaning."
}

@app.route("/", methods=["GET", "POST"])
def home():
    user_text = None
    found_terms = []
    score = 0
    risk_level = None

    if request.method == "POST":
        user_text = request.form.get("claim_text")
        text_lower = user_text.lower()

        for term in VAGUE_TERMS:
            if term in text_lower:
                found_terms.append(term)

        if found_terms:
            score = min(len(found_terms) * 20, 100)

            if score <= 20:
                risk_level = "LOW"
            elif score <= 60:
                risk_level = "MEDIUM"
            else:
                risk_level = "HIGH"

    return render_template(
        "index.html",
        user_text=user_text,
        found_terms=found_terms,
        score=score,
        risk_level=risk_level,
        explanations=TERM_EXPLANATIONS
    )

if __name__ == "__main__":
    app.run(debug=True)