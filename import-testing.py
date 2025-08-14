import numpy as np
from matplotlib import pyplot as plt

theta = np.linspace(0, 2 * np.pi, 100)
x = np.cos(theta)
y = np.sin(theta)

plt.plot(theta, x, label='cosine')
plt.plot(theta, y, label='sine')
plt.title('Sine and Cosine Functions')
plt.xlabel('Theta (radians)')
plt.show()