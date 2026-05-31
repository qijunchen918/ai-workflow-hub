#!/usr/bin/env python3
"""
素材搜集工作流
从多个平台搜集与指定话题相关的优质内容
"""

import argparse
import json
from datetime import datetime
from pathlib import Path

def collect_materials(topic, sources=None, limit=10):
    """
    搜集素材（示例框架）

    实际使用时需要配置各平台的API或爬虫
    这里提供的是工作流框架和输出格式
    """
    if sources is None:
        sources = ["wechat", "bilibili", "zhihu"]

    print(f"🔍 开始搜集素材: {topic}")
    print(f"📡 数据源: {', '.join(sources)}")
    print(f"📊 数量限制: {limit}")

    # 示例输出格式
    results = {
        "topic": topic,
        "collected_at": datetime.now().isoformat(),
        "sources": sources,
        "materials": []
    }

    # TODO: 接入实际数据源
    # 示例：
    # for source in sources:
    #     if source == "wechat":
    #         results["materials"].extend(search_wechat(topic, limit))
    #     elif source == "bilibili":
    #         results["materials"].extend(search_bilibili(topic, limit))

    # 保存结果
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    output_file = output_dir / f"materials_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print(f"✅ 素材已保存到: {output_file}")
    return results

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AI素材搜集工具")
    parser.add_argument("--topic", required=True, help="搜索话题")
    parser.add_argument("--source", default="wechat,bilibili", help="数据源，逗号分隔")
    parser.add_argument("--limit", type=int, default=10, help="每个源的数量限制")

    args = parser.parse_args()
    sources = [s.strip() for s in args.source.split(",")]
    collect_materials(args.topic, sources, args.limit)
