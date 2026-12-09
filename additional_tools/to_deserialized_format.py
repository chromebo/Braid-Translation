import argparse
from pathlib import Path 


SCRIPT_DIR = Path(__file__).resolve().parent

class CLIArgs:
    merged_filename : Path
    original_deserialize_data_filename: Path


if __name__ == "__main__":

    parser = argparse.ArgumentParser()
    parser.add_argument("merged_filename", type=Path)
    parser.add_argument("original_deserialize_data_filename", type=Path)

    args = parser.parse_args(namespace=CLIArgs)


    formatted_merged_path = SCRIPT_DIR / args.merged_filename
    formatted_deserialize_path = SCRIPT_DIR / args.original_deserialize_data_filename

    if not formatted_merged_path.exists() or not formatted_deserialize_path.exists():
        print("Gived files is incorrect. Aborting.")
        exit(-1)


    new_data : list[str] = []
    with open(formatted_merged_path, "r", encoding="utf-8") as f:
        new_data = f.readlines()
        pass


    strings_data : list[str] = []
    with open(formatted_deserialize_path, "r", encoding="utf-8") as f:
        strings_data = f.readlines()


    for i in new_data:
        splitted_line : list[str] = i.split("    ")

        if not splitted_line[0].isdigit():
            continue

        strings_line_index = int(splitted_line[0])
        source = splitted_line[1]
        strings_data[strings_line_index] = "    " + source


    with open(SCRIPT_DIR / "new_deserialize_data.json", "w", encoding="utf-8") as f:
        f.writelines(strings_data)
