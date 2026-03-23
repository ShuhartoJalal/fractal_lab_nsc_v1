import time
from core.fractal_basic import generate_fractal
from core.fractal_vectorized import generate_vectorized

def run_profile():
    start = time.time()
    generate_fractal(600, 600)
    print("Basic Time:", time.time() - start)

    start = time.time()
    generate_vectorized(width=600, height=600)
    print("Vectorized Time:", time.time() - start)

if __name__ == "__main__":
    run_profile()