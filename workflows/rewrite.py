#!/usr/bin/env python3
"""
文案改写工作流
将素材改写成适合不同平台的风格
"""

import argparse
from openai import OpenAI

PLATFORM_PROMPTS = {
    "xiaolvshu": """你是小绿书爆款文案写手。目标受众：25-40岁想改变但迷茫的上班族。
要求：标题20字以内带情绪词，开头3行抓人，口语化，短句为主，适当emoji，结尾有行动号召。""",

    "gongzhonghao": """你是公众号深度文章写手。
要求：标题引发好奇，1500-2500字，逻辑清晰有小标题，有深度但不说教，结尾引导关注。""",

    "video": """你是短视频脚本写手。
要求：前3秒抓人，每句≤15字，总300字以内，有节奏感，结尾引导互动。"""
}

def rewrite_content(text, platform="xiaolvshu"):
    """改写文案"""

    client = OpenAI()

    prompt = f"""{PLATFORM_PROMPTS.get(platform, PLATFORM_PROMPTS['xiaolvshu'])}

请改写以下内容：

{text}

请输出改写后的完整内容："""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )

    return response.choices[0].message.content

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AI文案改写工具")
    parser.add_argument("--input", required=True, help="输入文件路径")
    parser.add_argument("--platform", default="xiaolvshu", help="目标平台：xiaolvshu/gongzhonghao/video")

    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        text = f.read()

    result = rewrite_content(text, args.platform)

    print(f"\n📝 {args.platform} 版本：\n")
    print(result)
