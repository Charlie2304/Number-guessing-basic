import random
target = 0
guess = 0 

target = random.randint (1, 100)
guess = int (input ("Guess a number between 1 and 100, inclusive: "))
while (guess != target):
    if (guess < target):
        print ("That's too low")
    else:
        print ("That's too high")
    guess = int (input("Guess a number between 1 and 100, inclusive: "))

print ("The target was ", target, "Goodbye")
