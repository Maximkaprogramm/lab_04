import csv
import time

from algo.generators import generate_random
from algo.sort import bubble_sort, quick_sort


def speed_time(sort_func, numbers):
    copy_numbers = numbers[:]
    
    beginning = time.perf_counter()
    sort_func(copy_numbers)
    end = time.perf_counter()

    res_time = end - beginning
    return res_time

def average_time(sort_func, numbers, count=5):
    times = 0
    for _ in range(count):
        times += speed_time(sort_func, numbers)
    
    return times / count

def start_benchmark():
    with open("benchmark_res.csv", "w", newline="") as f:
        f_obj = csv.writer(f)
        f_obj.writerow(["Размер массива", "Time is Bubble Sort", "Time is Quick Sort"])
        
        for size in (100, 1000, 10000):
            arr = generate_random(size)
            bubble_time = average_time(bubble_sort, arr)
            quick_time = average_time(quick_sort, arr)

            f_obj.writerow([size, bubble_time, quick_time])

        
if __name__ == "__main__":
    start_benchmark()

