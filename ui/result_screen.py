import flet as ft
from typing import Callable
from theme.theme_manager import ThemeManager, ThemeConfig
from models.quiz import QuizSession

class ResultScreen(ft.Container):
    def __init__(
        self,
        session: QuizSession,
        theme_manager: ThemeManager,
        on_back_to_menu: Callable,
        on_retake_quiz: Callable
    ):
        super().__init__()
        self.session = session
        self.theme_manager = theme_manager
        self.on_back_to_menu = on_back_to_menu
        self.on_retake_quiz = on_retake_quiz
        self.show_correct_only: bool = False
        self.theme_manager.add_listener(self.apply_theme)
        self.build_ui()

    def _toggle_filter(self, correct_only: bool):
        if self.show_correct_only != correct_only:
            self.show_correct_only = correct_only
            self.build_ui()
            try:
                self.update()
            except Exception:
                pass

    def build_ui(self):
        theme = self.theme_manager.current_theme
        self.padding = ft.Padding.all(32)
        self.bgcolor = theme.bg_color

        accuracy = self.session.get_accuracy()
        score = self.session.calculate_score()
        total = self.session.total_questions
        formatted_time = self.session.get_formatted_time()

        # Grade / Rating
        if accuracy >= 90:
            badge_title = "MASTER LEVEL!"
            badge_color = theme.correct_border
            badge_icon = ft.Icons.EMOJI_EVENTS_ROUNDED
        elif accuracy >= 70:
            badge_title = "GREAT PERFORMANCE!"
            badge_color = theme.accent
            badge_icon = ft.Icons.STAR_ROUNDED
        elif accuracy >= 50:
            badge_title = "GOOD EFFORT!"
            badge_color = theme.text_primary
            badge_icon = ft.Icons.THUMBS_UP_DOWN_ROUNDED
        else:
            badge_title = "NEEDS REVIEW"
            badge_color = theme.incorrect_border
            badge_icon = ft.Icons.REPLAY_ROUNDED

        # Score Summary Card
        score_card = ft.Container(
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=12,
                controls=[
                    ft.Icon(badge_icon, size=48, color=badge_color),
                    ft.Text(badge_title, size=14, weight=ft.FontWeight.BOLD, color=badge_color),
                    ft.Row(
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=4,
                        controls=[
                            ft.Text(f"{score}", size=42, weight=ft.FontWeight.BOLD, color=theme.text_primary),
                            ft.Text(f"/ {total}", size=24, weight=ft.FontWeight.W_500, color=theme.text_secondary)
                        ]
                    ),
                    ft.Text(f"Accuracy: {accuracy:.1f}%  |  Time: {formatted_time}", size=14, color=theme.text_secondary),
                ]
            ),
            padding=28,
            bgcolor=theme.surface_color,
            border=ft.Border.all(1.5, badge_color),
            border_radius=16
        )

        # Review List Items
        review_items = []

        for idx, q in enumerate(self.session.questions):
            user_ans = self.session.get_user_answer(idx)
            is_correct = (user_ans == q.answer_index)

            # Filter mode logic
            if self.show_correct_only and not is_correct:
                continue

            status_icon = ft.Icons.CHECK_CIRCLE_ROUNDED if is_correct else ft.Icons.CANCEL_ROUNDED
            status_color = theme.correct_border if is_correct else theme.incorrect_border

            user_str = q.options[user_ans] if (user_ans is not None and user_ans < len(q.options)) else "Not answered"
            correct_str = q.options[q.answer_index]

            item = ft.Container(
                content=ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.START,
                    spacing=6,
                    controls=[
                        ft.Row(
                            controls=[
                                ft.Icon(status_icon, color=status_color, size=18),
                                ft.Text(f"Q{idx + 1}. {q.text}", size=14, weight=ft.FontWeight.BOLD, color=theme.text_primary, expand=True)
                            ],
                            alignment=ft.MainAxisAlignment.START
                        ),
                        ft.Row(
                            controls=[
                                ft.Text("Answer: " if is_correct else "Your Answer: ", size=12, weight=ft.FontWeight.W_600, color=theme.text_secondary),
                                ft.Text(user_str, size=12, color=status_color, weight=ft.FontWeight.W_500)
                            ]
                        ),
                        ft.Row(
                            controls=[
                                ft.Text("Correct Answer: ", size=12, weight=ft.FontWeight.W_600, color=theme.text_secondary),
                                ft.Text(correct_str, size=12, color=theme.correct_text, weight=ft.FontWeight.W_500)
                            ],
                            visible=not is_correct
                        ),
                        ft.Text(f"Explanation: {q.explanation}", size=11, color=theme.text_secondary, visible=bool(q.explanation))
                    ]
                ),
                padding=14,
                bgcolor=theme.surface_color,
                border=ft.Border.all(1, theme.border_color),
                border_radius=10
            )
            review_items.append(item)

        # Filter mode buttons
        filter_all_btn = ft.ElevatedButton(
            content=ft.Text("All Questions", size=12, weight=ft.FontWeight.BOLD, color=theme.accent_text if not self.show_correct_only else theme.text_primary),
            style=ft.ButtonStyle(
                bgcolor=theme.accent if not self.show_correct_only else theme.surface_variant,
                padding=ft.Padding.symmetric(horizontal=16, vertical=10)
            ),
            on_click=lambda _: self._toggle_filter(False)
        )

        filter_correct_btn = ft.ElevatedButton(
            content=ft.Text("✅ Correct Only Mode", size=12, weight=ft.FontWeight.BOLD, color=theme.accent_text if self.show_correct_only else theme.text_primary),
            style=ft.ButtonStyle(
                bgcolor=theme.correct_border if self.show_correct_only else theme.surface_variant,
                padding=ft.Padding.symmetric(horizontal=16, vertical=10)
            ),
            on_click=lambda _: self._toggle_filter(True)
        )

        filter_row = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Text("Review Mode:", size=14, weight=ft.FontWeight.BOLD, color=theme.text_primary),
                ft.Row([filter_all_btn, filter_correct_btn], spacing=8)
            ]
        )

        # Action Buttons
        retake_btn = ft.ElevatedButton(
            content=ft.Row([
                ft.Icon(ft.Icons.REPLAY_ROUNDED, color=theme.accent_text, size=16),
                ft.Text("Retake Quiz", size=15, weight=ft.FontWeight.BOLD, color=theme.accent_text)
            ]),
            style=ft.ButtonStyle(
                bgcolor=theme.accent,
                padding=ft.Padding.symmetric(horizontal=24, vertical=16)
            ),
            on_click=lambda _: self.on_retake_quiz()
        )

        menu_btn = ft.OutlinedButton(
            content=ft.Row([
                ft.Icon(ft.Icons.HOME_ROUNDED, color=theme.text_primary, size=16),
                ft.Text("Back to Menu", size=15, weight=ft.FontWeight.W_600, color=theme.text_primary)
            ]),
            style=ft.ButtonStyle(
                side=ft.BorderSide(1, theme.border_color),
                padding=ft.Padding.symmetric(horizontal=24, vertical=16)
            ),
            on_click=lambda _: self.on_back_to_menu()
        )

        action_row = ft.Row(
            controls=[menu_btn, retake_btn],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=16
        )

        self.content = ft.Column(
            controls=[
                ft.Text("QUIZ COMPLETED", size=12, weight=ft.FontWeight.BOLD, color=theme.accent),
                score_card,
                ft.Container(height=4),
                filter_row,
                ft.Column(controls=review_items, spacing=10),
                ft.Container(height=12),
                action_row
            ],
            scroll=ft.ScrollMode.AUTO,
            spacing=16
        )

    def apply_theme(self, theme: ThemeConfig):
        self.bgcolor = theme.bg_color
        self.build_ui()
        if self.page:
            self.update()

    def handle_keyboard(self, key_name: str):
        if not key_name:
            return
        key_clean = key_name.upper().strip()
        if key_clean in ["SPACE", "ENTER", "NUMPAD ENTER"]:
            self.on_retake_quiz()
        elif key_clean == "BACKSPACE":
            self.on_back_to_menu()
