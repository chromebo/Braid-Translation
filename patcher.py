import subprocess
import build
import config
import argparse

FORBIDDEN_CHARS : list[str] = ["\\", "/", ":", "*", "?", "\"", "<", ">", "|"]

INSTALL_BAT_CONTENT = f"""@echo off
chcp 65001 > nul
title Установка русификатора Braid: Anniversary Edition

if not exist "braid.dat" (
    echo [ОШИБКА] Файл braid.dat не найден!
    echo Поместите все файлы из архива в папку data установленной игры.
    pause
    exit /b 1
)

if not exist "braid.dat.bak" (
    copy /Y "braid.dat" "braid.dat.bak"
)

echo Применение патча русификатора...
hpatchz.exe -f "braid.dat.bak" "##_patch.hdiff" "braid.dat"

if %errorlevel% equ 0 (
    echo.
    echo [ГОТОВО] Русификатор успешно установлен!
    del "braid.dat.bak"
) else (
    echo.
    echo [ОШИБКА] Не удалось применить патч. Проверьте целостность файлов игры в Steam.
)
pause
"""

UNINSTALL_BAT_CONTENT = f"""@echo off
chcp 65001 > nul
title Удаление русификатора Braid: Anniversary Edition

if not exist "braid.dat" (
    echo [ОШИБКА] Файл braid.dat не найден!
    echo Поместите все файлы из архива в папку data установленной игры.
    pause
    exit /b 1
)

if not exist "braid.dat.bak" (
    copy /Y "braid.dat" "braid.dat.bak"
)

echo Откат патча русификатора...
hpatchz.exe -f "braid.dat.bak" "##_reverse_patch.hdiff" "braid.dat"

if %errorlevel% equ 0 (
    echo.
    echo [ГОТОВО] Русификатор успешно удален!
    del "braid.dat.bak"
) else (
    echo.
    echo [ОШИБКА] Не удалось применить патч. Проверьте целостность файлов игры в Steam.
)
pause
"""



class CLIArgs:
    locale: str
    skip_repack : bool = False
    skip_batch : bool = False


def repack_archive():
    build.execute(True)


def execute(locale: str, skip_batch: bool):
    proc = subprocess.Popen(
        [
            config.path_to_hdiffz,
            "-f",
            config.path_to_game_data_archive_backup,
            config.path_to_game_data_archive_folder / "braid.dat",
            config.path_to_patch_folder / f"{locale}_patch.hdiff"
        ])
    proc.wait()
    print(proc.stdout)
    print("Patch generation finished with code : " + str(proc.returncode))
    if (proc.returncode != 0):
        print("Translation patch generation failed. Check if you have enough free space on your disk and try again.")
        print("Generating patch aborted.")
        exit(-1)

    proc = subprocess.Popen(
        [
            config.path_to_hdiffz,
            "-f",
            config.path_to_game_data_archive_folder / "braid.dat",
            config.path_to_game_data_archive_backup,
            config.path_to_patch_folder / f"{locale}_reverse_patch.hdiff"
        ])
    proc.wait()
    print(proc.stdout)
    print("Reverse patch generation finished with code : " + str(proc.returncode))
    if (proc.returncode != 0):
        print("Reverse patch generation failed. Check if you have enough free space on your disk and try again.")
        print("Generating patch aborted.")
        exit(-1)

    if skip_batch:
        print("Batch files generating skipped.")
    else:
        print("Batch files creating")
        install_bat = INSTALL_BAT_CONTENT.replace("##", locale)
        with open(config.path_to_patch_folder / "install.bat", "w", encoding="utf-8") as f:
            f.write(install_bat)

        uninstall_bat = UNINSTALL_BAT_CONTENT.replace("##", locale)
        with open(config.path_to_patch_folder / "uninstall.bat", "w", encoding="utf-8") as f:
            f.write(uninstall_bat)
    print("Done.")



def main():
    parse = argparse.ArgumentParser(description="Script for generating delta patches.")

    parse.add_argument("locale", type=str, help="Locale to identify patch")
    parse.add_argument("--skip-repack", action="store_true", help="Skip game data archive repacking. Use only if you sure about archive level compressing")
    parse.add_argument("--skip-batch", action="store_true", help="Skip generating batch files. Only delta patch files will created.")

    args = parse.parse_args(namespace=CLIArgs())
    

    if len(args.locale) == 0:
        print("Locale wasn't setted! Aborting.")
        exit(-1)

    for char in FORBIDDEN_CHARS:
        if args.locale.find(char) != -1:
            print("Locale has forbidden in Windows chars. Aborting.")
            exit(-1)

    if not args.skip_repack:
        repack_archive()

    execute(args.locale, args.skip_batch)


if __name__ == "__main__":
    main()