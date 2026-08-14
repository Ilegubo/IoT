import sys
import argparse
import flet as ft
from theme.theme_manager import ThemeManager
from ui.app_navigator import AppNavigator

def main(page: ft.Page):
    # Page window configuration
    page.title = "Engineering Quiz Hub - IoT & Engineering Courses"
    page.window.width = 960
    page.window.height = 720
    page.window.min_width = 800
    page.window.min_height = 600
    page.window.center()
    page.padding = 0
    page.spacing = 0

    # Initialize Theme Manager (Default: Dark Modern)
    theme_manager = ThemeManager(initial_theme_key="dark modern")

    # Initialize App Navigator & Router
    AppNavigator(page=page, theme_manager=theme_manager)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Engineering Quiz Hub")
    parser.add_argument("--web", action="store_true", help="Serve as web app for mobile and local network access")
    parser.add_argument("--port", type=int, default=8550, help="Port for web server (default: 8550)")
    parser.add_argument("--host", type=str, default="0.0.0.0", help="Host address (default: 0.0.0.0 for LAN access)")
    args = parser.parse_args()

    if args.web:
        print(f"Starting Web Server for Mobile & LAN access at http://{args.host}:{args.port}")
        ft.app(target=main, view=ft.AppView.WEB_BROWSER, host=args.host, port=args.port)
    else:
        ft.app(target=main)
