#Find duplicates in a list.
#Test: [1,2,3,2,4,3] → [2,3]


from  collections import Counter
a=[1 ,2, 3, 6, 5, 4, 4, 2, 5, 3, 6, 1, 6, 5, 3, 2, 4, 1 ,2, 5, 1, 4, 3, 6, 8, 4, 3, 1, 5, 6, 2]
print([ k for k,v in Counter(a).items() if v>1])

print(Counter(a))