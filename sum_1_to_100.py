#!/usr/bin/env python3

def sum_builtin():
    return sum(range(1, 101))


def sum_gauss():
    n = 100
    return n * (n + 1) // 2


if __name__ == '__main__':
    print(sum_builtin())
    print(sum_gauss())
