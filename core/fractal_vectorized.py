import numpy as np

def generate_vectorized(
    xmin=-2.2, xmax=1.2,
    ymin=-1.6, ymax=1.6,
    width=800, height=800,
    max_iter=150
):
    x = np.linspace(xmin, xmax, width)
    y = np.linspace(ymin, ymax, height)

    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y

    Z = np.zeros_like(C)
    output = np.zeros(C.shape)

    for i in range(max_iter):
        mask = np.abs(Z) <= 2
        Z[mask] = Z[mask] * Z[mask] + C[mask]
        output[mask] = i

    return output