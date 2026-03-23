import time
import matplotlib.pyplot as plt
from core.fractal_basic import generate_fractal
from core.fractal_vectorized import generate_vectorized
from core.fractal_numba_fast import fast_fractal
from parallel.fractal_multiprocessing import parallel_run

def measure(fn, *args):
    start = time.time()
    fn(*args)
    return time.time() - start

if __name__ == "__main__":
    t1 = measure(generate_fractal)
    t2 = measure(generate_vectorized)
    t3 = measure(fast_fractal, 800, 800, 100)
    t4 = measure(parallel_run)

    print("Basic:", t1)
    print("NumPy:", t2)
    print("Numba:", t3)
    print("Parallel:", t4)

    methods = ["Basic", "NumPy", "Numba", "Parallel"]
    times = [t1, t2, t3, t4]

    plt.bar(methods, times)
    plt.title("Performance Comparison")
    plt.ylabel("Time (seconds)")
    plt.savefig("outputs/performance.png")
    plt.show()