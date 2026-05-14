"""LL(1) parsing table display for standard expression grammar."""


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


def main():
    print("Grammar used:")
    print("E->TR")
    print("R->+TR|#")
    print("T->FY")
    print("Y->*FY|#")
    print("F->(E)|i")

    print("\nLL(1) TABLE ENTRIES")
    for (non_terminal, terminal), production in sorted(TABLE.items()):
        print(f"M[{non_terminal}, {terminal}] = {production}")


if __name__ == "__main__":
    main()