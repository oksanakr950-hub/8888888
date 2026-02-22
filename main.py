# try:
#     print("Start code")
#     print(error)
#     print("No Errors")
# except:
#     print("We have an error")
#
# print("Code here after try except")

# try:
#     print("Some code")
# #    print(error)
#     print(10/0)
#     print("Some code without errors")
# except NameError:
#     print("We have a NameError")
# except ZeroDivisionError:
#     print("We have a Zero Division")
#
# print("Code after capsule")

# try:
#     a = input("Name: ")
#     if a == "123456789":
#         print(error)
#     else:
#         print("Good")
# except NameError:
#     print("NameError")
#     a = input("Name: ")

# age = input("What is your age? - ")
#
# try:
#     print("You are ", int(age), " years old.")
# except:
#     print("Write you age with numbers, please.")
#     age = input("What is your age? - ")

# try:
#     print(10/0)
# except (NameError, ZeroDivisionError, ValueError) as error:
#     print(error)
#
# print("Next code")

try:
    try:
        print("Start code")
        print(error)
        print("No errors")
    except SyntaxError:
        print("Syntax error")
except NameError as error:
    print(error)

