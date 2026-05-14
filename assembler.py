"""Simple SPCC assembler record generator.

Generates:
1. H record
2. E record
3. Symbol table (symbol, value)
"""


INSTRUCTION_SIZE = 3
PSEUDO_OPS = {"START", "END", "WORD", "RESW", "RESB", "BYTE"}


def parse_line(line):
    parts = line.strip().split()
    if not parts:
        return None
    if len(parts) == 1:
        return "", parts[0], ""
    if len(parts) == 2:
        return "", parts[0], parts[1]
    return parts[0], parts[1], parts[2]


def build_records(lines):
    program_name = "PROG"
    start_addr = 0
    location_counter = 0
    started = False
    symtab = {}

    for line in lines:
        parsed = parse_line(line)
        if parsed is None:
            continue
        label, opcode, operand = parsed
        op = opcode.upper()

        if op == "START":
            program_name = label if label else "PROG"
            start_addr = int(operand, 16)
            location_counter = start_addr
            started = True
            continue

        if not started:
            started = True

        if op == "END":
            break

        if label:
            symtab[label] = location_counter

        if op == "RESW":
            location_counter += INSTRUCTION_SIZE * int(operand)
        elif op == "RESB":
            location_counter += int(operand)
        elif op == "WORD":
            location_counter += 3
        elif op == "BYTE":
            location_counter += 1
        else:
            location_counter += INSTRUCTION_SIZE

    length = max(0, location_counter - start_addr)
    h_record = f"H^{program_name}^{start_addr:06X}^{length:06X}"
    e_record = f"E^{start_addr:06X}"
    return h_record, e_record, symtab


def main():
    print("Enter assembly program line by line. Type END line to stop.")
    print("Example: COPY START 1000")
    source_lines = []

    while True:
        line = input().strip()
        if not line:
            continue
        source_lines.append(line)
        if " END" in f" {line.upper()} " or line.upper().startswith("END"):
            break

    h_record, e_record, symtab = build_records(source_lines)

    print("\nH RECORD")
    print(h_record)

    print("\nE RECORD")
    print(e_record)

    print("\nSYMBOL TABLE")
    print("Symbol\tValue")
    for symbol, value in symtab.items():
        print(f"{symbol}\t{value:06X}")


if __name__ == "__main__":
    main()