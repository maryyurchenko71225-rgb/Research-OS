#!/usr/bin/env python3
"""Автоматический расчёт среднего арифметического и стандартного отклонения.

Числа принимаются списком аргументов командной строки либо JSON-списком,
загруженным из файла (путь после --file). По умолчанию вычисляется
стандартное отклонение выборки (n-1); с флагом --population — для
известной как вся совокупность совокупности (n).
"""

import json
import math
import sys


def parse_args(argv):
    values = []
    file_path = None
    population = False
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--file":
            i += 1
            if i >= len(argv):
                raise SystemExit("--file требует путь к файлу")
            file_path = argv[i]
        elif arg == "--population":
            population = True
        elif arg.startswith("--"):
            raise SystemExit(f"неизвестный аргумент: {arg}")
        else:
            values.append(arg)
        i += 1
    if file_path is not None:
        with open(file_path, encoding="utf-8") as handle:
            data = json.load(handle)
        if not isinstance(data, list):
            raise SystemExit("файл должен содержать JSON-список чисел")
        values.extend(str(v) for v in data)
    nums = []
    for value in values:
        try:
            nums.append(float(value))
        except ValueError:
            raise SystemExit(f"не число: {value}")
    return nums, population


def mean(nums):
    return sum(nums) / len(nums)


def main(argv):
    nums, population = parse_args(argv)
    n = len(nums)
    if n == 0:
        print("значений нет")
        return
    m = mean(nums)
    if n >= 2:
        denominator = n if population else n - 1
        s = math.sqrt(sum((x - m) ** 2 for x in nums) / denominator)
    elif population:
        s = 0.0
    else:
        s = None
    print(f"n={n}")
    print(f"mean={m}")
    if s is None:
        print("std=не определено (нужно минимум 2 значения)")
    else:
        print(f"std={s}")


if __name__ == "__main__":
    main(sys.argv[1:])
