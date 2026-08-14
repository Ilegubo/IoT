class QuizApp {
  constructor() {
    this.selectedCourseKey = "iot";
    this.currentQuestions = [];
    this.currentIndex = 0;
    this.userAnswers = {}; // questionIndex -> chosen option index
    this.revealedQuestions = {}; // questionIndex -> is revealed
    this.highlightedOptionIndex = null;
    this.showCorrectOnly = false;
    this.startTime = 0;
    this.timerInterval = null;
    this.elapsedSeconds = 0;

    this.initDOM();
    this.bindEvents();
    this.renderMenu();
  }

  initDOM() {
    // Screens
    this.menuScreen = document.getElementById("menu-screen");
    this.quizScreen = document.getElementById("quiz-screen");
    this.resultScreen = document.getElementById("result-screen");

    // Menu elements
    this.courseCardsContainer = document.getElementById("course-cards-container");
    this.startQuizBtn = document.getElementById("start-quiz-btn");
    this.themeDropdown = document.getElementById("theme-dropdown");

    // Quiz elements
    this.coursePill = document.getElementById("quiz-course-pill");
    this.timerDisplay = document.getElementById("timer-display");
    this.scoreDisplay = document.getElementById("score-display");
    this.progressText = document.getElementById("progress-text");
    this.progressPercent = document.getElementById("progress-percent");
    this.progressFill = document.getElementById("progress-fill");

    this.categoryTag = document.getElementById("question-category");
    this.questionText = document.getElementById("question-text");
    this.optionsList = document.getElementById("options-list");
    this.explanationBox = document.getElementById("explanation-box");
    this.explanationText = document.getElementById("explanation-text");

    this.prevBtn = document.getElementById("prev-btn");
    this.revealBtn = document.getElementById("reveal-btn");
    this.nextBtn = document.getElementById("next-btn");
    this.backToMenuBtn = document.getElementById("back-to-menu-btn");

    // Result elements
    this.scoreSummaryCard = document.getElementById("score-summary-card");
    this.filterAllBtn = document.getElementById("filter-all-btn");
    this.filterCorrectBtn = document.getElementById("filter-correct-btn");
    this.reviewList = document.getElementById("review-list");
    this.retakeBtn = document.getElementById("retake-btn");
    this.resultMenuBtn = document.getElementById("result-menu-btn");
  }

  bindEvents() {
    // Theme Switcher
    if (this.themeDropdown) {
      this.themeDropdown.value = themeManager.currentThemeKey;
      this.themeDropdown.addEventListener("change", (e) => {
        themeManager.applyTheme(e.target.value);
      });
    }

    // Timer Toggle
    if (this.timerToggle) {
      this.timerToggle.checked = this.timerEnabled;
      this.timerToggle.addEventListener("change", (e) => {
        this.timerEnabled = e.target.checked;
      });
    }

    // Clear Cache Button
    const clearCacheBtn = document.getElementById("clear-cache-btn");
    if (clearCacheBtn) {
      clearCacheBtn.addEventListener("click", () => this.clearCache());
    }

    // Start Quiz Button
    if (this.startQuizBtn) {
      this.startQuizBtn.addEventListener("click", () => this.startQuiz());
    }

    // Navigation Buttons
    if (this.backToMenuBtn) {
      this.backToMenuBtn.addEventListener("click", () => this.showScreen("menu"));
    }
    if (this.prevBtn) {
      this.prevBtn.addEventListener("click", () => this.previousQuestion());
    }
    if (this.revealBtn) {
      this.revealBtn.addEventListener("click", () => this.revealCurrentAnswer());
    }
    if (this.nextBtn) {
      this.nextBtn.addEventListener("click", () => this.nextQuestion());
    }
    // Result Filters
    if (this.filterAllBtn) {
      this.filterAllBtn.addEventListener("click", () => {
        this.showCorrectOnly = false;
        this.renderResults();
      });
    }
    if (this.filterCorrectBtn) {
      this.filterCorrectBtn.addEventListener("click", () => {
        this.showCorrectOnly = true;
        this.renderResults();
      });
    }

    // Result Buttons
    if (this.retakeBtn) {
      this.retakeBtn.addEventListener("click", () => this.startQuiz());
    }
    if (this.resultMenuBtn) {
      this.resultMenuBtn.addEventListener("click", () => this.showScreen("menu"));
    }

    // Global Keyboard Listener
    document.addEventListener("keydown", (e) => this.handleKeyboard(e));
  }

  showScreen(screenName) {
    this.menuScreen.classList.add("hidden");
    this.quizScreen.classList.add("hidden");
    this.resultScreen.classList.add("hidden");

    if (screenName === "menu") {
      this.stopTimer();
      this.menuScreen.classList.remove("hidden");
      this.renderMenu();
    } else if (screenName === "quiz") {
      this.quizScreen.classList.remove("hidden");
      this.renderQuiz();
    } else if (screenName === "result") {
      this.stopTimer();
      this.resultScreen.classList.remove("hidden");
      this.renderResults();
    }
  }

  renderMenu() {
    const courses = [
      {
        key: "iot",
        title: "IoT Multiple Choice Exam",
        icon: "📡",
        description: "25 Official ENCE 356 Multiple Choice Revision Questions",
        featured: true
      },
      {
        key: "iot_subjective",
        title: "IoT Subjective & Applied Design Exam",
        icon: "📝",
        description: "Section B (Essay) & Section C (Applied Design) Exam Questions with Model Answers",
        featured: true
      },
      {
        key: "ml",
        title: "Machine Learning",
        icon: "🧠",
        description: "Supervised, Unsupervised, Deep Learning & Regularization",
        featured: false
      },
      {
        key: "dsp",
        title: "Digital Signal Processing",
        icon: "📊",
        description: "Nyquist Sampling, FFT, FIR/IIR Filters & Z-Transforms",
        featured: false
      },
      {
        key: "routing",
        title: "Routing & Switching",
        icon: "🔀",
        description: "OSPF, STP, CIDR Subnetting, VLANs & Switching Protocols",
        featured: false
      }
    ];

    this.courseCardsContainer.innerHTML = "";

    courses.forEach(course => {
      const qCount = (QUIZ_DATASET[course.key] && QUIZ_DATASET[course.key].questions) ? QUIZ_DATASET[course.key].questions.length : 0;
      const isSelected = course.key === this.selectedCourseKey;

      const card = document.createElement("div");
      card.className = `course-card ${isSelected ? "selected" : ""}`;
      card.innerHTML = `
        <div class="card-left">
          <div class="course-icon-wrapper">${course.icon}</div>
          <div class="course-info">
            <div class="course-info-header">
              <h3>${course.title}</h3>
              <span class="badge ${course.featured ? 'featured' : 'count'}">
                ${course.featured ? 'FEATURED' : `${qCount} Qs`}
              </span>
            </div>
            <p class="course-description">${course.description}</p>
          </div>
        </div>
        <div class="radio-indicator"></div>
      `;

      card.addEventListener("click", () => {
        this.selectedCourseKey = course.key;
        this.renderMenu();
      });

      this.courseCardsContainer.appendChild(card);
    });
  }

  startQuiz() {
    const courseData = QUIZ_DATASET[this.selectedCourseKey];
    if (!courseData || !courseData.questions || courseData.questions.length === 0) {
      alert("No questions available for this course.");
      return;
    }

    this.currentQuestions = courseData.questions;
    this.currentIndex = 0;
    this.userAnswers = {};
    this.revealedQuestions = {};
    this.highlightedOptionIndex = null;
    this.startTime = Date.now();
    this.elapsedSeconds = 0;

    this.startTimer();
    this.showScreen("quiz");
  }

  showToast(message, type = "success") {
    const container = document.getElementById("toast-container");
    if (!container) return;

    const toast = document.createElement("div");
    toast.className = `toast-message ${type}`;
    toast.innerHTML = `
      <span class="toast-icon">${type === 'success' ? '✅' : 'ℹ️'}</span>
      <span class="toast-text">${message}</span>
    `;

    container.appendChild(toast);
    setTimeout(() => toast.classList.add("show"), 10);

    setTimeout(() => {
      toast.classList.remove("show");
      setTimeout(() => toast.remove(), 300);
    }, 3000);
  }

  clearCache() {
    try {
      localStorage.clear();
      sessionStorage.clear();
      if ('caches' in window) {
        caches.keys().then(names => {
          names.forEach(name => caches.delete(name));
        });
      }
    } catch (e) {
      console.error("Cache clear error:", e);
    }
    
    // Display Toast Feedback
    this.showToast("Browser cache & local storage cleared successfully!", "success");

    // Reset settings
    setTimeout(() => {
      this.selectedCourseKey = "iot";
      this.timerEnabled = true;
      const timerToggle = document.getElementById("timer-toggle");
      if (timerToggle) timerToggle.checked = true;
      this.renderMenu();
    }, 500);
  }

  formatMarkdownText(text) {
    if (!text) return "";
    let lines = text.split("\n");
    let inTable = false;
    let html = "";
    let tableRows = [];

    const flushTable = () => {
      if (tableRows.length === 0) return;
      html += '<div class="table-responsive"><table class="markdown-table">';
      tableRows.forEach(row => {
        if (row.type === "header") {
          html += "<thead><tr>" + row.cells.map(c => `<th>${c}</th>`).join("") + "</tr></thead><tbody>";
        } else {
          html += "<tr>" + row.cells.map(c => `<td>${c}</td>`).join("") + "</tr>";
        }
      });
      html += "</tbody></table></div>";
      tableRows = [];
      inTable = false;
    };

    lines.forEach(line => {
      let trimmed = line.trim();
      if (trimmed.startsWith("|") && trimmed.includes("|")) {
        if (trimmed.includes("---")) return;
        let parts = trimmed.split("|");
        if (parts.length >= 3) {
          let cells = parts.slice(1, -1).map(c => c.trim());
          if (!inTable) {
            inTable = true;
            tableRows = [];
            tableRows.push({ type: "header", cells });
          } else {
            tableRows.push({ type: "data", cells });
          }
          return;
        }
      }
      
      if (inTable) {
        flushTable();
      }
      if (trimmed.startsWith("### ")) {
        html += `<h4 class="md-heading">${trimmed.replace("### ", "")}</h4>`;
      } else if (trimmed.startsWith("• ")) {
        html += `<p class="md-bullet">• ${trimmed.replace("• ", "")}</p>`;
      } else if (trimmed !== "") {
        html += `<p class="md-paragraph">${trimmed}</p>`;
      }
    });

    if (inTable) {
      flushTable();
    }

    return html.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
  }

  formatElapsedTime(totalSeconds) {
    if (!this.timerEnabled) {
      return "Timer Off";
    }
    const hrs = Math.floor(totalSeconds / 3600);
    const mins = Math.floor((totalSeconds % 3600) / 60);
    const secs = totalSeconds % 60;

    if (hrs > 0) {
      return `${hrs}h ${String(mins).padStart(2, '0')}m ${String(secs).padStart(2, '0')}s`;
    } else if (mins > 0) {
      return `${mins}m ${String(secs).padStart(2, '0')}s`;
    } else {
      return `${secs}s`;
    }
  }

  startTimer() {
    this.stopTimer();
    this.timerInterval = setInterval(() => {
      this.elapsedSeconds = Math.floor((Date.now() - this.startTime) / 1000);
      if (this.timerDisplay) {
        this.timerDisplay.textContent = this.formatElapsedTime(this.elapsedSeconds);
      }
    }, 1000);
  }

  stopTimer() {
    if (this.timerInterval) {
      clearInterval(this.timerInterval);
      this.timerInterval = null;
    }
  }

  renderQuiz() {
    const q = this.currentQuestions[this.currentIndex];
    const total = this.currentQuestions.length;
    const progressVal = ((this.currentIndex + 1) / total) * 100;

    // Header stats
    const courseInfo = QUIZ_DATASET[this.selectedCourseKey];
    this.coursePill.textContent = (courseInfo && courseInfo.course) ? courseInfo.course.toUpperCase() : this.selectedCourseKey.toUpperCase();
    this.timerDisplay.textContent = this.formatElapsedTime(this.elapsedSeconds);

    const answeredCount = Object.keys(this.userAnswers).length;
    let score = 0;
    Object.keys(this.userAnswers).forEach(idx => {
      if (this.userAnswers[idx] === this.currentQuestions[idx].answer_index) {
        score++;
      }
    });

    this.scoreDisplay.textContent = `${score}/${answeredCount}`;
    this.progressText.textContent = `Question ${this.currentIndex + 1} of ${total}`;
    this.progressPercent.textContent = `${Math.round(progressVal)}% Complete`;
    this.progressFill.style.width = `${progressVal}%`;

    // Question content
    this.categoryTag.textContent = q.category || "QUESTION";
    this.questionText.textContent = q.text;

    // Options rendering
    const labels = ["A", "B", "C", "D"];
    const userChoice = this.userAnswers[this.currentIndex];
    const isRevealed = !!this.revealedQuestions[this.currentIndex];
    const isAnswered = userChoice !== undefined || isRevealed;

    this.optionsList.innerHTML = "";

    q.options.forEach((optText, i) => {
      // Hide unselected incorrect options when answered/revealed to prevent layout shift
      if (isAnswered && (i !== q.answer_index && i !== userChoice)) {
        return;
      }

      const labelChar = labels[i] || (i + 1);
      const optCard = document.createElement("div");
      optCard.className = "option-card";

      if (isAnswered) {
        if (i === q.answer_index) {
          optCard.classList.add("correct");
        } else if (userChoice !== undefined && i === userChoice && i !== q.answer_index) {
          optCard.classList.add("incorrect");
        }
      } else {
        if (this.highlightedOptionIndex === i) {
          optCard.classList.add("focused");
        }
      }

      optCard.innerHTML = `
        <div class="option-badge">${labelChar}</div>
        <div class="option-label">${optText}</div>
        ${isAnswered && (i === q.answer_index || (userChoice !== undefined && i === userChoice)) ? `
          <div class="indicator-icon">${i === q.answer_index ? '✓' : '✗'}</div>
        ` : ''}
      `;

      optCard.addEventListener("click", () => {
        if (!isAnswered) this.selectOption(i);
      });
      this.optionsList.appendChild(optCard);
    });

    // Explanation Box
    if (isAnswered && q.explanation) {
      this.explanationBox.classList.remove("hidden");
      this.explanationText.innerHTML = this.formatMarkdownText(q.explanation);
    } else {
      this.explanationBox.classList.add("hidden");
    }

    // Navigation buttons
    this.prevBtn.disabled = (this.currentIndex === 0);
    if (this.revealBtn) {
      this.revealBtn.disabled = isRevealed;
    }
    this.nextBtn.innerHTML = (this.currentIndex === total - 1)
      ? `<span>Finish Quiz</span> ➔`
      : `<span>Next</span> ➔`;
  }

  selectOption(optionIndex) {
    this.userAnswers[this.currentIndex] = optionIndex;
    this.highlightedOptionIndex = optionIndex;
    this.renderQuiz();
  }

  revealCurrentAnswer() {
    this.revealedQuestions[this.currentIndex] = true;
    this.renderQuiz();
  }

  previousQuestion() {
    if (this.currentIndex > 0) {
      this.currentIndex--;
      this.highlightedOptionIndex = null;
      this.renderQuiz();
    } else {
      this.showScreen("menu");
    }
  }

  nextQuestion() {
    if (this.currentIndex < this.currentQuestions.length - 1) {
      this.currentIndex++;
      this.highlightedOptionIndex = null;
      this.renderQuiz();
    } else {
      this.showScreen("result");
    }
  }

  calculateScore() {
    let score = 0;
    this.currentQuestions.forEach((q, idx) => {
      if (this.userAnswers[idx] === q.answer_index) {
        score++;
      }
    });
    return score;
  }

  renderResults() {
    const total = this.currentQuestions.length;
    const score = this.calculateScore();
    const accuracy = total > 0 ? (score / total) * 100 : 0;

    let badgeTitle = "GOOD EFFORT!";
    let badgeIcon = "👍";

    if (accuracy >= 90) {
      badgeTitle = "MASTER LEVEL!";
      badgeIcon = "🏆";
    } else if (accuracy >= 70) {
      badgeTitle = "GREAT PERFORMANCE!";
      badgeIcon = "⭐";
    } else if (accuracy < 50) {
      badgeTitle = "NEEDS REVIEW";
      badgeIcon = "🔄";
    }

    this.scoreSummaryCard.innerHTML = `
      <div class="badge-icon">${badgeIcon}</div>
      <div class="badge-title">${badgeTitle}</div>
      <div class="score-display">${score} <span>/ ${total}</span></div>
      <div class="score-meta">Accuracy: ${accuracy.toFixed(1)}% | Time: ${this.formatElapsedTime(this.elapsedSeconds)}</div>
    `;

    if (this.filterAllBtn && this.filterCorrectBtn) {
      if (this.showCorrectOnly) {
        this.filterAllBtn.classList.remove("active");
        this.filterCorrectBtn.classList.add("active");
      } else {
        this.filterAllBtn.classList.add("active");
        this.filterCorrectBtn.classList.remove("active");
      }
    }

    this.reviewList.innerHTML = "";
    this.currentQuestions.forEach((q, idx) => {
      const userAns = this.userAnswers[idx];
      const isCorrect = userAns === q.answer_index;

      if (this.showCorrectOnly && !isCorrect) {
        return;
      }

      const userStr = (userAns !== undefined && q.options[userAns]) ? q.options[userAns] : "Not answered";
      const correctStr = q.options[q.answer_index];

      const item = document.createElement("div");
      item.className = "review-item";
      item.innerHTML = `
        <div class="review-q-header">
          <span>${isCorrect ? '✅' : '❌'}</span>
          <span>Q${idx + 1}. ${q.text}</span>
        </div>
        <div class="review-answer ${isCorrect ? 'correct-ans' : 'wrong-ans'}">
          <span class="label">${isCorrect ? 'Answer:' : 'Your Answer:'}</span> ${userStr}
        </div>
        ${!isCorrect ? `
          <div class="review-answer correct-ans">
            <span class="label">Correct Answer:</span> ${correctStr}
          </div>
        ` : ''}
        ${q.explanation ? `<div class="review-answer"><span class="label">Explanation:</span> ${q.explanation}</div>` : ''}
      `;
      this.reviewList.appendChild(item);
    });
  }

  handleKeyboard(e) {
    const key = e.key.toUpperCase();

    // Ignore keyboard input inside input/select fields
    if (["INPUT", "SELECT", "TEXTAREA"].includes(document.activeElement.tagName)) {
      return;
    }

    // Active Screen Routing
    if (!this.menuScreen.classList.contains("hidden")) {
      const courseKeys = ["iot", "iot_subjective", "ml", "dsp", "routing"];
      let currentIdx = courseKeys.indexOf(this.selectedCourseKey);
      if (currentIdx === -1) currentIdx = 0;

      if (key === "ARROWDOWN" || key === "ARROWRIGHT" || key === "RIGHT") {
        e.preventDefault();
        const nextIdx = (currentIdx + 1) % courseKeys.length;
        this.selectCourse(courseKeys[nextIdx]);
      } else if (key === "ARROWUP" || key === "ARROWLEFT" || key === "LEFT") {
        e.preventDefault();
        const prevIdx = (currentIdx - 1 + courseKeys.length) % courseKeys.length;
        this.selectCourse(courseKeys[prevIdx]);
      } else if (key === "ENTER" || key === " ") {
        e.preventDefault();
        this.startQuiz();
      }
    } else if (!this.quizScreen.classList.contains("hidden")) {
      const q = this.currentQuestions[this.currentIndex];
      if (!q) return;

      const optionMap = { "A": 0, "1": 0, "B": 1, "2": 1, "C": 2, "3": 2, "D": 3, "4": 3 };

      if (key in optionMap) {
        e.preventDefault();
        const idx = optionMap[key];
        if (idx < q.options.length) {
          this.selectOption(idx);
        }
      } else if (key === "ARROWDOWN") {
        e.preventDefault();
        const numOpts = q.options.length;
        this.highlightedOptionIndex = (this.highlightedOptionIndex === null) ? 0 : (this.highlightedOptionIndex + 1) % numOpts;
        this.renderQuiz();
      } else if (key === "ARROWUP") {
        e.preventDefault();
        const numOpts = q.options.length;
        this.highlightedOptionIndex = (this.highlightedOptionIndex === null) ? numOpts - 1 : (this.highlightedOptionIndex - 1 + numOpts) % numOpts;
        this.renderQuiz();
      } else if (key === "ARROWRIGHT" || key === "RIGHT") {
        e.preventDefault();
        this.nextQuestion();
      } else if (key === "ARROWLEFT" || key === "LEFT") {
        e.preventDefault();
        this.previousQuestion();
      } else if (key === "R") {
        e.preventDefault();
        this.revealCurrentAnswer();
      } else if (key === "ENTER" || key === " ") {
        e.preventDefault();
        if (this.userAnswers[this.currentIndex] === undefined && this.highlightedOptionIndex !== null) {
          this.selectOption(this.highlightedOptionIndex);
        } else {
          this.nextQuestion();
        }
      } else if (key === "BACKSPACE") {
        e.preventDefault();
        this.previousQuestion();
      }
    } else if (!this.resultScreen.classList.contains("hidden")) {
      if (key === "ENTER" || key === " ") {
        e.preventDefault();
        this.startQuiz();
      } else if (key === "BACKSPACE") {
        e.preventDefault();
        this.showScreen("menu");
      }
    }
  }
}

document.addEventListener("DOMContentLoaded", () => {
  window.app = new QuizApp();
});
