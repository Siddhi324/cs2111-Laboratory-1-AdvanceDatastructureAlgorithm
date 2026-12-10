
# Experiment 6
# Currency Exchange Arbitrage Detection
# Using Bellman-Ford Algorithm

import math


def convert_rate(rate):
    return -math.log(rate)


def detect_arbitrage(vertices, edges):

    # Initialize all distances to zero
    dist = [0.0] * vertices

    # Relax all edges V-1 times
    for i in range(vertices - 1):

        updated = False

        for u, v, weight in edges:

            if dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                updated = True

        if not updated:
            break

    # Check for negative weight cycle
    for u, v, weight in edges:

        if dist[u] + weight < dist[v] - 1e-12:
            print("\nArbitrage opportunity detected!")
            return True

    print("\nNo arbitrage opportunity exists.")
    return False


def main():

    print("====== CURRENCY ARBITRAGE DETECTION ======")

    vertices = int(input("Enter number of currencies: "))

    if vertices <= 0:
        print("Invalid number of currencies.")
        return

    currencies = []

    print("\nEnter currency names:")

    for i in range(vertices):
        currency = input("Currency {}: ".format(i)).strip()

        if not currency:
            print("Currency name cannot be empty.")
            return

        currencies.append(currency)

    edges = []

    edge_count = int(input("\nEnter number of exchange rates: "))

    if edge_count < 0:
        print("Invalid number of exchange rates.")
        return

    print("\nEnter exchange rates in the format:")
    print("Source_Index Destination_Index Exchange_Rate")

    for i in range(edge_count):

        u, v, rate = input().split()
        u = int(u)
        v = int(v)
        rate = float(rate)

        if not (0 <= u < vertices and 0 <= v < vertices):
            print("Invalid currency index.")
            return

        if rate <= 0:
            print("Exchange rate must be positive.")
            return

        weight = convert_rate(rate)

        edges.append((u, v, weight))

    print("\nCurrency List:")

    for i in range(vertices):
        print(i, ":", currencies[i])

    print("\nChecking for arbitrage opportunities...")

    detect_arbitrage(vertices, edges)


if __name__ == "__main__":
    main()
