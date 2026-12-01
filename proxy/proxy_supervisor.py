"""
Диспетчер внутри контейнера mitmproxy. Контейнер всегда жив, а mitmdump
запускается только пока существует файл-флаг data/proxy.on
(его создаёт и удаляет контейнер monitor).
"""
from pathlib import Path
import signal
import subprocess
import sys
import time


FLAG = Path(__file__).parent.parent / "data" / "proxy.on"

MITMDUMP_CMD = [
    "mitmdump", 
    "-s", "proxy/mitm_addon.py",
    "--allow-hosts", r"^courier\.wb\.ru",
    "--listen-port", "8080",
    "--set", f"confdir={FLAG.parent / 'mitmproxy'}",
    "--save-stream-file", f"{FLAG.parent / 'wb_traffic_dump'}"
]

proc = None


def is_running() -> bool:
    return proc is not None and proc.poll() is None


def start():
    global proc
    print("proxy_supervisor: запускаю mitmdump", flush=True)
    proc = subprocess.Popen(MITMDUMP_CMD)


def stop():
    global proc
    if is_running():
        print("proxy_supervisor: останавливаю mitmdump", flush=True)
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
    proc = None


def shutdown(*_):
    stop()
    sys.exit(0)


def main():
    signal.signal(signal.SIGTERM, shutdown)
    signal.signal(signal.SIGINT, shutdown)
    print("proxy_supervisor: готов, жду флаг", FLAG, flush=True)

    while True:
        flag_exists = FLAG.exists()
        if flag_exists and not is_running():
            start()
        elif not flag_exists and is_running():
            stop()
            print("proxy_supervisor: mitmdump выключен, ожидание флага", flush=True)
        time.sleep(1)


if __name__ == "__main__":
    main()