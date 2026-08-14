import flet as ft
from typing import Optional
from theme.theme_manager import ThemeManager, ThemeConfig
from models.question import load_questions_for_course
from models.quiz import QuizSession
from ui.menu_screen import MenuScreen
from ui.quiz_screen import QuizScreen
from ui.result_screen import ResultScreen

class AppNavigator:
    def __init__(self, page: ft.Page, theme_manager: ThemeManager):
        self.page = page
        self.theme_manager = theme_manager
        
        self.current_screen_name: str = "menu"
        self.current_screen_obj = None
        self.active_session: Optional[QuizSession] = None

        # Bind theme manager to page settings
        self.theme_manager.add_listener(self.apply_page_theme)
        
        # Attach page keyboard event listener
        self.page.on_keyboard_event = self._on_keyboard_event

        # Show initial menu screen
        self.show_menu()

    def apply_page_theme(self, theme: ThemeConfig):
        self.page.bgcolor = theme.bg_color
        self.page.update()

    def show_menu(self):
        self.current_screen_name = "menu"
        self.current_screen_obj = MenuScreen(
            theme_manager=self.theme_manager,
            on_start_quiz=self.start_quiz
        )
        self.page.controls = [self.current_screen_obj]
        self.apply_page_theme(self.theme_manager.current_theme)
        self.page.update()

    def start_quiz(self, course_key: str, course_name: str, timer_enabled: bool = True):
        questions = load_questions_for_course(course_key)
        if not questions:
            print(f"No questions loaded for {course_key}")
            return

        self.active_session = QuizSession(
            course_name=course_name,
            course_key=course_key,
            questions=questions,
            timer_enabled=timer_enabled
        )
        
        self.current_screen_name = "quiz"
        self.current_screen_obj = QuizScreen(
            session=self.active_session,
            theme_manager=self.theme_manager,
            on_back_to_menu=self.show_menu,
            on_finish_quiz=self.show_results
        )
        self.page.controls = [self.current_screen_obj]
        self.apply_page_theme(self.theme_manager.current_theme)
        self.page.update()

    def show_results(self, session: QuizSession):
        self.current_screen_name = "result"
        self.current_screen_obj = ResultScreen(
            session=session,
            theme_manager=self.theme_manager,
            on_retake_quiz=lambda: self.start_quiz(session.course_key, session.course_name),
            on_back_to_menu=self.show_menu
        )
        self.page.controls = [self.current_screen_obj]
        self.apply_page_theme(self.theme_manager.current_theme)
        self.page.update()

    def _on_keyboard_event(self, e: ft.KeyboardEvent):
        key = e.key
        if self.current_screen_obj and hasattr(self.current_screen_obj, "handle_keyboard"):
            self.current_screen_obj.handle_keyboard(key)
