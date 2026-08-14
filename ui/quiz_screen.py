import flet as ft
from typing import Callable, Optional
from theme.theme_manager import ThemeManager, ThemeConfig
from models.quiz import QuizSession
from models.question import Question

class QuizScreen(ft.Container):
    def __init__(
        self,
        session: QuizSession,
        theme_manager: ThemeManager,
        on_back_to_menu: Callable[[], None],
        on_finish_quiz: Callable[[QuizSession], None]
    ):
        super().__init__()
        self.session = session
        self.theme_manager = theme_manager
        self.on_back_to_menu = on_back_to_menu
        self.on_finish_quiz = on_finish_quiz
        self.expand = True

        self.highlighted_option_index: Optional[int] = None
        self.theme_manager.add_listener(self.apply_theme)
        self.build_ui()

    def build_ui(self):
        theme = self.theme_manager.current_theme
        self.padding = ft.Padding.all(28)
        self.bgcolor = theme.bg_color

        question: Optional[Question] = self.session.get_current_question()
        if not question:
            self.content = ft.Text("No questions available.", color=theme.text_primary)
            return

        total_q = self.session.total_questions
        curr_idx = self.session.current_index
        progress_val = (curr_idx + 1) / max(1, total_q)

        # Header Bar
        header = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.OutlinedButton(
                    content=ft.Row(
                        controls=[
                            ft.Icon(ft.Icons.ARROW_BACK_ROUNDED, size=16, color=theme.text_primary),
                            ft.Text("Menu", size=13, weight=ft.FontWeight.W_500, color=theme.text_primary)
                        ],
                        spacing=4
                    ),
                    style=ft.ButtonStyle(
                        side=ft.BorderSide(1, theme.border_color),
                        padding=ft.Padding.symmetric(horizontal=12, vertical=10)
                    ),
                    on_click=lambda _: self.on_back_to_menu()
                ),
                ft.Container(
                    content=ft.Text(
                        self.session.course_name.upper(),
                        size=12,
                        weight=ft.FontWeight.BOLD,
                        color=theme.accent
                    ),
                    padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                    bgcolor=theme.surface_variant,
                    border_radius=16
                ),
                ft.Row(
                    controls=[
                        ft.Icon(ft.Icons.TIMER_OUTLINED, size=16, color=theme.text_secondary),
                        ft.Text(
                            self.session.get_formatted_time(),
                            size=13,
                            color=theme.text_secondary,
                            weight=ft.FontWeight.W_500
                        ),
                        ft.Container(width=12),
                        ft.Icon(ft.Icons.CHECK_CIRCLE_OUTLINE, size=16, color=theme.correct_border),
                        ft.Text(
                            f"{self.session.calculate_score()}/{curr_idx if self.session.is_current_answered() else curr_idx}",
                            size=13,
                            color=theme.text_primary,
                            weight=ft.FontWeight.BOLD
                        )
                    ],
                    spacing=4
                )
            ]
        )

        # Progress Bar & Counter
        progress_bar = ft.Column(
            spacing=6,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text(
                            f"Question {curr_idx + 1} of {total_q}",
                            size=13,
                            weight=ft.FontWeight.W_600,
                            color=theme.text_secondary
                        ),
                        ft.Text(
                            f"{int(progress_val * 100)}% Complete",
                            size=12,
                            color=theme.text_secondary
                        )
                    ]
                ),
                ft.ProgressBar(
                    value=progress_val,
                    color=theme.accent,
                    bgcolor=theme.surface_variant,
                    height=6
                )
            ]
        )

        # Question Card
        category_badge = ft.Container(
            content=ft.Text(
                question.category.upper() if question.category else "QUESTION",
                size=10,
                weight=ft.FontWeight.BOLD,
                color=theme.accent
            ),
            padding=ft.Padding.symmetric(horizontal=8, vertical=3),
            bgcolor=theme.bg_color,
            border=ft.Border.all(1, theme.border_color),
            border_radius=6
        )

        question_card = ft.Container(
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.START,
                spacing=12,
                controls=[
                    category_badge,
                    ft.Text(
                        question.text,
                        size=18,
                        weight=ft.FontWeight.W_600,
                        color=theme.text_primary
                    )
                ]
            ),
            padding=24,
            bgcolor=theme.surface_color,
            border=ft.Border.all(1, theme.border_color),
            border_radius=14
        )

        # Options Container
        user_choice = self.session.get_user_answer()
        is_revealed = self.session.is_current_revealed()
        is_answered = (user_choice is not None) or is_revealed

        option_cards = []
        labels = ["A", "B", "C", "D"]

        for i, option_text in enumerate(question.options):
            label_char = labels[i] if i < len(labels) else str(i + 1)
            
            # Hide unselected incorrect options when answered/revealed to prevent layout shifts
            if is_answered and (i != question.answer_index and i != user_choice):
                continue

            # Determine styling based on selection state & correct answer
            bg = theme.option_bg
            border_color = theme.border_color
            border_width = 1
            text_color = theme.text_primary
            badge_bg = theme.surface_variant
            badge_text_color = theme.text_secondary

            if is_answered:
                if i == question.answer_index:
                    # Correct Answer (Subtle Green)
                    bg = theme.correct_bg
                    border_color = theme.correct_border
                    border_width = 2
                    text_color = theme.correct_text
                    badge_bg = theme.correct_border
                    badge_text_color = "#ffffff"
                elif user_choice is not None and i == user_choice and i != question.answer_index:
                    # Incorrect Selected Answer (Subtle Red)
                    bg = theme.incorrect_bg
                    border_color = theme.incorrect_border
                    border_width = 2
                    text_color = theme.incorrect_text
                    badge_bg = theme.incorrect_border
                    badge_text_color = "#ffffff"
            else:
                if self.highlighted_option_index == i:
                    bg = theme.option_hover_bg
                    border_color = theme.accent
                    border_width = 1.5

            option_row = ft.Row(
                controls=[
                    ft.Container(
                        content=ft.Text(
                            label_char,
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color=badge_text_color
                        ),
                        width=32,
                        height=32,
                        alignment=ft.Alignment.CENTER,
                        bgcolor=badge_bg,
                        border_radius=8
                    ),
                    ft.Text(
                        option_text,
                        size=15,
                        color=text_color,
                        weight=ft.FontWeight.W_500 if (is_answered and (i == question.answer_index or i == user_choice)) else ft.FontWeight.NORMAL,
                        expand=True
                    ),
                    # Subtle icon indicator when answered/revealed
                    ft.Icon(
                        ft.Icons.CHECK_CIRCLE_ROUNDED if i == question.answer_index else ft.Icons.CANCEL_ROUNDED,
                        color=theme.correct_border if i == question.answer_index else theme.incorrect_border,
                        size=20,
                        visible=is_answered and (i == question.answer_index or (user_choice is not None and i == user_choice))
                    )
                ],
                alignment=ft.MainAxisAlignment.START,
                spacing=14
            )

            opt_card = ft.Container(
                content=option_row,
                padding=16,
                bgcolor=bg,
                border=ft.Border.all(border_width, border_color),
                border_radius=12,
                on_click=lambda e, opt_idx=i: self._select_option(opt_idx) if not is_answered else None
            )
            option_cards.append(opt_card)

        # Explanation box if answered or revealed
        explanation_box = ft.Container()
        if is_answered and question.explanation:
            explanation_box = ft.Container(
                content=ft.Row(
                    controls=[
                        ft.Icon(ft.Icons.INFO_OUTLINE_ROUNDED, color=theme.accent, size=18),
                        ft.Column(
                            controls=[
                                ft.Text("EXPLANATION", size=10, weight=ft.FontWeight.BOLD, color=theme.accent),
                                self._build_markdown_explanation(question.explanation, theme)
                            ],
                            spacing=4,
                            expand=True
                        )
                    ],
                    spacing=10,
                    alignment=ft.CrossAxisAlignment.START
                ),
                padding=14,
                bgcolor=theme.surface_variant,
                border=ft.Border.all(1, theme.border_color),
                border_radius=10
            )

        # Navigation Controls Footer (Single Line Alignment)
        prev_btn = ft.ElevatedButton(
            content=ft.Row([
                ft.Icon(ft.Icons.ARROW_BACK, size=14, color=theme.prev_btn_text),
                ft.Text("Previous", size=13, weight=ft.FontWeight.BOLD, color=theme.prev_btn_text)
            ], spacing=4),
            style=ft.ButtonStyle(
                bgcolor=theme.prev_btn_bg,
                color=theme.prev_btn_text,
                padding=ft.Padding.symmetric(horizontal=16, vertical=14)
            ),
            on_click=lambda _: self._handle_previous(),
            disabled=(curr_idx == 0)
        )

        reveal_btn = ft.ElevatedButton(
            content=ft.Row([
                ft.Icon(ft.Icons.LIGHTBULB_OUTLINE_ROUNDED, size=14, color=theme.reveal_btn_text),
                ft.Text("Reveal Answer", size=13, weight=ft.FontWeight.BOLD, color=theme.reveal_btn_text)
            ], spacing=4),
            style=ft.ButtonStyle(
                bgcolor=theme.reveal_btn_bg,
                color=theme.reveal_btn_text,
                padding=ft.Padding.symmetric(horizontal=16, vertical=14)
            ),
            on_click=lambda _: self._handle_reveal(),
            disabled=is_revealed
        )

        next_text = "Finish Quiz" if (curr_idx == total_q - 1) else "Next Question"
        next_btn = ft.ElevatedButton(
            content=ft.Row([
                ft.Text(next_text, size=14, weight=ft.FontWeight.BOLD, color=theme.accent_text),
                ft.Icon(ft.Icons.ARROW_FORWARD, size=14, color=theme.accent_text)
            ], spacing=4),
            style=ft.ButtonStyle(
                bgcolor=theme.accent,
                color=theme.accent_text,
                padding=ft.Padding.symmetric(horizontal=20, vertical=14)
            ),
            on_click=lambda _: self._handle_next()
        )

        footer_buttons = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                prev_btn,
                reveal_btn,
                next_btn
            ]
        )

        shortcut_hints = ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    "Shortcuts: [A-D / 1-4] Select  |  [← / →] Prev / Next  |  [R] Reveal  |  [Space/Enter] Submit",
                    size=11,
                    color=theme.text_secondary
                )
            ]
        )

        main_body = ft.Column(
            controls=[
                question_card,
                ft.Column(controls=option_cards, spacing=10),
                explanation_box
            ],
            scroll=ft.ScrollMode.AUTO,
            spacing=14,
            expand=True
        )

        self.content = ft.Column(
            controls=[
                header,
                ft.Container(height=4),
                progress_bar,
                ft.Container(height=8),
                main_body,
                ft.Container(height=4),
                shortcut_hints,
                footer_buttons
            ],
            spacing=10,
            expand=True
        )

    def _select_option(self, option_index: int):
        # Allow selecting/changing option
        self.session.select_option(option_index)
        self.highlighted_option_index = option_index
        self.build_ui()
        try:
            self.update()
        except Exception:
            pass

    def _handle_reveal(self):
        self.session.reveal_current_answer()
        self.build_ui()
        try:
            self.update()
        except Exception:
            pass

    def _handle_previous(self):
        if self.session.previous_question():
            self.highlighted_option_index = None
            self.build_ui()
            try:
                self.update()
            except Exception:
                pass
        else:
            self.on_back_to_menu()

    def _handle_next(self):
        if self.session.next_question():
            self.highlighted_option_index = None
            self.build_ui()
            try:
                self.update()
            except Exception:
                pass
        else:
            self.on_finish_quiz(self.session)

    def apply_theme(self, theme: ThemeConfig):
        self.bgcolor = theme.bg_color
        self.build_ui()
        try:
            self.update()
        except Exception:
            pass

    def handle_keyboard(self, key_name: str):
        """Processes mapped keyboard events."""
        question = self.session.get_current_question()
        if not question or not key_name:
            return

        key_clean = key_name.upper().strip()

        # Map option selection keys: A, B, C, D or 1, 2, 3, 4
        option_map = {
            "A": 0, "1": 0,
            "B": 1, "2": 1,
            "C": 2, "3": 2,
            "D": 3, "4": 3
        }

        if key_clean in option_map:
            idx = option_map[key_clean]
            if idx < len(question.options):
                self._select_option(idx)

        elif key_clean in ["ARROWDOWN", "ARROW DOWN", "DOWN"]:
            num_opts = len(question.options)
            if self.highlighted_option_index is None:
                self.highlighted_option_index = 0
            else:
                self.highlighted_option_index = (self.highlighted_option_index + 1) % num_opts
            self.build_ui()
            try:
                self.update()
            except Exception:
                pass

        elif key_clean in ["ARROWUP", "ARROW UP", "UP"]:
            num_opts = len(question.options)
            if self.highlighted_option_index is None:
                self.highlighted_option_index = num_opts - 1
            else:
                self.highlighted_option_index = (self.highlighted_option_index - 1) % num_opts
            self.build_ui()
            try:
                self.update()
            except Exception:
                pass

        elif key_clean in ["ARROWRIGHT", "ARROW RIGHT", "RIGHT"]:
            self._handle_next()

        elif key_clean in ["ARROWLEFT", "ARROW LEFT", "LEFT"]:
            self._handle_previous()

        elif key_clean == "R":
            self._handle_reveal()

        elif key_clean in ["SPACE", "ENTER", "NUMPAD ENTER"]:
            if not self.session.is_current_answered() and self.highlighted_option_index is not None:
                self._select_option(self.highlighted_option_index)
            else:
                self._handle_next()

        elif key_clean == "BACKSPACE":
            self._handle_previous()

    def _build_markdown_explanation(self, text: str, theme: ThemeConfig) -> ft.Control:
        if not text:
            return ft.Container()
        lines = text.split("\n")
        controls = []
        table_rows_raw = []
        in_table = False

        def flush_table():
            nonlocal table_rows_raw, in_table
            if not table_rows_raw:
                return
            header_cells = [c for c in table_rows_raw if c["type"] == "header"]
            data_cells = [c for c in table_rows_raw if c["type"] == "data"]
            if header_cells:
                cols = [
                    ft.DataColumn(ft.Text(cell, weight=ft.FontWeight.BOLD, size=10, color=theme.text_primary))
                    for cell in header_cells[0]["cells"]
                ]
                rows = [
                    ft.DataRow(cells=[
                        ft.DataCell(ft.Text(cell, size=10, color=theme.text_secondary))
                        for cell in row["cells"]
                    ])
                    for row in data_cells
                ]
                controls.append(
                    ft.Container(
                        content=ft.DataTable(
                            columns=cols,
                            rows=rows,
                            border=ft.Border.all(1, theme.border_color),
                            horizontal_margin=4,
                            column_spacing=6,
                            heading_row_height=26,
                            data_row_min_height=22
                        ),
                        border_radius=6,
                        margin=ft.Margin.symmetric(vertical=4)
                    )
                )
            table_rows_raw = []
            in_table = False

        for line in lines:
            trimmed = line.strip()
            if trimmed.startswith("|") and trimmed.endswith("|"):
                if "---" in trimmed:
                    continue
                cells = [c.strip() for c in trimmed.split("|")[1:-1]]
                if not in_table:
                    in_table = True
                    table_rows_raw = []
                    table_rows_raw.append({"type": "header", "cells": cells})
                else:
                    table_rows_raw.append({"type": "data", "cells": cells})
            else:
                if in_table:
                    flush_table()

                if trimmed.startswith("### "):
                    controls.append(ft.Text(trimmed.replace("### ", ""), size=13, weight=ft.FontWeight.BOLD, color=theme.accent))
                elif trimmed.startswith("• "):
                    controls.append(ft.Text(f"• {trimmed.replace('• ', '')}", size=12, color=theme.text_primary))
                elif trimmed != "":
                    clean_txt = trimmed.replace("**", "")
                    controls.append(ft.Text(clean_txt, size=12, color=theme.text_primary))

        if in_table:
            flush_table()

        return ft.Column(controls=controls, spacing=4)
