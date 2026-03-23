from numba import njit
import numpy as np

@njit
def fast_fractal(width, height, max_iter):
    result = np.zeros((height, width))

    for i in range(height):
        for j in range(width):

            real = -2.2 + (j / width) * 3.4
            imag = -1.6 + (i / height) * 3.2

            zr = 0.0
            zi = 0.0

            count = 0
            while count < max_iter and (zr*zr + zi*zi) <= 4:
                temp = zr*zr - zi*zi + real
                zi = 2*zr*zi + imag
                zr = temp
                count += 1

            result[i, j] = count

    return result