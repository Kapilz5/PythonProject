'''The for Loop (Definite Iteration)
In Python, a for loop iterates over items of any sequence (list, tuple, str, range, dict, etc.) in order.'''

# 1. Iterating over a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# 2. Iterating with range(start, stop, step)
for i in range(1, 6, 2):  # Prints 1, 3, 5
    print(i)

# 3. Iterating over a Dictionary (.items())
user = {"name": "Kapil", "role": "Dev"}
for key, value in user.items():
    print(f"{key}: {value}")

'''The while Loop (Indefinite Iteration)
A while loop executes continuously as long as its condition remains True.'''
count = 3
while count > 0:
    print(f"Countdown: {count}")
    count -= 1
# Output: Countdown 3, Countdown 2, Countdown 1

'''Loop Control Statements (break, continue, pass)These statements alter the normal execution flow of loops:
Statement::Action::Example
break::Exits the loop immediately, skipping any remaining iterations.::Terminating search once item is found.
continue::Skips the rest of the current iteration and jumps directly to the next cycle.::Skipping invalid/odd data.
pass::A null placeholder statement. Does nothing; used as a syntactical placeholder.::Defining an empty loop or function stub.'''

# break example
for num in range(10):
    if num == 5:
        break  # Loop stops completely when num reaching 5
    print(num, end=" ")  # Output: 0 1 2 3 4

print()

# continue example
for num in range(5):
    if num == 2:
        continue  # Skips 2, proceeds to 3
    print(num, end=" ")  # Output: 0 1 3 4

'''The Unique else Clause in Loops (for-else / while-else)
Python has a unique feature: loops can have an else block!

Rule: The else block executes ONLY if the loop finishes naturally (i.e., it ran through all iterations without encountering a break statement).'''

numbers = [1, 3, 5, 7]
target = 4

for num in numbers:
    if num == target:
        print(f"Found {target}!")
        break
else:
    # Executed ONLY because the loop finished without hitting 'break'
    print(f"{target} was not found in the list.")

correct_pin = "1234"
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    guess = input(f"Enter PIN (Attempt {attempts + 1}/{max_attempts}): ")
    if guess == correct_pin:
        print("✅ Access Granted!")
        break  # Exits immediately -> SKIPS the 'else' block!
    attempts += 1
else:
    # Runs ONLY if the loop ended naturally (attempts reached 3 without 'break')
    print("🔒 Too many failed attempts. Account locked!")


