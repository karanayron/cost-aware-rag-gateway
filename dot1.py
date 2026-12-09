import numpy as np

a = np.array([3.0, 4.0])
print("length:", np.sqrt(a @ a))

a_norm = a / np.sqrt(a @ a)
print("normalized:", a_norm)
print("new length:", np.sqrt(a_norm @ a_norm))