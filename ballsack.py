class Parcel:
    def __init__(self, weight, profit):
        self.weight = weight
        self.profit = profit
        self.ratio = profit / weight  # Profit-to-weight ratio

def fractional_knapsack(parcels, capacity):
    # Sort parcels based on profit-to-weight ratio in descending order
    parcels.sort(key=lambda x: x.ratio, reverse=True)

    total_profit = 0.0  # Total profit
    for parcel in parcels:
        if capacity <= 0:
            break  # Truck is full

        if parcel.weight <= capacity:
            # Take the full parcel
            capacity -= parcel.weight
            total_profit += parcel.profit
        else:
            # Take fraction of the parcel
            fraction = capacity / parcel.weight
            total_profit += parcel.profit * fraction
            capacity = 0  # Truck is full after this

    return total_profit

# Example Data
profits = [100, 60, 120]
weights = [20, 10, 30]
capacity = 50

# Create list of Parcel objects
parcels = [Parcel(weights[i], profits[i]) for i in range(len(profits))]

# Calculate maximum profit
max_profit = fractional_knapsack(parcels, capacity)

print("Maximum Profit that can be earned = {:.2f}".format(max_profit))
