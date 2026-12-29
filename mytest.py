#Hello! Testing
#29.12 erroe no mudule named "matplotlib"
import matplotlib.pyplot as plt
import random
import numpy as np

grass2d= np.zeros([10,10]) # erzeuge eine leere Matrix
#2 Schleifen 1. für die Reihen 2. für die Elemente der Reihen
for it in range(10):
    for jt in range(10):
        grass2d[it,jt]=int(random.uniform(0,2))
print(grass2d)
plt.matshow(grass2d)