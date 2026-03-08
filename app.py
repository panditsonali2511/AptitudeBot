from flask import Flask, render_template, request, jsonify
import sqlite3
from groq import Groq

app = Flask(__name__)

DB_PATH = "aptitude_bot.db"

client = Groq(api_key="YOUR API KEY HERE")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/quiz")
def quiz():
    return render_template("quiz.html")


# -------- GET TOPICS --------

@app.route("/get_topics")
def get_topics():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT DISTINCT topic FROM questions")

    topics = [row[0] for row in cursor.fetchall()]

    conn.close()

    return jsonify(topics)


# -------- GET QUESTIONS --------

@app.route("/get_questions")
def get_questions():

    topic = request.args.get("topic")

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT question, option1, option2, option3, option4, answer
        FROM questions
        WHERE topic=?
    """, (topic,))

    rows = cursor.fetchall()
    conn.close()

    questions = []

    for row in rows:
        questions.append({
            "question": row["question"],
            "options": [
                row["option1"],
                row["option2"],
                row["option3"],
                row["option4"]
            ],
            "answer": row["answer"]
        })

    return jsonify(questions)


@app.route("/ask_doubt", methods=["POST"])
def ask_doubt():

    data = request.get_json()
    question = data["question"]

    try:

        chat = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "user",
                    "content": question
                }
            ]
        )

        answer = chat.choices[0].message.content

        return jsonify({"answer": answer})

    except Exception as e:

        print("AI ERROR:", e)

        return jsonify({
            "answer": "AI error occurred. Check terminal."
        })
if __name__ == "__main__":
    app.run(debug=True)