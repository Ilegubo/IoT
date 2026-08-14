import sys
import os
import time

# Ensure root directory is in sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.question import load_questions_for_course, Question
from models.quiz import QuizSession
from theme.theme_manager import ThemeManager, THEMES

def run_tests():
    print("==========================================")
    print("RUNNING AUTOMATED UNIT & INTEGRATION TESTS")
    print("==========================================")

    # 1. Test JSON Question Data Loading
    courses = ["iot", "iot_subjective", "ml", "dsp", "routing"]
    for c_key in courses:
        questions = load_questions_for_course(c_key)
        assert len(questions) > 0, f"Failed to load questions for course '{c_key}'"
        print(f"[PASS] Course '{c_key}': Successfully loaded {len(questions)} questions.")
        
        # Validate individual question structure
        for q in questions:
            assert isinstance(q.id, int), f"Invalid ID in {q}"
            assert len(q.text) > 0, f"Empty text in {q}"
            if c_key != "iot_subjective":
                assert len(q.options) >= 2, f"Fewer than 2 options in {q}"
            assert 0 <= q.answer_index < len(q.options), f"Invalid answer_index in {q}"
    
    # 2. Test IoT Question Specifics
    iot_qs = load_questions_for_course("iot")
    first_iot = iot_qs[0]
    assert "6LoWPAN" in first_iot.text, f"Unexpected first IoT question: {first_iot.text}"
    assert first_iot.answer_index == 1
    print(f"[PASS] IoT Module First Question Verified: '{first_iot.text}'")

    # 3. Test ThemeManager (All 5 Themes)
    tm = ThemeManager(initial_theme_key="dark modern")
    assert tm.current_key == "dark modern"
    
    theme_keys = ["solarized dark", "solarized light", "cursor dark", "light modern", "dark modern", "glassmorphism"]
    for key in theme_keys:
        tm.set_theme(key)
        assert tm.current_key == key
        cfg = tm.current_theme
        assert cfg.bg_color is not None
        assert cfg.correct_border is not None
        assert cfg.incorrect_border is not None
        print(f"[PASS] Theme '{key}' configured properly: bg={cfg.bg_color}, accent={cfg.accent}")

    # 4. Test QuizSession Logic
    session = QuizSession(course_name="Internet of Things", course_key="iot", questions=iot_qs)
    assert session.total_questions == len(iot_qs)
    assert session.current_index == 0
    assert session.calculate_score() == 0
    assert session.get_accuracy() == 0.0

    # Answer Q0 correctly (answer_index is 1)
    is_correct = session.select_option(1)
    assert is_correct is True
    assert session.calculate_score() == 1
    print("[PASS] Q0 Option Selection correctly scored.")

    # Move next
    has_next = session.next_question()
    assert has_next is True
    assert session.current_index == 1

    # Answer Q1 incorrectly (correct is 1 (CoAP), select 0 (HTTP))
    is_correct = session.select_option(0)
    assert is_correct is False
    assert session.calculate_score() == 1

    # Check accuracy calculation
    acc = session.get_accuracy()
    expected_acc = (1 / len(iot_qs)) * 100.0
    assert abs(acc - expected_acc) < 0.01
    print(f"[PASS] Quiz Accuracy calculation verified: {acc:.2f}%")

    # Test formatted time
    session.start_time = time.time() - 3665  # 1h 01m 05s
    assert session.get_formatted_time() == "1h 01m 05s"
    session.start_time = time.time() - 75    # 1m 15s
    assert session.get_formatted_time() == "1m 15s"
    session.start_time = time.time() - 15    # 15s
    assert session.get_formatted_time() == "15s"
    print("[PASS] Time formatting (hr, min, sec) verified.")

    # Reset
    session.reset()
    assert session.current_index == 0
    assert session.calculate_score() == 0
    print("[PASS] Quiz Session Reset verified.")

    # 5. Test QuizScreen Keyboard Handler (A, B, C, D, 1, 2, 3, 4)
    from ui.quiz_screen import QuizScreen
    qs_ui = QuizScreen(session=session, theme_manager=tm, on_back_to_menu=lambda: None, on_finish_quiz=lambda s: None)
    
    # Test pressing 'B' (index 1) for Q0
    qs_ui.handle_keyboard("B")
    assert session.get_user_answer() == 1
    assert session.calculate_score() == 1
    print("[PASS] QuizScreen handle_keyboard('B') successfully selected Option B.")

    # Test reveal answer capability
    session.reset()
    qs_ui.build_ui()
    assert session.is_current_revealed() is False
    qs_ui._handle_reveal()
    assert session.is_current_revealed() is True
    print("[PASS] Reveal Answer functionality verified.")

    print("\n==========================================")
    print("ALL TESTS PASSED SUCCESSFULLY! (100% CLEAN)")
    print("==========================================")

if __name__ == "__main__":
    run_tests()
