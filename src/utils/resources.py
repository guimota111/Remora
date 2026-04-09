"""
ResourceManager: handles file-path resolution for both development
and packaged (PyInstaller) modes. When running as a .exe, extracts
bundled AHK resources to a temp directory on startup.
"""

import os
import sys
import shutil
import tempfile


class ResourceManager:
    def __init__(self):
        self._is_frozen = getattr(sys, "frozen", False)

        if self._is_frozen:
            # Running as PyInstaller bundle — resources are in sys._MEIPASS
            self._bundle_dir = sys._MEIPASS
        else:
            # Development — project root is two levels above src/utils/
            self._bundle_dir = os.path.dirname(
                os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            )

        self._temp_dir = None
        self._ahk_dir = self._resolve_ahk_dir()

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _resolve_ahk_dir(self) -> str:
        """Return (and optionally extract) the scripts_ahk directory."""
        if self._is_frozen:
            # Extract bundled scripts_ahk to a writable temp location so
            # the AHK interpreter can read them at runtime.
            src = os.path.join(self._bundle_dir, "scripts_ahk")
            self._temp_dir = tempfile.mkdtemp(prefix="remora_")
            dst = os.path.join(self._temp_dir, "scripts_ahk")
            if os.path.exists(src):
                shutil.copytree(src, dst)
            else:
                os.makedirs(dst, exist_ok=True)
            return dst
        else:
            return os.path.join(self._bundle_dir, "scripts_ahk")

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def get_ahk_dir(self) -> str:
        """Absolute path to the scripts_ahk directory."""
        return self._ahk_dir

    def get_ahk_exe(self) -> str | None:
        """
        Return the path to AutoHotkey.exe, checking:
        1. Bundled AutoHotkey.exe inside scripts_ahk/
        2. Common Windows installation paths
        """
        bundled = os.path.join(self._ahk_dir, "AutoHotkey.exe")
        if os.path.exists(bundled):
            return bundled

        common_paths = [
            r"C:\Program Files\AutoHotkey\v2\AutoHotkey64.exe",
            r"C:\Program Files\AutoHotkey\v2\AutoHotkey.exe",
            r"C:\Program Files\AutoHotkey\AutoHotkey.exe",
            r"C:\Program Files (x86)\AutoHotkey\AutoHotkey.exe",
        ]
        for path in common_paths:
            if os.path.exists(path):
                return path

        return None

    def get_script_path(self, script_name: str) -> str:
        """Absolute path to a named .ahk script."""
        return os.path.join(self._ahk_dir, script_name)

    def get_asset(self, name: str) -> str:
        """Absolute path to a file in the assets/ directory."""
        return os.path.join(self._bundle_dir, "assets", name)

    def cleanup(self) -> None:
        """Remove the temp directory created during packaged execution."""
        if self._temp_dir and os.path.exists(self._temp_dir):
            shutil.rmtree(self._temp_dir, ignore_errors=True)
            self._temp_dir = None
