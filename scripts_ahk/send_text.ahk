#Requires AutoHotkey v2.0

; =============================================================================
; send_text.ahk — Envia texto para uma janela específica via Send()
;
; Uso:
;   AutoHotkey.exe send_text.ahk "Título da Janela" "Texto a Enviar"
;
; Argumentos (A_Args):
;   [1] windowTitle  — título (ou parte do título) da janela alvo
;   [2] textToSend   — texto a ser enviado
;
; Códigos de saída:
;   0  — sucesso
;   1  — erro (janela não encontrada / timeout)
; =============================================================================

if (A_Args.Length < 2) {
    MsgBox("Uso: send_text.ahk <TítuloJanela> <Texto>`n`nArgumentos insuficientes.", "Remora — Erro", "Icon!")
    ExitApp(1)
}

windowTitle := A_Args[1]
textToSend  := A_Args[2]

; Modo de teste: sai imediatamente sem fazer nada
if (textToSend = "__REMORA_TEST__") {
    ExitApp(0)
}

; Janela vazia = enviar ao foco atual
if (windowTitle = "") {
    SetKeyDelay(10, 10)
    SendText(textToSend)
    ExitApp(0)
}

; Verifica se a janela existe
if (!WinExist(windowTitle)) {
    MsgBox(
        "Janela '" . windowTitle . "' não encontrada.`n`n"
        . "Certifique-se de que o Motion está aberto e que o título está correto.",
        "Remora — Aviso",
        "Icon!"
    )
    ExitApp(1)
}

; Ativa e aguarda a janela ficar em foco (timeout: 3 s)
WinActivate(windowTitle)
if (!WinWaitActive(windowTitle, , 3)) {
    MsgBox(
        "Não foi possível ativar a janela '" . windowTitle . "' em 3 segundos.",
        "Remora — Erro",
        "Icon!"
    )
    ExitApp(1)
}

; Aguarda 100 ms extra para garantir foco completo
Sleep(100)

; Envia o texto (SendText não interpreta teclas especiais — ideal para laudos)
SetKeyDelay(10, 10)
SendText(textToSend)

ExitApp(0)
