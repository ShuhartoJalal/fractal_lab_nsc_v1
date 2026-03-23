import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import matplotlib.pyplot as plt
from core.fractal_basic import generate_fractal
from core.fractal_vectorized import generate_vectorized
from core.fractal_numba_fast import fast_fractal
import os

os.makedirs("outputs", exist_ok=True)

def save_multiple_resolutions():
    for size in [256, 512, 1024]:
        img = generate_vectorized(width=size, height=size)
        plt.imshow(img, cmap="hot")
        plt.axis("off")
        plt.savefig(f"outputs/output_{size}.png")
        plt.close()

def compare_methods():
    fig, ax = plt.subplots(1, 3, figsize=(12,4))
    ax[0].imshow(generate_fractal(400,400))
    ax[0].set_title("Basic")

    ax[1].imshow(generate_vectorized(width=400,height=400))
    ax[1].set_title("NumPy")

    ax[2].imshow(fast_fractal(400,400,100))
    ax[2].set_title("Numba")

    for a in ax:
        a.axis("off")

    plt.savefig("outputs/comparison.png")
    plt.close()

def color_variation():
    img = generate_vectorized(width=512,height=512)
    for cmap in ["hot", "viridis", "plasma"]:
        plt.imshow(img, cmap=cmap)
        plt.axis("off")
        plt.savefig(f"outputs/color_{cmap}.png")
        plt.close()

def zoom_view():
    img = generate_vectorized(
        xmin=-0.75, xmax=-0.7,
        ymin=0.1, ymax=0.15,
        width=800, height=800
    )
    plt.imshow(img, cmap="hot")
    plt.axis("off")
    plt.savefig("outputs/zoom.png")
    plt.close()

if __name__ == "__main__":
    save_multiple_resolutions()
    compare_methods()
    color_variation()
    zoom_view()
    print("✅ All images generated")