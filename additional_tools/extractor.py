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


    res_arr : list[str] = []

    with open(formatted_path, "r", encoding="utf-8") as f:
        # line_count = sum(1 for _ in f)
        lines : list[str] = f.readlines()
        for i in range(0, len(lines)):
            if str(lines[i]).find("\"text\"") != -1:
                res_arr.append(str(i) + lines[i])


    with open(SCRIPT_DIR / "extracted.txt", "w", encoding="utf-8") as f:
        f.writelines(res_arr)