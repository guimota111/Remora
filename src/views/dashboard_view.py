"""Dashboard — página inicial do Remora."""

import flet as ft
from views.base_view import BaseView
from utils.theme import THEME


class DashboardView(BaseView):

    def build(self) -> ft.Control:
        # ── AHK status ────────────────────────────────────────────────
        ahk_ok = self.ahk.is_available()
        ahk_color = THEME["success"] if ahk_ok else THEME["error"]
        ahk_label = "AutoHotkey disponível" if ahk_ok else "AutoHotkey não encontrado"
        ahk_detail = self.ahk.get_status().get("exe", "")

        status_card = self.card(
            title="Status do Sistema",
            icon=ft.icons.MONITOR_HEART_OUTLINED,
            content=ft.Column(
                [
                    self._status_row(ft.icons.CIRCLE, ahk_color, ahk_label, ahk_detail),
                    self._status_row(
                        ft.icons.CIRCLE,
                        THEME["success"],
                        "Interface Flet: ativa",
                        "Python/Flet",
                    ),
                ],
                spacing=10,
            ),
        )

        # ── Quick-test AHK ────────────────────────────────────────────
        test_result = ft.Text("", size=12, color=THEME["text_secondary"])

        def run_test(e):
            if not self.ahk.is_available():
                test_result.value = "❌  AHK não disponível"
                test_result.color = THEME["error"]
                self.page.update()
                return

            test_result.value = "Testando…"
            test_result.color = THEME["text_secondary"]
            self.page.update()

            def cb(rc, _out, err):
                if rc == 0:
                    test_result.value = "✓  Teste OK — AHK respondeu corretamente."
                    test_result.color = THEME["success"]
                else:
                    test_result.value = f"⚠  Código: {rc}  |  {err[:80]}"
                    test_result.color = THEME["warning"]
                self.page.update()

            self.ahk.ping(callback=cb)

        actions_card = self.card(
            title="Ações Rápidas",
            icon=ft.icons.SEND_OUTLINED,
            content=ft.Column(
                [
                    ft.Text(
                        "Use os botões abaixo para testar a integração com o Motion.",
                        size=12,
                        color=THEME["text_secondary"],
                    ),
                    ft.Row(
                        [
                            ft.ElevatedButton(
                                "Testar AHK",
                                icon=ft.icons.PLAY_ARROW,
                                bgcolor=THEME["accent"],
                                color="#000000",
                                on_click=run_test,
                            ),
                            test_result,
                        ],
                        spacing=14,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                ],
                spacing=12,
            ),
        )

        # ── Info & Guide ──────────────────────────────────────────────
        info_card = self.card(
            title="Remora  v0.1.0",
            icon=ft.icons.INFO_OUTLINE,
            content=ft.Column(
                [
                    ft.Text(
                        "App auxiliar para o Motion Patologia.\n"
                        "Consulte classificações TNM, protocolos CAP e "
                        "tabelas de códigos ICD-O-3/TUSS sem sair do sistema.",
                        size=13,
                        color=THEME["text_secondary"],
                    ),
                    ft.Text(
                        "Desenvolvido por e para patologistas.",
                        size=12,
                        italic=True,
                        color=THEME["text_hint"],
                    ),
                ],
                spacing=6,
            ),
        )

        guide_items = [
            ("TNM",     ft.icons.BIOTECH,        "Estadiamento TNM por órgão — AJCC 8ª ed."),
            ("CAP",     ft.icons.DESCRIPTION,     "Templates de laudos estruturados (CAP 2024)"),
            ("Códigos", ft.icons.MANAGE_SEARCH,   "ICD-O-3 topografia, morfologia e TUSS"),
        ]

        guide_card = self.card(
            title="Guia Rápido",
            icon=ft.icons.HELP_OUTLINE,
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Icon(ico, color=THEME["accent"], size=16),
                            ft.Container(
                                ft.Text(lbl, size=12, weight=ft.FontWeight.BOLD,
                                        color=THEME["accent"]),
                                width=62,
                            ),
                            ft.Text(desc, size=12, color=THEME["text_secondary"], expand=True),
                        ],
                        spacing=8,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    )
                    for lbl, ico, desc in guide_items
                ],
                spacing=10,
            ),
        )

        # ── Layout ────────────────────────────────────────────────────
        return ft.Column(
            [
                self.section_title("Dashboard"),
                self.subtitle("Bem-vindo ao Remora"),
                ft.Container(height=12),
                ft.ResponsiveRow(
                    [
                        ft.Column([status_card], col={"sm": 12, "md": 6, "lg": 4}),
                        ft.Column([info_card],   col={"sm": 12, "md": 6, "lg": 4}),
                        ft.Column([guide_card],  col={"sm": 12, "md": 12, "lg": 4}),
                    ]
                ),
                ft.Container(height=8),
                actions_card,
            ],
            spacing=6,
        )

    # ------------------------------------------------------------------

    def _status_row(
        self,
        icon: str,
        color: str,
        label: str,
        detail: str = "",
    ) -> ft.Row:
        controls = [
            ft.Icon(icon, size=10, color=color),
            ft.Text(label, size=13, color=THEME["text"]),
        ]
        if detail:
            controls.append(
                ft.Text(f"({detail})", size=11, color=THEME["text_hint"])
            )
        return ft.Row(controls, spacing=8, vertical_alignment=ft.CrossAxisAlignment.CENTER)
