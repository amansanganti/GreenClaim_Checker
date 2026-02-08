from flask import Flask, render_template, request

app = Flask(__name__)

# ---------- DATA ---------- #

VAGUE_TERMS = [
    "eco-friendly", "green", "natural",
    "sustainable", "environmentally friendly", "planet friendly"
]

TERM_EXPLANATIONS = {
    "eco-friendly": "Vague unless backed by certifications or lifecycle analysis.",
    "green": "No standard definition without measurable impact.",
    "natural": "Does not guarantee sustainability or low impact.",
    "sustainable": "Must specify what is sustained and how.",
    "environmentally friendly": "Needs proof like emissions or resource reduction.",
    "planet friendly": "Marketing term without metrics."
}

EVIDENCE_CHECKLIST = {
    "eco-friendly": [
        "ISO 14001 certification",
        "Lifecycle Assessment (LCA)",
        "Measured carbon reduction (%)"
    ],
    "sustainable": [
        "SDG / ESG framework reference",
        "Renewable resource data",
        "Long-term impact metrics"
    ],
    "natural": [
        "Ingredient sourcing transparency",
        "Environmental impact comparison"
    ],
    "green": [
        "Quantified environmental improvement",
        "Industry baseline comparison"
    ]
}

REWRITE_SUGGESTIONS = {
    "eco-friendly": "Add measurable benefits like % reduction in emissions.",
    "sustainable": "Specify sustainability metrics or standards.",
    "natural": "Explain sourcing and environmental impact.",
    "green": "Quantify improvements instead of vague wording."
}

AI_REWRITE_TEMPLATES = {
    "eco-friendly": "reduces environmental impact through measurable improvements",
    "sustainable": "uses certified sustainable practices with documented metrics",
    "green": "demonstrates quantifiable environmental benefits",
    "natural": "uses responsibly sourced materials with environmental impact assessment"
}
GREENWASHING_PATTERNS = {
    "Vagueness": ["eco-friendly", "green", "sustainable", "natural"],
    "Absolute Claim": ["100%", "completely", "zero", "entirely", "carbon neutral"],
    "Marketing Buzzwords": ["planet friendly", "environmentally friendly"]
}
# ---------- ROUTES ---------- #

@app.route("/", methods=["GET", "POST"])
def home():
    user_text = None
    found_terms = []
    score = 0
    risk_level = None
    claim_strength = 100
    evidence_confidence = 100
    evidence_needed = {}
    ai_rewritten_claim = None
    detected_patterns = []
    rewrite_examples = []

    if request.method == "POST":
        user_text = request.form.get("claim_text", "").lower()
        # -------- PATTERN CLASSIFICATION -------- #
        for pattern, keywords in GREENWASHING_PATTERNS.items():
            for word in keywords:
                if word in user_text:
                    detected_patterns.append(pattern)
                    break

        # remove duplicates
        detected_patterns = list(set(detected_patterns))

        for term in VAGUE_TERMS:
            if term in user_text:
                found_terms.append(term)

        score = min(len(found_terms) * 20, 100)
        claim_strength = 100 - score

        evidence_confidence = 100

        evidence_confidence -= len(found_terms) * 15

        for term in found_terms:
            if term in EVIDENCE_CHECKLIST:
                evidence_confidence -= 10

        evidence_confidence = max(0, min(100, evidence_confidence))

        if score <= 20:
            risk_level = "LOW"
        elif score <= 60:
            risk_level = "MEDIUM"
        else:
            risk_level = "HIGH"

        for term in found_terms:
            if term in EVIDENCE_CHECKLIST:
                evidence_needed[term] = EVIDENCE_CHECKLIST[term]
            if term in REWRITE_SUGGESTIONS:
                rewrite_examples.append(REWRITE_SUGGESTIONS[term])
            # -------- AI-ASSISTED CLAIM REWRITE -------- #
            if found_terms:
                rewritten = user_text

                for term in found_terms:
                    if term in AI_REWRITE_TEMPLATES:
                        rewritten = rewritten.replace(
                            term,
                            AI_REWRITE_TEMPLATES[term]
                        )

                ai_rewritten_claim = rewritten.capitalize()

        

    return render_template(
        "index.html",
        user_text=user_text,
        found_terms=found_terms,
        score=score,
        risk_level=risk_level,
        claim_strength=claim_strength,
        explanations=TERM_EXPLANATIONS,
        evidence_needed=evidence_needed,
        evidence_confidence=evidence_confidence,
        detected_patterns=detected_patterns,
        ai_rewritten_claim=ai_rewritten_claim,
        rewrite_examples=rewrite_examples
    )

@app.route("/learn")
def learn():
    return render_template("learn.html")

if __name__ == "__main__":
    app.run(debug=True)