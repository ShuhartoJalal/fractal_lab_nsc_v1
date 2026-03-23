import numpy as np
import time

def memory_access():
    A = np.random.rand(3000, 3000)

    start = time.time()
    for i in range(A.shape[0]):
        _ = np.sum(A[i])
    print("Row access:", time.time() - start)

    start = time.time()
    for j in range(A.shape[1]):
        _ = np.sum(A[:, j])
    print("Column access:", time.time() - start)

if __name__ == "__main__":
    memory_access()