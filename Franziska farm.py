#Hello! Testing
#28.12
import matplotlib.pyplot as plt
import random
import numpy as np

grass2d= np.zeros([10,10]) # create an empty matrix
#2 loops 1. for rows 2. for the elements of the rows
for it in range(10):
    for jt in range(10):
        #grass2d[it][jt]=int(random.uniform(0,2)) with int only whole numbers 
        grass2d[it][jt]=random.uniform(0,1) 
#print(grass2d) I only see the matrix in terminal
plt.matshow(grass2d,cmap=plt.cm.Greens)
plt.show()