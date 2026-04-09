#Requires AutoHotkey v2.0

; =============================================================================
; remora_utils.ahk — Utilitários compartilhados entre os scripts Remora
;
; Para usar em outro script:
;   #Include remora_utils.ahk
; =============================================================================


; Retorna o título da janela atualmente em foco
GetActiveWindowTitle() {
    try {
        return WinGetTitle("A")
    } catch {
        return ""
    }
}


; Verifica se o Motion está em execução (correspondência parcial de título)
IsMotionRunning(motionTitle := "Motion") {
    return WinExist(motionTitle) ? true : false
}


; Foca um controle específico em uma janela
; Retorna true em caso de sucesso
FocusControl(windowTitle, controlClassNN) {
    if (!WinExist(windowTitle))
        return false
    try {
        ControlFocus(controlClassNN, windowTitle)
        return true
    } catch {
        return false
    }
}


; Digita texto com delay natural (melhor compatibilidade em alguns campos)
TypeNaturally(text, delayMs := 25) {
    SetKeyDelay(delayMs, delayMs)
    SendText(text)
}


; Aguarda um controle ficar visível (polling)
; Retorna true se encontrado dentro do timeout
WaitForControl(windowTitle, controlClassNN, timeoutSec := 5) {
    deadline := A_TickCount + (timeoutSec * 1000)
    loop {
        if (A_TickCount > deadline)
            return false
        try {
            ControlGetVisible(controlClassNN, windowTitle)
            return true
        } catch {
            Sleep(100)
        }
    }
}


; Limpa o conteúdo de um Edit control
ClearEditControl(windowTitle, controlClassNN) {
    if WinExist(windowTitle) {
        ControlSetText("", controlClassNN, windowTitle)
    }
}
