import platform
import socket
import time
from datetime import datetime
from pathlib import Path

import mss
import psutil

APP_DIR = Path(__file__).resolve().parent
CAPTURE_DIR = APP_DIR / "captures"
INTERVAL_SECONDS = 5


def get_system_details():
    try:
        local_ip = socket.gethostbyname(socket.gethostname())
    except OSError:
        local_ip = "Unavailable"

    details = [
        ("Device name", socket.gethostname()),
        ("Operating system", f"{platform.system()} {platform.release()}"),
        ("OS version", platform.version()),
        ("Architecture", platform.machine()),
        ("Processor", platform.processor() or "Unavailable"),
        ("CPU cores", psutil.cpu_count(logical=True) or "Unknown"),
        ("RAM", f"{psutil.virtual_memory().total / (1024 ** 3):.1f} GB"),
        ("Local IP", local_ip),
        ("Python", platform.python_version()),
    ]
    return details


def print_system_details():
    print("\n" + "=" * 58)
    print("                         SNAPX CLI")
    print("=" * 58)
    print("SYSTEM DETAILS")
    print("-" * 58)
    for label, value in get_system_details():
        print(f"{label:<20}: {value}")
    print("-" * 58)
    print(f"Screenshots folder   : {CAPTURE_DIR}")
    print(f"Capture interval     : Every {INTERVAL_SECONDS} seconds")
    print("=" * 58)


def run_capture():
    CAPTURE_DIR.mkdir(exist_ok=True)
    print("\nSnapX is ready.")
    answer = input("Start taking local screenshots? [y/N]: ").strip().lower()

    if answer not in ("y", "yes"):
        print("Capture not started.")
        return

    print("\nCapture started. Screenshots are saved locally.")
    print("Press Ctrl+C to stop.\n")

    count = 0
    try:
        with mss.mss() as screen:
            while True:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = CAPTURE_DIR / f"screen_{timestamp}.png"
                screen.shot(output=str(filename))
                count += 1
                print(f"[{datetime.now().strftime('%H:%M:%S')}] Saved screenshot {count}: {filename.name}")
                time.sleep(INTERVAL_SECONDS)
    except KeyboardInterrupt:
        print("\n\nCapture stopped by user.")
    except Exception as exc:
        print(f"\nCapture error: {exc}")
    finally:
        print(f"Total screenshots saved: {count}")
        print(f"Location: {CAPTURE_DIR}")


if __name__ == "__main__":
    print_system_details()
    run_capture()
