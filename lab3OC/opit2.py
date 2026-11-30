import time
import numpy as np

N = 8192
a = np.arange(N * N, dtype=np.int32).reshape(N, N)

row_times = []
col_times = []

for run in range(3):
    t0 = time.perf_counter()
    sum_rows = 0
    for i in range(N):
        sum_rows += int(a[i, :].sum())
    row_times.append((time.perf_counter() - t0) * 1000)

    t0 = time.perf_counter()
    sum_cols = 0
    for j in range(N):
        sum_cols += int(a[:, j].sum())
    col_times.append((time.perf_counter() - t0) * 1000)

    assert sum_rows == sum_cols
    print(f"Замер {run + 1}: строки = {row_times[-1]:.2f} мс | столбцы = {col_times[-1]:.2f} мс | сумма = {sum_rows}")

avg_row = sum(row_times) / 3
avg_col = sum(col_times) / 3
print(f"\nСреднее: строки = {avg_row:.2f} мс | столбцы = {avg_col:.2f} мс | медленнее в {avg_col / avg_row:.2f} раз")