import numpy as np

def compute_escape(c, max_iter=150):
    z = 0
    for i in range(max_iter):
        z = z*z + c
        if (z.real*z.real + z.imag*z.imag) > 4:
            return i
    return max_iter

def generate_fractal(width=800, height=800):
    x = np.linspace(-2.2, 1.2, width)
    y = np.linspace(-1.6, 1.6, height)

    img = np.zeros((height, width))

    for row in range(height):
        for col in range(width):
            c = complex(x[col], y[row])
            img[row, col] = compute_escape(c)

    return img