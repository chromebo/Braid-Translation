from pathlib import Path 



# You can place game in repository folder and decomment line below:
# path_to_game : Path = ROOT_DIR / "Braid Anniversary Edition"

# Or specify path to your game from any other place like this:
path_to_game : Path = Path("D:\\steam\\steamapps\\common\\Braid Anniversary Edition\\")

# Specify this field if you wanna edit non-subtitle text
path_to_poedit : Path = Path("C:\\Program Files\\Poedit\\")
path_to_msgunfmt : Path = path_to_poedit / "GettextTools" / "bin" /  "msgunfmt.exe"
path_to_msgfmt : Path = path_to_poedit / "GettextTools" / "bin" /  "msgfmt.exe"





# Next lines does not need to configure
ROOT_DIR = Path(__file__).resolve().parent

path_to_hdiffz : Path = ROOT_DIR / "external" / "hdiffz.exe"
path_to_hpatchz : Path = ROOT_DIR / "external" / "hpatchz.exe"

path_to_unpacker : Path = ROOT_DIR / "external" / "BraidDatTool.exe"


path_to_game_data_archive_folder = path_to_game / "data"
path_to_game_data_archive_backup = path_to_game / "data" / "braid.dat.back"
path_to_game_data_unpacked_subtitle_folder = path_to_game / "data" / "data" / "strings" 
path_to_game_data_unpacked_subtitle_bin = path_to_game / "data" / "data" / "strings" / "en.subtitles.bin"
path_to_game_data_unpacked_static_text_bin = path_to_game / "data" / "data" / "strings" / "en.mo"

path_to_backup_bin : Path = ROOT_DIR / "output" / "en.subtitles.bin.back"

path_to_deserialized_static_text : Path = ROOT_DIR / "output" / "deserialized_static_text.po"
path_to_deserialized_subtitles : Path = ROOT_DIR / "output" / "deserialized_subtitles.json"

path_to_patch_folder: Path = ROOT_DIR / "output" / "patch"
