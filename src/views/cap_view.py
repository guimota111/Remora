"""CAP View — templates de laudos estruturados."""

import flet as ft
from views.base_view import BaseView
from utils.theme import THEME
from data.cap_data import CAP_TEMPLATES, TEMPLATE_OPTIONS


class CAPView(BaseView):

    def __init__(self, page, ahk, resource_mgr):
        super().__init__(page, ahk, resource_mgr)
        self._selected = list(CAP_TEMPLATES.keys())[0]
        self._template_container = ft.Column(spacing=10)
        self._motion_title = "Motion - "

    # ------------------------------------------------------------------
    # Public
    # ------------------------------------------------------------------

    def build(self) -> ft.Control:
        dropdown = ft.Dropdown(
            value=self._selected,
            options=[
                ft.dropdown.Option(
                    key=key,
                    text=f"{nome}  [{cat}]",
                )
                for key, nome, cat in TEMPLATE_OPTIONS
            ],
            label="Protocolo CAP",
            bgcolor=THEME["tag_bg"],
            color=THEME["text"],
            label_style=ft.TextStyle(color=THEME["text_secondary"]),
            border_color=THEME["card_border"],
            focused_border_color=THEME["accent"],
            width=420,
            on_change=self._on_protocol_change,
        )

        self._motion_field = ft.TextField(
            value=self._motion_title,
            label="Título da janela do Motion",
            bgcolor=THEME["tag_bg"],
            color=THEME["text"],
            label_style=ft.TextStyle(color=THEME["text_secondary"]),
            border_color=THEME["card_border"],
            focused_border_color=THEME["accent"],
            width=280,
            dense=True,
            on_change=lambda e: setattr(self, "_motion_title", e.control.value),
        )

        self._ahk_status = ft.Text("", size=12, color=THEME["text_secondary"])

        self._refresh_template()

        return ft.Column(
            [
                self.section_title("Protocolos CAP"),
                self.subtitle(
                    "Templates de laudos estruturados — College of American Pathologists 2024"
                ),
                ft.Container(height=12),
                ft.Wrap(
                    [dropdown],
                    spacing=10,
                    run_spacing=10,
                ),
                ft.Container(height=4),
                self._template_container,
            ],
            spacing=6,
        )

    # ------------------------------------------------------------------
    # Event handlers
    # ------------------------------------------------------------------

    def _on_protocol_change(self, e) -> None:
        self._selected = e.control.value
        self._refresh_template()
        self.page.update()

    def _send_to_motion(self, e) -> None:
        tpl = CAP_TEMPLATES.get(self._selected)
        if not tpl:
            return

        text = tpl["template"]
        window = self._motion_title.strip()

        if not window:
            self._ahk_status.value = "⚠  Informe o título da janela do Motion."
            self._ahk_status.color = THEME["warning"]
            self.page.update()
            return

        if not self.ahk.is_available():
            self._ahk_status.value = "❌  AHK não disponível."
            self._ahk_status.color = THEME["error"]
            self.page.update()
            return

        self._ahk_status.value = "Enviando…"
        self._ahk_status.color = THEME["text_secondary"]
        self.page.update()

        def cb(rc, _out, err):
            if rc == 0:
                self._ahk_status.value = "✓  Template inserido no Motion."
                self._ahk_status.color = THEME["success"]
            else:
                self._ahk_status.value = f"⚠  {err[:100]}"
                self._ahk_status.color = THEME["warning"]
            self.page.update()

        self.ahk.send_text_to_window(window, text, callback=cb)

    # ------------------------------------------------------------------
    # Internal
    # ------------------------------------------------------------------

    def _refresh_template(self) -> None:
        tpl = CAP_TEMPLATES.get(self._selected)
        self._template_container.controls.clear()
        if not tpl:
            return

        version_tag = self.tag(tpl["versao"], THEME["accent2"])
        cat_tag = self.tag(tpl["categoria"])

        header_card = self.card(
            title=tpl["nome"],
            icon=ft.icons.DESCRIPTION_OUTLINED,
            content=ft.Column(
                [
                    ft.Row([version_tag, cat_tag], spacing=8),
                    ft.Text(
                        "Clique em 'Copiar Template' para copiar o laudo estruturado, "
                        "ou use 'Inserir no Motion' para enviar via AHK.",
                        size=12,
                        color=THEME["text_secondary"],
                    ),
                    ft.Row(
                        [
                            ft.ElevatedButton(
                                "Copiar Template",
                                icon=ft.icons.CONTENT_COPY,
                                bgcolor=THEME["accent"],
                                color="#000000",
                                on_click=lambda e: self.copy_to_clipboard(
                                    tpl["template"], "Template copiado!"
                                ),
                            ),
                            ft.OutlinedButton(
                                "Inserir no Motion",
                                icon=ft.icons.SEND,
                                style=ft.ButtonStyle(color=THEME["accent"]),
                                on_click=self._send_to_motion,
                            ),
                            self._motion_field,
                        ],
                        spacing=10,
                        wrap=True,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                    self._ahk_status,
                ],
                spacing=10,
            ),
        )

        # Preview with line numbers
        template_lines = tpl["template"].split("\n")
        preview_rows = []
        for i, line in enumerate(template_lines, 1):
            is_section = line.strip() and line[0].isupper() and ":" in line[:30]
            preview_rows.append(
                ft.Container(
                    content=ft.Row(
                        [
                            ft.Container(
                                ft.Text(
                                    str(i),
                                    size=10,
                                    color=THEME["text_hint"],
                                    text_align=ft.TextAlign.RIGHT,
                                ),
                                width=28,
                            ),
                            ft.Text(
                                line if line.strip() else " ",
                                size=12,
                                font_family="monospace",
                                color=THEME["accent"] if is_section else THEME["text"],
                                weight=ft.FontWeight.BOLD if is_section else None,
                                expand=True,
                                no_wrap=False,
                            ),
                        ],
                        spacing=8,
                        vertical_alignment=ft.CrossAxisAlignment.START,
                    ),
                    bgcolor=f"{THEME['accent']}08" if is_section else "transparent",
                    padding=ft.padding.symmetric(horizontal=4, vertical=1),
                )
            )

        preview_card = self.card(
            title="Pré-visualização do Template",
            icon=ft.icons.PREVIEW,
            content=ft.Container(
                content=ft.Column(preview_rows, spacing=0),
                bgcolor=THEME["tag_bg"],
                border_radius=8,
                padding=10,
                border=ft.border.all(1, THEME["card_border"]),
            ),
        )

        self._template_container.controls.extend([header_card, preview_card])
