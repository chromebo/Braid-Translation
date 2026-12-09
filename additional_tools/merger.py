from pathlib import Path 

SCRIPT_DIR = Path(__file__).resolve().parent

if __name__ == "__main__":

    raw : list[str] = []

    for i in range(1, 29):
        with open(SCRIPT_DIR / "splitted_translated" /  (str(i) +".txt"), "r", encoding="utf-8") as f:
            raw.extend(f.readlines())
            raw[-1] += "\n"


    with open(SCRIPT_DIR / "merged.txt", "w", encoding="utf-8") as f:
        f.writelines(raw)


