import re


def eliminate_implications(expression):
    expression = re.sub(r"(\w+)\s*->\s*(\w+)", r"(~\1 | \2)", expression)
    expression = re.sub(r"(\w+)\s*<->\s*(\w+)", r"((~\1 | \2) & (~\2 | \1))", expression)
    return expression


def push_negations(expression):
    expression = expression.replace(" ", "")
    previous = None
    while previous != expression:
        previous = expression
        expression = re.sub(r"~\(~([^()]+)\)", r"\1", expression)
        expression = re.sub(r"~\(([^()]+)&([^()]+)\)", r"(~\1|~\2)", expression)
        expression = re.sub(r"~\(([^()]+)\|([^()]+)\)", r"(~\1&~\2)", expression)
    return expression


def distribute(expression):
    expression = expression.replace(" ", "")
    pattern = re.compile(r"\(([^()]+)\|([^()]+)\)")
    previous = None
    while previous != expression:
        previous = expression
        match = pattern.search(expression)
        if not match:
            break
        left, right = match.group(1), match.group(2)
        if "&" in left:
            parts = left.split("&", 1)
            replacement = f"(({parts[0]}|{right})&({parts[1]}|{right}))"
        elif "&" in right:
            parts = right.split("&", 1)
            replacement = f"(({left}|{parts[0]})&({left}|{parts[1]}))"
        else:
            break
        expression = expression[:match.start()] + replacement + expression[match.end():]
    return expression


def to_cnf(expression):
    expression = eliminate_implications(expression)
    expression = push_negations(expression)
    expression = distribute(expression)
    return expression


def main():
    expression = input("Enter first-order logic expression: ")
    print("CNF:", to_cnf(expression))


if __name__ == "__main__":
    main()
