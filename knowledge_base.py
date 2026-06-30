from flask import Blueprint, render_template, request, jsonify
import os
import json

kb_bp = Blueprint('knowledge_base', __name__)

# 加载灵山景区知识库数据
def load_knowledge_base():
    kb_file = os.path.join(os.path.dirname(__file__), 'data', '灵山_knowledge.json')
    if os.path.exists(kb_file):
        with open(kb_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    # 如果文件不存在，创建默认知识库
    default_knowledge = {
        "景点介绍": {
            "灵山大照壁": {
                "title": "灵山大照壁",
                "content": "灵山大照壁位于灵山胜境景区入口处，面朝太湖，背靠景区核心区域，是游客进入景区后看到的第一道标志性景观，也是整个禅意之旅的开篇序章。这座照壁长 39.8 米，高 7 米，采用优质青石雕刻而成，凭借恢弘的体量与精湛的工艺，被誉为 '华夏第一壁'，整体造型庄重大气，雕刻细节细腻考究，兼具景观性与文化性。"
            },
            "五明桥": {
                "title": "五明桥",
                "content": "五明桥地处灵山大照壁北侧，横跨香水海，是连接景区入口与核心朝圣区域的必经之路，5 座石拱桥并列排布，间距均匀，桥身通体采用汉白玉雕刻而成，桥面与桥栏均饰有精美佛教图案，造型规整大气，质感温润典雅。"
            },
            "佛足坛": {
                "title": "佛足坛",
                "content": "佛足坛位于五明桥北侧、菩提大道起点，处于景区中轴线之上，与后方五智门、灵山大佛遥相呼应，是核心朝圣重要节点。景点主体为一对巨型佛足印，左右对称摆放，单只足印长 1.2 米、宽 0.6 米，由整块青铜铸造而成，经过特殊防腐处理，色泽温润、经久耐用。"
            },
            "灵山大佛": {
                "title": "灵山大佛",
                "content": "灵山大佛位于祥符禅寺北侧、秦履峰南侧，矗立在景区最高处，是灵山胜境的核心地标，可俯瞰景区与太湖全景。佛像高 88 米（主体 79 米 + 莲花瓣 9 米），含台基总高 101.5 米，耗铜 725 吨，由 2000 块铸铜面板拼接而成，体量宏大、庄严巍峨。"
            },
            "灵山梵宫": {
                "title": "灵山梵宫",
                "content": "灵山梵宫位于景区西侧、香水海之畔，与五印坛城隔湖相望，背靠秦履峰，是景区规模最大、艺术价值最高的单体建筑。建筑面积 72000㎡，最高处 66.5 米，呈 '莲花环抱' 之势，有五座莲花圣塔；主体钢混结构，融合石材雕刻与玻璃幕墙，内部汇集东阳木雕、琉璃、油画、景泰蓝、玉雕、漆画等非遗工艺。"
            }
        },
        "开放信息": {
            "开放时间": {
                "title": "开放时间",
                "content": "景区开放时间：8:00-17:00，冬季 16:30 闭馆。"
            },
            "门票价格": {
                "title": "门票价格",
                "content": "成人票：210元/人，儿童票：105元/人（1.2-1.5米），60-69岁老人：160元/人，70岁以上老人：105元/人。"
            },
            "表演时间": {
                "title": "表演时间",
                "content": "九龙灌浴表演：10:00、11:30、13:30、15:00，周末及节假日加场。《灵山吉祥颂》：10:35、11:30、14:00、16:00，凭门票免费入场。"
            }
        },
        "交通信息": {
            "公交路线": {
                "title": "公交路线",
                "content": "乘坐88路、89路、91路公交车到灵山胜境站下车即到。"
            },
            "自驾路线": {
                "title": "自驾路线",
                "content": "从无锡市区出发，沿环太湖公路至马山，按景区指示牌行驶即可到达。景区内有大型停车场。"
            }
        }
    }
    save_knowledge_base(default_knowledge)
    return default_knowledge

# 保存知识库数据
def save_knowledge_base(data):
    kb_file = os.path.join(os.path.dirname(__file__), 'data', '灵山_knowledge.json')
    os.makedirs(os.path.dirname(kb_file), exist_ok=True)
    with open(kb_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

@kb_bp.route('/knowledge_base')
def knowledge_base():
    knowledge = load_knowledge_base()
    return render_template('knowledge_base.html', knowledge=knowledge)

@kb_bp.route('/api/query', methods=['POST'])
def query_knowledge():
    data = request.json
    query = data.get('query', '')
    knowledge = load_knowledge_base()
    
    # 简单的关键词匹配
    results = []
    for category, items in knowledge.items():
        for key, item in items.items():
            if isinstance(item, dict):
                content = item.get('content', '')
                if query in key or query in content:
                    results.append({
                        'category': category,
                        'title': item.get('title', key),
                        'content': content,
                        'image': item.get('image', ''),
                        'audio': item.get('audio', '')
                    })
            else:
                if query in key or query in item:
                    results.append({
                        'category': category,
                        'title': key,
                        'content': item
                    })
    
    if not results:
        results.append({
            'category': '其他',
            'title': '未找到相关信息',
            'content': '抱歉，暂未找到与您查询相关的信息。'
        })
    
    return jsonify({'results': results})

@kb_bp.route('/api/update_kb', methods=['POST'])
def update_knowledge_base():
    data = request.json
    category = data.get('category')
    title = data.get('title')
    content = data.get('content')
    
    knowledge = load_knowledge_base()
    
    if category not in knowledge:
        knowledge[category] = {}
    
    knowledge[category][title] = {
        'title': title,
        'content': content
    }
    
    save_knowledge_base(knowledge)
    
    return jsonify({'status': 'success', 'message': '知识库已更新'})