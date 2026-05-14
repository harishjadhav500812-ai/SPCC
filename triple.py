"""Generate triples from postfix or infix expression."""


def precedence(op):
    if op in "*/":
        return 2
    if op in "+-":
        return 1
    return 0


def infix_to_postfix(expr):
    stack = []
    out = []
    for ch in expr.replace(" ", ""):
        if ch.isalnum():
            out.append(ch)
        elif ch == "(":
            stack.append(ch)
        elif ch == ")":
            while stack and stack[-1] != "(":
                out.append(stack.pop())
            stack.pop()
        else:
            while stack and precedence(stack[-1]) >= precedence(ch):
                out.append(stack.pop())
            stack.append(ch)
    while stack:
        out.append(stack.pop())
    return "".join(out)


def generate_triples(postfix):
    stack = []
    triples = []

    for ch in postfix:
        if ch.isalnum():
            stack.append(ch)
        else:
            op2 = stack.pop()
            op1 = stack.pop()
            idx = len(triples)
            triples.append((ch, op1, op2))
            stack.append(f"({idx})")

    return triples


def main():
    mode = input("Enter mode (infix/postfix): ").strip().lower()
    expr = input("Enter expression: ").strip()

    postfix = expr if mode == "postfix" else infix_to_postfix(expr)
    triples = generate_triples(postfix)

    print("\nPOSTFIX USED:", postfix)
    print("\nTRIPLES")
    print("Index\tOp\tArg1\tArg2")
    for idx, (op, arg1, arg2) in enumerate(triples):
        print(f"{idx}\t{op}\t{arg1}\t{arg2}")


if __name__ == "__main__":
    main()