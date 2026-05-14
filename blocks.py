"""Find basic blocks from TAC input."""


def find_leaders(tac_lines):
    leaders = {1}
    for idx, stmt in enumerate(tac_lines, start=1):
        parts = stmt.lower().split()
        if "goto" in parts:
            target = int(parts[-1])
            leaders.add(target)
            if idx + 1 <= len(tac_lines):
                leaders.add(idx + 1)
    return sorted(leaders)


def main():
    n = int(input("Enter number of TAC statements: "))
    print("Enter TAC statements one per line (example: if a < b goto 6)")
    tac_lines = [input().strip() for _ in range(n)]

    leaders = find_leaders(tac_lines)
    blocks = []

    for i, leader in enumerate(leaders):
        start = leader
        end = leaders[i + 1] - 1 if i + 1 < len(leaders) else len(tac_lines)
        blocks.append((start, end, tac_lines[start - 1:end]))

    print("\nLEADERS:", leaders)
    print("\nBASIC BLOCKS")
    for idx, (start, end, lines) in enumerate(blocks, start=1):
        print(f"Block {idx} ({start} to {end})")
        for line_no, text in enumerate(lines, start=start):
            print(f"{line_no}: {text}")

    print(f"\nTotal Basic Blocks = {len(blocks)}")


if __name__ == "__main__":
    main()