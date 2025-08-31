function checkAnswer(question, answer) {
  let correctAnswers = {
    1: "phishing",
    2: "phishing",
    3: "legit"
  };

  let result = document.getElementById("answer" + question);

  if (answer === correctAnswers[question]) {
    result.innerHTML = "✅ Correct!";
    result.style.color = "green";
  } else {
    result.innerHTML = "❌ Incorrect. Be careful!";
    result.style.color = "red";
  }
}