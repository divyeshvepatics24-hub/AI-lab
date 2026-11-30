import re


def parse_atom(text):
    match = re.fullmatch(r"\s*(\w+)\((.*?)\)\s*", text)
    if not match:
        raise ValueError("Use predicates such as Parent(x,y)")
    arguments = [item.strip() for item in match.group(2).split(",") if item.strip()]
    return match.group(1), tuple(arguments)


def split_atoms(text):
    atoms = []
    depth = 0
    start = 0
    for index, character in enumerate(text):
        if character == "(":
            depth += 1
        elif character == ")":
            depth -= 1
        elif character == "," and depth == 0:
            atoms.append(text[start:index].strip())
            start = index + 1
    final_atom = text[start:].strip()
    if final_atom:
        atoms.append(final_atom)
    return atoms


def unify_pattern(pattern, fact, bindings=None):
    if bindings is None:
        bindings = {}
    if pattern[0] != fact[0] or len(pattern[1]) != len(fact[1]):
        return None
    result = dict(bindings)
    for expected, actual in zip(pattern[1], fact[1]):
        if expected[0].islower():
            if expected in result and result[expected] != actual:
                return None
            result[expected] = actual
        elif expected != actual:
            return None
    return result


def forward_chain(facts, rules, query):
    known = set(facts)
    changed = True
    while changed:
        changed = False
        for premises, conclusion in rules:
            bindings_list = [{}]
            for premise in premises:
                next_bindings = []
                for bindings in bindings_list:
                    for fact in known:
                        result = unify_pattern(premise, fact, bindings)
                        if result is not None:
                            next_bindings.append(result)
                bindings_list = next_bindings
            for bindings in bindings_list:
                derived = (conclusion[0], tuple(bindings.get(term, term) for term in conclusion[1]))
                if derived not in known:
                    known.add(derived)
                    changed = True
    return query in known, known


def main():
    fact_count = int(input("Number of facts: "))
    facts = [parse_atom(input("Fact: ")) for _ in range(fact_count)]
    rule_count = int(input("Number of rules: "))
    rules = []
    for _ in range(rule_count):
        premises_text, conclusion_text = input("Rule (A(x), B(x) -> C(x)): ").split("->")
        premises = [parse_atom(item) for item in split_atoms(premises_text)]
        rules.append((premises, parse_atom(conclusion_text)))
    query = parse_atom(input("Query: "))
    proved, known = forward_chain(facts, rules, query)
    print("Query proved" if proved else "Query not proved")
    print("Known facts:", sorted(known))


if __name__ == "__main__":
    main()
