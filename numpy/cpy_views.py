import numpy as np

original_array=np.array([2,5,9,34,76,9,6])

cpy_array=original_array.copy()
view_array=original_array.view()

original_array[0]=12

print(f"Orijinal: \n{original_array}")
print(f"view: \n{view_array}")
print(f"copy: \n{cpy_array}")