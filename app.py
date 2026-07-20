from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>🎓 AI Study Planner</h1>
    <h2>Welcome to our IBM SkillsBuild Project!</h2>
    <p>This is our first Flask web application.</p>
    """

if __name__ == "__main__":
    app.run(debug=True)
    if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    