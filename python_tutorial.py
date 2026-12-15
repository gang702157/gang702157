# -*- coding: utf-8 -*-
"""
Python 用法全景教学脚本
运行方式：python3 python_tutorial.py
说明：按顺序演示 Python 的核心语法，每节先看讲解，再看运行结果。
"""

import os
import tempfile


def title(n, name):
    print("\n" + "=" * 58)
    print("  第 %s 节 | %s" % (n, name))
    print("=" * 58)


def note(text):
    print("  >> " + text)


def show(label, value):
    print("  %-22s %r" % (label + ":", value))


# ---------------------------------------------------------------- 1
def sec01():
    title(1, "输出与注释")
    note("print() 输出内容；# 后面是注释，不执行")
    print("Hello, Python!")
    print("多个值:", 1, 2, 3, sep="-", end="!\n")
    # 这是一行注释
    show("1 + 2 =", 1 + 2)


# ---------------------------------------------------------------- 2
def sec02():
    title(2, "变量与基本数据类型")
    note("变量无需声明类型；四种基本类型：int / float / str / bool")
    age = 25               # 整数 int
    height = 1.75          # 浮点 float
    name = "小明"           # 字符串 str
    is_student = True      # 布尔 bool
    show("age", age)
    show("height", height)
    show("name", name)
    show("is_student", is_student)
    show("类型", (type(age).__name__, type(height).__name__,
                   type(name).__name__, type(is_student).__name__))


# ---------------------------------------------------------------- 3
def sec03():
    title(3, "类型转换")
    note("int() / float() / str() / bool() 相互转换")
    show("字符串转整数", int("123"))
    show("整数转字符串", str(123) + "元")
    show("字符串转浮点", float("3.14"))
    show("bool(0)", bool(0))
    show("bool('abc')", bool("abc"))


# ---------------------------------------------------------------- 4
def sec04():
    title(4, "运算符")
    note("算术 + - * / // % ** ；比较 == != > < ；逻辑 and or not")
    show("7 / 2", 7 / 2)
    show("7 // 2 (整除)", 7 // 2)
    show("7 % 2 (取余)", 7 % 2)
    show("2 ** 10 (幂)", 2 ** 10)
    show("3 == 3", 3 == 3)
    show("True and False", True and False)
    show("not True", not True)


# ---------------------------------------------------------------- 5
def sec05():
    title(5, "字符串操作")
    note("索引、切片、常用方法、f-string 格式化")
    s = "Hello Python"
    show("原字符串", s)
    show("s[0]", s[0])
    show("s[-1]", s[-1])
    show("s[0:5] (切片)", s[0:5])
    show("s.upper()", s.upper())
    show("s.lower()", s.lower())
    show("s.split()", s.split())
    show("'a' in s", "a" in s)
    name, score = "小明", 95
    show("f-string", f"{name} 考了 {score} 分")
    show("格式化拼接", "{} 考了 {} 分".format(name, score))


# ---------------------------------------------------------------- 6
def sec06():
    title(6, "列表 list")
    note("有序、可变；增删改查、切片、排序")
    nums = [3, 1, 2]
    nums.append(4)          # 末尾追加
    nums.insert(0, 9)       # 指定位置插入
    nums.remove(9)          # 删除指定值
    show("列表", nums)
    show("nums[0]", nums[0])
    show("nums[1:3]", nums[1:3])
    show("len(nums)", len(nums))
    show("sorted(nums)", sorted(nums))
    nums.sort()
    show("nums.sort() 后", nums)


# ---------------------------------------------------------------- 7
def sec07():
    title(7, "元组 tuple")
    note("有序、不可变；用圆括号，适合不希望被修改的数据")
    t = (1, 2, 3)
    show("元组", t)
    show("t[1]", t[1])
    x, y = (100, 200)
    show("元组解包 x, y", (x, y))
    a, b = 10, 20
    a, b = b, a
    show("交换后 a, b", (a, b))


# ---------------------------------------------------------------- 8
def sec08():
    title(8, "字典 dict")
    note("键值对；通过 key 访问，增删改查")
    person = {"name": "小明", "age": 25}
    person["city"] = "北京"      # 新增
    person["age"] = 26           # 修改
    show("字典", person)
    show("person['name']", person["name"])
    show("person.get('sex')", person.get("sex"))  # 不存在返回 None
    show("所有 key", list(person.keys()))
    show("所有 value", list(person.values()))
    show("所有键值对", list(person.items()))


# ---------------------------------------------------------------- 9
def sec09():
    title(9, "集合 set")
    note("无序、不重复；常用于去重和集合运算")
    a = {1, 2, 3}
    b = {3, 4, 5}
    show("去重", set([1, 1, 2, 2, 3]))
    show("a | b (并集)", a | b)
    show("a & b (交集)", a & b)
    show("a - b (差集)", a - b)


# ---------------------------------------------------------------- 10
def sec10():
    title(10, "条件判断 if / elif / else")
    note("按条件分支执行；缩进代表代码块")

    def judge(score):
        if score >= 90:
            return "优秀"
        elif score >= 60:
            return "及格"
        else:
            return "不及格"

    for s in [95, 75, 40]:
        show("%d 分" % s, judge(s))


# ---------------------------------------------------------------- 11
def sec11():
    title(11, "循环 for / while")
    note("for 遍历序列；while 按条件循环；range() 生成数字序列")
    total = 0
    for i in range(1, 6):
        total += i
    show("for 求 1..5 的和", total)
    count = 3
    while count > 0:
        count -= 1
    show("while 结束后的 count", count)
    show("遍历列表", [x * 2 for x in [1, 2, 3]])


# ---------------------------------------------------------------- 12
def sec12():
    title(12, "函数")
    note("def 定义；参数、默认参数、return、lambda 匿名函数")

    def greet(name, greeting="你好"):
        return "%s，%s！" % (greeting, name)

    show(" greet('小明')", greet("小明"))
    show("自定义默认参数", greet("小红", "早上好"))
    square = lambda x: x * x
    show("lambda 平方", square(6))


# ---------------------------------------------------------------- 13
def sec13():
    title(13, "推导式 comprehension")
    note("一行代码生成列表 / 字典 / 集合，Python 特色写法")
    show("列表推导式", [x ** 2 for x in range(6)])
    show("带条件的推导式", [x for x in range(10) if x % 2 == 0])
    show("字典推导式", {x: x ** 2 for x in range(1, 4)})
    show("集合推导式", {x % 3 for x in range(6)})


# ---------------------------------------------------------------- 14
def sec14():
    title(14, "异常处理 try / except / finally")
    note("捕获运行时错误，避免程序崩溃；finally 无论是否出错都执行")
    try:
        result = 10 / 0
    except ZeroDivisionError as e:
        show("捕获异常", "除数不能为零 (%s)" % type(e).__name__)
    finally:
        note("finally 总是执行")
    try:
        value = int("abc")
    except ValueError:
        show("捕获 ValueError", "无法把 'abc' 转成整数")


# ---------------------------------------------------------------- 15
def sec15():
    title(15, "文件读写")
    note("open() 打开；with 自动关闭文件；读写文本")
    path = os.path.join(tempfile.gettempdir(), "py_tutorial_demo.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("第一行\n第二行\n")
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    show("读到的内容", content)
    show("临时文件路径", path)
    os.remove(path)


# ---------------------------------------------------------------- 16
def sec16():
    title(16, "类与对象（面向对象）")
    note("class 定义类；__init__ 构造方法；self 指实例；继承复用代码")

    class Animal:
        def __init__(self, name):
            self.name = name

        def speak(self):
            return "%s 发出声音" % self.name

    class Dog(Animal):
        def speak(self):
            return "%s 汪汪叫" % self.name

    dog = Dog("小黑")
    show("对象属性", dog.name)
    show("调用方法", dog.speak())


# ---------------------------------------------------------------- 17
def sec17():
    title(17, "模块与导入")
    note("import 导入标准库；from ... import ... 导入指定内容")
    import math
    from datetime import date
    show("math.pi", round(math.pi, 4))
    show("math.sqrt(16)", math.sqrt(16))
    show("今天的日期", str(date.today()))


# ---------------------------------------------------------------- 18
def sec18():
    title(18, "常用内置函数")
    note("len / max / min / sum / range / enumerate / zip / type 等")
    data = [5, 2, 8, 1]
    show("len", len(data))
    show("max", max(data))
    show("min", min(data))
    show("sum", sum(data))
    show("enumerate", list(enumerate(["a", "b"])))
    show("zip", list(zip([1, 2], ["a", "b"])))
    show("type", type(data).__name__)


def main():
    print("=" * 58)
    print("  Python 用法全景教学 | 共 18 节")
    print("=" * 58)
    for fn in [sec01, sec02, sec03, sec04, sec05, sec06, sec07, sec08,
               sec09, sec10, sec11, sec12, sec13, sec14, sec15, sec16,
               sec17, sec18]:
        fn()
    print("\n" + "=" * 58)
    print("  全部演示结束")
    print("=" * 58)


if __name__ == "__main__":
    main()
