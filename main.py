#1
def odd_numbers(start, end):
    for num in range(start, end + 1):
        if num % 2 != 0:
            yield num

for n in odd_numbers(1, 10):
    print(n)

print("\n")

#2
def values_out_of_range(start, end, list):
    for num in range(0, start + 1):
        yield list[num]
    for num in range(end, len(list)):
        yield list[num]

list = [0,1,2,3,4,5,6,7,8,9,10]
for num in values_out_of_range(2, 8, list):
    print(num)


print("\n")


#3
def show_line(symbol, func):
    func(symbol)

def show_horizontal_line(symbol):
    print(10*symbol)
def show_vertical_line(symbol):
    print(10*(f'{symbol}\n'))

show_line('#', show_horizontal_line)

show_line('#', show_vertical_line)

print("\n")
#4,5
import time

# декоратор для вимірювання часу
def timer_decorator(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()

        print("Час виконання:", end - start, "секунд")
        return result
    return wrapper


@timer_decorator
def get_even_numbers(a,b):
    even_numbers = []
    for i in range(a, b + 1):
        if i % 2 == 0:
            even_numbers.append(i)
    return even_numbers


numbers = get_even_numbers(3,10)

print("Парні числа:")
print(numbers)