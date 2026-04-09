"""TNM View — consulta interativa de critérios de estadiamento."""

import flet as ft
from views.base_view import BaseView
from utils.theme import THEME
from data.tnm_data import TNM_DATA, CANCER_OPTIONS


class TNMView(BaseView):

    def __init__(self, page, ahk, resource_mgr):
        super().__init__(page, ahk, resource_mgr)
        self._selected = list(TNM_DATA.keys())[0]
        self._content = ft.Column(spacing=10, scroll=ft.ScrollMode.ADAPTIVE)

    # ------------------------------------------------------------------
    # Public
    # ------------------------------------------------------------------

    def build(self) -> ft.Control:
        dropdown = ft.Dropdown(
            value=self._selected,
            options=[
                ft.dropdown.Option(key=k, text=nome)
                for k, nome in CANCER_OPTIONS
            ],
            label="Tipo tumoral",
            bgcolor=THEME["tag_bg"],
            color=THEME["text"],
            label_style=ft.TextStyle(color=THEME["text_secondary"]),
            border_color=THEME["card_border"],
            focused_border_color=THEME["accent"],
            width=360,
            on_change=self._on_cancer_change,
        )

        # Initial content
        self._refresh_content()

        return ft.Column(
            [
                self.section_title("Estadiamento TNM"),
                self.subtitle("AJCC Cancer Staging Manual — 8ª Edição (2017)"),
                ft.Container(height=12),
                ft.Row(
                    [
                        dropdown,
                        ft.Container(expand=True),
                        ft.TextButton(
                            "Copiar tudo",
                            icon=ft.icons.CONTENT_COPY,
                            on_click=self._copy_all,
                            style=ft.ButtonStyle(color=THEME["accent"]),
                        ),
                    ],
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                ft.Container(height=4),
                self._content,
            ],
            spacing=4,
        )

    # ------------------------------------------------------------------
    # Event handlers
    # ------------------------------------------------------------------

    def _on_cancer_change(self, e) -> None:
        self._selected = e.control.value
        self._refresh_content()
        self.page.update()

    def _copy_all(self, e) -> None:
        data = TNM_DATA.get(self._selected, {})
        lines = [
            f"=== {data.get('nome', '')} ({data.get('edicao', '')}) ===\n"
        ]
        for stage_key, label in [("T", "T — Tumor Primário"),
                                   ("N", "N — Linfonodos Regionais"),
                                   ("M", "M — Metástase a Distância")]:
            lines.append(f"\n{label}:")
            for code, desc in data.get(stage_key, {}).items():
                lines.append(f"  {code}: {desc}")
        lines.append("\nEstadiamento:")
        for entry in data.get("estadios", []):
            lines.append(f"  Estádio {entry['estadio']}: {entry['descricao']}")

        self.copy_to_clipboard("\n".join(lines), "TNM completo copiado!")

    # ------------------------------------------------------------------
    # Internal
    # ------------------------------------------------------------------

    def _refresh_content(self) -> None:
        data = TNM_DATA.get(self._selected, {})
        self._content.controls.clear()

        # Note
        if nota := data.get("nota"):
            self._content.controls.append(
                ft.Container(
                    content=ft.Row(
                        [
                            ft.Icon(ft.icons.INFO_OUTLINE, color=THEME["accent2"], size=15),
                            ft.Text(nota, size=12, color=THEME["text_secondary"], expand=True),
                        ],
                        spacing=8,
                        vertical_alignment=ft.CrossAxisAlignment.START,
                    ),
                    bgcolor=f"{THEME['accent2']}12",
                    border_radius=8,
                    border=ft.border.all(1, f"{THEME['accent2']}40"),
                    padding=ft.padding.symmetric(horizontal=12, vertical=8),
                )
            )

        # T / N / M sections
        for stage_key, label, color in [
            ("T", "T — Tumor Primário",          THEME["t_stage"]),
            ("N", "N — Linfonodos Regionais",     THEME["n_stage"]),
            ("M", "M — Metástase a Distância",    THEME["m_stage"]),
        ]:
            criteria = data.get(stage_key, {})
            if criteria:
                self._content.controls.append(
                    self._build_stage_section(label, criteria, color)
                )

        # Staging table
        estadios = data.get("estadios", [])
        if estadios:
            self._content.controls.append(
                self._build_staging_table(estadios)
            )

    def _build_stage_section(
        self,
        title: str,
        criteria: dict,
        color: str,
    ) -> ft.Container:
        rows = []
        for code, desc in criteria.items():
            rows.append(
                ft.Container(
                    content=ft.Row(
                        [
                            ft.Container(
                                content=ft.Text(
                                    code,
                                    size=13,
                                    weight=ft.FontWeight.BOLD,
                                    color=color,
                                ),
                                width=68,
                                padding=ft.padding.symmetric(horizontal=8, vertical=3),
                                bgcolor=f"{color}18",
                                border_radius=6,
                            ),
                            ft.Text(
                                desc,
                                size=12,
                                color=THEME["text"],
                                expand=True,
                            ),
                            self.copy_button(
                                f"{code}: {desc}",
                                tooltip=f"Copiar {code}",
                            ),
                        ],
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=10,
                    ),
                    padding=ft.padding.symmetric(horizontal=10, vertical=6),
                    border=ft.border.only(
                        bottom=ft.BorderSide(1, THEME["divider"])
                    ),
                )
            )

        header = ft.Container(
            content=ft.Row(
                [
                    ft.Container(width=4, height=20, bgcolor=color, border_radius=2),
                    ft.Text(title, size=14, weight=ft.FontWeight.BOLD, color=color),
                    ft.Container(expand=True),
                    self.copy_button(
                        "\n".join(f"{c}: {d}" for c, d in criteria.items()),
                        tooltip=f"Copiar todos os critérios {title[0]}",
                    ),
                ],
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=8,
            ),
            padding=ft.padding.only(left=12, right=4, top=10, bottom=6),
            bgcolor=f"{color}10",
        )

        return ft.Container(
            content=ft.Column(
                [header, ft.Column(rows, spacing=0)],
                spacing=0,
            ),
            bgcolor=THEME["card"],
            border_radius=10,
            border=ft.border.all(1, THEME["card_border"]),
            clip_behavior=ft.ClipBehavior.HARD_EDGE,
        )

    def _build_staging_table(self, estadios: list) -> ft.Container:
        header_row = ft.Container(
            content=ft.Row(
                [
                    ft.Container(
                        ft.Text("Estádio", size=12, weight=ft.FontWeight.BOLD,
                                color=THEME["text"]),
                        width=110,
                    ),
                    ft.Text("TNM / Critérios", size=12, weight=ft.FontWeight.BOLD,
                            color=THEME["text"], expand=True),
                ],
                spacing=0,
            ),
            padding=ft.padding.symmetric(horizontal=12, vertical=8),
            bgcolor=f"{THEME['accent']}18",
        )

        rows = [header_row]
        for i, entry in enumerate(estadios):
            bg = THEME["card"] if i % 2 == 0 else f"{THEME['card_border']}30"
            rows.append(
                ft.Container(
                    content=ft.Row(
                        [
                            ft.Container(
                                content=ft.Row(
                                    [
                                        ft.Container(
                                            width=3, height=16,
                                            bgcolor=THEME["accent"],
                                            border_radius=2,
                                        ),
                                        ft.Text(
                                            f"  {entry['estadio']}",
                                            size=12,
                                            weight=ft.FontWeight.BOLD,
                                            color=THEME["accent"],
                                        ),
                                    ],
                                    spacing=4,
                                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                ),
                                width=110,
                            ),
                            ft.Text(
                                entry["descricao"],
                                size=12,
                                color=THEME["text"],
                                expand=True,
                            ),
                            self.copy_button(
                                f"Estádio {entry['estadio']}: {entry['descricao']}",
                                tooltip="Copiar linha",
                            ),
                        ],
                        spacing=0,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                    padding=ft.padding.symmetric(horizontal=12, vertical=7),
                    bgcolor=bg,
                    border=ft.border.only(
                        bottom=ft.BorderSide(1, THEME["divider"])
                    ),
                )
            )

        return self.card(
            title="Estadiamento por Grupos",
            icon=ft.icons.TABLE_CHART_OUTLINED,
            content=ft.Column(rows, spacing=0),
            padding=0,
        )
