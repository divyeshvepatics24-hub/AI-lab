import math
import random


def simulated_annealing(function, start, initial_temperature=1000, cooling_rate=0.995, minimum_temperature=0.001):
    current = start
    current_value = function(current)
    best = current
    best_value = current_value
    temperature = initial_temperature
    while temperature > minimum_temperature:
        candidate = current + random.uniform(-1, 1)
        candidate_value = function(candidate)
        difference = candidate_value - current_value
        if difference > 0 or random.random() < math.exp(difference / temperature):
            current = candidate
            current_value = candidate_value
        if current_value > best_value:
            best = current
            best_value = current_value
        temperature *= cooling_rate
    return best, best_value


def main():
    function = lambda x: -(x - 4) ** 2 + 16
    start = float(input("Starting value: "))
    point, value = simulated_annealing(function, start)
    print("Best solution:", point)
    print("Maximum value:", value)


if __name__ == "__main__":
    main()
