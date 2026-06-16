# Sorting Hat greeting!
print("There's nothing hidden in your head the Sorting Hat can't see, So try me on and I will tell you where you ought to be.")

gryffindor = 0
ravenclaw = 0
hufflepuff = 0
slytherin = 0

# Question 1
q_one = input("Do you like Dawn or Dusk?: ").lower()

if q_one == "dawn":
    gryffindor += 1
    ravenclaw += 1
    print(f"Gryffindor: {gryffindor}, Ravenclaw: {ravenclaw}")

elif q_one == "dusk":
    hufflepuff += 1
    slytherin += 1
    print(f"Hufflepuff: {hufflepuff}, Slytherin: {slytherin}")
else:
    print("Wrong input")

# Question 2
q_two = input("When I’m dead, I want people to remember me as (The Good / The Great / The Wise / The Bold): ").lower()

if q_two == "the good":
    hufflepuff += 2
    print(f"Hufflepuff: {hufflepuff}")

elif q_two == "the great":
    slytherin += 2
    print(f"Slytherin: {slytherin}")

elif q_two == "the wise":
    ravenclaw += 2
    print(f"Ravenclaw: {ravenclaw}")

elif q_two == "the bold":
    gryffindor += 2
    print(f"Gryffindor: {gryffindor}")

else:
    print("Wrong input")

# Question 3
q_three = int(input("Enter 1-4:"))

if q_three == 1:
    slytherin += 4
elif q_three == 2:
    hufflepuff += 4
elif q_three == 3:
    ravenclaw += 4
elif q_three == 4:
    gryffindor += 4
else:
    print("Wrong input.")

# Final Scores
print("Final Scores:")
print("Gryffindor:", gryffindor)
print("Ravenclaw:", ravenclaw)
print("Hufflepuff:", hufflepuff)
print("Slytherin:", slytherin)

# Calculating the winning house
houses = {
    "Gryffindor": gryffindor,
    "Ravenclaw": ravenclaw,
    "Hufflepuff": hufflepuff,
    "Slytherin": slytherin
}
winning_house = max(houses, key=houses.get)
print("The Sorting Hat has sorted you into:", winning_house)
