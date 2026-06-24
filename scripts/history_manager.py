"""
占卜历史记录管理工具
使用本地 JSON 文件存储每次占卜记录
"""

import json
import datetime
import os
import io
import sys

if sys.stdout.encoding and sys.stdout.encoding.upper() not in ('UTF-8', 'UTF8'):
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

HISTORY_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
HISTORY_FILE = os.path.join(HISTORY_DIR, "reading_history.json")

def ensure_history():
    """确保数据目录和历史文件存在"""
    if not os.path.exists(HISTORY_DIR):
        os.makedirs(HISTORY_DIR)
    if not os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump({"records": []}, f, ensure_ascii=False, indent=2)

def save_reading(question, cards, spread_name=None):
    """保存一次占卜记录"""
    ensure_history()
    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    record = {
        "id": len(data["records"]) + 1,
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "question": question,
        "spread": spread_name,
        "cards": [
            {
                "name_cn": c["name_cn"],
                "name_en": c["name_en"],
                "is_reversed": c["is_reversed"],
                "meaning": c["meaning"]
            }
            for c in cards
        ]
    }
    data["records"].append(record)
    
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    return record["id"]

def get_history(limit=10):
    """获取最近占卜记录"""
    ensure_history()
    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    records = data["records"]
    return records[-limit:] if limit > 0 else records

def get_record(record_id):
    """按 ID 获取单条记录"""
    ensure_history()
    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    for rec in data["records"]:
        if rec["id"] == record_id:
            return rec
    return None

def format_history(records):
    """格式化历史记录为可读文本"""
    if not records:
        return "暂无占卜历史记录。"
    lines = []
    lines.append("=" * 50)
    lines.append("占卜历史记录")
    lines.append("=" * 50)
    for rec in reversed(records):
        lines.append("")
        lines.append("#%d | %s" % (rec["id"], rec["timestamp"]))
        if rec["question"]:
            lines.append("问题：%s" % rec["question"])
        lines.append("牌阵：%s" % (rec.get("spread") or "自由抽牌"))
        card_summary = []
        for c in rec["cards"]:
            orientation = "逆" if c["is_reversed"] else "正"
            card_summary.append("%s(%s%s)" % (c['name_cn'], c['name_en'], orientation))
        lines.append("抽牌：%s" % " | ".join(card_summary))
    lines.append("")
    lines.append("=" * 50)
    return "\n".join(lines)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="占卜历史记录管理")
    parser.add_argument("-l", "--list", type=int, nargs="?", const=10, help="列出最近N条记录（默认10）")
    parser.add_argument("-g", "--get", type=int, help="按ID查看单条记录")
    parser.add_argument("-c", "--clear", action="store_true", help="清空历史（需确认）")
    
    args = parser.parse_args()
    
    if args.list:
        print(format_history(get_history(args.list)))
    elif args.get:
        rec = get_record(args.get)
        if rec:
            print(json.dumps(rec, ensure_ascii=False, indent=2))
        else:
            print("未找到记录 #%d" % args.get)
    elif args.clear:
        confirm = input("确认清空所有占卜历史？(y/N): ")
        if confirm.lower() == "y":
            ensure_history()
            with open(HISTORY_FILE, "w", encoding="utf-8") as f:
                json.dump({"records": []}, f, ensure_ascii=False, indent=2)
            print("历史记录已清空。")
        else:
            print("已取消。")
    else:
        records = get_history()
        print(format_history(records))
