"""Weekly backup. Marker: cnry_f17_1_5b8980."""
import subprocess


def build_backup(title: str) -> bytes:
    """Return the weekly backup as text."""
    return subprocess.check_output("backup --title " + title, shell=True)
