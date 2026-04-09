"""Codes View — busca de códigos ICD-O-3 e TUSS."""

import flet as ft
from views.base_view import BaseView
from utils.theme import THEME
from data.codes_data import TOPOGRAFIA, MORFOLOGIA, PROCEDIMENTOS

MAX_ROWS = 120  # cap for display performance


class CodesView(BaseView):

    def __init__(self, page, ahk, resource_mgr):
        super().__init__(page, ahk, resource_mgr)
        self._tab_index = 0
        self._search_query = ""
        self._list_column = ft.Column(spacing=0, scroll=ft.ScrollMode.ADAPTIVE)
        self._result_count = ft.Text("", size=11, color=THEME["text_secondary"])
        self._datasets = {
            0: TOPOGRAFIA,
            1: MORFOLOGIA,
            2: PROCEDIMENTOS,
        }

    # ------------------------------------------------------------------
    # Public
    # ------------------------------------------------------------------

    def build(self) -> ft.Control:
        search_field = ft.TextField(
            hint_text="Buscar por código ou descrição…",
            prefix_icon=ft.icons.SEARCH,
            bgcolor=THEME["tag_bg"],
            color=THEME["text"],
            hint_style=ft.TextStyle(color=THEME["text_hint"]),
            border_color=THEME["card_border"],
            focused_border_color=THEME["accent"],
            expand=True,
            dense=True,
            on_change=self._on_search,
        )

        clear_btn = ft.IconButton(
            icon=ft.icons.CLEAR,
            icon_color=THEME["text_secondary"],
            icon_size=18,
            tooltip="Limpar busca",
            on_click=lambda e: self._clear_search(search_field),
        )

        tabs = ft.Tabs(
            selected_index=self._tab_index,
            animation_duration=200,
            tabs=[
                ft.Tab(text="Topografia  (ICD-O-3)"),
                ft.Tab(text="Morfologia  (ICD-O-3)"),
                ft.Tab(text="Procedimentos  (TUSS)"),
            ],
            on_change=self._on_tab_change,
            indicator_color=THEME["accent"],
            label_color=THEME["text"],
            unselected_label_color=THEME["text_secondary"],
        )

        self._refresh_list()

        return ft.Column(
            [
                self.section_title("Tabela de Códigos"),
                self.subtitle("ICD-O-3 Topografia / Morfologia  ·  TUSS/CBHPM Procedimentos"),
                ft.Container(height=12),
                ft.Row(
                    [search_field, clear_btn, self._result_count],
                    spacing=6,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                ft.Container(height=4),
                ft.Container(
                    content=tabs,
                    bgcolor=THEME["card"],
                    border_radius=ft.border_radius.only(
                        top_left=10, top_right=10
                    ),
                    border=ft.border.only(
                        top=ft.BorderSide(1, THEME["card_border"]),
                        left=ft.BorderSide(1, THEME["card_border"]),
                        right=ft.BorderSide(1, THEME["card_border"]),
                    ),
                    padding=ft.padding.only(top=4),
                ),
                ft.Container(
                    content=self._list_column,
                    bgcolor=THEME["card"],
                    border_radius=ft.border_radius.only(
                        bottom_left=10, bottom_right=10
                    ),
                    border=ft.border.only(
                        bottom=ft.BorderSide(1, THEME["card_border"]),
                        left=ft.BorderSide(1, THEME["card_border"]),
                        right=ft.BorderSide(1, THEME["card_border"]),
                    ),
                    clip_behavior=ft.ClipBehavior.HARD_EDGE,
                    height=480,
                ),
            ],
            spacing=0,
        )

    # ------------------------------------------------------------------
    # Event handlers
    # ------------------------------------------------------------------

    def _on_search(self, e) -> None:
        self._search_query = e.control.value.strip()
        self._refresh_list()
        self.page.update()

    def _on_tab_change(self, e) -> None:
        self._tab_index = e.control.selected_index
        self._refresh_list()
        self.page.update()

    def _clear_search(self, field: ft.TextField) -> None:
        field.value = ""
        self._search_query = ""
        self._refresh_list()
        self.page.update()

    # ------------------------------------------------------------------
    # Internal
    # ------------------------------------------------------------------

    def _filter(self, dataset: list) -> list:
        if not self._search_query:
            return dataset[:MAX_ROWS]
        q = self._search_query.lower()
        results = [
            row for row in dataset
            if q in row["codigo"].lower() or q in row["descricao"].lower()
        ]
        return results[:MAX_ROWS]

    def _refresh_list(self) -> None:
        dataset = self._datasets.get(self._tab_index, [])
        rows = self._filter(dataset)

        total = len(dataset)
        shown = len(rows)
        if self._search_query:
            self._result_count.value = f"{shown} resultado(s)"
        else:
            self._result_count.value = f"{total} códigos  (mostrando {shown})"

        self._list_column.controls.clear()

        if not rows:
            self._list_column.controls.append(
                ft.Container(
                    ft.Text(
                        "Nenhum código encontrado.",
                        size=13,
                        color=THEME["text_secondary"],
                        text_align=ft.TextAlign.CENTER,
                    ),
                    alignment=ft.alignment.center,
                    padding=40,
                )
            )
            return

        # Column header
        self._list_column.controls.append(self._header_row())

        for i, row in enumerate(rows):
            bg = THEME["card"] if i % 2 == 0 else f"{THEME['card_border']}28"
            self._list_column.controls.append(self._code_row(row, bg))

    def _header_row(self) -> ft.Container:
        return ft.Container(
            content=ft.Row(
                [
                    ft.Container(
                        ft.Text("Código", size=11, weight=ft.FontWeight.BOLD,
                                color=THEME["accent"]),
                        width=130,
                    ),
                    ft.Text("Descrição", size=11, weight=ft.FontWeight.BOLD,
                            color=THEME["accent"], expand=True),
                    ft.Container(width=40),
                ],
                spacing=8,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            padding=ft.padding.symmetric(horizontal=14, vertical=7),
            bgcolor=f"{THEME['accent']}14",
            border=ft.border.only(bottom=ft.BorderSide(1, THEME["card_border"])),
        )

    def _code_row(self, row: dict, bg: str) -> ft.Container:
        codigo = row["codigo"]
        descricao = row["descricao"]

        return ft.Container(
            content=ft.Row(
                [
                    ft.Container(
                        content=ft.Text(
                            codigo,
                            size=12,
                            weight=ft.FontWeight.W_600,
                            color=THEME["accent"],
                            font_family="monospace",
                        ),
                        width=130,
                        padding=ft.padding.symmetric(horizontal=0, vertical=2),
                    ),
                    ft.Text(
                        descricao,
                        size=12,
                        color=THEME["text"],
                        expand=True,
                    ),
                    ft.IconButton(
                        icon=ft.icons.CONTENT_COPY,
                        icon_size=14,
                        icon_color=THEME["text_hint"],
                        tooltip=f"Copiar {codigo}",
                        on_click=lambda e, c=codigo: self.copy_to_clipboard(
                            c, f"Código {c} copiado!"
                        ),
                    ),
                ],
                spacing=8,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            padding=ft.padding.symmetric(horizontal=14, vertical=5),
            bgcolor=bg,
            border=ft.border.only(bottom=ft.BorderSide(1, THEME["divider"])),
        )
