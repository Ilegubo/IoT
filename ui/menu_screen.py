import flet as ft
from typing import Callable, Dict
from theme.theme_manager import ThemeManager, ThemeConfig, THEMES
from models.question import load_questions_for_course

COURSES = [
    {
        "key": "iot",
        "title": "IoT Multiple Choice Exam",
        "icon": ft.Icons.SENSORS_ROUNDED,
        "description": "25 Official ENCE 356 Multiple Choice Revision Questions",
        "featured": True
    },
    {
        "key": "iot_subjective",
        "title": "IoT Subjective & Applied Design Exam",
        "icon": ft.Icons.ASSIGNMENT_ROUNDED,
        "description": "Section B (Essay) & Section C (Applied Design) Exam Questions with Model Answers",
        "featured": True
    },
    {
        "key": "ml",
        "title": "Machine Learning",
        "icon": ft.Icons.PSYCHOLOGY_ROUNDED,
        "description": "Supervised, Unsupervised, Deep Learning & Regularization",
        "featured": False
    },
    {
        "key": "dsp",
        "title": "Digital Signal Processing",
        "icon": ft.Icons.GRAPHIC_EQ_ROUNDED,
        "description": "Nyquist Sampling, FFT, FIR/IIR Filters & Z-Transforms",
        "featured": False
    },
    {
        "key": "routing",
        "title": "Routing & Switching",
        "icon": ft.Icons.ROUTER_ROUNDED,
        "description": "OSPF, STP, CIDR Subnetting, VLANs & Switching Protocols",
        "featured": False
    }
]

class MenuScreen(ft.Container):
    def __init__(self, theme_manager: ThemeManager, on_start_quiz: Callable[[str, str, bool], None]):
        super().__init__()
        self.theme_manager = theme_manager
        self.on_start_quiz = on_start_quiz
        self.selected_course_key = "iot"
        self.timer_enabled: bool = True
        self.expand = True

        self.theme_manager.add_listener(self.apply_theme)
        self.build_ui()

    def build_ui(self):
        theme = self.theme_manager.current_theme
        self.padding = ft.Padding.all(32)
        self.bgcolor = theme.bg_color

        # Title & Subtitle
        title_row = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Column(
                    spacing=4,
                    controls=[
                        ft.Text(
                            "ENGINEERING QUIZ HUB",
                            size=12,
                            weight=ft.FontWeight.BOLD,
                            color=theme.accent,
                        ),
                        ft.Text(
                            "Master Core Engineering Subjects",
                            size=26,
                            weight=ft.FontWeight.BOLD,
                            color=theme.text_primary,
                        ),
                    ]
                ),
                self._build_theme_dropdown(theme)
            ]
        )

        # Course Selection Header
        header_text = ft.Text(
            "Select Course",
            size=18,
            weight=ft.FontWeight.W_600,
            color=theme.text_primary
        )

        # Course Cards Grid
        self.cards_column = ft.Column(spacing=14)
        self._refresh_course_cards(theme)

        # Timer Toggle Control
        self.timer_switch = ft.Switch(
            label="Enable Quiz Timer",
            value=self.timer_enabled,
            active_color=theme.accent,
            label_text_style=ft.TextStyle(color=theme.text_primary, size=13, weight=ft.FontWeight.W_500),
            on_change=self._handle_timer_toggle
        )

        # Start Button
        self.start_button = ft.ElevatedButton(
            content=ft.Row(
                controls=[
                    ft.Icon(ft.Icons.PLAY_ARROW_ROUNDED, color=theme.accent_text),
                    ft.Text("Start Quiz Now", size=16, weight=ft.FontWeight.BOLD, color=theme.accent_text)
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=8
            ),
            style=ft.ButtonStyle(
                color=theme.accent_text,
                bgcolor=theme.accent,
                padding=ft.Padding.symmetric(horizontal=32, vertical=20),
                shape=ft.RoundedRectangleBorder(radius=12)
            ),
            on_click=self._handle_start
        )

        self.content = ft.Column(
            controls=[
                title_row,
                ft.Divider(height=24, color=theme.border_color),
                header_text,
                self.cards_column,
                ft.Container(height=8),
                ft.Row([self.timer_switch], alignment=ft.MainAxisAlignment.CENTER),
                ft.Container(height=8),
                ft.Row([self.start_button], alignment=ft.MainAxisAlignment.CENTER)
            ],
            scroll=ft.ScrollMode.AUTO,
            spacing=14
        )

    def _build_theme_dropdown(self, theme: ThemeConfig) -> ft.Container:
        dropdown_options = [
            ft.dropdown.Option(key=key, text=THEMES[key].name)
            for key in self.theme_manager.available_theme_keys
        ]
        
        self.theme_dd = ft.Dropdown(
            value=self.theme_manager.current_key,
            options=dropdown_options,
            width=180,
            color=theme.text_primary,
            bgcolor=theme.surface_color,
            border_color=theme.border_color,
            text_size=13,
            label="Theme",
            label_style=ft.TextStyle(color=theme.text_secondary, size=11),
            on_select=self._handle_theme_change
        )

        clear_cache_btn = ft.OutlinedButton(
            content=ft.Row([
                ft.Icon(ft.Icons.DELETE_SWEEP_ROUNDED, size=16, color=theme.text_primary),
                ft.Text("Clear Cache", size=12, color=theme.text_primary)
            ], spacing=4),
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=8),
                side=ft.BorderSide(1, theme.border_color)
            ),
            on_click=self._handle_clear_cache
        )

        return ft.Container(
            content=ft.Row([
                self.theme_dd,
                clear_cache_btn
            ], spacing=8, alignment=ft.MainAxisAlignment.END)
        )

    def _handle_theme_change(self, e):
        new_theme = e.control.value
        self.theme_manager.set_theme(new_theme)

    def _refresh_course_cards(self, theme: ThemeConfig):
        cards = []
        for course in COURSES:
            is_selected = course["key"] == self.selected_course_key
            border_color = theme.accent if is_selected else theme.border_color
            bg = theme.surface_variant if is_selected else theme.surface_color

            # Count available questions
            q_list = load_questions_for_course(course["key"])
            q_count = len(q_list)

            card = ft.Container(
                content=ft.Row(
                    controls=[
                        ft.Container(
                            content=ft.Icon(
                                course["icon"],
                                color=theme.accent if is_selected else theme.text_secondary,
                                size=28
                            ),
                            padding=12,
                            bgcolor=theme.bg_color,
                            border_radius=10
                        ),
                        ft.Column(
                            controls=[
                                ft.Row(
                                    controls=[
                                        ft.Text(
                                            course["title"],
                                            size=16,
                                            weight=ft.FontWeight.BOLD,
                                            color=theme.text_primary
                                        ),
                                        ft.Container(
                                            content=ft.Text(
                                                "FEATURED" if course["featured"] else f"{q_count} Qs",
                                                size=10,
                                                weight=ft.FontWeight.BOLD,
                                                color=theme.accent_text if course["featured"] else theme.text_secondary
                                            ),
                                            bgcolor=theme.accent if course["featured"] else theme.surface_variant,
                                            padding=ft.Padding.symmetric(horizontal=8, vertical=2),
                                            border_radius=10
                                        )
                                    ],
                                    spacing=10
                                ),
                                ft.Text(
                                    course["description"],
                                    size=13,
                                    color=theme.text_secondary
                                )
                            ],
                            expand=True,
                            spacing=2
                        ),
                        ft.Radio(value=course["key"], active_color=theme.accent)
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                ),
                padding=16,
                bgcolor=bg,
                border=ft.Border.all(1.5 if is_selected else 1, border_color),
                border_radius=12,
                on_click=lambda e, key=course["key"]: self._select_course(key)
            )
            cards.append(card)

        self.cards_column.controls = cards

    def _select_course(self, key: str):
        self.selected_course_key = key
        self._refresh_course_cards(self.theme_manager.current_theme)
        try:
            self.update()
        except Exception:
            pass

    def _handle_timer_toggle(self, e):
        self.timer_enabled = e.control.value

    def _handle_clear_cache(self, e):
        self.selected_course_key = "iot"
        self.timer_enabled = True
        if hasattr(self, "timer_switch"):
            self.timer_switch.value = True
        self._refresh_course_cards(self.theme_manager.current_theme)
        if self.page:
            self.page.snack_bar = ft.SnackBar(
                content=ft.Text("Cache and settings cleared successfully!"),
                bgcolor=self.theme_manager.current_theme.accent
            )
            self.page.snack_bar.open = True
            self.update()

    def _handle_start(self, e):
        course_info = next((c for c in COURSES if c["key"] == self.selected_course_key), COURSES[0])
        self.on_start_quiz(course_info["key"], course_info["title"], self.timer_enabled)

    def apply_theme(self, theme: ThemeConfig):
        self.bgcolor = theme.bg_color
        self.build_ui()
        if self.page:
            self.update()

    def handle_keyboard(self, key_name: str):
        """Handle keyboard input on Menu Screen."""
        if not key_name:
            return
        key_clean = key_name.upper().strip()
        if key_clean in ["ENTER", "SPACE", "NUMPAD ENTER"]:
            self._handle_start(None)
        elif key_clean in ["ARROWDOWN", "ARROW DOWN", "DOWN", "ARROWRIGHT", "ARROW RIGHT", "RIGHT"]:
            keys = [c["key"] for c in COURSES]
            idx = keys.index(self.selected_course_key)
            new_idx = (idx + 1) % len(keys)
            self._select_course(keys[new_idx])
        elif key_clean in ["ARROWUP", "ARROW UP", "UP", "ARROWLEFT", "ARROW LEFT", "LEFT"]:
            keys = [c["key"] for c in COURSES]
            idx = keys.index(self.selected_course_key)
            new_idx = (idx - 1) % len(keys)
            self._select_course(keys[new_idx])
