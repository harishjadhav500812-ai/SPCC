"""Compute FIRST sets for a grammar."""


def read_grammar():
    n = int(input("Enter number of productions: "))
    grammar = {}
    print("Enter productions like E->TR|#")
    for _ in range(n):
        line = input().strip().replace(" ", "")
        lhs, rhs = line.split("->")
        grammar[lhs] = rhs.split("|")
    return grammar


def first_of_string(symbols, grammar, first, visiting):
    result = set()
    if symbols == "":
        result.add("#")
        return result

    for symbol in symbols:
        if not symbol.isupper() or symbol == "#":
            result.add(symbol)
            return result

        fset = first_of_nonterminal(symbol, grammar, first, visiting)
        result.update(fset - {"#"})
        if "#" not in fset:
            return result

    result.add("#")
    return result


def first_of_nonterminal(nt, grammar, first, visiting):
    if nt in first:
        return first[nt]
    if nt in visiting:
        return set()

    visiting.add(nt)
    result = set()
    for production in grammar.get(nt, []):
        result.update(first_of_string(production, grammar, first, visiting))
    visiting.remove(nt)
    first[nt] = result
    return result


def main():
    grammar = read_grammar()
    first = {}

    for nt in grammar:
        first_of_nonterminal(nt, grammar, first, set())

    print("\nFIRST sets")
    for nt in grammar:
        print(f"FIRST({nt}) = {{ {', '.join(sorted(first[nt]))} }}")


if __name__ == "__main__":
    main()