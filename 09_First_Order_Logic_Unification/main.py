import re


def is_variable(term):
    return term and term[0].islower()


def parse_term(term):
    term = term.strip()
    if "(" not in term:
        return term
    name, content = term.split("(", 1)
    content = content[:-1]
    arguments = []
    depth = 0
    start = 0
    for index, character in enumerate(content):
        if character == "(":
            depth += 1
        elif character == ")":
            depth -= 1
        elif character == "," and depth == 0:
            arguments.append(parse_term(content[start:index]))
            start = index + 1
    if content:
        arguments.append(parse_term(content[start:]))
    return (name, arguments)


def substitute(term, substitutions):
    if isinstance(term, str):
        while term in substitutions:
            term = substitutions[term]
        return term
    return term[0], [substitute(argument, substitutions) for argument in term[1]]


def occurs(variable, term, substitutions):
    term = substitute(term, substitutions)
    if variable == term:
        return True
    return isinstance(term, tuple) and any(occurs(variable, argument, substitutions) for argument in term[1])


def unify(first, second, substitutions=None):
    if substitutions is None:
        substitutions = {}
    first = substitute(first, substitutions)
    second = substitute(second, substitutions)
    if first == second:
        return substitutions
    if isinstance(first, str) and is_variable(first):
        if occurs(first, second, substitutions):
            return None
        substitutions[first] = second
        return substitutions
    if isinstance(second, str) and is_variable(second):
        if occurs(second, first, substitutions):
            return None
        substitutions[second] = first
        return substitutions
    if isinstance(first, tuple) and isinstance(second, tuple) and first[0] == second[0] and len(first[1]) == len(second[1]):
        for left, right in zip(first[1], second[1]):
            substitutions = unify(left, right, substitutions)
            if substitutions is None:
                return None
        return substitutions
    return None


def main():
    first = parse_term(input("First expression: "))
    second = parse_term(input("Second expression: "))
    result = unify(first, second)
    print("Unifier:", result if result is not None else "Unification failed")


if __name__ == "__main__":
    main()
