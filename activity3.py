import array as arr
ar1=arr.array("i",[1,2,3,4,5,6,2,5,4,2,3])
print(f"The original array is {str(ar1)}")
n=ar1.count(2)
print(f"The number 2 has appeared {n} times.")
ar1.reverse()
print(f"The reversed array is {str(ar1)}")