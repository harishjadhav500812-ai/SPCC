"""LL(1) stack simulation for expression grammar."""


TABLE = {
    ("E", "i"): "TR",
    ("E", "("): "TR",
    ("R", "+"): "+TR",
    ("R", ")"): "#",
    ("R", "$"): "#",
    ("T", "i"): "FY",
    ("T", "("): "FY",
    ("Y", "*"): "*FY",
    ("Y", "+"): "#",
    ("Y", ")"): "#",
    ("Y", "$"): "#",
    ("F", "i"): "i",
    ("F", "("): "(E)",
}

NON_TERMINALS = {"E", "R", "T", "Y", "F"}


def parse(input_string):
    stack = ["$", "E"]
    ip = list(input_string.replace(" ", ""))
    if not ip or ip[-1] != "$":
        ip.append("$")

    index = 0
    print("\nStack\t\tInput\t\tAction")

    while stack:
        top = stack[-1]
        current = ip[index]

        stack_str = "".join(stack)
        input_str = "".join(ip[index:])

        if top == current:
            print(f"{stack_str}\t\t{input_str}\t\tMatch {current}")
            stack.pop()
            index += 1
        elif top in NON_TERMINALS:
            rule = TABLE.get((top, current))
            if rule is None:
                print(f"{stack_str}\t\t{input_str}\t\tError")
                return False

            print(f"{stack_str}\t\t{input_str}\t\t{top}->{rule}")
            stack.pop()
            if rule != "#":
                for symbol in reversed(rule):
                    stack.append(symbol)
        else:
            print(f"{stack_str}\t\t{input_str}\t\tError")
            return False

        if index >= len(ip):
            break

    return index == len(ip)


def main():
    user_input = input("Enter input string for grammar (example: i+i*i$): ").strip()
    accepted = parse(user_input)
    print("\nAccepted" if accepted else "\nRejected")


if __name__ == "__main__":
    main()