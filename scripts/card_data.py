# 塔罗牌 78 张完整牌库
# 基于 Rider-Waite-Smith 系统，古典韦特塔罗解读
# 包含中英文名称、编号、关键词、正逆位含义

CARD_DATABASE = {
    # ==================== 大阿卡纳 (Major Arcana) ====================
    "major": [
        {
            "id": 0, "name_cn": "愚人", "name_en": "The Fool",
            "keywords": ["开始", "冒险", "天真", "自由", "无限可能"],
            "element": "风",
            "astrology": "天王星",
            "upright": "新的开始、冒险精神、天真烂漫、活在当下、无限可能。象征踏上未知旅程的勇气。",
            "reversed": "愚蠢的冒险、鲁莽、疏忽、不切实际、犹豫不前。提醒你需要三思而后行。"
        },
        {
            "id": 1, "name_cn": "魔术师", "name_en": "The Magician",
            "keywords": ["创造力", "技能", "意志力", "资源", "显化"],
            "element": "水星",
            "astrology": "水星",
            "upright": "能力发挥、创造力爆发、资源齐聚、心想事成、技能娴熟。你有实现目标所需的一切工具。",
            "reversed": "才能浪费、操纵、欺骗、潜能未开发、缺乏计划。注意有人在操控局面。"
        },
        {
            "id": 2, "name_cn": "女祭司", "name_en": "The High Priestess",
            "keywords": ["直觉", "潜意识", "神秘", "内在智慧", "静默"],
            "element": "月亮",
            "astrology": "月亮",
            "upright": "直觉指引、倾听内心、静观其变、深层智慧、灵性觉醒。答案在你内心深处。",
            "reversed": "忽视直觉、秘密泄露、表面化、压抑情感、拒绝倾听内在声音。"
        },
        {
            "id": 3, "name_cn": "女皇", "name_en": "The Empress",
            "keywords": ["丰收", "母性", "富饶", "自然", "感官"],
            "element": "金星",
            "astrology": "金星",
            "upright": "丰盛收获、孕育创造力、母性关怀、与自然连接、享受感官愉悦。成果即将显现。",
            "reversed": "创造力阻塞、过度依赖、忽略自我照顾、依赖他人、情感空虚。"
        },
        {
            "id": 4, "name_cn": "皇帝", "name_en": "The Emperor",
            "keywords": ["权威", "秩序", "父亲", "稳定", "统治"],
            "element": "火星",
            "astrology": "白羊座",
            "upright": "建立秩序、坚定领导、权威决策、结构稳固、自律自强。是时候以理性和纪律行事。",
            "reversed": "专制独裁、滥用权力、缺乏纪律、固执己见、软弱无力。"
        },
        {
            "id": 5, "name_cn": "教皇", "name_en": "The Hierophant",
            "keywords": ["传统", "教育", "信仰", "仪式", "精神导师"],
            "element": "金牛座",
            "astrology": "金牛座",
            "upright": "寻求指导、传统价值、教育学习、精神信仰、遵循规范。向有经验的人学习。",
            "reversed": "非传统、打破规则、过度教条、需要个人独立思考、质疑权威。"
        },
        {
            "id": 6, "name_cn": "恋人", "name_en": "The Lovers",
            "keywords": ["爱情", "选择", "和谐", "结合", "价值观"],
            "element": "双子座",
            "astrology": "双子座",
            "upright": "深刻联结、重要选择、和谐关系、价值观统一、追随真心。听从内心的声音做选择。",
            "reversed": "关系破裂、价值观冲突、选择困难、分离、不和谐。"
        },
        {
            "id": 7, "name_cn": "战车", "name_en": "The Chariot",
            "keywords": ["胜利", "意志力", "决心", "控制", "征服"],
            "element": "巨蟹座",
            "astrology": "巨蟹座",
            "upright": "坚定意志、克服困难、势如破竹、掌控局面、最终胜利。你拥有战胜一切的力量。",
            "reversed": "方向迷失、失控、缺乏自律、冲突升级、放弃。"
        },
        {
            "id": 8, "name_cn": "力量", "name_en": "Strength",
            "keywords": ["内在力量", "勇气", "耐心", "温和", "坚韧"],
            "element": "狮子座",
            "astrology": "狮子座",
            "upright": "内在力量、勇气面对、温柔征服、耐心坚持、以柔克刚。真正的力量来自内心而非蛮力。",
            "reversed": "自我怀疑、软弱、恐惧、缺乏自信、情绪失控。"
        },
        {
            "id": 9, "name_cn": "隐士", "name_en": "The Hermit",
            "keywords": ["内省", "独处", "寻找真理", "引导", "沉默"],
            "element": "处女座",
            "astrology": "处女座",
            "upright": "寻求真理、独处反思、内在引导、深入思考、精神探索。答案在静默之中。",
            "reversed": "孤独过度、逃避社交、固执己见、拒绝帮助、迷失方向。"
        },
        {
            "id": 10, "name_cn": "命运之轮", "name_en": "Wheel of Fortune",
            "keywords": ["命运", "转变", "循环", "契机", "运气"],
            "element": "木星",
            "astrology": "木星",
            "upright": "命运转变、好运降临、生命循环、新契机、因果轮回。一切都在变化之中。",
            "reversed": "厄运、失控、计划受挫、抵制变化、恶性循环。"
        },
        {
            "id": 11, "name_cn": "正义", "name_en": "Justice",
            "keywords": ["公正", "真相", "平衡", "因果", "法律"],
            "element": "天秤座",
            "astrology": "天秤座",
            "upright": "公正裁决、真相大白、因果报应、平衡决策、法律事务顺利。种什么因得什么果。",
            "reversed": "不公正、逃避责任、欺骗、失衡、法律纠纷不利。"
        },
        {
            "id": 12, "name_cn": "倒吊人", "name_en": "The Hanged Man",
            "keywords": ["牺牲", "暂停", "新视角", "换位思考", "放下"],
            "element": "水",
            "astrology": "海王星",
            "upright": "暂停等待、换位思考、自愿牺牲、放下执念、获得新视角。有时候停下来才能看清方向。",
            "reversed": "拖延、抗拒放下、无谓牺牲、停滞不前、固执己见。"
        },
        {
            "id": 13, "name_cn": "死神", "name_en": "Death",
            "keywords": ["结束", "转变", "放下", "新生", "不可避免"],
            "element": "天蝎座",
            "astrology": "天蝎座",
            "upright": "结束旧篇章、彻底转变、涅槃重生、放下过去、不可抗拒。结束是为了新的开始。",
            "reversed": "抗拒改变、停滞不前、恐惧未知、顽固不化、不愿放手。"
        },
        {
            "id": 14, "name_cn": "节制", "name_en": "Temperance",
            "keywords": ["平衡", "中庸", "调和", "耐心", "适度"],
            "element": "射手座",
            "astrology": "射手座",
            "upright": "平衡调和、耐心等待、融合结合、适度原则、心灵平静。找到中间道路。",
            "reversed": "失衡、极端、急躁、缺乏调和、过度放纵。"
        },
        {
            "id": 15, "name_cn": "恶魔", "name_en": "The Devil",
            "keywords": ["束缚", "物质", "欲望", "成瘾", "执着"],
            "element": "摩羯座",
            "astrology": "摩羯座",
            "upright": "物质束缚、欲望陷阱、成瘾依赖、负面模式、被控制。你的枷锁其实是自己加上的。",
            "reversed": "觉醒解脱、摆脱束缚、克服欲望、重获自由、认清真相。"
        },
        {
            "id": 16, "name_cn": "高塔", "name_en": "The Tower",
            "keywords": ["剧变", "崩塌", "觉醒", "震荡", "重建"],
            "element": "火星",
            "astrology": "火星",
            "upright": "突然变故、旧有崩塌、打破幻象、强制觉醒、推倒重建。摧毁虚假的根基才能建真正的。",
            "reversed": "避免灾难、延迟危机、抗拒改变、小规模冲突、预警。"
        },
        {
            "id": 17, "name_cn": "星星", "name_en": "The Star",
            "keywords": ["希望", "灵感", "平静", "愈合", "方向"],
            "element": "水瓶座",
            "astrology": "水瓶座",
            "upright": "希望重现、心灵愈合、灵感涌现、平静安宁、找到方向。暴风雨后的宁静与希望。",
            "reversed": "失去希望、绝望、灵感枯竭、自我怀疑、迷失方向。"
        },
        {
            "id": 18, "name_cn": "月亮", "name_en": "The Moon",
            "keywords": ["幻觉", "恐惧", "潜意识", "不安", "迷惑"],
            "element": "双鱼座",
            "astrology": "双鱼座",
            "upright": "潜意识浮现、恐惧不安、幻觉迷惑、需要警惕、面对未知。真相被迷雾笼罩。",
            "reversed": "恐惧消散、看清真相、释放焦虑、走出迷雾、恢复平静。"
        },
        {
            "id": 19, "name_cn": "太阳", "name_en": "The Sun",
            "keywords": ["喜悦", "成功", "活力", "清晰", "快乐"],
            "element": "太阳",
            "astrology": "太阳",
            "upright": "光明照耀、巨大成功、欢乐喜悦、活力充沛、一切明朗。最好的牌之一。",
            "reversed": "暂时阴霾、快乐受阻、小挫折、自信不足、乐观缺失。"
        },
        {
            "id": 20, "name_cn": "审判", "name_en": "Judgement",
            "keywords": ["觉醒", "重生", "召唤", "评估", "最终决定"],
            "element": "火",
            "astrology": "冥王星",
            "upright": "内心召唤、觉醒重生、自我评估、最终审判、全新阶段。是时候回应内心的呼唤。",
            "reversed": "拒绝召唤、自我怀疑、错失良机、悔恨、不愿面对。"
        },
        {
            "id": 21, "name_cn": "世界", "name_en": "The World",
            "keywords": ["完成", "圆满", "成就", "旅行", "和谐"],
            "element": "土星",
            "astrology": "土星",
            "upright": "圆满完成、目标达成、旅程结束、世界在手中、和谐完整。一个循环的完美终点。",
            "reversed": "未完成、延迟、缺乏闭环、停滞不前、错过机会。"
        }
    ],
    # ==================== 权杖组 (Wands) ====================
    "wands": [
        {
            "id": 22, "name_cn": "权杖Ace", "name_en": "Ace of Wands",
            "keywords": ["开始", "灵感", "创造", "热情", "新机会"],
            "element": "火",
            "upright": "新灵感迸发、创造力的开始、充满热情、新机会来临、大胆行动。",
            "reversed": "创意受阻、缺乏动力、延迟开始、机会错失、缺乏方向。"
        },
        {
            "id": 23, "name_cn": "权杖二", "name_en": "Two of Wands",
            "keywords": ["规划", "决策", "未来", "远见", "探索"],
            "element": "火", "astrology": "火星在白羊座",
            "upright": "规划未来、需要决策、远大抱负、走出舒适区、探索可能。",
            "reversed": "优柔寡断、惧怕未知、计划受阻、缺乏远见、原地踏步。"
        },
        {
            "id": 24, "name_cn": "权杖三", "name_en": "Three of Wands",
            "keywords": ["远航", "扩张", "合作", "等待", "商机"],
            "element": "火", "astrology": "太阳在白羊座",
            "upright": "事业扩张、远见布局、国际合作、耐心等待成果、商机出现。",
            "reversed": "进展缓慢、计划推迟、缺乏远见、合作受阻、不耐烦。"
        },
        {
            "id": 25, "name_cn": "权杖四", "name_en": "Four of Wands",
            "keywords": ["庆祝", "回家", "和谐", "稳定", "喜悦"],
            "element": "火", "astrology": "金星在白羊座",
            "upright": "庆祝团聚、安居乐业、和谐稳定、阶段性成功、家庭欢乐。",
            "reversed": "庆祝取消、家宅不安、缺乏稳定、过渡期、归心似箭。"
        },
        {
            "id": 26, "name_cn": "权杖五", "name_en": "Five of Wands",
            "keywords": ["竞争", "冲突", "紧张", "多样性", "挑战"],
            "element": "火", "astrology": "土星在狮子座",
            "upright": "竞争激烈、意见冲突、混乱局面、多方角力、需要合作。",
            "reversed": "避免冲突、妥协达成、内斗结束、协调合作、放下成见。"
        },
        {
            "id": 27, "name_cn": "权杖六", "name_en": "Six of Wands",
            "keywords": ["胜利", "赞扬", "自信", "公开认可", "好消息"],
            "element": "火", "astrology": "木星在狮子座",
            "upright": "获得认可、胜利凯旋、自信满满、公众赞誉、好消息传来。",
            "reversed": "缺乏认可、骄傲自满、挫败感、声望受损、嫉妒围绕。"
        },
        {
            "id": 28, "name_cn": "权杖七", "name_en": "Seven of Wands",
            "keywords": ["防御", "坚持", "挑战", "勇气", "保卫立场"],
            "element": "火", "astrology": "火星在狮子座",
            "upright": "坚守立场、迎难而上、捍卫信念、占据优势、勇气可嘉。",
            "reversed": "不堪重负、放弃防守、优势丧失、被压倒、屈服。"
        },
        {
            "id": 29, "name_cn": "权杖八", "name_en": "Eight of Wands",
            "keywords": ["快速", "进展", "消息", "行动", "加速"],
            "element": "火", "astrology": "水星在射手座",
            "upright": "飞速进展、好消息将至、行动加速、水到渠成、风驰电掣。",
            "reversed": "延迟受阻、沟通不畅、进展放缓、计划延误、混乱。"
        },
        {
            "id": 30, "name_cn": "权杖九", "name_en": "Nine of Wands",
            "keywords": ["坚韧", "防御", "警觉", "韧性", "最后冲刺"],
            "element": "火", "astrology": "月亮在射手座",
            "upright": "坚韧不拔、保持警觉、最后一搏、虽疲犹战、经验宝贵。",
            "reversed": "筋疲力尽、放弃抵抗、过度防御、偏执多疑、准备不足。"
        },
        {
            "id": 31, "name_cn": "权杖十", "name_en": "Ten of Wands",
            "keywords": ["负担", "压力", "责任", "劳累", "过度承担"],
            "element": "火", "astrology": "土星在射手座",
            "upright": "负担沉重、责任过多、压力山大、不堪重负、需要分担。",
            "reversed": "卸下负担、学会放手、委派任务、减轻压力、重新规划。"
        },
        {
            "id": 32, "name_cn": "权杖侍从", "name_en": "Page of Wands",
            "keywords": ["探索", "热情", "消息", "自由精神", "新项目"],
            "element": "火", "astrology": "火元素",
            "upright": "探索精神、热情洋溢、好消息到来、新项目启动、自由自在。",
            "reversed": "缺乏方向、计划流产、三分钟热度、消息延迟、幼稚。"
        },
        {
            "id": 33, "name_cn": "权杖骑士", "name_en": "Knight of Wands",
            "keywords": ["冒险", "冲动", "激情", "追逐", "变化"],
            "element": "火", "astrology": "火元素",
            "upright": "冒险行动、充满激情、追逐目标、迅速变化、勇往直前。",
            "reversed": "冲动行事、半途而废、急躁冒进、缺乏耐力、冒险失败。"
        },
        {
            "id": 34, "name_cn": "权杖王后", "name_en": "Queen of Wands",
            "keywords": ["热情", "魅力", "自信", "乐天", "温暖"],
            "element": "火", "astrology": "火元素",
            "upright": "魅力四射、自信热情、温暖大方、乐观开朗、领导风范。",
            "reversed": "善妒跋扈、缺乏自信、情绪化、自我中心、冷漠。"
        },
        {
            "id": 35, "name_cn": "权杖国王", "name_en": "King of Wands",
            "keywords": ["领袖", "远见", "勇气", "创业", "尊贵"],
            "element": "火", "astrology": "火元素",
            "upright": "天生领袖、远见卓识、勇气可嘉、创业成功、成熟稳重。",
            "reversed": "专制傲慢、苛求完美、事业受挫、冲动决策、失去人心。"
        }
    ],
    # ==================== 圣杯组 (Cups) ====================
    "cups": [
        {
            "id": 36, "name_cn": "圣杯Ace", "name_en": "Ace of Cups",
            "keywords": ["爱", "情感", "直觉", "丰沛", "新感情"],
            "element": "水",
            "upright": "爱情萌芽、情感充盈、直觉敏锐、心灵满足、新感情到来。",
            "reversed": "情感枯竭、爱意受阻、压抑情感、空虚失落、缺乏连结。"
        },
        {
            "id": 37, "name_cn": "圣杯二", "name_en": "Two of Cups",
            "keywords": ["结合", "吸引力", "友谊", "合作伙伴", "平等"],
            "element": "水", "astrology": "金星在巨蟹座",
            "upright": "爱意结合、互相吸引、深厚友谊、平等合作、两情相悦。",
            "reversed": "关系破裂、分离、不平等关系、沟通不畅、分手。"
        },
        {
            "id": 38, "name_cn": "圣杯三", "name_en": "Three of Cups",
            "keywords": ["庆祝", "友谊", "分享", "欢乐", "聚会"],
            "element": "水", "astrology": "水星在天蝎座",
            "upright": "欢聚庆祝、真挚友谊、分享喜悦、姐妹情谊、社交愉快。",
            "reversed": "过度放纵、友谊破裂、孤立、八卦是非、庆祝取消。"
        },
        {
            "id": 39, "name_cn": "圣杯四", "name_en": "Four of Cups",
            "keywords": ["冥想", "不满", "反思", "冷漠", "机会"],
            "element": "水", "astrology": "月亮在天蝎座",
            "upright": "沉思内省、不满现状、情感疏离、对机会视而不见、需要调整。",
            "reversed": "走出阴霾、重新觉察、接纳新机会、恢复活力、主动出击。"
        },
        {
            "id": 40, "name_cn": "圣杯五", "name_en": "Five of Cups",
            "keywords": ["悲伤", "损失", "后悔", "失望", "向前看"],
            "element": "水", "astrology": "火星在天蝎座",
            "upright": "悲伤失落、专注失去、后悔难过、失望情绪、但仍有希望。",
            "reversed": "接受现实、释怀放下、重拾希望、向前看、走出悲伤。"
        },
        {
            "id": 41, "name_cn": "圣杯六", "name_en": "Six of Cups",
            "keywords": ["怀旧", "回忆", "礼物", "童年", "重逢"],
            "element": "水", "astrology": "太阳在天蝎座",
            "upright": "怀旧回忆、收到礼物、单纯美好、久别重逢、童年温馨。",
            "reversed": "困于过去、放下执念、成长向前、不切实际、拒绝回忆。"
        },
        {
            "id": 42, "name_cn": "圣杯七", "name_en": "Seven of Cups",
            "keywords": ["幻想", "选择", "幻觉", "梦想", "诱惑"],
            "element": "水", "astrology": "金星在天蝎座",
            "upright": "多重选择、幻想诱惑、白日做梦、不切实际、需要清醒。",
            "reversed": "专注目标、做出选择、清醒务实、打破幻象、脚踏实地。"
        },
        {
            "id": 43, "name_cn": "圣杯八", "name_en": "Eight of Cups",
            "keywords": ["离去", "寻找", "放下", "精神追求", "转身"],
            "element": "水", "astrology": "土星在双鱼座",
            "upright": "主动离开、追求更高目标、放下不满、精神探索、转身前行。",
            "reversed": "逃避现实、徘徊不定、不敢离开、迷失方向、回头。"
        },
        {
            "id": 44, "name_cn": "圣杯九", "name_en": "Nine of Cups",
            "keywords": ["满足", "愿望", "享受", "幸福", "满足"],
            "element": "水", "astrology": "木星在双鱼座",
            "upright": "愿望成真、心满意足、幸福快乐、物质与情感丰裕、享乐。",
            "reversed": "愿望落空、表面光鲜、傲慢自满、内在空虚、贪得无厌。"
        },
        {
            "id": 45, "name_cn": "圣杯十", "name_en": "Ten of Cups",
            "keywords": ["幸福", "家庭", "和谐", "圆满", "情感满足"],
            "element": "水", "astrology": "火星在双鱼座",
            "upright": "家庭幸福、情感圆满、和谐美满、心灵安宁、幸福人生。",
            "reversed": "家庭不和、梦想破碎、关系紧张、情感失落、表面和谐。"
        },
        {
            "id": 46, "name_cn": "圣杯侍从", "name_en": "Page of Cups",
            "keywords": ["直觉", "敏感", "创意", "灵感", "消息"],
            "element": "水", "astrology": "水元素",
            "upright": "直觉敏锐、创意浮现、情感消息、敏感细腻、浪漫幻想。",
            "reversed": "情感不成熟、创意阻塞、逃避现实、幼稚幻想、失望。"
        },
        {
            "id": 47, "name_cn": "圣杯骑士", "name_en": "Knight of Cups",
            "keywords": ["浪漫", "追求", "理想", "邀请", "魅力"],
            "element": "水", "astrology": "水元素",
            "upright": "浪漫追求、理想主义、优雅邀请、充满魅力、艺术气质。",
            "reversed": "不切实际、情感欺骗、嫉妒幻想、追求虚幻、退缩。"
        },
        {
            "id": 48, "name_cn": "圣杯王后", "name_en": "Queen of Cups",
            "keywords": ["温柔", "直觉", "关怀", "疗愈", "敏感"],
            "element": "水", "astrology": "水元素",
            "upright": "温柔体贴、直觉强大、关怀他人、情感疗愈、善解人意。",
            "reversed": "情绪化、过度敏感、自我牺牲、情感依赖、逃避现实。"
        },
        {
            "id": 49, "name_cn": "圣杯国王", "name_en": "King of Cups",
            "keywords": ["情感成熟", "慈悲", "智慧", "包容", "沉稳"],
            "element": "水", "astrology": "水元素",
            "upright": "情感成熟、慈悲智慧、包容沉稳、情绪掌控、公正温和。",
            "reversed": "情绪压抑、情感操纵、冷漠无情、双重标准、失控。"
        }
    ],
    # ==================== 宝剑组 (Swords) ====================
    "swords": [
        {
            "id": 50, "name_cn": "宝剑Ace", "name_en": "Ace of Swords",
            "keywords": ["真理", "突破", "清晰", "智慧", "决断"],
            "element": "风",
            "upright": "真理显现、思维清晰、重大突破、智慧觉醒、果断决策。",
            "reversed": "混乱迷惑、错误判断、信息不实、思维阻塞、不公。"
        },
        {
            "id": 51, "name_cn": "宝剑二", "name_en": "Two of Swords",
            "keywords": ["权衡", "拒绝", "僵局", "回避", "选择"],
            "element": "风", "astrology": "月亮在天秤座",
            "upright": "难以抉择、逃避现实、内心矛盾、拒绝面对、需要平衡。",
            "reversed": "信息不足、做出选择、面对真相、打破僵局、释放压力。"
        },
        {
            "id": 52, "name_cn": "宝剑三", "name_en": "Three of Swords",
            "keywords": ["伤心", "痛苦", "分离", "眼泪", "疗愈"],
            "element": "风", "astrology": "土星在天秤座",
            "upright": "心碎痛苦、分离之痛、悲伤流泪、被刺伤、需要疗愈。",
            "reversed": "释放伤痛、逐步疗愈、减轻痛苦、修复关系、恢复。"
        },
        {
            "id": 53, "name_cn": "宝剑四", "name_en": "Four of Swords",
            "keywords": ["休息", "冥想", "恢复", "静养", "沉思"],
            "element": "风", "astrology": "木星在天秤座",
            "upright": "需要休息、静养恢复、冥想沉思、暂时退却、充电。",
            "reversed": "无法休息、焦躁不安、恢复缓慢、返回战场、行动。"
        },
        {
            "id": 54, "name_cn": "宝剑五", "name_en": "Five of Swords",
            "keywords": ["冲突", "失败", "损失", "屈辱", "险胜"],
            "element": "风", "astrology": "金星在水瓶座",
            "upright": "冲突落败、付出了代价的胜利、屈辱、损失、不光彩。",
            "reversed": "和解、避免冲突、放下执念、重建、吸取教训。"
        },
        {
            "id": 55, "name_cn": "宝剑六", "name_en": "Six of Swords",
            "keywords": ["过渡", "疗愈", "旅程", "放下", "前行"],
            "element": "风", "astrology": "水星在水瓶座",
            "upright": "过渡时期、疗愈之旅、放下过去、逐渐好转、平静前行。",
            "reversed": "困于过去、拒绝前行、过渡受阻、无法释怀、返回。"
        },
        {
            "id": 56, "name_cn": "宝剑七", "name_en": "Seven of Swords",
            "keywords": ["策略", "欺骗", "偷窃", "隐蔽", "计谋"],
            "element": "风", "astrology": "月亮在水瓶座",
            "upright": "使用策略、暗中行事、智取、欺骗隐瞒、不被发现。",
            "reversed": "计谋败露、自食其果、坦诚面对、被识破、坦白。"
        },
        {
            "id": 57, "name_cn": "宝剑八", "name_en": "Eight of Swords",
            "keywords": ["困境", "束缚", "无助", "限制", "自我设限"],
            "element": "风", "astrology": "木星在双子座",
            "upright": "身陷困境、自我设限、无助感、感觉被困、其实是心理枷锁。",
            "reversed": "解放、看清真相、走出困境、摆脱束缚、重获自由。"
        },
        {
            "id": 58, "name_cn": "宝剑九", "name_en": "Nine of Swords",
            "keywords": ["噩梦", "焦虑", "恐惧", "失眠", "忧虑"],
            "element": "风", "astrology": "火星在双子座",
            "upright": "焦虑恐惧、噩梦缠身、深夜忧虑、极度不安、精神压力。",
            "reversed": "释放心结、面对恐惧、寻求帮助、焦虑减轻、希望浮现。"
        },
        {
            "id": 59, "name_cn": "宝剑十", "name_en": "Ten of Swords",
            "keywords": ["终结", "死亡", "背叛", "低谷", "新生"],
            "element": "风", "astrology": "太阳在双子座",
            "upright": "痛苦终结、跌入谷底、背叛受伤、结束、黎明前的黑暗。",
            "reversed": "绝处逢生、缓慢恢复、拒绝结束、重生、无法更糟。"
        },
        {
            "id": 60, "name_cn": "宝剑侍从", "name_en": "Page of Swords",
            "keywords": ["好奇", "机智", "沟通", "警觉", "新想法"],
            "element": "风", "astrology": "风元素",
            "upright": "好奇心强、机智聪敏、沟通表达、警觉敏锐、新点子。",
            "reversed": "言辞伤人、多疑猜忌、冲动沟通、信息误传、幼稚。"
        },
        {
            "id": 61, "name_cn": "宝剑骑士", "name_en": "Knight of Swords",
            "keywords": ["急进", "果断", "追求", "直言", "行动"],
            "element": "风", "astrology": "风元素",
            "upright": "行动迅速、果断决定、直言不讳、追求目标、强势进取。",
            "reversed": "冲动冒进、不计后果、言语伤人、方向错误、急躁。"
        },
        {
            "id": 62, "name_cn": "宝剑王后", "name_en": "Queen of Swords",
            "keywords": ["独立", "洞察", "理性", "公正", "孤独"],
            "element": "风", "astrology": "风元素",
            "upright": "独立理性、洞察力强、客观公正、言辞犀利、头脑清晰。",
            "reversed": "尖酸刻薄、冷漠无情、过度理性、偏颇判断、悲伤。"
        },
        {
            "id": 63, "name_cn": "宝剑国王", "name_en": "King of Swords",
            "keywords": ["权威", "公正", "智慧", "理性", "原则"],
            "element": "风", "astrology": "风元素",
            "upright": "权威公正、智慧判断、理性分析、坚守原则、法治精神。",
            "reversed": "滥用权力、判断失误、专制冷酷、不公决策、滥用权威。"
        }
    ],
    # ==================== 星币组 (Pentacles) ====================
    "pentacles": [
        {
            "id": 64, "name_cn": "星币Ace", "name_en": "Ace of Pentacles",
            "keywords": ["新开始", "财富", "机会", "物质", "收获"],
            "element": "土",
            "upright": "财富机遇、新开始、物质丰裕、投资机会、脚踏实地。",
            "reversed": "错失良机、财务损失、计划延迟、缺乏规划、浪费。"
        },
        {
            "id": 65, "name_cn": "星币二", "name_en": "Two of Pentacles",
            "keywords": ["平衡", "适应", "多重任务", "理财", "灵活"],
            "element": "土", "astrology": "木星在摩羯座",
            "upright": "灵活应对、多方平衡、理财安排、时间管理、适应变化。",
            "reversed": "不堪重负、财务混乱、失衡、顾此失彼、过度支出。"
        },
        {
            "id": 66, "name_cn": "星币三", "name_en": "Three of Pentacles",
            "keywords": ["团队", "合作", "技能", "学习", "工匠"],
            "element": "土", "astrology": "火星在摩羯座",
            "upright": "团队合作、技能专精、学习成长、共同创作、精益求精。",
            "reversed": "缺乏合作、技能不足、团队不和、进度滞后、质量不佳。"
        },
        {
            "id": 67, "name_cn": "星币四", "name_en": "Four of Pentacles",
            "keywords": ["守财", "保守", "控制", "占有", "稳定"],
            "element": "土", "astrology": "太阳在摩羯座",
            "upright": "节俭守财、保守安稳、控制欲强、重视物质、不愿放手。",
            "reversed": "过度挥霍、财务失控、慷慨给予、放手、物质焦虑。"
        },
        {
            "id": 68, "name_cn": "星币五", "name_en": "Five of Pentacles",
            "keywords": ["贫困", "失落", "孤立", "缺乏", "困难"],
            "element": "土", "astrology": "水星在金牛座",
            "upright": "物质匮乏、感到被遗弃、困顿困难、孤立无援、需要帮助。",
            "reversed": "走出困境、改善状况、寻得帮助、精神富足、恢复。"
        },
        {
            "id": 69, "name_cn": "星币六", "name_en": "Six of Pentacles",
            "keywords": ["施舍", "慷慨", "分享", "帮助", "公平"],
            "element": "土", "astrology": "月亮在金牛座",
            "upright": "慷慨给予、接受帮助、分享财富、公平分配、慈善。",
            "reversed": "索取过度、不公平、债务、依赖他人、吝啬。"
        },
        {
            "id": 70, "name_cn": "星币七", "name_en": "Seven of Pentacles",
            "keywords": ["等待", "投资", "评估", "收获", "耐心"],
            "element": "土", "astrology": "土星在金牛座",
            "upright": "等待收获、评估进展、长期投资、耐心期待、耕耘。",
            "reversed": "投资失败、缺乏回报、浪费精力、不耐烦、放弃。"
        },
        {
            "id": 71, "name_cn": "星币八", "name_en": "Eight of Pentacles",
            "keywords": ["勤奋", "技能", "专注", "学徒", "精进"],
            "element": "土", "astrology": "太阳在处女座",
            "upright": "勤奋工作、技能精进、专注学习、学徒阶段、全情投入。",
            "reversed": "粗心大意、技能不足、缺乏专注、工作枯燥、敷衍了事。"
        },
        {
            "id": 72, "name_cn": "星币九", "name_en": "Nine of Pentacles",
            "keywords": ["富足", "自足", "奢侈", "独立", "优雅"],
            "element": "土", "astrology": "金星在处女座",
            "upright": "舒适富足、独立自足、优雅生活、享乐成果、自我成就。",
            "reversed": "财务依赖、表面光鲜、不安全感、孤独、过度奢侈。"
        },
        {
            "id": 73, "name_cn": "星币十", "name_en": "Ten of Pentacles",
            "keywords": ["家业", "传承", "富足", "家族", "长久"],
            "element": "土", "astrology": "水星在处女座",
            "upright": "家族传承、财富稳固、长久基业、家庭富足、世代繁荣。",
            "reversed": "家道中落、家族纷争、遗产问题、财务损失、传承断裂。"
        },
        {
            "id": 74, "name_cn": "星币侍从", "name_en": "Page of Pentacles",
            "keywords": ["学习", "实践", "消息", "勤奋", "新技能"],
            "element": "土", "astrology": "土元素",
            "upright": "勤奋学习、脚踏实地、好消息传来、实践出真知、新技能。",
            "reversed": "缺乏进步、懒惰拖延、学而无用、错过机会、不切实际。"
        },
        {
            "id": 75, "name_cn": "星币骑士", "name_en": "Knight of Pentacles",
            "keywords": ["负责", "勤奋", "保守", "可靠", "耐心"],
            "element": "土", "astrology": "土元素",
            "upright": "认真负责、勤奋务实、可靠稳重、耐心坚持、按部就班。",
            "reversed": "停滞不前、懒惰懈怠、固执己见、缺乏冒险、无聊。"
        },
        {
            "id": 76, "name_cn": "星币王后", "name_en": "Queen of Pentacles",
            "keywords": ["丰饶", "踏实", "母性", "务实", "关怀"],
            "element": "土", "astrology": "土元素",
            "upright": "丰饶踏实、务实关怀、善于理财、温暖持家、自然滋养。",
            "reversed": "财务依赖、忽视家庭、过度物质、不安全感、焦虑。"
        },
        {
            "id": 77, "name_cn": "星币国王", "name_en": "King of Pentacles",
            "keywords": ["富足", "稳重", "成功", "商业", "慷慨"],
            "element": "土", "astrology": "土元素",
            "upright": "财富成功、稳重可靠、商业头脑、慷慨大方、事业有成。",
            "reversed": "财务失败、贪婪丑陋、傲慢自大、管理不善、物欲横流。"
        }
    ]
}
