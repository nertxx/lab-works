"""Вариант 11"""
def generate_permutations(array, start=0):
    if start == len(array):
        print(array)
        return
    for i in range(start, len(array)):
        array[start], array[i] = array[i], array[start]
        generate_permutations(array, start + 1)
        array[start], array[i] = array[i], array[start]
def is_permutation(array):
    n = len(array)
    return sorted(array) == list(range(1, n + 1))
array = [1, 2, 3, 4, 5]
print("Все перестановки:")
generate_permutations(array)
print()
test_array = [1, 5, 3, 2, 4]
print("Проверяемый массив:", test_array)
if is_permutation(test_array):
    print("Массив является перестановкой")
else:
    print("Массив не является перестановкой")