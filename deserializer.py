import re
import subprocess
from pathlib import Path


def execute_subtitles(subtitle_bin_path: Path) -> list[dict[str, object]]:

    # ---------- Шаг 1: извлечение ----------
    with open(subtitle_bin_path, "rb") as f:
        data = f.read()

    # Ключи секций и имена маркеров: только [a-z0-9_] без пробелов
    KEY_RE = re.compile(rb"^[a-z0-9_]+$")

    strings : list[dict[str, object]] = []
    i = 0
    while i < len(data):
        if 0x20 <= data[i] < 0x7F or data[i] >= 0xC0:
            j = i
            while j < len(data) and data[j] != 0:
                j += 1
            raw = data[i:j]
            try:
                s = raw.decode("utf-8")
            except UnicodeDecodeError:
                i = j + 1
                continue
            # Фильтр: похоже ли на человеческий текст
            is_key = bool(KEY_RE.match(raw))
            has_space = b" " in raw
            has_letter = any(c.isalpha() for c in s)
            if has_space and has_letter and not is_key and len(s) >= 3:
                strings.append({"offset": i, "length": j - i, "text": s})
            i = j + 1
        else:
            i += 1

    print(f"Lines count: {len(strings)}")
    return strings

def execute_static_text(path_to_msgunfmt: Path, path_to_unpacked_static_text: Path, output_path: Path):
    if not path_to_msgunfmt.exists():
        print("Poedit path in config.py is wrong or not specified. Deserializing cannot execute.")
        return

    proc = subprocess.Popen([path_to_msgunfmt, path_to_unpacked_static_text, "-o", output_path])
    proc.wait()
    print("Static text deserialize finished with code:" + str(proc.returncode))