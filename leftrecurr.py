"""Remove immediate left recursion for one production."""


def remove_immediate_left_recursion(prod):
    lhs, rhs = prod.split("->")
    lhs = lhs.strip()
    rules = [x.strip() for x in rhs.split("|")]

    alpha = []
    beta = []
    for rule in rules:
        if rule.startswith(lhs):
            alpha.append(rule[len(lhs):].strip())
        else:
            beta.append(rule)

    if not alpha:
        return [f"{lhs} -> {' | '.join(rules)}"]

    lhs_dash = lhs + "'"
    new_lhs_rules = [f"{b} {lhs_dash}".strip() for b in beta]
    new_dash_rules = [f"{a} {lhs_dash}".strip() for a in alpha] + ["epsilon"]

    return [
        f"{lhs} -> {' | '.join(new_lhs_rules)}",
        f"{lhs_dash} -> {' | '.join(new_dash_rules)}",
    ]


def main():
    print("Enter production (example: E->E+T|T)")
    production = input().strip()
    result = remove_immediate_left_recursion(production)
    print("\nGrammar after removing left recursion:")
    for line in result:
        print(line)


if __name__ == "__main__":
    main()