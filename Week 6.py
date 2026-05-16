first_name = input('Enter your first name: ')
last_name = input('Enter your last name: ')
spouse_first_name = input('Please enter your spouse first name: ')
spouse_last_name = input('Please enter your spouse last name: ')
age = int(input('Please enter your age: '))
description = input('Please describe yourself: ')

# A basic calculator
test1 = float(input('Please enter your test 1 score: '))
test2 = float(input('Please enter your test 2 score: '))
test3 = float(input('Please enter your test 3 score: '))
test4 = float(input('Please enter your test 4 score: '))
test5 = float(input('Please enter your test 5 score: '))
test6 = float(input('Please enter your test 6 score: '))

# calculating the average
average = float(test1 + test2 + test3 + test4 + test5 + test6) / 6
if average >= 90:
    print("A")
elif average >= 80:
    print("B")
elif average >= 70:
    print("C")
elif average >= 60:
    print("D")
else:
    print("You fail baim baim")

print(f"my first name is: {first_name}")
print(f"my last name is: {last_name}")
print(f"my spouse first name is: {spouse_first_name}")
print(f"my spouse last name is: {spouse_last_name}")
print(f"my age is: {age}")
print(f"my description is: {description}")
print(f"my average is: {average}")