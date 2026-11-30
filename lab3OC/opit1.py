import mmap
import time

def print_mem(stage, prev_faults=0, elapsed_ms=0.0):
    vm, rss = 0, 0
    with open("/proc/self/status") as f:
        for line in f:
            if line.startswith("VmSize:"): vm = int(line.split()[1]) / 1024
            if line.startswith("VmRSS:"):  rss = int(line.split()[1]) / 1024

    with open("/proc/self/stat") as f:
        tail = f.read().rsplit(")", 1)[1]
        faults = int(tail.split()[7])

    print(f"{stage:<22} | VmSize: {vm:6.1f} МиБ | RSS: {rss:5.1f} МиБ | +faults: {faults - prev_faults:6d} | {elapsed_ms:6.2f} мс")
    return faults

PAGE_SIZE = mmap.PAGESIZE
SIZE = 256 * 1024 * 1024  # 256 МиБ

faults = print_mem("1. Начало")

mm = mmap.mmap(-1, SIZE)
faults = print_mem("2. После выделения", faults)

t0 = time.perf_counter()
checksum = 0
for i in range(0, SIZE, PAGE_SIZE):
    checksum += mm[i]
faults = print_mem("3. Первое чтение", faults, (time.perf_counter() - t0) * 1000)

t0 = time.perf_counter()
for i in range(0, SIZE, PAGE_SIZE):
    mm[i] = 1
faults = print_mem("4. Первая запись", faults, (time.perf_counter() - t0) * 1000)

t0 = time.perf_counter()
for i in range(0, SIZE, PAGE_SIZE):
    mm[i] = 2
faults = print_mem("5. Повторная запись", faults, (time.perf_counter() - t0) * 1000)

assert mm[0] == 2 and mm[PAGE_SIZE] == 2 and mm[(SIZE - 1) // PAGE_SIZE * PAGE_SIZE] == 2
mm.close()
print_mem("6. После освобождения", faults)
print("Контрольная сумма:", checksum)