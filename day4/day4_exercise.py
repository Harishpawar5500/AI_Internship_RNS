"""

Task 1: create a .gitignore file.
Task 2: NumPy create/reshape/slice, mean/std, and a loop-vs-vectorized
        speed comparison (using the standard-library `timeit` module in
        place of the notebook-only `%timeit` magic).

"""
import timeit

import numpy as np


def create_gitignore() -> None:
    """Write a .gitignore that excludes venvs, secrets and common data files."""
    gitignore_content = """# Virtual environments
.venv/
venv/
env/

# Environment variables & secrets
.env
.env.*

# Data files
data/
*.csv
*.tsv
*.xlsx
*.xls
*.json
*.parquet
*.db
*.sqlite3

# Jupyter & Python cache
.ipynb_checkpoints/
__pycache__/
*.py[cod]
"""
    with open(".gitignore", "w", encoding="utf-8") as f:
        f.write(gitignore_content.strip() + "\n")
    print(".gitignore created successfully!")


def numpy_create_reshape_slice() -> np.ndarray:
    
    arr_1d = np.arange(1, 13)
    zeros_arr = np.zeros((2, 3))          # noqa: F841 (kept to match original demo)
    linspace_arr = np.linspace(0, 1, 5)   # noqa: F841

    print("1D Array:", arr_1d)
    print(f"Shape: {arr_1d.shape} | Dtype: {arr_1d.dtype}\n")

    arr_2d = arr_1d.reshape(3, 4)
    print("Reshaped 2D Array (3x4):")
    print(arr_2d, "\n")

    slice_sub = arr_2d[:2, 1:3]
    print("Sliced Sub-array (rows 0-1, cols 1-2):")
    print(slice_sub, "\n")

    print("Last column:", arr_2d[:, -1])
    print("Every second element of 1D array:", arr_1d[::2])

    return arr_2d


def numpy_mean_std(arr_2d: np.ndarray) -> None:
    """Compute overall and axis-wise mean/standard deviation."""
    mean_val = np.mean(arr_2d)
    std_val = np.std(arr_2d)

    col_means = np.mean(arr_2d, axis=0)
    row_stds = np.std(arr_2d, axis=1)

    print(f"Overall Mean: {mean_val:.4f}")
    print(f"Overall Std Dev: {std_val:.4f}")
    print(f"Column-wise Means (axis=0): {col_means}")
    print(f"Row-wise Std Devs (axis=1): {np.round(row_stds, 4)}")


def square_with_loop(data):
    """Square every element with a pure-Python for loop."""
    result = []
    for x in data:
        result.append(x ** 2)
    return result


def benchmark_loop_vs_numpy() -> None:
    """Compare a Python for-loop vs vectorized NumPy for squaring 1M ints."""
    n = 1_000_000
    py_list = list(range(n))
    np_arr = np.arange(n, dtype=np.int64)

    print("Benchmarking squaring 1,000,000 elements:")

    loop_time = timeit.timeit(lambda: square_with_loop(py_list), number=10)
    print(f"Pure Python loop:  {loop_time / 10 * 1000:.2f} ms per loop (avg of 10 runs)")

    numpy_time = timeit.timeit(lambda: np_arr ** 2, number=100)
    print(f"NumPy vectorized:  {numpy_time / 100 * 1000:.3f} ms per loop (avg of 100 runs)")


def main() -> None:
    create_gitignore()
    print()
    arr_2d = numpy_create_reshape_slice()
    print()
    numpy_mean_std(arr_2d)
    print()
    benchmark_loop_vs_numpy()


if __name__ == "__main__":
    main()
