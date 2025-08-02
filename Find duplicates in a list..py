#Find duplicates in a list.
#Test: [1,2,3,2,4,3] → [2,3]


from  collections import Counter
a=[1,2,3,4,5,1,2,3,4,5,6]
print([ k for k,v in Counter(a).items() if v>1])