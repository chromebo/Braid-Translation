import argparse
from pathlib import Path 


SCRIPT_DIR = Path(__file__).resolve().parent

class CLIArgs:
    filename : Path


if __name__ == "__main__":

    parser = argparse.ArgumentParser()
    parser.add_argument("filename", type=Path)

    args = parser.parse_args(namespace=CLIArgs)

    formatted_path = SCRIPT_DIR / args.filename

    if not formatted_path.exists():
        print("Gived file is incorrect. Aborting.")
        exit(-1)


    raw : list[str] = []
    res : list[list[str]] = []
    with open(formatted_path, "r", encoding="utf-8") as f:
        raw = f.readlines()

    last_inserted_id_border : int = 0 
    for i in range(0, len(raw)):
        if i % 1000 == 0 or i == len(raw) - 1:
            res.append(raw[last_inserted_id_border: i].copy())
            last_inserted_id_border = i


    for i in range(0, len(res)):
        with open(SCRIPT_DIR / "splitted_original" / (str(i) +".txt"), "w", encoding="utf-8") as f:
            f.writelines(res[i])
