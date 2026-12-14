'''def even_check(number):
    return number % 2 == 0

number = int(input())

print(even_check(number))'''

def check_even_list(num_list):
    even_numbers = []
    for number in num_list:
        if number % 2 == 0:
            even_numbers.append(number)
        else:
            pass
    return even_numbers

n = int(input("How many elements ? "))
num_list = []
for i in range(n):
    num_list.append(int(input(f"Enter elemnt{i+1}:")))

print(num_list)
'''print("/n")'''
print(check_even_list(num_list))
print("*****************")

print("hi")

