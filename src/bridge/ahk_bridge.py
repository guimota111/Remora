"""
AHKBridge: the Python ↔ AutoHotkey 2.0 communication layer.

Usage example
-------------
    bridge = AHKBridge(ahk_exe_path="...", scripts_dir="...")
    bridge.send_text_to_window(
        window_title="Motion - ",
        text="Adenocarcinoma moderadamente diferenciado...",
        callback=lambda rc, out, err: print(rc, err),
    )
"""

import os
import subprocess
import threading
from typing import Callable, Optional


class AHKBridge:
    """Manages AHK 2.0 script execution from Python."""

    def __init__(
        self,
        ahk_exe_path: Optional[str] = None,
        scripts_dir: Optional[str] = None,
    ):
        self.ahk_exe = ahk_exe_path
        self.scripts_dir = scripts_dir or ""
        self._last_error: Optional[str] = None

    # ------------------------------------------------------------------
    # Status
    # ------------------------------------------------------------------

    def is_available(self) -> bool:
        """True if the AHK executable exists and is reachable."""
        return bool(self.ahk_exe and os.path.exists(self.ahk_exe))

    def get_status(self) -> dict:
        return {
            "available": self.is_available(),
            "exe": self.ahk_exe or "não encontrado",
            "scripts_dir": self.scripts_dir,
            "last_error": self._last_error,
        }

    # ------------------------------------------------------------------
    # Core runner
    # ------------------------------------------------------------------

    def run_script(
        self,
        script_name: str,
        args: Optional[list] = None,
        callback: Optional[Callable[[int, str, str], None]] = None,
        async_run: bool = True,
    ) -> None:
        """
        Execute an AHK script.

        Parameters
        ----------
        script_name : str
            File name relative to scripts_dir (e.g. "send_text.ahk").
        args : list, optional
            Command-line arguments forwarded to the script as A_Args[].
        callback : callable(returncode, stdout, stderr), optional
            Invoked when the script finishes (always in a daemon thread).
        async_run : bool
            When True the script runs in a background thread so the UI
            stays responsive.
        """
        if not self.is_available():
            self._last_error = "AutoHotkey não encontrado. Verifique a instalação."
            if callback:
                callback(-1, "", self._last_error)
            return

        script_path = os.path.join(self.scripts_dir, script_name)
        if not os.path.exists(script_path):
            self._last_error = f"Script não encontrado: {script_path}"
            if callback:
                callback(-1, "", self._last_error)
            return

        cmd = [self.ahk_exe, script_path] + (args or [])

        def _execute():
            try:
                result = subprocess.run(
                    cmd,
                    capture_output=True,
                    text=True,
                    timeout=30,
                )
                self._last_error = result.stderr if result.returncode != 0 else None
                if callback:
                    callback(result.returncode, result.stdout, result.stderr)
            except subprocess.TimeoutExpired:
                msg = "Timeout: o script demorou mais de 30 s para executar."
                self._last_error = msg
                if callback:
                    callback(-1, "", msg)
            except Exception as exc:
                self._last_error = str(exc)
                if callback:
                    callback(-1, "", str(exc))

        if async_run:
            t = threading.Thread(target=_execute, daemon=True)
            t.start()
        else:
            _execute()

    # ------------------------------------------------------------------
    # High-level convenience methods
    # ------------------------------------------------------------------

    def send_text_to_window(
        self,
        window_title: str,
        text: str,
        callback: Optional[Callable] = None,
    ) -> None:
        """Send arbitrary text to a window identified by title."""
        self.run_script(
            "send_text.ahk",
            args=[window_title, text],
            callback=callback,
        )

    def insert_report(
        self,
        window_title: str,
        report_text: str,
        field_name: str = "",
        callback: Optional[Callable] = None,
    ) -> None:
        """Insert a formatted pathology report into Motion."""
        self.run_script(
            "insert_report.ahk",
            args=[window_title, report_text, field_name],
            callback=callback,
        )

    def ping(self, callback: Optional[Callable] = None) -> None:
        """Quick connectivity test — script exits immediately with 0."""
        self.run_script("send_text.ahk", args=["", "__REMORA_TEST__"], callback=callback)
