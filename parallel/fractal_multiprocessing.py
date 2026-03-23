from multiprocessing import Pool
import numpy as np

def worker(row):
    width = 800
    result = np.zeros(width)

    for col in range(width):
        real = -2.2 + (col / width) * 3.4
        imag = -1.6 + (row / 800) * 3.2

        zr = zi = 0
        count = 0

        while count < 100 and (zr*zr + zi*zi) <= 4:
            temp = zr*zr - zi*zi + real
            zi = 2*zr*zi + imag
            zr = temp
            count += 1

        result[col] = count

    return result

def parallel_run():
    with Pool(4) as p:
        data = p.map(worker, range(800))

    return np.array(data)