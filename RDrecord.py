"""Generate D and R records with local symbol table from asm-like input."""


INSTRUCTION_SIZE = 3


def parse_program(lines):
    extdef = []
    extref = []
    symtab = {}
    lc = 0

    for raw in lines:
        parts = raw.replace(",", " ").split()
        if not parts:
            continue

        upper_parts = [p.upper() for p in parts]
        op = upper_parts[0]

        if "START" in upper_parts:
            start_index = upper_parts.index("START")
            if start_index + 1 < len(parts):
                lc = int(parts[start_index + 1], 16)
            continue
        if op == "EXTDEF":
            extdef.extend(parts[1:])
            continue
        if op == "EXTREF":
            extref.extend(parts[1:])
            continue
        if op == "END":
            break

        if len(parts) >= 2 and parts[0].upper() not in {"ADD", "SUB", "MUL", "DIV", "LDA", "STA"}:
            label = parts[0]
            symtab[label] = lc

        lc += INSTRUCTION_SIZE

    return extdef, extref, symtab


def main():
    print("Enter asm lines for D/R records. Type END to stop.")
    lines = []
    while True:
        line = input().strip()
        if not line:
            continue
        lines.append(line)
        if line.upper().startswith("END"):
            break

    extdef, extref, symtab = parse_program(lines)

    d_parts = ["D"]
    for symbol in extdef:
        if symbol in symtab:
            d_parts.extend([symbol, f"{symtab[symbol]:06X}"])
    print("\nD RECORD")
    print("^".join(d_parts))

    print("\nR RECORD")
    print("^".join(["R"] + extref))

    print("\nLOCAL SYMBOL TABLE")
    print("Symbol\tValue")
    for symbol, value in symtab.items():
        print(f"{symbol}\t{value:06X}")


if __name__ == "__main__":
    main()