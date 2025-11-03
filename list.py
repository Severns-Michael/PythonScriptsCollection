import copy

nums = [10, 20, 30, 40, 50]
print (nums)

numbers = [3, -1,4,-1,5,9]
# Remove duplicates
removedupes = list(dict.fromkeys(numbers))
# Keep only positive numbers
positive = [n for n in removedupes if n > 0]
#sort by assending order
result= sorted(positive)

print(result)

words = ["apple", "banana", "pear", "grape", "orange", "kiwi", "apricot"]
# Capitalize words that start with 'a'
a_cap= [w.upper() for w in words if w.startswith('a')]
print(a_cap)

grid = [[1,2],[3,4]]
# deep copy  new outer container nad clones all nested objects
deep = copy.deepcopy(grid)
deep[0][0] = 99
print(grid)
print(deep)
#shallow copy new outer container object refrences original objects changes in nested objects affect both
grid1 = [[10,2],[3,4]]
shallow = copy.copy(grid1)
shallow[0][1] = 88
print(grid1)
print(shallow)

# Enumerate give index plus value
numbers = [5, 10, 15, 20, 25]
for i, n in enumerate(numbers):
    print(f"Index: {i}, Value: {n}")

