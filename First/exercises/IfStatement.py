import random
# number = int(input("Please, give a number"))

# if number < 0:
#     print("This number is negative")
# elif number == 0:
#     print("This number is zero")
# elif number > 0:
#     print("This number is positive")
# else:
#     print("Not a number!")

# age = input("What is your age?: \n")

# age = int(age)

# if age < 13:
#     print("Child")
# elif age > 13 and age < 17:
#     print("Teenager")
# else:
#     print("Adult")

# number = int(input("Give me a number: \n"))

# if(number % 2 == 0):
#     print("Even")
# else:
#     print("Odd")

# score = int(input("Give me a number: \n"))

# if(score > 90 and score < 100):
#     print("A")
# elif(score > 80 and score < 90):
#     print("B")
# elif(score > 70 and score < 79):
#     print("C")
# elif(score > 60 and score < 69):
#     print("D")
# elif(score < 60):
#     print("F")
# else:
#     print("NOT VALID")

# number_one = int(input("Enter first number: \n"))
# number_two = int(input("Enter second number: \n"))

# if(number_one > number_two):
#     print(f"Number {number_one} is larger")
# elif(number_two):
#     print(f"Number {number_two} is lager")
# else:
#     print("NOT VALID")

# x = 0
# while(x < 10):
#     print(x)
#     x += 1

# rand = random.randint(0, 10)


# while(True):
#     x = int(input("Please, insert the correct number: "))
#     if(x == rand):
#         print("Congratulations! The correct number was ", rand)
#         break
#     print("Sorry, incorrect number")
#     continue

# acc = 0
# while(True):
#     x = int(input("Please, insert a number: \n"))
#     acc += x
#     print(acc)
#     if(acc > 100000):
#         break
#     continue

# x = 0
# while(x <= 20):
#     if(x % 2 == 0):
#         print(x)
#     if(x > 20):
#         break
#     x += 1
#     continue

# acc = 0
# while(acc <= 10):
#     print(5 * acc)
#     acc += 1

# Prime Number Challeng
def is_prime(n):
    if n <=1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

number = int(input("Enter a number: \n"))
if(is_prime(number)):
    print(f"{number} is a prime number.")
else:
    print(f"{number} is not a prime number.")