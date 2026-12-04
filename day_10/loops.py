from countries import countries

count = 0
count2 = 10
lépcső = '#'
list = ['Python', 'Numpy','Pandas','Django', 'Flask']
sum = 0
sum_odd = 0
sum_even = 0
fruits = ['banana', 'orange', 'mango', 'lemon']

for i in range(0,11):
    print(i)

while count != 11:
    print(count)
    count += 1
print('\n--------------------')
for i in range(10,-1,-1):
    print(i)

while count2 != -1:
    print(count2)
    count2 -= 1

print("\n-----------------")
for i in range(8):
    print(lépcső)
    lépcső += '#'

print("\n-----------------")
for i in range(8):
    for _ in range(8):
        print('#', end=' ')
    print()

print("\n-----------------")
for i in range(11):
    print(f"{i} x {i} = {i*i}")
    i += 1  

print("\n-----------------")
for i in range(len(list)):
    print(list[i])

print("\n-----------------")
for i in range(0,101):
    if(i % 2 == 0):
        print(i)

print("\n-----------------")
for i in range(0,101):
    if(i % 2 != 0):
        print(i)

print("\n-----------------")
for i in range(0,101):
    sum += i
print(f"The sum of all numbers is: {sum}")

print("\n-----------------")
for i in range(0,101):
    if(i % 2 == 0):
        sum_even += i
    elif(i % 2 != 0):
        sum_odd += i
    
print(f"The sum of all even numbers is: {sum_even}")
print(f"The sum of all odd numbers is: {sum_odd}")

print("\n-----------------")
for i in range(len(countries)):
    if(countries[i].__contains__("land")):
        print(countries[i])

print("\n-----------------")
for i in range(len(fruits)):
    i += 1
    print(fruits[-i])
    
