from flask import Blueprint, render_template, request, jsonify
import os
import json
import requests
from datetime import datetime

digital_human_bp = Blueprint('digital_human', __name__)

AI_SERVICE_URL =
API_KEY =

@digital_human_bp.route('/digital_human')
def digital_human_page():
    return render_template('digital_human.html')

@digital_human_bp.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    user_input = data.get('message', '')
    input_type = data.get('type', 'text')
    
    try:
        response = requests.post(
            AI_SERVICE_URL,
            json={'question': user_input},
            headers={'apikey': API_KEY},
            timeout=60
        )
        
        if response.status_code == 200:
            ai_result = response.json()
            answer = ai_result.get('answer', '')
            name = ai_result.get('name', '小灵')
        else:
            answer = "抱歉，AI服务暂时不可用，请稍后再试。"
            name = '小灵'
    except Exception as e:
        print(f"调用AI服务失败: {e}")
        answer = "抱歉，网络连接异常，请稍后再试。"
        name = '小灵'
    
    log_entry = {
        'timestamp': datetime.now().isoformat(),
        'user_input': user_input,
        'response': answer,
        'emotion': 'happy',
        'input_type': input_type
    }
    
    log_file = 'logs/interactions.json'
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    
    if os.path.exists(log_file):
        with open(log_file, 'r', encoding='utf-8') as f:
            logs = json.load(f)
    else:
        logs = []
    
    logs.append(log_entry)
    
    with open(log_file, 'w', encoding='utf-8') as f:
        json.dump(logs, f, ensure_ascii=False, indent=2)
    
    return jsonify({
        'response': answer,
        'emotion': 'happy',
        'facial_expression': '😊',
        'tts_url': '/static/audio/sample.mp3'
    })

@digital_human_bp.route('/api/set_config', methods=['POST'])
def set_config():
    data = request.json
    appearance = data.get('appearance')
    voice = data.get('voice')
    emotion = data.get('emotion')
    
    if appearance:
        digital_human.set_appearance(appearance)
    if voice:
        digital_human.set_voice(voice)
    if emotion:
        digital_human.set_emotion(emotion)
    
    return jsonify({'status': 'success', 'message': '数字人配置已更新'})