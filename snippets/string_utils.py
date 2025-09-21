#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""字符串处理工具函数集合

这个模块包含常用的字符串处理函数，可在日常编程中复用。
"""


def remove_whitespace(text):
    """移除字符串中的所有空白字符
    
    参数:
        text (str): 输入字符串
    
    返回:
        str: 移除空白后的字符串
    """
    return ''.join(text.split())


def to_snake_case(text):
    """将驼峰命名或其他格式转换为蛇形命名
    
    参数:
        text (str): 输入字符串
    
    返回:
        str: 蛇形命名格式的字符串
    """
    import re
    # 处理驼峰命名
    s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', text)
    # 处理连续大写字母
    return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower()


def truncate_text(text, max_length, suffix="..."):
    """截断过长的文本，并添加后缀
    
    参数:
        text (str): 输入字符串
        max_length (int): 最大长度
        suffix (str): 截断后的后缀
    
    返回:
        str: 截断后的字符串
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - len(suffix)] + suffix


# 示例用法
if __name__ == "__main__":
    # 测试移除空白
    print(remove_whitespace("  hello   world  \t\n"))  # 输出: helloworld
    
    # 测试蛇形命名转换
    print(to_snake_case("camelCaseExample"))  # 输出: camel_case_example
    print(to_snake_case("HTTPResponse"))  # 输出: http_response
    
    # 测试文本截断
    print(truncate_text("这是一个很长的文本示例，用于测试截断功能", 10))  # 输出: 这是一个很长...