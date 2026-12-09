import json
import subprocess
from pathlib import Path

def execute_subtitles(bin_backup_path: Path, translated_deserialized_file_path: Path, game_bin_folder_path: Path):

    if not bin_backup_path.exists():
        print("Has no binary backup to recreate subtitle binary. Serialize aborted")
        return

    if not translated_deserialized_file_path.exists():
        print("Has no source to rectreate subtitle binary. Serialize aborted")
        return


    with open(bin_backup_path, "rb") as f:
        data = bytearray(f.read())

    with open(translated_deserialized_file_path, "r", encoding="utf-8") as f:
        translations = json.load(f)

    # Идём по оригиналу; когда попадаем в offset строки — вставляем перевод
    result = bytearray()
    i = 0
    by_offset = {e["offset"]: e for e in translations}
    while i < len(data):
        if i in by_offset:
            entry = by_offset[i]
            result.extend(entry["text"].encode("utf-8"))
            result.append(0)
            i += entry["length"] + 1   # пропускаем оригинальную строку + \0
        else:
            result.append(data[i])
            i += 1

    with open(game_bin_folder_path / "en.subtitles.bin", "wb") as f:
        f.write(result)


def execute_static_text(path_to_msgfmt: Path, path_to_source: Path, path_to_game_data_unpacked_static_text_bin: Path):
    if not path_to_msgfmt.exists():
        print("Poedit path in config.py is wrong or not specified. Serializing cannot execute.")
        return

    proc = subprocess.Popen([path_to_msgfmt, path_to_source, "-o", path_to_game_data_unpacked_static_text_bin])
    proc.wait()
    print("Static text deserialize finished with code:" + str(proc.returncode))