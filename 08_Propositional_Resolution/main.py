import re


def tokenize(expression):
    return re.findall(r"[A-Za-z][A-Za-z0-9_]*|[()~&|]", expression)


def parse(expression):
    tokens = tokenize(expression)
    position = 0

    def literal():
        nonlocal position
        if position < len(tokens) and tokens[position] == "~":
            position += 1
            value = tokens[position]
            position += 1
            return ("not", value)
        value = tokens[position]
        position += 1
        return ("var", value)

    def clause():
        nonlocal position
        result = {literal()}
        while position < len(tokens) and tokens[position] == "|":
            position += 1
            result.add(literal())
        return result

    clauses = []
    while position < len(tokens):
        if tokens[position] == "(":
            position += 1
            clauses.append(clause())
            if position < len(tokens) and tokens[position] == ")":
                position += 1
        else:
            clauses.append(clause())
        if position < len(tokens) and tokens[position] == "&":
            position += 1
    return clauses


def negate_literal(literal):
    return ("not", literal[1]) if literal[0] == "var" else ("var", literal[1])


def resolution(knowledge_base, query):
    clauses = []
    for sentence in knowledge_base:
        clauses.extend(parse(sentence))
    for clause in parse(query):
        clauses.append({negate_literal(literal) for literal in clause})
    known = {frozenset(clause) for clause in clauses}
    while True:
        new = set()
        clause_list = list(known)
        for i in range(len(clause_list)):
            for j in range(i + 1, len(clause_list)):
                first, second = clause_list[i], clause_list[j]
                for literal in first:
                    opposite = negate_literal(literal)
                    if opposite in second:
                        resolvent = (set(first) - {literal}) | (set(second) - {opposite})
                        if not resolvent:
                            return True
                        if not any(negate_literal(item) in resolvent for item in resolvent):
                            new.add(frozenset(resolvent))
        if new.issubset(known):
            return False
        known.update(new)


def main():
    count = int(input("Number of CNF knowledge-base sentences: "))
    knowledge_base = [input("Enter CNF sentence: ") for _ in range(count)]
    query = input("Enter query in CNF: ")
    print("Query proved by resolution" if resolution(knowledge_base, query) else "Query not proved")


if __name__ == "__main__":
    main()
