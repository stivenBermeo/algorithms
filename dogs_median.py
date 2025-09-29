from functools import reduce
from math import sqrt

dog_heights = [600, 470, 170, 430, 300]
print("Dog Heights")
print(dog_heights)

sum = reduce(lambda x,y : x+y, dog_heights)

print("Sum %s" % str(sum))


median = sum / len(dog_heights)

print("Median %s" % str(median))


idv_var = [(height - median) ** 2 for height in dog_heights]
print("individual variances ^ 2")
print(idv_var)
idv_var_sum = reduce(lambda x,y : x+y, idv_var)
variance =  idv_var_sum / len(dog_heights)
print("Variance %s" % str(variance))

print("Standard Deviation %s" % str(sqrt(variance)))

