"""Generate quadruples from postfix or infix expression."""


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


def generate_quadruples(postfix):
    stack = []
    temp = 1
    rows = []

    for ch in postfix:
        if ch.isalnum():
            stack.append(ch)
        else:
            op2 = stack.pop()
            op1 = stack.pop()
            res = f"t{temp}"
            temp += 1
            rows.append((ch, op1, op2, res))
            stack.append(res)

    return rows


def main():
    mode = input("Enter mode (infix/postfix): ").strip().lower()
    expr = input("Enter expression: ").strip()

    postfix = expr if mode == "postfix" else infix_to_postfix(expr)
    rows = generate_quadruples(postfix)

    print("\nPOSTFIX USED:", postfix)
    print("\nQUADRUPLES")
    print("Op\tArg1\tArg2\tRes")
    for op, arg1, arg2, res in rows:
        print(f"{op}\t{arg1}\t{arg2}\t{res}")


if __name__ == "__main__":
    main()