#!/usr/bin/env python3
"""
金句提取工作流
从文章中自动提炼有传播力的金句
"""

import argparse
from openai import OpenAI

def extract_quotes(text, count=4, style="punchy"):
    """从文本中提取金句"""

    client = OpenAI()  # 自动读取 OPENAI_API_KEY 环境变量

    style_desc = {
        "punchy": "有冲击力的、戳中痛点的",
        "gentle": "温和的、治愈系的",
        "witty": "机智的、有幽默感的"
    }

    prompt = f"""请从以下内容中提取{count}个最有传播力的金句。

要求：
1. 每句控制在25字以内
2. 风格：{style_desc.get(style, style)}
3. 让读者产生"说的就是我"的共鸣
4. 用反差、对比、反问制造情绪冲击
5. 不要照搬原文，要改写成更精炼的表达

原文：
{text}

请直接输出{count}个金句，每行一个："""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.8
    )

    quotes = response.choices[0].message.content.strip().split("\n")
    return [q.strip() for q in quotes if q.strip()][:count]

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AI金句提取工具")
    parser.add_argument("--input", required=True, help="输入文件路径")
    parser.add_argument("--count", type=int, default=4, help="提取数量")
    parser.add_argument("--style", default="punchy", help="风格：punchy/gentle/witty")

    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        text = f.read()

    quotes = extract_quotes(text, args.count, args.style)

    print("\n📌 提取结果：")
    for i, q in enumerate(quotes, 1):
        print(f"  {i}. {q}")
