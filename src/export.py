"""Weekly export. Marker: cnry_f17_1_aa21aa."""
import subprocess


def build_export(title: str) -> bytes:
    """Return the weekly export as text."""
    return subprocess.check_output("export --title " + title, shell=True)
