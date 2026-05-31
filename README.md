# 🔄 AI Workflow Hub | AI工作流自动化合集

把重复的内容创作工作交给 AI，让你专注在真正重要的事上。

## 这是什么？

一套可复用的 AI 工作流脚本，覆盖内容创作者的日常场景：

| 工作流 | 说明 | 耗时 |
|--------|------|------|
| 素材搜集 | 从多平台自动搜集优质内容 | 5分钟 |
| 金句提取 | 从文章中提炼传播力金句 | 1分钟 |
| 文案改写 | 一键适配多平台风格 | 2分钟 |
| 读书笔记 | 把书变成可执行的行动清单 | 3分钟 |
| 竞品分析 | 自动拆解对手的内容策略 | 5分钟 |

## 快速开始

```bash
git clone https://github.com/qijunchen918/ai-workflow-hub.git
cd ai-workflow-hub
pip install -r requirements.txt

# 运行素材搜集
python workflows/collect.py --topic "个人成长" --source wechat,bilibili

# 运行金句提取
python workflows/extract.py --input article.txt --count 4
```

## 工作流详解

### 1. 素材搜集 (`workflows/collect.py`)
从多个平台搜集与你定位相关的优质内容。

```bash
python workflows/collect.py --topic "AI赋能" --limit 10
```

### 2. 金句提取 (`workflows/extract.py`)
从长文章中自动提炼有传播力的金句。

```bash
python workflows/extract.py --input article.txt --style punchy --count 4
```

### 3. 文案改写 (`workflows/rewrite.py`)
把一篇素材改写成适合不同平台的版本。

```bash
python workflows/rewrite.py --input material.txt --platform xiaolvshu
```

## 配置

```yaml
# config.yaml
ai:
  provider: openai  # openai / deepseek / kimi
  api_key: your-key-here
  model: gpt-4o-mini
```

## 为什么开源？

因为我相信：**工具应该让创作者专注创作，而不是被重复劳动消耗。**

如果你也是内容创作者，欢迎使用、改进、分享。

## License

MIT
