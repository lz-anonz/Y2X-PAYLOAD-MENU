import socket
import os
import subprocess
import time
import sys

JS_PORT = 50000
ELF_PORT = 9021

PAYLOAD_DIR = "payloads"
JS_DIR = os.path.join(PAYLOAD_DIR, "JS")
ELF_DIR = os.path.join(PAYLOAD_DIR, "ELF")

GLOBAL_HOST = None

BANNER = r"""
█   █  ███  █   █    ████   ███  █   █ █      ███   ███  ████     █   █ █████ █   █ █   █ 
 █ █  █   █  █ █     █   █ █   █  █ █  █     █   █ █   █ █   █    ██ ██ █     ██  █ █   █ 
  █      █    █      ████  █████   █   █     █   █ █████ █   █    █ █ █ ████  █ █ █ █   █ 
  █     █    █ █     █     █   █   █   █     █   █ █   █ █   █    █   █ █     █  ██ █   █ 
  █   █████ █   █    █     █   █   █   █████  ███  █   █ ████     █   █ █████ █   █  ███  

═════════════════════════════════════════════════════════════════════════════════════════════════════
                                YUMMY PAYLOAD MENU - By: LZ
═════════════════════════════════════════════════════════════════════════════════════════════════════
"""


def send_payload(file_path, host, port):
    try:
        with open(file_path, 'rb') as f:
            data = f.read()

        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((host, port))
        sock.sendall(data)
        sock.close()

        print(f"\n[+] Sent {len(data)} bytes → {host}:{port}")

    except Exception as e:
        print(f"\n[-] Error: {e}")


def choose_file(directory):
    if not os.path.exists(directory):
        os.makedirs(directory)

    files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]

    if not files:
        print("\n[-] No files found.")
        return None

    print("\nAvailable Files:\n")
    for i, f in enumerate(files, 1):
        print(f"[{i}] {f}")

    try:
        choice = int(input("\nSelect file > ").strip())
        return os.path.join(directory, files[choice - 1])
    except:
        print("\n[-] Invalid selection.")
        return None


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    input("\nPress ENTER to continue...")


def start_log_server():
    script_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "log_server.py")
    cwd = os.path.dirname(script_path)

    try:
        if os.name == "nt":
            # Windows
            subprocess.Popen(
                f'start cmd /k ""{sys.executable}" "{script_path}""',
                shell=True,
                cwd=cwd
            )
        else:
            # Linux (GNOME default safe fallback)
            subprocess.Popen([
                "gnome-terminal",
                "--",
                "python3",
                script_path
            ], cwd=cwd)

        print("\n[+] Log server opened in new terminal")

    except Exception as e:
        print(f"\n[-] Failed to start log server: {e}")


def main_menu():
    global GLOBAL_HOST

    clear()
    print(BANNER)

    GLOBAL_HOST = input("Enter HOST/IP (used for all actions) > ").strip()

    if not GLOBAL_HOST:
        print("\n[-] No host provided. Exiting.")
        return

    while True:
        clear()
        print(BANNER)

        print(f"[ACTIVE HOST] {GLOBAL_HOST}")
        print("[1] Start Log Server (Live) + Send setlogserver.js")
        print("[2] Send JS Payload (PORT 50000)")
        print("[3] Send ELF/BIN Payload (PORT 9021)")
        print("[4] Send Custom Payload (CUSTOM HOST/PORT)")
        print("[5] Change Host/IP")
        print("[6] Exit")

        print("\n══════════════════════════════════════════════════════════════════════════════════")

        choice = input("\nSelect Option > ").strip()

        # =========================
        # LOG SERVER FLOW
        # =========================
        if choice == "1":
            clear()
            print(BANNER)

            print("\n[LOG SERVER]")

            js_file = os.path.join(JS_DIR, "setlogserver.js")

            if not os.path.exists(js_file):
                print("\n[-] setlogserver.js not found in JS folder.")
                pause()
                continue

            print("\n[+] Opening log server...")
            start_log_server()

            time.sleep(2)

            input("\nPress ENTER to send setlogserver.js > ")

            send_payload(js_file, GLOBAL_HOST, JS_PORT)

            print("\n[+] setlogserver.js sent.")
            pause()

        # =========================
        # JS PAYLOAD
        # =========================
        elif choice == "2":
            clear()
            print(BANNER)

            print("\n[JS PAYLOAD MODE]")

            file_path = choose_file(JS_DIR)
            if not file_path:
                pause()
                continue

            send_payload(file_path, GLOBAL_HOST, JS_PORT)
            pause()

        # =========================
        # ELF PAYLOAD
        # =========================
        elif choice == "3":
            clear()
            print(BANNER)

            print("\n[ELF PAYLOAD MODE]")

            file_path = choose_file(ELF_DIR)
            if not file_path:
                pause()
                continue

            send_payload(file_path, GLOBAL_HOST, ELF_PORT)
            pause()

        # =========================
        # CUSTOM PAYLOAD (ANY FOLDER)
        # =========================
        elif choice == "4":
            clear()
            print(BANNER)

            print("\n[CUSTOM PAYLOAD MODE]")

            custom_dir = input("Enter Folder Path - (or press ENTER for default 'payloads') > ").strip()

            if not custom_dir:
                custom_dir = PAYLOAD_DIR

            if not os.path.exists(custom_dir):
                print("\n[-] Folder Does Not Exist.")
                pause()
                continue

            file_path = choose_file(custom_dir)
            if not file_path:
                pause()
                continue

            host = input(f"Enter HOST (default {GLOBAL_HOST}) > ").strip()
            if not host:
                host = GLOBAL_HOST

            try:
                port = int(input("Enter PORT > ").strip())
            except ValueError:
                print("\n[-] Invalid PORT.")
                pause()
                continue

            send_payload(file_path, host, port)
            pause()

        # =========================
        # CHANGE HOST
        # =========================
        elif choice == "5":
            GLOBAL_HOST = input("\nEnter NEW HOST/IP > ").strip()
            print("\n[+] Host updated.")
            pause()

        elif choice == "6":
            print("\nExiting...")
            break

        else:
            print("\n[-] Invalid option.")
            pause()

if __name__ == "__main__":
    main_menu()