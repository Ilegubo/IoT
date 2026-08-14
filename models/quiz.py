from typing import List, Dict, Optional
import time
from .question import Question

class QuizSession:
    def __init__(self, course_name: str, course_key: str, questions: List[Question], timer_enabled: bool = True):
        self.course_name: str = course_name
        self.course_key: str = course_key
        self.questions: List[Question] = questions
        self.timer_enabled: bool = timer_enabled
        self.current_index: int = 0
        self.user_answers: Dict[int, int] = {}  # index -> chosen option index
        self.revealed_questions: Dict[int, bool] = {}  # index -> is revealed
        self.start_time: float = time.time()
        self.end_time: Optional[float] = None

    @property
    def total_questions(self) -> int:
        return len(self.questions)

    def get_current_question(self) -> Optional[Question]:
        if 0 <= self.current_index < len(self.questions):
            return self.questions[self.current_index]
        return None

    def select_option(self, option_index: int) -> bool:
        """Record option selection for current question. Returns True if correct."""
        if not self.get_current_question():
            return False
        
        self.user_answers[self.current_index] = option_index
        correct_index = self.questions[self.current_index].answer_index
        return option_index == correct_index

    def reveal_current_answer(self):
        self.revealed_questions[self.current_index] = True

    def is_current_revealed(self) -> bool:
        return self.revealed_questions.get(self.current_index, False)

    def is_current_answered(self) -> bool:
        return self.current_index in self.user_answers

    def get_user_answer(self, index: Optional[int] = None) -> Optional[int]:
        if index is None:
            index = self.current_index
        return self.user_answers.get(index)

    def next_question(self) -> bool:
        if self.current_index < self.total_questions - 1:
            self.current_index += 1
            return True
        else:
            if self.end_time is None:
                self.end_time = time.time()
            return False

    def previous_question(self) -> bool:
        if self.current_index > 0:
            self.current_index -= 1
            return True
        return False

    def calculate_score(self) -> int:
        score = 0
        for idx, question in enumerate(self.questions):
            if idx in self.user_answers and self.user_answers[idx] == question.answer_index:
                score += 1
        return score

    def get_accuracy(self) -> float:
        if self.total_questions == 0:
            return 0.0
        return (self.calculate_score() / self.total_questions) * 100.0

    def get_elapsed_seconds(self) -> int:
        end = self.end_time if self.end_time is not None else time.time()
        return max(0, int(end - self.start_time))

    def get_formatted_time(self) -> str:
        if not self.timer_enabled:
            return "Timer Disabled"
        total_seconds = self.get_elapsed_seconds()
        hrs = total_seconds // 3600
        mins = (total_seconds % 3600) // 60
        secs = total_seconds % 60

        if hrs > 0:
            return f"{hrs}h {mins:02d}m {secs:02d}s"
        elif mins > 0:
            return f"{mins}m {secs:02d}s"
        else:
            return f"{secs}s"

    def reset(self):
        self.current_index = 0
        self.user_answers.clear()
        self.revealed_questions.clear()
        self.start_time = time.time()
        self.end_time = None
