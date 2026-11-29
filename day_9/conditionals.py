my_age = 21
age = int(input('How old are you?: '))
a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
grade = int(input("What was your score for the test?: "))
month  = (input("What month is it currently?: ")).lower()
fruits = ['banana', 'orange', 'mango', 'lemon']
fruit  = input("Gimme a fruit: ")

person={
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
}

if(age >= 18):
    print('You are old enough to drive!')
elif(age < 18):
    print(f'You still need {18-age} years before you can learn how to drive')

if(age == my_age):
    print("We are the same age!")
elif(age-my_age > 1):
    print(f"You are {age-my_age} year(s) older than me")
else:
    print(f"You are {my_age-age} year(s) younger than me!")

if(a>b):
    print(f"{a} is greater than {b}")
elif(a<b):
    print(f"{a} is smaller than {b}")
else:
    print("Both numbers are the same")

if(grade <= 100 and grade >= 90):
    print("Your grade is: A")
elif(grade <= 89 and grade >= 80):
    print("Your grade is: B")
elif(grade <= 79 and grade >= 70):
    print("Your grade is: C")
elif(grade <= 69 and grade >= 60):
    print("Your grade is: D")
else:
    print("Your grade is F")

print(month)

if(month == "december" or month == "january" or month == "february"):
    print("It is currently winter")
elif(month == "march" or month == "april" or month == "may"):
    print("It is currently spring")
elif(month == "june" or month == "july" or month == "august"):
    print("It is currently summer")
elif(month == "september" or month == "october" or month == "november"): 
    print("It is currently autumn")

if(fruits.__contains__(fruit)):
    print("The fruit you gave is alraedy in the list!")
else:
    print("The fruit you gave is not the list so I will add it to it!")
    fruits.append(fruit)
    print(fruits)

if(person.__contains__("skills")):
    print(person['skills'][2])
    if(person['skills'].__contains__('Python')):
        print("So you know python right?")

if(person['skills'].__contains__('JavaScript') and person['skills'].__contains__('React')):
    print("He is a front-end developer")
elif(person['skills'].__contains__('Node') and person['skills'].__contains__('Python') and person['skills'].__contains__('MongoDB')):
    print("He is a back-end developer")
elif(person['skills'].__contains__('React') and person['skills'].__contains__('Node') and person['skills'].__contains__('MongoDB')):
    print("He is a full-stack developer")
else:
    print('unknown title')

if(person['country'] == 'Finland' and person['is_married'] == True):
    print('Asabeneh Yetayeh lives in Finland. He is married.')