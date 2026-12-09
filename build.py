import serializer
import os
import subprocess
import config


def execute(is_generate_patch_mode : bool = False):
    serializer.execute_subtitles(config.path_to_backup_bin, config.path_to_deserialized_subtitles, config.path_to_game_data_unpacked_subtitle_folder)
    print("Subtitle translation serialized")

    if not config.path_to_msgunfmt.exists():
        print("Poedit path in config.py is wrong or not specified. Static text serializing skipped.")
    else:
        serializer.execute_static_text(config.path_to_msgfmt, config.path_to_deserialized_static_text, config.path_to_game_data_unpacked_static_text_bin)
        print("Static text translation serialized")

    if not config.path_to_unpacker.exists():
        print("BraidDotTool.exe path was wrong or not specified. Aborting.")
        exit(-1)

    if (config.path_to_game_data_archive_folder / "braid.dat").exists():
        os.remove(config.path_to_game_data_archive_folder / "braid.dat")
        print("Old .dat archive deleted")

    print("Game archive repack started")


    if not config.path_to_unpacker.exists():
        print("BraidDatTool path in config.py is wrong or not specified. Aborting.")
        exit(-1)


    compression_level : int = 1
    if is_generate_patch_mode:
        compression_level = 6
    else:
        compression_level = 1

    proc = subprocess.Popen([config.path_to_unpacker, "-r", "braid.dat", str(compression_level)], cwd=config.path_to_game_data_archive_folder)
    proc.wait()
    print(proc.stdout)
    print("Repack finished with code: " + str(proc.returncode))

    if proc.returncode != 0:
        print("Repacking process error has occured. Code: " + str(proc.returncode))
        print("Aborting.")
        exit(-1)

    # This is required, because BraidDotTool give repacked archive "_new" suffix, that not readable for game. 
    os.rename(config.path_to_game_data_archive_folder / "braid.dat_new", config.path_to_game_data_archive_folder / "braid.dat")
    print("Repack renamed")

    if is_generate_patch_mode:
        print("Game data archive is ready for creating patch. Exiting.")
        exit(0)
    else:
        print("Launch game")
        os.chdir(config.path_to_game)
        os.startfile("braid64_d3d11_final.exe")


if __name__ == "__main__":
    execute()