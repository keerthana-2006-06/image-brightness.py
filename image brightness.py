import numpy as np

image = np.array([[120, 150, 200],
                  [80, 100, 130],
                  [60, 90, 110]])

# Increase brightness
bright = image * 1.5

# Clip values to 255
bright = np.clip(bright, 0, 255)

print("Bright Image:\n", bright)