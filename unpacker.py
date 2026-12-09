import config
import subprocess
import deserializer
import json
from pathlib import Path
import argparse


class CLIArgs:
    unpack_only : bool = False
    deserialize_only : bool = False


def main():
    parse = argparse.ArgumentParser(description="Script for unpack general data from Braid. Usually this only needs to be done once.")

    parse.add_argument("--unpack-only", action="store_true", help="Unpack game data files without deserialize subtitle binaries")
    parse.add_argument("--deserialize-only", action="store_true", help="Deserialize already extracted binaries without unpacking game data")

    args = parse.parse_args(namespace=CLIArgs())

    if not args.deserialize_only:
        unpack_data()
    if not args.unpack_only:
        deserialize_binaries()

    print("Exiting.")



def deserialize_binaries():
    print("Data deserialize started")

    deserialized_subtitles = deserializer.execute_subtitles(config.path_to_backup_bin)

    with open(config.path_to_deserialized_subtitles, "w", encoding="utf-8") as f:
        json.dump(deserialized_subtitles, f, ensure_ascii=False, indent=2)

    if not Path(str(config.path_to_deserialized_subtitles) + ".back").exists():
        with open(str(config.path_to_deserialized_subtitles) + ".back", "w", encoding="utf-8") as f:
            json.dump(deserialized_subtitles, f, ensure_ascii=False, indent=2)
    else:
        print("Older deserialized subtitles backup exists, save skipping")

    print("Copying subtitle files finished")


    if not config.path_to_msgunfmt.exists():
        print("Poedit path in config.py is wrong or not specified. Static text deserializing skipped.")
    else:
        deserializer.execute_static_text(config.path_to_msgunfmt, config.path_to_game_data_unpacked_static_text_bin, config.path_to_deserialized_static_text)

    print("Data deserialize finished")
    


def unpack_data():
    if config.path_to_unpacker.exists() == False:
        print("BraidDatTool not found in \"external\" directory. Download it by link: \n https://github.com/Thief1987/BraidDatTool/releases")
        exit(-1)

    if config.path_to_game_data_archive_folder.exists() == False:
        print("config.path_to_game_data_archive_folder not found. Open config.py and set path to game data folder")
        exit(-1)


    if not (config.path_to_game_data_archive_backup).exists():
        print("Creating game data archive backup")
        backup_data : bytes
        with open(config.path_to_game_data_archive_folder / "braid.dat", "rb") as f:
            backup_data = f.read()

        with open(config.path_to_game_data_archive_backup, "wb") as f:
            f.write(backup_data)
    else:
        print("Game data archive backup already exists. Skip creating backup")


    proc = subprocess.Popen([config.path_to_unpacker, "-u", "braid.dat"], cwd=config.path_to_game_data_archive_folder)
    proc.wait()

    print("Unpack finished with code:" + str(proc.returncode))
    print("Started copying subtitles file")

    if (config.path_to_game_data_unpacked_subtitle_bin.exists() == False):
        print("config.path_to_game_data_subtitle_bin not found. Open config.py and set path to game data folder")
        exit(-1)

    data : bytes
    with open(config.path_to_game_data_unpacked_subtitle_bin, "rb") as f:
        data = f.read()


    if not config.path_to_backup_bin.exists():
        with open(config.path_to_backup_bin, "wb") as f:
            f.write(data)
    else:
        print("Older binaries backup exists, save skipping")

    print("Copying subtitle files finished")





if __name__ == "__main__":
    main()
    



