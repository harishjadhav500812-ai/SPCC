"""Simple macro processor tables generator (DEFTAB, NAMTAB)."""


def generate_tables(lines):
    deftab = []
    namtab = {}

    in_macro = False
    macro_name = ""
    start_index = 0

    for line in lines:
        text = line.strip()
        if not text:
            continue

        parts = text.split()
        head = parts[0].upper()

        if head == "MACRO":
            in_macro = True
            macro_name = ""
            start_index = len(deftab)
            continue

        if in_macro:
            deftab.append(text)
            if macro_name == "":
                macro_name = parts[0]

            if head == "MEND":
                end_index = len(deftab) - 1
                namtab[macro_name] = (start_index, end_index)
                in_macro = False

    return deftab, namtab


def main():
    print("Enter macro program line by line. Type END to stop input.")
    lines = []
    while True:
        line = input().rstrip()
        if not line:
            continue
        lines.append(line)
        if line.strip().upper() == "END":
            break

    deftab, namtab = generate_tables(lines)

    print("\nDEFTAB")
    for idx, row in enumerate(deftab):
        print(f"{idx}\t{row}")

    print("\nNAMTAB")
    print("Name\tStart\tEnd")
    for name, (start, end) in namtab.items():
        print(f"{name}\t{start}\t{end}")


if __name__ == "__main__":
    main()