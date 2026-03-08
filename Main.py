import sqlite3
import time

def save_score(name, category, difficulty_level, score, total):
    conn = sqlite3.connect("aptitude_bot.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO scores (name, category, level, score, total_questions)
    VALUES (?, ?, ?, ?, ?)
    """, (name, category, difficulty_level, score, total))

    conn.commit()
    conn.close()

def connect_db():
    return sqlite3.connect("aptitude_bot.db")

def get_topics():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT topic FROM questions")
    topics = cursor.fetchall()
    conn.close()
    return [t[0] for t in topics]

def start_quiz(topic):
    conn = connect_db()
    cursor = conn.cursor()

    levels = ["Easy", "Medium", "Hard"]
    questions = []

    for level in levels:
        cursor.execute("""
        SELECT question, option1, option2, option3, option4, answer, explanation
        FROM questions
        WHERE topic=? AND level=?
        ORDER BY RANDOM()
        LIMIT 5
        """, (topic, level))

        questions.extend(cursor.fetchall())

    conn.close()

    if not questions:
        print("⚠ No questions found.")
        return 0

    score = 0

    option_map = {
        1: "A",
        2: "B",
        3: "C",
        4: "D"
    }

    for q in questions:
        print("\n---------------------------------")
        print("Question:", q[0])
        print("1.", q[1])
        print("2.", q[2])
        print("3.", q[3])
        print("4.", q[4])

        try:
            ans = int(input("Enter option number (1-4): "))
        except:
            print("Invalid input.")
            continue

        if option_map.get(ans) == q[5]:
            print("✅ Correct")
            score += 1
        else:
            print("❌ Wrong")
            print("Correct Answer:", q[5])
            print("Explanation:", q[6])

    return score

def doubt_mode():
    print("\nAsk your doubt (type 'exit' to stop)")

    while True:
        doubt = input("You: ").lower()

        if doubt == "exit":
            break

        if "percentage" in doubt:
            print("Bot: Percentage means value per 100. Formula = (Part/Whole) × 100")
        elif "profit" in doubt:
            print("Bot: Profit = Selling Price - Cost Price")
        elif "loss" in doubt:
            print("Bot: Loss = Cost Price - Selling Price")
        elif "time and work" in doubt:
            print("Bot: If A can do work in x days, 1 day's work = 1/x")
        else:
            print("Bot: I am still learning. Try asking about percentage, profit, loss, etc.")



def main():
    print("🎓 Placement Aptitude Training Chatbot")
    name = input("Enter your name: ")

    while True:
        print("\n1. Start Quiz")
        print("2. Ask Doubt")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            topics = get_topics()

            if not topics:
                print("⚠ No topics found. Run setup_database.py first.")
                continue

            print("\nAvailable Topics:")
            for i, t in enumerate(topics, 1):
                print(i, t)

            try:
                topic_choice = int(input("Select topic number: "))
                topic = topics[topic_choice - 1]
            except:
                print("Invalid topic selection.")
                continue

            difficulty = input("Choose difficulty (Easy/Medium/Hard): ").capitalize()

            score = start_quiz(topic)
            print(f"\nYour Score: {score}/5")
            save_score(name, topic, difficulty, score, 5)

        elif choice == "2":
            doubt_mode()

        elif choice == "3":
            print("Good luck for placements 💼")
            break

        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()