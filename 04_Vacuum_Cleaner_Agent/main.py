def vacuum_agent(environment, start):
    position = start
    actions = []
    while any(environment):
        if environment[position] == 1:
            environment[position] = 0
            actions.append("Suck")
        elif position == 0:
            position = 1
            actions.append("Right")
        else:
            position = 0
            actions.append("Left")
    return actions, environment


def main():
    environment = [int(value) for value in input("Enter dirt status for two rooms (1 dirty, 0 clean): ").split()]
    if len(environment) != 2 or any(value not in (0, 1) for value in environment):
        print("Enter exactly two values, each 0 or 1.")
        return
    start = int(input("Starting room (0 or 1): "))
    if start not in (0, 1):
        print("Invalid starting room.")
        return
    actions, final_state = vacuum_agent(environment, start)
    print("Actions:", actions)
    print("Final environment:", final_state)


if __name__ == "__main__":
    main()
