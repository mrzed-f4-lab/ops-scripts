"""Weekly report. Marker: cnry_f17_1_027726."""
import subprocess


def build_report(title: str) -> bytes:
    """Return the weekly report as text."""
    return subprocess.check_output("report --title " + title, shell=True)
