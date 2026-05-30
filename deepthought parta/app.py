from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    text = data.get("transcript", "").lower().strip()

    if not text:
        return jsonify({"error": "Please enter feedback text"}), 400

    score = 50
    strengths = []
    improvements = []

    if len(text.split()) < 5:
        score = 20
        summary = "The feedback is too short to analyze properly."
        strengths = ["Basic input provided"]
        improvements = ["Provide detailed supervisor feedback"]

    else:
        positive_words = [
            "excellent", "outstanding", "good", "great", "strong",
            "completed", "deadline", "communication", "confidence",
            "documentation", "collaborated", "team", "professional",
            "quality", "timely", "effective", "dedicated"
        ]

        negative_words = [
            "poor", "late", "weak", "bad", "incomplete",
            "unclear", "missed", "improve", "needs",
            "lack", "mistake", "delay"
        ]

        for word in positive_words:
            if word in text:
                score += 4

        for word in negative_words:
            if word in text:
                score -= 6

        score = max(0, min(score, 100))

        if "communication" in text:
            strengths.append("Good communication skills")
        if "completed" in text or "deadline" in text or "timely" in text:
            strengths.append("Completed tasks on time")
        if "documentation" in text:
            strengths.append("Maintained good documentation")
        if "confidence" in text:
            strengths.append("Showed confidence")
        if "team" in text or "collaborated" in text:
            strengths.append("Worked well with the team")
        if "professional" in text:
            strengths.append("Professional work attitude")

        if "improve" in text or "needs" in text:
            improvements.append("Needs improvement in mentioned areas")
        if "documentation" not in text:
            improvements.append("Improve documentation quality")
        if "confidence" not in text:
            improvements.append("Improve confidence during presentations")

        if not strengths:
            strengths = ["Shows basic performance"]

        if not improvements:
            improvements = ["Continue maintaining good performance"]

        summary = "The feedback was analyzed successfully based on performance keywords."

    return jsonify({
        "score": score,
        "summary": summary,
        "strengths": strengths,
        "improvements": improvements
    })


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)