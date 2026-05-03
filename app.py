from flask import Flask, render_template, request

app = Flask(__name__)

def simple_sentiment(text):
    negative_words = ["tired", "exhausted", "sad", "angry", "stressed", "burnt", "overwhelmed","bad"]
    text = text.lower()
    for word in negative_words:
        if word in text:
            return -1
    return 1

def calculate_burnout(sleep, screen, study, mood, text):
    score = 0

    if sleep < 6:
        score += 2
    if sleep < 4:
        score += 2
    if sleep < 2:
        score += 2
    if screen > 6:
        score += 2
    if screen > 10:
        score += 2
    if screen > 14:
        score += 2
    if study > 8:
        score -= 2
    if study > 12:
        score -= 2
    if mood <= 2:
        score += 2
    if mood <= 3:
        score += 1
    if mood <= 5:
        score -= 1

    if text:
        sentiment = simple_sentiment(text)
        if sentiment < 0:
            score += 2

    return score

def get_status(score):
    if score <= 4:
        return "Healthy 😊"
    elif score <= 8:
        return "Warning 😐"
    elif score <=10:
        return "Burnout Risk 😫"
    else:
        return "Burned out 😵"

def get_color(score):
    if score <= 4:
        return "#00ffcc"
    elif score <= 8:
        return "#ffcc00"
    else:
        return "#ff4d6d"

def get_suggestions(sleep, screen, study, mood):
    tips = []

    if sleep < 6:
        tips.append("Get at least 7–8 hours of sleep.")
    if screen > 6:
        tips.append("Take a 15-min no-screen break.")
    if study > 8:
        tips.append("Try Pomodoro sessions (50-10).")
    if mood <= 2:
        tips.append("Talk to someone or relax with music.")

    if not tips:
        tips.append("You're balanced. Keep it up!")

    return tips

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        sleep = float(request.form["sleep"])
        screen = float(request.form["screen"])
        study = float(request.form["study"])
        mood = int(request.form["mood"])
        text = request.form["text"]

        score = calculate_burnout(sleep, screen, study, mood, text)
        status = get_status(score)
        color = get_color(score)
        tips = get_suggestions(sleep, screen, study, mood)

        return render_template("index.html",
                               result=True,
                               score=score,
                               status=status,
                               color=color,
                               tips=tips)

    return render_template("index.html", result=False)

if __name__ == "__main__":
    app.run(debug=True)
