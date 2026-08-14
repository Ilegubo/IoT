from dataclasses import dataclass
from typing import Dict, List, Callable, Optional

@dataclass
class ThemeConfig:
    name: str
    key: str
    is_dark: bool
    bg_color: str
    surface_color: str
    surface_variant: str
    text_primary: str
    text_secondary: str
    accent: str
    accent_text: str
    correct_bg: str
    correct_border: str
    correct_text: str
    incorrect_bg: str
    incorrect_border: str
    incorrect_text: str
    border_color: str
    option_bg: str
    option_hover_bg: str
    prev_btn_bg: str = "#991b1b"
    prev_btn_text: str = "#ffffff"
    reveal_btn_bg: str = "#d97706"
    reveal_btn_text: str = "#ffffff"

THEMES: Dict[str, ThemeConfig] = {
    "dark modern": ThemeConfig(
        name="Dark Modern",
        key="dark modern",
        is_dark=True,
        bg_color="#0f172a",
        surface_color="#1e293b",
        surface_variant="#334155",
        text_primary="#f8fafc",
        text_secondary="#94a3b8",
        accent="#818cf8",
        accent_text="#0f172a",
        correct_bg="#064e3b",
        correct_border="#4ade80",
        correct_text="#4ade80",
        incorrect_bg="#7f1d1d",
        incorrect_border="#f87171",
        incorrect_text="#f87171",
        border_color="#334155",
        option_bg="#24334a",
        option_hover_bg="#2e405c",
        prev_btn_bg="#991b1b",
        prev_btn_text="#ffffff",
        reveal_btn_bg="#d97706",
        reveal_btn_text="#ffffff"
    ),
    "glassmorphism": ThemeConfig(
        name="Glassmorphism UI",
        key="glassmorphism",
        is_dark=True,
        bg_color="#0b0f19",
        surface_color="#1e293b",
        surface_variant="#334155",
        text_primary="#ffffff",
        text_secondary="#cbd5e1",
        accent="#38bdf8",
        accent_text="#0b0f19",
        correct_bg="#064e3b",
        correct_border="#34d399",
        correct_text="#34d399",
        incorrect_bg="#7f1d1d",
        incorrect_border="#f87171",
        incorrect_text="#f87171",
        border_color="#ffffff22",
        option_bg="#1e293b",
        option_hover_bg="#334155",
        prev_btn_bg="#dc2626",
        prev_btn_text="#ffffff",
        reveal_btn_bg="#f59e0b",
        reveal_btn_text="#ffffff"
    ),
    "solarized dark": ThemeConfig(
        name="Solarized Dark",
        key="solarized dark",
        is_dark=True,
        bg_color="#002b36",
        surface_color="#073642",
        surface_variant="#094352",
        text_primary="#93a1a1",
        text_secondary="#586e75",
        accent="#2aa198",
        accent_text="#ffffff",
        correct_bg="#0a3d31",
        correct_border="#859900",
        correct_text="#859900",
        incorrect_bg="#3b1e24",
        incorrect_border="#dc322f",
        incorrect_text="#dc322f",
        border_color="#0f4b59",
        option_bg="#094352",
        option_hover_bg="#0d5264",
        prev_btn_bg="#dc322f",
        prev_btn_text="#ffffff",
        reveal_btn_bg="#b58900",
        reveal_btn_text="#ffffff"
    ),
    "solarized light": ThemeConfig(
        name="Solarized Light",
        key="solarized light",
        is_dark=False,
        bg_color="#fdf6e3",
        surface_color="#eee8d5",
        surface_variant="#e0d7c3",
        text_primary="#586e75",
        text_secondary="#93a1a1",
        accent="#268bd2",
        accent_text="#ffffff",
        correct_bg="#e5eedb",
        correct_border="#859900",
        correct_text="#5b6900",
        incorrect_bg="#f9e4e4",
        incorrect_border="#dc322f",
        incorrect_text="#aa1c1a",
        border_color="#d5ccb6",
        option_bg="#e8e1cd",
        option_hover_bg="#ded5bf",
        prev_btn_bg="#dc322f",
        prev_btn_text="#ffffff",
        reveal_btn_bg="#b58900",
        reveal_btn_text="#ffffff"
    ),
    "cursor dark": ThemeConfig(
        name="Cursor Dark",
        key="cursor dark",
        is_dark=True,
        bg_color="#0b0d0e",
        surface_color="#16191b",
        surface_variant="#212629",
        text_primary="#ecefe6",
        text_secondary="#8c9296",
        accent="#3878ff",
        accent_text="#ffffff",
        correct_bg="#062f22",
        correct_border="#10b981",
        correct_text="#34d399",
        incorrect_bg="#381717",
        incorrect_border="#ef4444",
        incorrect_text="#f87171",
        border_color="#2a3036",
        option_bg="#1d2226",
        option_hover_bg="#282f34",
        prev_btn_bg="#ef4444",
        prev_btn_text="#ffffff",
        reveal_btn_bg="#f59e0b",
        reveal_btn_text="#ffffff"
    ),
    "light modern": ThemeConfig(
        name="Light Modern",
        key="light modern",
        is_dark=False,
        bg_color="#f8fafc",
        surface_color="#ffffff",
        surface_variant="#f1f5f9",
        text_primary="#0f172a",
        text_secondary="#64748b",
        accent="#6366f1",
        accent_text="#ffffff",
        correct_bg="#f0fdf4",
        correct_border="#22c55e",
        correct_text="#15803d",
        incorrect_bg="#fef2f2",
        incorrect_border="#f43f5e",
        incorrect_text="#b91c1c",
        border_color="#e2e8f0",
        option_bg="#f8fafc",
        option_hover_bg="#f1f5f9",
        prev_btn_bg="#f43f5e",
        prev_btn_text="#ffffff",
        reveal_btn_bg="#d97706",
        reveal_btn_text="#ffffff"
    )
}

class ThemeManager:
    def __init__(self, initial_theme_key: str = "dark modern"):
        self.current_key: str = initial_theme_key if initial_theme_key in THEMES else "dark modern"
        self._listeners: List[Callable[[ThemeConfig], None]] = []

    @property
    def current_theme(self) -> ThemeConfig:
        return THEMES[self.current_key]

    def set_theme(self, theme_key: str):
        if theme_key in THEMES and theme_key != self.current_key:
            self.current_key = theme_key
            self._notify_listeners()

    def add_listener(self, listener: Callable[[ThemeConfig], None]):
        if listener not in self._listeners:
            self._listeners.append(listener)

    def remove_listener(self, listener: Callable[[ThemeConfig], None]):
        if listener in self._listeners:
            self._listeners.remove(listener)

    def _notify_listeners(self):
        theme = self.current_theme
        for listener in self._listeners:
            try:
                listener(theme)
            except Exception as e:
                print(f"Error notifying theme listener: {e}")

    @property
    def available_theme_keys(self) -> List[str]:
        return list(THEMES.keys())
