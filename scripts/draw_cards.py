"""
塔罗牌抽牌工具
支持：随机抽牌、指定牌阵、正逆位判定
"""

import random
import json
import sys
import io
from card_data import CARD_DATABASE

# Windows GBK 终端兼容
if sys.stdout.encoding and sys.stdout.encoding.upper() not in ('UTF-8', 'UTF8'):
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

# 扁平化所有牌
def get_all_cards():
    cards = []
    for group in CARD_DATABASE.values():
        cards.extend(group)
    return cards

# 牌阵定义
SPREADS = {
    "single": {
        "name": "单张牌",
        "description": "快速指引，适合日常一问",
        "positions": ["今日指引"]
    },
    "three": {
        "name": "三牌阵",
        "description": "过去-现在-未来，适用于时间线分析",
        "positions": ["过去", "现在", "未来"]
    },
    "cross": {
        "name": "圣三角",
        "description": "身心灵三角，适用于全面状态分析",
        "positions": ["身 / 物质", "心 / 情感", "灵 / 精神"]
    },
    "celtic_cross": {
        "name": "凯尔特十字",
        "description": "最经典全面牌阵，深入分析局面",
        "positions": [
            "当前状况", "阻碍/助力", "潜在目标", "近期过去",
            "最佳可能", "近期未来", "自身态度", "外界影响",
            "希望与恐惧", "最终结果"
        ]
    },
    "relationship": {
        "name": "关系牌阵",
        "description": "分析两性/人际关系",
        "positions": ["自身状态", "对方状态", "关系现状", "关系发展"]
    },
    "decision": {
        "name": "决策牌阵",
        "description": "面对选择时的分析",
        "positions": ["问题核心", "选项A结果", "选项B结果", "建议"]
    }
}

def draw_cards(num_cards=1, allow_reversed=True, spread=None):
    """随机抽取指定数量的塔罗牌"""
    all_cards = get_all_cards()
    
    if num_cards > len(all_cards):
        num_cards = len(all_cards)
    
    drawn = random.sample(all_cards, num_cards)
    results = []
    
    for card in drawn:
        is_reversed = False
        if allow_reversed:
            is_reversed = random.random() < 0.5
        
        results.append({
            "id": card["id"],
            "name_cn": card["name_cn"],
            "name_en": card["name_en"],
            "keywords": card["keywords"],
            "is_reversed": is_reversed,
            "meaning": card["reversed"] if is_reversed else card["upright"],
            "element": card.get("element", ""),
            "astrology": card.get("astrology", "")
        })
    
    return results

def format_reading(cards, spread_name=None, question=""):
    """将抽牌结果格式化为可读的占卜解读文本"""
    lines = []
    lines.append("=" * 50)
    lines.append("[Tarot] 塔罗牌占卜")
    if question:
        lines.append("问题：%s" % question)
    lines.append("=" * 50)
    
    if spread_name and spread_name in SPREADS:
        spread = SPREADS[spread_name]
        lines.append("")
        lines.append("牌阵：%s" % spread['name'])
        lines.append("说明：%s" % spread['description'])
        for i, card in enumerate(cards):
            pos = spread["positions"][i] if i < len(spread["positions"]) else "位置%d" % (i+1)
            orientation = "逆位" if card["is_reversed"] else "正位"
            lines.append("")
            lines.append("--- %s ---" % pos)
            lines.append("牌面：%s (%s) — %s" % (card['name_cn'], card['name_en'], orientation))
            lines.append("元素：%s" % card['element'])
            lines.append("关键词：%s" % '、'.join(card['keywords']))
            lines.append("解读：%s" % card['meaning'])
    else:
        for i, card in enumerate(cards):
            orientation = "逆位" if card["is_reversed"] else "正位"
            lines.append("")
            lines.append("--- 第%d张 ---" % (i+1))
            lines.append("牌面：%s (%s) — %s" % (card['name_cn'], card['name_en'], orientation))
            lines.append("元素：%s" % card['element'])
            lines.append("关键词：%s" % '、'.join(card['keywords']))
            lines.append("解读：%s" % card['meaning'])
    
    lines.append("")
    lines.append("=" * 50)
    lines.append("塔罗牌反映的是当下的能量场，最终决定权在你手中。")
    lines.append("=" * 50)
    return "\n".join(lines)

def list_spreads():
    """列出所有支持的牌阵"""
    lines = ["支持的牌阵："]
    for key, spread in SPREADS.items():
        lines.append("  %-20s %-10s %s" % (key, spread['name'], spread['description']))
    return "\n".join(lines)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="塔罗牌抽牌工具")
    parser.add_argument("-n", "--num", type=int, default=1, help="抽牌数量（默认1）")
    parser.add_argument("--no-reversed", action="store_true", help="禁用逆位")
    parser.add_argument("-s", "--spread", type=str, help="牌阵名称 (single/three/cross/celtic_cross/relationship/decision)")
    parser.add_argument("-q", "--question", type=str, help="占卜问题")
    parser.add_argument("-l", "--list-spreads", action="store_true", help="列出所有牌阵")
    parser.add_argument("-j", "--json", action="store_true", help="以JSON格式输出")
    
    args = parser.parse_args()
    
    if args.list_spreads:
        print(list_spreads())
        sys.exit(0)
    
    if args.spread:
        if args.spread not in SPREADS:
            print("错误：未知牌阵 '%s'" % args.spread)
            print(list_spreads())
            sys.exit(1)
        num = len(SPREADS[args.spread]["positions"])
    else:
        num = args.num
    
    cards = draw_cards(num, allow_reversed=not args.no_reversed, spread=args.spread)
    
    if args.json:
        print(json.dumps(cards, ensure_ascii=False, indent=2))
    else:
        print(format_reading(cards, spread_name=args.spread, question=args.question))
