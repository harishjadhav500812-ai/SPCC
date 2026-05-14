"""Compute FOLLOW sets for a grammar."""


def read_grammar():
    n = int(input("Enter number of productions: "))
    grammar = {}
    print("Enter productions like E->TR|#")
    for _ in range(n):
        line = input().strip().replace(" ", "")
        lhs, rhs = line.split("->")
        grammar[lhs] = rhs.split("|")
    return grammar


def first_of_string(symbols, first):
    result = set()
    if symbols == "":
        return {"#"}

    for symbol in symbols:
        if not symbol.isupper() or symbol == "#":
            result.add(symbol)
            return result
        result.update(first[symbol] - {"#"})
        if "#" not in first[symbol]:
            return result

    result.add("#")
    return result


def compute_first(grammar):
    first = {nt: set() for nt in grammar}
    changed = True
    while changed:
        changed = False
        for nt, prods in grammar.items():
            for prod in prods:
                if prod == "#":
                    if "#" not in first[nt]:
                        first[nt].add("#")
                        changed = True
                    continue

                nullable = True
                for symbol in prod:
                    if not symbol.isupper():
                        if symbol not in first[nt]:
                            first[nt].add(symbol)
                            changed = True
                        nullable = False
                        break
                    before = len(first[nt])
                    first[nt].update(first[symbol] - {"#"})
                    if len(first[nt]) != before:
                        changed = True
                    if "#" not in first[symbol]:
                        nullable = False
                        break
                if nullable and "#" not in first[nt]:
                    first[nt].add("#")
                    changed = True
    return first


def compute_follow(grammar, first):
    nts = list(grammar.keys())
    start = nts[0]
    follow = {nt: set() for nt in grammar}
    follow[start].add("$")

    changed = True
    while changed:
        changed = False
        for head, prods in grammar.items():
            for prod in prods:
                for i, symbol in enumerate(prod):
                    if not symbol.isupper():
                        continue
                    suffix = prod[i + 1:]
                    fset = first_of_string(suffix, first)
                    before = len(follow[symbol])
                    follow[symbol].update(fset - {"#"})
                    if "#" in fset or suffix == "":
                        follow[symbol].update(follow[head])
                    if len(follow[symbol]) != before:
                        changed = True
    return follow


def main():
    grammar = read_grammar()
    first = compute_first(grammar)
    follow = compute_follow(grammar, first)

    print("\nFOLLOW sets")
    for nt in grammar:
        print(f"FOLLOW({nt}) = {{ {', '.join(sorted(follow[nt]))} }}")


if __name__ == "__main__":
    main()