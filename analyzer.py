from textblob import TextBlob


def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > 0.3:
        sentiment = "Positive"
    elif polarity < -0.2:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return sentiment, polarity


def analyze_clarity(text):
    word_count = len(text.split())

    if word_count > 120:
        return "High"
    elif word_count > 60:
        return "Medium"
    else:
        return "Low"


def analyze_confidence(text):
    confident_words = [
        "definitely",
        "clearly",
        "strong",
        "confident",
        "sure",
        "successfully",
        "achieved",
        "improved"
    ]

    score = sum(word in text.lower() for word in confident_words)

    if score >= 3:
        return "High"
    elif score >= 1:
        return "Medium"
    else:
        return "Low"


def technical_depth(text):
    tech_keywords = [
        "algorithm",
        "architecture",
        "scalable",
        "database",
        "optimization",
        "api",
        "pipeline",
        "microservices",
        "machine learning",
        "model",
        "performance"
    ]

    score = sum(word in text.lower() for word in tech_keywords)

    if score >= 4:
        return "High"
    elif score >= 2:
        return "Medium"
    else:
        return "Low"


def generate_report(text):

    sentiment, polarity = analyze_sentiment(text)
    clarity = analyze_clarity(text)
    confidence = analyze_confidence(text)
    tech = technical_depth(text)

    # Base candidate score
    score = (polarity + 1) * 5

    strengths = []
    weaknesses = []
    suggestions = []

    # Strength detection
    if tech == "High":
        strengths.append(
            "Demonstrates strong understanding of technical concepts and system architecture."
        )

    if confidence in ["High", "Medium"]:
        strengths.append(
            "Candidate communicates ideas with a confident tone."
        )

    if sentiment == "Positive":
        strengths.append(
            "Positive and solution-oriented response detected."
        )

    # Weakness detection
    if clarity == "Low":
        weaknesses.append(
            "Response is relatively short and lacks deeper explanation."
        )

    if tech == "Low":
        weaknesses.append(
            "Limited technical terminology detected in the response."
        )

    if confidence == "Low":
        weaknesses.append(
            "Response language indicates lower confidence."
        )

    # Suggestions
    if clarity == "Low":
        suggestions.append(
            "Provide more detailed explanations with examples or real-world scenarios."
        )

    if confidence == "Low":
        suggestions.append(
            "Use assertive language to demonstrate stronger confidence."
        )

    if tech == "Low":
        suggestions.append(
            "Include more technical details about tools, architecture, or algorithms used."
        )

    # Interview readiness score
    readiness_score = round(score + (1 if tech == "High" else 0.5), 2)

    report = {
        "Candidate Score": round(score, 2),
        "Interview Readiness Score": readiness_score,
        "Sentiment": sentiment,
        "Clarity": clarity,
        "Confidence": confidence,
        "Technical Depth": tech,
        "Strengths": strengths,
        "Weaknesses": weaknesses,
        "Suggestions": suggestions
    }

    return report