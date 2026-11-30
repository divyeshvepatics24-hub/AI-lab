import itertools
import re


def tokenize(expression):
    return re.findall(r"<->|->|[A-Za-z][A-Za-z0-9_]*|[()~&|]", expression)


def parse(tokens):
    position = 0

    def primary():
        nonlocal position
        token = tokens[position]
        if token == "~":
            position += 1
            return ("not", primary())
        if token == "(":
            position += 1
            result = implication()
            position += 1
            return result
        position += 1
        return ("var", token)

    def conjunction():
        nonlocal position
        result = primary()
        while position < len(tokens) and tokens[position] == "&":
            position += 1
            result = ("and", result, primary())
        return result

    def disjunction():
        nonlocal position
        result = conjunction()
        while position < len(tokens) and tokens[position] == "|":
            position += 1
            result = ("or", result, conjunction())
        return result

    def implication():
        nonlocal position
        result = disjunction()
        if position < len(tokens) and tokens[position] == "->":
            position += 1
            result = ("implies", result, implication())
        elif position < len(tokens) and tokens[position] == "<->":
            position += 1
            result = ("iff", result, implication())
        return result

    tree = implication()
    if position != len(tokens):
        raise ValueError("Invalid expression")
    return tree


def evaluate(tree, model):
    kind = tree[0]
    if kind == "var":
        return model[tree[1]]
    if kind == "not":
        return not evaluate(tree[1], model)
    left = evaluate(tree[1], model)
    right = evaluate(tree[2], model)
    if kind == "and":
        return left and right
    if kind == "or":
        return left or right
    if kind == "implies":
        return not left or right
    return left == right


def variables(tree):
    if tree[0] == "var":
        return {tree[1]}
    if tree[0] == "not":
        return variables(tree[1])
    if len(tree) == 3:
        return variables(tree[1]) | variables(tree[2])
    return set()


def entails(knowledge_base, query):
    trees = [parse(tokenize(item)) for item in knowledge_base]
    query_tree = parse(tokenize(query))
    names = sorted(set().union(*(variables(tree) for tree in trees), variables(query_tree)))
    for values in itertools.product([False, True], repeat=len(names)):
        model = dict(zip(names, values))
        if all(evaluate(tree, model) for tree in trees) and not evaluate(query_tree, model):
            return False
    return True


def main():
    count = int(input("Number of knowledge-base sentences: "))
    knowledge_base = [input("Sentence: ") for _ in range(count)]
    query = input("Query: ")
    print("Entailed" if entails(knowledge_base, query) else "Not entailed")


if __name__ == "__main__":
    main()
