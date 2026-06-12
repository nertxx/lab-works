"""Вариант 11"""
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
def insert(root, value):
    if root is None:
        return Node(value)
    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)
    return root
def print_tree(root, indent=""):
    if root is not None:
        print_tree(root.right, indent + "    ")
        print(indent + str(root.value))
        print_tree(root.left, indent + "    ")
def inorder_traversal(root, result):
    if root is not None:
        inorder_traversal(root.left, result)
        result.append(root.value)
        inorder_traversal(root.right, result)
def binary_tree_sort(array):
    root = None
    for value in array:
        print(f"Вставляем {value}:")
        root = insert(root, value)
        print_tree(root)
        print()
    sorted_array = []
    inorder_traversal(root, sorted_array)
    return sorted_array
array = [8, 3, 10, 1, 6, 14, 4, 7, 13, 2]
print("Исходный массив:")
print(array)
print()
sorted_array = binary_tree_sort(array)
print("Обход дерева in-order:")
print(sorted_array)
print()
print("Итоговый отсортированный массив:")
print(sorted_array)