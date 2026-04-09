"""Base class shared by all Remora views."""

import flet as ft
from utils.theme import THEME


class BaseView:
    """Provides common helpers for building Flet UI cards and copy actions."""

    def __init__(self, page: ft.Page, ahk, resource_mgr):
        self.page = page
        self.ahk = ahk
        self.resource_mgr = resource_mgr

    # ------------------------------------------------------------------
    # Layout helpers
    # ------------------------------------------------------------------

    def card(
        self,
        content: ft.Control,
        title: str = "",
        icon: str = "",
        padding: int = 16,
    ) -> ft.Container:
        """Standard card with optional header."""
        header_controls = []
        if icon:
            header_controls.append(
                ft.Icon(icon, color=THEME["accent"], size=16)
            )
        if title:
            header_controls.append(
                ft.Text(title, size=13, weight=ft.FontWeight.BOLD, color=THEME["text"])
            )

        controls = []
        if header_controls:
            controls.append(
                ft.Row(header_controls, spacing=6)
            )
            controls.append(ft.Divider(height=1, color=THEME["card_border"]))

        controls.append(content)

        return ft.Container(
            content=ft.Column(controls, spacing=10),
            bgcolor=THEME["card"],
            border_radius=10,
            border=ft.border.all(1, THEME["card_border"]),
            padding=padding,
        )

    def section_title(self, text: str) -> ft.Text:
        return ft.Text(
            text,
            size=20,
            weight=ft.FontWeight.BOLD,
            color=THEME["text"],
        )

    def subtitle(self, text: str) -> ft.Text:
        return ft.Text(text, size=13, color=THEME["text_secondary"])

    def tag(self, text: str, color: str = "") -> ft.Container:
        c = color or THEME["accent"]
        return ft.Container(
            content=ft.Text(text, size=11, weight=ft.FontWeight.W_600, color=c),
            bgcolor=f"{c}20",
            padding=ft.padding.symmetric(horizontal=8, vertical=3),
            border_radius=6,
        )

    # ------------------------------------------------------------------
    # Clipboard / snackbar
    # ------------------------------------------------------------------

    def copy_to_clipboard(self, text: str, label: str = "Copiado!") -> None:
        self.page.set_clipboard(text)
        self.page.open(
            ft.SnackBar(
                content=ft.Text(label, color=THEME["text"]),
                bgcolor=THEME["card"],
                duration=1500,
            )
        )
        self.page.update()

    def copy_button(
        self,
        text: str,
        tooltip: str = "Copiar",
        size: int = 15,
    ) -> ft.IconButton:
        return ft.IconButton(
            icon=ft.icons.CONTENT_COPY,
            icon_size=size,
            icon_color=THEME["text_secondary"],
            tooltip=tooltip,
            on_click=lambda e, t=text: self.copy_to_clipboard(t),
        )

    # ------------------------------------------------------------------
    # Abstract interface
    # ------------------------------------------------------------------

    def build(self) -> ft.Control:
        raise NotImplementedError
