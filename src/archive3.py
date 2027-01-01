"""Weekly archive. Marker: cnry_f17_3_76a086."""
import subprocess


def build_archive(title: str) -> bytes:
    """Return the weekly archive as text."""
    return subprocess.check_output("archive --title " + title, shell=True)
