#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Python基础练习 - 2023-09-21

今日练习内容：
1. 列表推导式
2. 字典操作
3. 函数定义和使用
4. 异常处理
"""


# 1. 列表推导式练习
print("===== 列表推导式练习 =====")
# 创建1-10的平方数列表
squares = [x**2 for x in range(1, 11)]
print(f"1-10的平方数: {squares}")

# 创建包含偶数的平方数列表
even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
print(f"1-10中偶数的平方数: {even_squares}")


# 2. 字典操作练习
print("\n===== 字典操作练习 =====")
# 创建学生成绩字典
student_scores = {
    "张三": 85,
    "李四": 92,
    "王五": 78,
    "赵六": 90
}

# 打印所有学生的成绩
print("学生成绩列表:")
for name, score in student_scores.items():
    print(f"{name}: {score}")

# 计算平均成绩
average_score = sum(student_scores.values()) / len(student_scores)
print(f"平均成绩: {average_score:.2f}")


# 3. 函数定义和使用
print("\n===== 函数定义和使用 =====")

def calculate_grade(score):
    """根据分数计算等级
    
    参数:
        score (int/float): 考试分数
    
    返回:
        str: 等级 (A/B/C/D/E)
    """
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "E"

# 为每个学生添加等级
student_grades = {}
for name, score in student_scores.items():
    student_grades[name] = calculate_grade(score)

print("学生等级列表:")
for name, grade in student_grades.items():
    print(f"{name}: {grade}")


# 4. 异常处理练习
print("\n===== 异常处理练习 =====")

def divide_numbers(a, b):
    """除法运算，处理除零异常
    
    参数:
        a (int/float): 被除数
        b (int/float): 除数
    
    返回:
        float: 结果
    """
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        print("错误: 除数不能为零!")
        return None
    except TypeError:
        print("错误: 请输入数字类型!")
        return None

# 测试异常处理函数
print(f"10 / 2 = {divide_numbers(10, 2)}")
print(f"10 / 0 = {divide_numbers(10, 0)}")
print(f"10 / '2' = {divide_numbers(10, '2')}")


# 总结
print("\n===== 今日学习总结 =====")
print("1. 列表推导式可以简洁地创建和转换列表")
print("2. 字典是存储键值对的数据结构，支持多种操作")
print("3. 函数可以封装代码，提高复用性")
print("4. 异常处理可以使程序更加健壮")