weights =[]

for i in range (10):
    weight = float(input(f"Enter the weight of the user {i+1}:"))
    weights.append(weight)
avg_weight=sum(weights)/len(weights)
max_weight=max(weights)
min_weight=min(weights)

print(f"Average weight : {avg_weight:.2f}")
print(f"Maximum weight : {max_weight:.2f}")
print(f"Minimum weight : {min_weight:.2f}")