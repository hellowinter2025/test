import math
import time
import sys

def calculate_pi_chudnovsky(digits):
    """
    使用 Chudnovsky 算法计算圆周率到指定的小数位数。
    该算法收敛速度极快，每项增加约14位精度。
    """
    # 设置精度：额外多算几位以防舍入误差
    extra_digits = 10
    total_digits = digits + extra_digits
    
    # 设置十进制上下文精度
    try:
        from decimal import Decimal, getcontext
        getcontext().prec = total_digits
    except ImportError:
        print("错误: 需要 'decimal' 模块 (标准库自带)")
        return None

    ONE = Decimal(1)
    ZERO = Decimal(0)
    
    # Chudnovsky 公式常数
    # 1 / pi = 12 * sum( (-1)^k * (6k)! * (545140134k + 13591409) / ((3k)! * (k!)^3 * (640320)^(3k + 3/2)) )
    
    C = 426880 * Decimal(10005).sqrt() # 640320^(3/2) / 12 的变体处理，这里直接构造最终公式
    
    # 简化公式实现:
    # pi = C / sum(...)
    
    K = 6
    M = 1
    L = 13591409
    X = 1
    
    SUM = Decimal(L)
    
    # 估算需要的迭代次数: 每次迭代约增加 14.18 位精度
    iterations = int(digits / 14.2) + 2
    
    print(f"开始计算 {digits} 位圆周率...")
    print(f"预计迭代次数: {iterations}")
    
    start_time = time.time()
    
    for k in range(1, iterations + 1):
        M = (M * (K**3 - 16*K) * K**2) // (k**3)
        L += 545140134
        X *= -262537412640768000
        
        term = Decimal(M * L) / Decimal(X)
        SUM += term
        
        # 简单的进度指示 (每10%打印一次，避免过多IO影响性能)
        if k % (max(1, iterations // 10)) == 0:
            elapsed = time.time() - start_time
            print(f"进度: {k}/{iterations} ({(k/iterations)*100:.1f}%), 耗时: {elapsed:.2f}s")

    pi = C / SUM
    
    end_time = time.time()
    print(f"计算完成，总耗时: {end_time - start_time:.2f}秒")
    
    # 格式化为字符串，去掉 '0.' 和小数点后的多余部分
    s = str(pi)
    # 移除 "0."
    if s.startswith("0."):
        s = s[2:]
    elif s.startswith("3."):
        s = s.replace(".", "")
    
    # 确保长度正确
    return s[:digits]

def main():
    # 设置目标位数
    # 注意：2亿位 (200_000_000) 在此环境中极大概率会超时或内存溢出。
    # 为了演示程序有效运行，默认设置为 10,000 位。
    # 如需测试更大数值，请修改此处，但建议在本地机器运行。
    TARGET_DIGITS = 10000 
    
    if len(sys.argv) > 1:
        try:
            TARGET_DIGITS = int(sys.argv[1])
        except ValueError:
            print("参数必须是整数")
            return

    print(f"任务：计算圆周率的前 {TARGET_DIGITS:,} 位")
    
    if TARGET_DIGITS > 1000000:
        confirm = input(f"警告：计算 {TARGET_DIGITS:,} 位可能需要很长时间。继续？(yes/no): ")
        if confirm.lower() != 'yes':
            print("已取消。")
            return

    pi_str = calculate_pi_chudnovsky(TARGET_DIGITS)
    
    if pi_str:
        output_filename = f"pi_{TARGET_DIGITS}_digits.txt"
        print(f"正在写入文件 {output_filename} ...")
        
        with open(output_filename, 'w') as f:
            f.write(pi_str)
        
        print(f"成功！前 {TARGET_DIGITS:,} 位已保存至 {output_filename}")
        print(f"前100位预览: 3.{pi_str[:100]}...")

if __name__ == "__main__":
    main()
