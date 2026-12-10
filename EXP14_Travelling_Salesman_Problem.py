
# Experiment 14: Travelling Salesman Problem Using Dynamic Programming

import math

# Step 1: TSP using Dynamic Programming
def tsp(mask, pos, n, dist, dp):

    # If all cities are visited, return to starting city
    if mask == (1 << n) - 1:
        return dist[pos][0]

    # Return stored result if already calculated
    if dp[mask][pos] != -1:
        return dp[mask][pos]

    ans = math.inf

    # Visit every unvisited city
    for city in range(n):

        if (mask & (1 << city)) == 0:

            newMask = mask | (1 << city)

            newAns = dist[pos][city] + tsp(
                newMask, city, n, dist, dp
            )

            ans = min(ans, newAns)

    # Store the minimum cost
    dp[mask][pos] = ans

    return ans


# Step 2: Main Function
def main():

    n = int(input("Enter the number of cities: "))

    if n < 2:
        print("Enter at least 2 cities.")
        return

    # Accept distance matrix
    dist = []

    print("\nEnter the distance matrix:")

    for i in range(n):

        row = list(map(int, input(
            f"Enter distances from city {i}: "
        ).split()))

        if len(row) != n:
            print("Invalid row. Enter exactly", n, "values.")
            return

        if any(value < 0 for value in row):
            print("Distances cannot be negative.")
            return

        dist.append(row)

    # Initialize DP table
    dp = [[-1] * n for _ in range(1 << n)]

    # Start from city 0
    minCost = tsp(1, 0, n, dist, dp)

    print("\nMinimum travelling cost:", minCost)


# Step 3: Program Execution
if __name__ == "__main__":
    main()
