import numpy as np
import matplotlib.pyplot as plt

# Membuat domain x dari 0 sampai 2π
x = np.linspace(0, 2*np.pi, 1000)

# Fungsi sinus
y = np.sin(x)

# Plot
plt.plot(x, y)
plt.title("Hello")
plt.xlabel("x")
plt.ylabel("sin(x)")
plt.grid(True)
plt.show()