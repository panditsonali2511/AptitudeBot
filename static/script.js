let currentQuestionIndex = 0;
let questions = [];
let score = 0;

const chatArea = document.querySelector(".container");

/* ---------- Get Topic from URL ---------- */

const urlParams = new URLSearchParams(window.location.search);
const topic = urlParams.get("topic");

console.log("Topic received:", topic);

/* ---------- Load Questions ---------- */

async function loadQuestions() {

    if (!topic || topic === "null") {
        chatArea.innerHTML = "<p>No topic selected!</p>";
        return;
    }

    try {

        const response = await fetch("/get_questions?topic=" + encodeURIComponent(topic));
        questions = await response.json();

        console.log("Questions received:", questions);

        if (!questions || questions.length === 0) {
            chatArea.innerHTML = "<p>No questions found!</p>";
            return;
        }

        currentQuestionIndex = 0;
        score = 0;

        showQuestion();

    } catch (error) {
        console.error("Fetch error:", error);
        chatArea.innerHTML = "<p>Error loading questions!</p>";
    }
}

/* ---------- Show Question ---------- */

function showQuestion() {

    if (currentQuestionIndex >= questions.length) {

        chatArea.innerHTML = `
            <h2>Quiz Completed 🎉</h2>
            <p>Your Score: ${score} / ${questions.length}</p>
            <a href="/">Go Home</a>
        `;

        return;
    }

    const q = questions[currentQuestionIndex];

    let optionsHTML = "";

    q.options.forEach(opt => {
        optionsHTML += `<button class="option-btn">${opt}</button><br><br>`;
    });

    const questionHTML = `
        <div id="quizBox">

            <p><strong>Question ${currentQuestionIndex + 1} of ${questions.length}</strong></p>

            <p>${q.question}</p>

            <div class="options">
                ${optionsHTML}
            </div>

            <p id="result"></p>

        </div>
    `;

    chatArea.innerHTML = questionHTML;

    /* Attach click events safely */

    const buttons = document.querySelectorAll(".option-btn");

    buttons.forEach(btn => {

        btn.addEventListener("click", function () {
            checkAnswer(this.innerText);
        });

    });

}

/* ---------- Check Answer ---------- */

function checkAnswer(selected) {

    const correct = questions[currentQuestionIndex].answer.trim().toLowerCase();
    const chosen = selected.trim().toLowerCase();

    const result = document.getElementById("result");
    const buttons = document.querySelectorAll(".option-btn");

    buttons.forEach(btn => {

        btn.disabled = true;

        const btnText = btn.innerText.trim().toLowerCase();

        if (btnText === correct) {
            btn.style.backgroundColor = "green";
            btn.style.color = "white";
        }

        if (btnText === chosen && chosen !== correct) {
            btn.style.backgroundColor = "red";
            btn.style.color = "white";
        }

    });

    if (chosen === correct) {
        score++;
        result.innerHTML = "Correct ✅";
    } else {
        result.innerHTML = "Wrong ❌";
    }

    setTimeout(() => {

        currentQuestionIndex++;
        showQuestion();

    }, 1000);
}

/* ---------- Start Quiz ---------- */

loadQuestions();