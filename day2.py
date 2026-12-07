a = "ABC"
list1 = list(a)
print(list1)

list1 = []
list3 =[1,2]
list4 = list3 * 6
print(list4)

for i in range(5):
    print(i)

h = [x**2 for x in range(5)] #List Comprehension
print(h)

matrix = [[0] * 3] * 3

matrix1 = [[0 for _ in range(3)] for _ in range(3)]

print(matrix)
print(matrix1)

nums = [10, 20, 30, 40, 50]
print(nums[4])
num2 = nums[1:4]  #[start:stop:step]
print(num2)

name = "Srijoni"
print(name)
list2 = list(name)
print(list2)
print(len(list2))
listr = list2[::-1]
print(listr)
str1 = ''.join(listr)
print(str1) #inojirs
print(id(str1))

# list(), len(), join(), id(),





