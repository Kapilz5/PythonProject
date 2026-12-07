#Example 1: Basic Matching (Replacing if-elif-else)
http_status = 404

match http_status:
    case 200:
        print("OK: Request succeeded.")
    case 404:
        print("Not Found: Resource missing.")
    case 500:
        print("Server Error: Internal breakdown.")
    case _:
        # Triggers if no other case matches (like 'else')
        print(f"Unknown status code: {http_status}")

#Example 2: Combined OR Patterns (|)
day = "Saturday"

match day:
    case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
        print("Weekday 💼")
    case "Saturday" | "Sunday":
        print("Weekend 🎉")
    case _:
        print("Invalid day name!")

#Example 3: Adding Conditions / Guards (if)
score = 88

match score:
    case val if val >= 90:
        print(f"Grade A ({val})")
    case val if val >= 80:
        print(f"Grade B ({val})")  # Output: Grade B (88)
    case val if val >= 70:
        print(f"Grade C ({val})")
    case _:
        print("Needs Improvement")

#Example 4: Structural Unpacking (Lists & Tuples)
# A point represented as (x, y) coordinates
point = (0, 5)

match point:
    case (0, 0):
        print("At the origin (0, 0)")
    case (0, y):
        print(f"On the Y-axis at height y = {y}")  # Matches! Output: On the Y-axis at height y = 5
    case (x, 0):
        print(f"On the X-axis at position x = {x}")
    case (x,y):
        print(f"Point located at ({x}, {y})")

command = ["move", "left", "10"]

match command:
    case ["quit"]:
        print("Quitting application...")
    case ["move", direction]:
        print(f"Moving {direction}")
    case ["move", direction, steps]:
        print(f"Moving {direction} by {steps} steps")
    case _:
        print("Unknown command format")