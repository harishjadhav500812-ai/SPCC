"""Simple lexical analyzer for SPCC lab."""

import re


KEYWORDS = {
    "int",
    "float",
    "char",
    "if",
    "else",
    "switch",
    "while",
    "for",
    "return",
}

TOKEN_REGEX = re.compile(
    r"""
    (==|!=|<=|>=|\+|\-|\*|/|=|<|>)
    |([(){}\[\],;])
    |([A-Za-z_][A-Za-z0-9_]*)
    |(\d+\.\d+|\d+)
    |("[^"]*")
    """,
    re.VERBOSE,
)


def token_type(token):
    if token in KEYWORDS:
        return "Keyword"
    if re.fullmatch(r"\d+\.\d+|\d+", token):
        return "Number"
    if re.fullmatch(r"==|!=|<=|>=|\+|\-|\*|/|=|<|>", token):
        return "Operator"
    if re.fullmatch(r"[(){}\[\],;]", token):
        return "Separator"
    if re.fullmatch(r'"[^"]*"', token):
        return "String"
    if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", token):
        return "Identifier"
    return "Unknown"


def main():
    print("Enter source line:")
    text = input().strip()
    tokens = [m.group(0) for m in TOKEN_REGEX.finditer(text)]

    if not tokens:
        print("No valid tokens found")
        return

    print("\nTOKEN\t\tCATEGORY")
    for tk in tokens:
        print(f"{tk}\t\t{token_type(tk)}")


if __name__ == "__main__":
    main()