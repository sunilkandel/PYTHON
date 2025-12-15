weight = []

for i in range (10):
    weights = float(input(f"Enter the weights of 10 users {i + 1} : "))
    weight.append(weights)
average_weight = sum(weight)/len(weight)
max_weight = max(weight)
min_weight = min(weight)
print(f"\n\nAverege weight of {len(weight)} users is: {average_weight}")
print(f"Maximum weight of {len(weight)} users is: {max_weight}")
print(f"Minimum weight of {len(weight)} users is: {min_weight}")