
import matplotlib.pyplot as plt
import numpy as np
x = np.array([2, 8, 7, 9, 12, 16, 19])
y = np.array([84, 92, 100, 87, 94, 110, 116])
colors = np.array(["red", "yellow", "black", "blue", "beige", "hotpink", "orange"])
plt.scatter(x, y, c = colors)
plt.show()

