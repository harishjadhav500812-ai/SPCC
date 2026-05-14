"""Simple linker/loader record generator for SPCC lab.

Outputs:
1. BLOCK table
2. D record
3. R record
4. Local symbol table
"""


INSTRUCTION_SIZE = 3


def parse_line(line):
    parts = line.strip().replace(",", " ").split()
    return parts


def process_program(lines):
    block_table = {}
    block_order = []
    block_lc = {}
    global_lc = 0
    current_block = "DEFAULT"
    extdef = []
    extref = []
    local_symtab = {}

    block_table[current_block] = 0
    block_order.append(current_block)
    block_lc[current_block] = 0

    for raw in lines:
        parts = parse_line(raw)
        if not parts:
            continue

        upper_parts = [p.upper() for p in parts]
        op = upper_parts[0]

        if "START" in upper_parts:
            continue

        if op == "USE":
            current_block = parts[1] if len(parts) > 1 else "DEFAULT"
            if current_block not in block_table:
                block_table[current_block] = len(block_table)
                block_order.append(current_block)
                block_lc[current_block] = 0
            continue

        if op == "EXTDEF":
            extdef.extend(parts[1:])
            continue

        if op == "EXTREF":
            extref.extend(parts[1:])
            continue

        if op == "END":
            break

        label = ""
        opcode = ""
        operand = ""

        if len(parts) == 1:
            opcode = parts[0]
        elif len(parts) == 2:
            opcode, operand = parts
        else:
            label, opcode = parts[0], parts[1]
            operand = parts[2] if len(parts) > 2 else ""

        if label:
            local_symtab[label] = global_lc

        opcode = opcode.upper()
        if opcode == "RESW":
            size = INSTRUCTION_SIZE * int(operand)
        elif opcode == "RESB":
            size = int(operand)
        else:
            size = INSTRUCTION_SIZE

        block_lc[current_block] += size
        global_lc += size

    d_parts = ["D"]
    for symbol in extdef:
        if symbol in local_symtab:
            d_parts.extend([symbol, f"{local_symtab[symbol]:06X}"])
    d_record = "^".join(d_parts)

    r_parts = ["R"] + extref
    r_record = "^".join(r_parts)

    return block_table, block_order, d_record, r_record, local_symtab


def main():
    print("Enter asm lines for linker/loader task. Type END to stop.")
    lines = []
    while True:
        line = input().strip()
        if not line:
            continue
        lines.append(line)
        if line.upper().startswith("END"):
            break

    block_table, block_order, d_record, r_record, local_symtab = process_program(lines)

    print("\nBLOCK TABLE")
    print("Block\tBlock No")
    for block in block_order:
        print(f"{block}\t{block_table[block]}")

    print("\nD RECORD")
    print(d_record)

    print("\nR RECORD")
    print(r_record)

    print("\nLOCAL SYMBOL TABLE")
    print("Symbol\tValue")
    for symbol, value in local_symtab.items():
        print(f"{symbol}\t{value:06X}")


if __name__ == "__main__":
    main()