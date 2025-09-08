# 1. List of friends and name lengths
friends = ["Aditya", "Rohit", "Sneha", "Karan", "Meera"]

# Create list of tuples (name, length)
friend_tuples = [(name, len(name)) for name in friends]

print("Friends with name lengths:")
print(friend_tuples)