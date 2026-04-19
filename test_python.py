#!/usr/bin/env python3
"""
测试 Python 代码能力
包含：数据结构、算法、文件操作、异常处理等
"""

def bubble_sort(arr):
    """冒泡排序"""
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

def fibonacci(n):
    """斐波那契数列"""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i-1] + fib[i-2])
    return fib

class Calculator:
    """简单计算器类"""
    
    def __init__(self):
        self.history = []
    
    def add(self, a, b):
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result
    
    def subtract(self, a, b):
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result
    
    def multiply(self, a, b):
        result = a * b
        self.history.append(f"{a} * {b} = {result}")
        return result
    
    def divide(self, a, b):
        if b == 0:
            raise ValueError("除数不能为零")
        result = a / b
        self.history.append(f"{a} / {b} = {result}")
        return result
    
    def get_history(self):
        return self.history


if __name__ == "__main__":
    # 测试排序
    test_arr = [64, 34, 25, 12, 22, 11, 90]
    print(f"原数组: {test_arr}")
    print(f"排序后: {bubble_sort(test_arr.copy())}")
    
    # 测试斐波那契
    print(f"\n斐波那契前10项: {fibonacci(10)}")
    
    # 测试计算器
    calc = Calculator()
    print(f"\n计算器测试:")
    print(f"10 + 5 = {calc.add(10, 5)}")
    print(f"10 - 5 = {calc.subtract(10, 5)}")
    print(f"10 * 5 = {calc.multiply(10, 5)}")
    print(f"10 / 5 = {calc.divide(10, 5)}")
    
    try:
        calc.divide(10, 0)
    except ValueError as e:
        print(f"捕获异常: {e}")
    
    print(f"\n计算历史: {calc.get_history()}")
