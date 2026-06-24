# 塔罗牌占卜 Skill — Tarot Divination

基于 Rider-Waite-Smith（韦特塔罗）古典系统的 Codex 占卜技能。

## 功能

- **78 张完整牌库** — 22 张大阿卡纳 + 56 张小阿卡纳，每张配中英对照、关键词、元素、古典正逆位解读
- **6 种牌阵** — 单张牌、三牌阵、圣三角、凯尔特十字、关系牌阵、决策牌阵
- **正逆位随机判定** — 每张牌 50% 概率正位/逆位
- **占卜历史记录** — 自动保存每次占卜，支持回顾与查询

## 安装

```powershell
# 克隆到 Codex 技能目录
git clone https://github.com/<你的用户名>/<仓库名>.git "$env:USERPROFILE\.codex\skills\tarot-divination"
```

或者手动复制：

```powershell
Copy-Item -Path "路径\到\tarot-divination" -Destination "$env:USERPROFILE\.codex\skills\tarot-divination" -Recurse -Force
```

重启 Codex 后生效。

## 触发

在 Codex 中说：
- "帮我占卜"
- "抽一张牌"
- "塔罗解读"
- "塔罗占卜"
- "算一卦"

## 手动使用

```powershell
# 抽三张牌（三牌阵）
python scripts/draw_cards.py -s three -q "你的问题"

# 单张牌
python scripts/draw_cards.py -n 1 -s single -q "今日指引"

# 凯尔特十字
python scripts/draw_cards.py -s celtic_cross -q "深入问题"

# 查看历史记录
python scripts/history_manager.py
```

## 目录结构

```
tarot-divination/
├── SKILL.md                       # 核心指令
├── agents/
│   └── openai.yaml                # UI 元数据
├── scripts/
│   ├── card_data.py               # 78 张牌库
│   ├── draw_cards.py              # 抽牌工具
│   └── history_manager.py         # 历史记录
├── references/
│   └── tarot_spreads.md           # 牌阵参考
└── data/
    └── reading_history.json       # 历史记录（自动生成）
```
