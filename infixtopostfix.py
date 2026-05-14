"""Convert infix expression to postfix and prefix."""


def precedence(op):
    if op == "^":
        return 3
    if op in "*/":
        return 2
    if op in "+-":
        return 1
    return 0


def infix_to_postfix(expr):
    stack = []
    output = []

    for ch in expr.replace(" ", ""):
        if ch.isalnum():
            output.append(ch)
        elif ch == "(":
            stack.append(ch)
        elif ch == ")":
            while stack and stack[-1] != "(":
                output.append(stack.pop())
            if stack and stack[-1] == "(":
                stack.pop()
        else:
            while stack and precedence(stack[-1]) >= precedence(ch):
                output.append(stack.pop())
            stack.append(ch)

    while stack:
        output.append(stack.pop())

    return "".join(output)


def infix_to_prefix(expr):
    rev = []
    for ch in expr[::-1]:
        if ch == "(":
            rev.append(")")
        elif ch == ")":
            rev.append("(")
        else:
            rev.append(ch)
    return infix_to_postfix("".join(rev))[::-1]


def main():
    expression = input("Enter infix expression: ").strip()
    print("Postfix:", infix_to_postfix(expression))
    print("Prefix:", infix_to_prefix(expression))


if __name__ == "__main__":
    main()