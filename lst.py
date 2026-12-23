# a = [10, 20, 30, 40]
# total = 0
# for i in a:
#     total = total + i
# print("Sum =", total)

# a = [10, 50, 20, 80, 30]
# largest = a[0]
# for i in a:
#     if i > largest:
#         largest = i

# print("Largest =", largest)

# numbers = [10, 20, 30, 40, 50]
# print("Original list:", numbers)
# numbers.append(60)
# print("After append:", numbers)
# numbers.insert(2, 25)
# print("After insert:", numbers)
# numbers.remove(30)
# print("After remove:", numbers)
# numbers.pop()
# print("After pop:", numbers)
# numbers.sort()
# print("After sort:", numbers)
# numbers.reverse()
# print("After reverse:", numbers)
# print("Length:", len(numbers))
# print("First element:", numbers[0])
# print("Last element:", numbers[-1])
# numbers = [10, 20, 30, 40, 50, 60]

# print(numbers[1:4])
# print(numbers[:3])
# print(numbers[2:])
# print(numbers[:])

numbers = [10, 20, 30, 40, 50, 60]

print(numbers[::2])
print(numbers[1::2])
print(numbers[::-1])