# day = 6
# match day:
#     case 1:
#         print("Saturday")
#     case 2:
#         print("Sunday")
#     case 3:
#         print("Monday")
#     case 4:
#         print("Tuesday")
#     case _:
#         print("I do not know the day")

# day = 7
# match day:
#     case 1 | 2 | 3 | 4 | 5:
#         print("Today is a weekday")
#     case 6 | 7:
#         print("I love weekends!")

month = 5
day = 7
match day:
    case 1 | 2 | 3 | 4 | 5 if month == 4:
        print("Lucky Day")
    case 1 | 2 | 3 | 4 | 5 if month == 5:
        print("Bad Day")
    case _:
        print("Now matched day")