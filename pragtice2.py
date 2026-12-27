# 1. Why is indentation important in Python?
# Answer
# indentation wxay muhiim uthy pythone sbbtoo ah pythone wxuu ubaahanyhy indentation si codeka ufahmo 
# hadii aadan indentation dhihin eror baa imaanaya

# 2. What is the difference between if, if-else and elif?
# Answer
# if wxaa loo isticmaalaa hal condition
# if-else wxaa loo isticmalaa 2 condition mid true iyo mid false
# elif wxaa loo isticmaalaa more condition

# 3. Build an EVC Plus program.?
# Answer
blance = 100
print ("1. Check blance")
print ("2. Send money")
choise = int(input("Enter your choise" ))
if choise == 1:
    print("Your blance is :" , blance)
elif choise == 2:
    amount = int(input("Enter your amount:"))
    if amount <= blance :
     blance = blance - amount
     print("successful")
     print ("Your blance is :" , blance)
    else:
     print ("Insufficient blance")
else: 
    print("invalid choise")

# 4. Enter your age and nationality, then find out if you have the right to vote. Only a person who is 18 or older and Somali can vote.
# Answer
age = int(input("Enter your age :"))
nationality = (input("Enter your nationality :"))
if age >= 18 and nationality == "Somalia" :
    print("You can vote")
else : 
    print("You can't vote")

#  5. Enter a number, then find out if it is positive, negative or zero.
# Answer
number = int(input("Enter a number:"))
if number > 0 :
    print("The number is positive")
elif number < 0 :
    print("The number is negative")
else :
    print("The number is zero") 

# 6. Enter a number, then check if it is even or odd.
# Answer
number = int(input("Enter a number :")) 
if number % 2 == 0 :
    print("the number is Even")
else :
    print("the number is Odd")