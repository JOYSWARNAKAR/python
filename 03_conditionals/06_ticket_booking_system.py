ticket_type = input("Enter your ticket type (sleeper/AC/general/luxury): ").lower()

match ticket_type:
    case "sleeper":
        print("Sleeper seat")
    case "ac":
        print("AC seat")
    case "general":
        print("General seat")
    case "luxury":
        print("Luxury seat")
    case _:
        print("Invalid ticket type, please select a (sleeper/AC/general/luxury) ticket")