"""
Remora — Dashboard do Patologista
Ponto de entrada da aplicação Flet.

Execução em desenvolvimento:
    python src/main.py

Empacotamento (via build.py):
    python build.py
"""

import sys
import os

# Garante que os módulos em src/ sejam encontrados tanto em dev quanto
# quando empacotado pelo PyInstaller.
_src_dir = os.path.dirname(os.path.abspath(__file__))
if _src_dir not in sys.path:
    sys.path.insert(0, _src_dir)

import flet as ft

from bridge.ahk_bridge import AHKBridge
from utils.resources import ResourceManager
from utils.theme import THEME
from views.dashboard_view import DashboardView
from views.tnm_view import TNMView
from views.cap_view import CAPView
from views.codes_view import CodesView

APP_VERSION = "0.1.0"


def main(page: ft.Page) -> None:
    # ── Window setup ──────────────────────────────────────────────────
    page.title = "Remora — Dashboard do Patologista"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = THEME["bg"]
    page.padding = 0

    try:
        page.window.width = 1280
        page.window.height = 820
        page.window.min_width = 900
        page.window.min_height = 600
    except AttributeError:
        # Flet < 0.21 fallback
        page.window_width = 1280
        page.window_height = 820

    page.theme = ft.Theme(color_scheme_seed=ft.colors.BLUE_400)

    # ── Services ──────────────────────────────────────────────────────
    resource_mgr = ResourceManager()
    ahk = AHKBridge(
        ahk_exe_path=resource_mgr.get_ahk_exe(),
        scripts_dir=resource_mgr.get_ahk_dir(),
    )

    # ── Views ─────────────────────────────────────────────────────────
    views = [
        DashboardView(page, ahk, resource_mgr),
        TNMView(page, ahk, resource_mgr),
        CAPView(page, ahk, resource_mgr),
        CodesView(page, ahk, resource_mgr),
    ]

    # ── Content area ──────────────────────────────────────────────────
    content_col = ft.Column(
        scroll=ft.ScrollMode.ADAPTIVE,
        expand=True,
        spacing=0,
    )

    def navigate_to(index: int) -> None:
        content_col.controls.clear()
        content_col.controls.append(views[index].build())
        page.update()

    # ── Navigation rail ───────────────────────────────────────────────
    nav_destinations = [
        ("Dashboard",  ft.icons.HOME_OUTLINED,          ft.icons.HOME),
        ("TNM",        ft.icons.BIOTECH_OUTLINED,        ft.icons.BIOTECH),
        ("CAP",        ft.icons.DESCRIPTION_OUTLINED,    ft.icons.DESCRIPTION),
        ("Códigos",    ft.icons.MANAGE_SEARCH_OUTLINED,  ft.icons.MANAGE_SEARCH),
    ]

    rail = ft.NavigationRail(
        selected_index=0,
        label_type=ft.NavigationRailLabelType.ALL,
        min_width=82,
        bgcolor=THEME["sidebar"],
        indicator_color=THEME["accent"],
        destinations=[
            ft.NavigationRailDestination(
                icon=icon_out,
                selected_icon=icon_sel,
                label=label,
            )
            for label, icon_out, icon_sel in nav_destinations
        ],
        on_change=lambda e: navigate_to(e.control.selected_index),
    )

    # ── Header bar ────────────────────────────────────────────────────
    ahk_ok = ahk.is_available()
    ahk_dot_color = THEME["success"] if ahk_ok else THEME["warning"]
    ahk_tooltip = "AHK disponível" if ahk_ok else "AutoHotkey não encontrado — integração AHK desabilitada"

    header = ft.Container(
        content=ft.Row(
            [
                ft.Text(
                    "REMORA",
                    size=17,
                    weight=ft.FontWeight.BOLD,
                    color=THEME["accent"],
                    letter_spacing=2,
                ),
                ft.Text(
                    "  ·  Dashboard do Patologista",
                    size=13,
                    color=THEME["text_secondary"],
                ),
                ft.Container(expand=True),
                # AHK status badge
                ft.Tooltip(
                    message=ahk_tooltip,
                    content=ft.Container(
                        content=ft.Row(
                            [
                                ft.Icon(ft.icons.CIRCLE, size=9, color=ahk_dot_color),
                                ft.Text(
                                    "AHK",
                                    size=11,
                                    color=THEME["text_secondary"],
                                    weight=ft.FontWeight.W_500,
                                ),
                            ],
                            spacing=4,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        bgcolor=THEME["card"],
                        border_radius=12,
                        padding=ft.padding.symmetric(horizontal=9, vertical=4),
                        border=ft.border.all(1, THEME["card_border"]),
                    ),
                ),
                ft.Container(width=12),
                ft.Text(
                    f"v{APP_VERSION}",
                    size=11,
                    color=THEME["text_hint"],
                ),
                ft.Container(width=8),
            ],
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        height=48,
        bgcolor=THEME["sidebar"],
        padding=ft.padding.symmetric(horizontal=20),
        border=ft.border.only(
            bottom=ft.BorderSide(1, THEME["card_border"])
        ),
    )

    # ── Root layout ───────────────────────────────────────────────────
    page.add(
        ft.Column(
            [
                header,
                ft.Row(
                    [
                        rail,
                        ft.VerticalDivider(width=1, color=THEME["card_border"]),
                        ft.Container(
                            content=content_col,
                            expand=True,
                            padding=ft.padding.all(20),
                        ),
                    ],
                    expand=True,
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    spacing=0,
                ),
            ],
            expand=True,
            spacing=0,
        )
    )

    navigate_to(0)

    # ── Graceful shutdown ─────────────────────────────────────────────
    def on_window_event(e):
        if e.data == "close":
            resource_mgr.cleanup()
            try:
                page.window.close()
            except AttributeError:
                page.window_close()

    try:
        page.window.prevent_close = True
    except AttributeError:
        page.window_prevent_close = True

    page.on_window_event = on_window_event


if __name__ == "__main__":
    ft.app(target=main)
