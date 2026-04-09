#Requires AutoHotkey v2.0

; =============================================================================
; insert_report.ahk — Insere um laudo formatado no Motion
;
; Uso:
;   AutoHotkey.exe insert_report.ahk "TítuloJanela" "TextoDoLaudo" ["NomeCampo"]
;
; Argumentos (A_Args):
;   [1] windowTitle  — título (ou parte do título) da janela Motion
;   [2] reportText   — texto completo do laudo
;   [3] fieldName    — (opcional) identificador do campo alvo no Motion
;
; Fluxo:
;   1. Localiza e ativa a janela Motion
;   2. Navega para o campo (se especificado)
;   3. Seleciona todo conteúdo existente e substitui pelo novo laudo
; =============================================================================

if (A_Args.Length < 2) {
    MsgBox("Argumentos insuficientes.", "Remora — Erro", "Icon!")
    ExitApp(1)
}

windowTitle := A_Args[1]
reportText  := A_Args[2]
fieldName   := A_Args.Length >= 3 ? A_Args[3] : ""

; ── Localiza a janela ────────────────────────────────────────────────
if (!WinExist(windowTitle)) {
    MsgBox(
        "Janela '" . windowTitle . "' não encontrada.`n`n"
        . "O Motion está aberto?",
        "Remora — Aviso",
        "Icon!"
    )
    ExitApp(1)
}

WinActivate(windowTitle)
if (!WinWaitActive(windowTitle, , 3)) {
    MsgBox("Timeout ao ativar '" . windowTitle . "'.", "Remora — Erro", "Icon!")
    ExitApp(1)
}

Sleep(150)

; ── Navega para o campo (opcional) ───────────────────────────────────
; Esta seção pode ser expandida conforme a estrutura de UI do Motion.
; Por padrão apenas posiciona o cursor no campo ativo.
if (fieldName != "") {
    ; Placeholder: adicione aqui a lógica de navegação específica do Motion
    ; Exemplo: ControlClick, ControlFocus ou uma sequência de Tab/atalho
    ; ControlFocus("Edit1", windowTitle)   ; ajuste o controle conforme necessário
}

; ── Seleciona conteúdo existente e substitui ─────────────────────────
; Ctrl+A seleciona tudo no campo ativo; útil ao sobrescrever laudos
Send("^a")
Sleep(80)

; Usa SendText para evitar interpretação de caracteres especiais
SetKeyDelay(8, 8)
SendText(reportText)

ExitApp(0)
