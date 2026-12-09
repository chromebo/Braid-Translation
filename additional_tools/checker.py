

if __name__ == "__main__":

    raw : list[str] = []

    with open("text_concrete.txt", "r", encoding="utf-8") as f:
        raw = f.readlines()

    for i in range(-1, 30000, 5):
        corrected_indx = int(i / 5)
        # print("-------------------")
        # print(int(raw[corrected_indx].split("    ")[0]))
        # print(i)
        if int(raw[corrected_indx].split("    ")[0]) != i:
            if (corrected_indx == 0):
                continue

            print(corrected_indx)
            pass