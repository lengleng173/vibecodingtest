import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

formatter = logging.Formatter(
    fmt="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

# 避免重复导入时添加重复 handler
if not logger.handlers:
    # 控制台输出
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # 文件输出
    file_handler = logging.FileHandler("test.log", encoding="utf-8")
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)


def add(a: int | float, b: int | float) -> int | float:
    """返回两个数字的和。"""
    # bool 是 int 的子类，需显式拒绝以避免 True/False 被当作 1/0
    if isinstance(a, bool) or isinstance(b, bool):
        logger.error("add() 接收到 bool 类型: a=%s (%s), b=%s (%s)", a, type(a).__name__, b, type(b).__name__)
        raise TypeError(f"add() 不支持 bool 类型，收到了 {type(a).__name__} 和 {type(b).__name__}")

    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        logger.error("add() 接收到无效类型: a=%s (%s), b=%s (%s)", a, type(a).__name__, b, type(b).__name__)
        raise TypeError(f"add() 只支持 int 或 float，收到了 {type(a).__name__} 和 {type(b).__name__}")

    result = a + b
    logger.info("add(a=%s, b=%s) = %s", a, b, result)
    return result


if __name__ == "__main__":
    # ---- 5 个测试用例 ----
    test_cases = [
        (3, 5),               # 1. 正整数相加
        (-2.5, 4.0),          # 2. 浮点数包含负数
        (0, 0),               # 3. 零值边界
        (1e10, 1e10),         # 4. 大数相加
        ("hello", 1),         # 5. 错误类型——触发 TypeError
    ]

    for i, (x, y) in enumerate(test_cases, 1):
        print(f"\n--- 测试用例 {i}: add({x!r}, {y!r}) ---")
        try:
            result = add(x, y)
            print(f"结果: {result}")
        except TypeError as e:
            print(f"TypeError 已捕获: {e}")
