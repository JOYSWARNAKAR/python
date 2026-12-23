snack = input("What snack would you like? ").lower()

print("user choose:", snack)

if snack == "cookies" or snack == "samosha":
    print("Great choice! We'll serve you", snack)

    # print(f"Great choice! We'll serve you {snack}")
else:
    print("Sorry, we only serve cookies and samosa. Please choose one of those.")