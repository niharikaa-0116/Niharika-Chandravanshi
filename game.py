#GUESS THE NUMBER
# import random

# secret = random.randint(1,100)

# attemts = 0
# guess = None

# print('guess the number between 1 to 100')

# while guess != secret:
#     guess = int(input("enter your number:-"))
#     attemts += 1

#     if guess< secret:
#         print("too low")
#     elif guess> secret :
#         print("too high")
#     else:
#         print("correct ! you gussed")

# print(f'you gussed the number in {attemts} attemts')


#HEAD AND TAIL
import random
score = 0
guess = input("enter your number:-")

while guess == random.choice(['h','t']):
    score += 1
    print('correct',score)
    guess = input('Head or tails?(h/t)' )
print('wrong ! game over','final score',score)



#html c se java combine