set1={"red","blue","green","orange"}
set2={"orange","yellow","black","green"}
set3=set1.union(set2)
print(f" The result of set 3 is {set3}")
set3=set1.intersection(set2)
print(f"The result of set 3 is {set3}")
set4=set1.difference(set2)
print(set4)
set4=set2.difference(set1)
print(set4)