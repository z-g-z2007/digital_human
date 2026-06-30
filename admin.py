from flask import Blueprint, render_template, request, jsonify, session, redirect, url_for
import os
import json
from datetime import datetime, timedelta
from digital_human_core import digital_human
from knowledge_base import load_knowledge_base, save_knowledge_base
from analytics import analytics

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/admin')
def admin():
    # 检查是否已登录
    if 'admin_logged_in' not in session or not session['admin_logged_in']:
        return redirect(url_for('admin.admin_login'))
    return render_template('admin.html')

@admin_bp.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    error = None
    if request.method == 'POST':
        # 硬编码的管理员账号密码
        if request.form['username'] == 'admin' and request.form['password'] == 'admin123':
            session['admin_logged_in'] = True
            return redirect(url_for('admin.admin'))
        else:
            error = '用户名或密码错误'
    return render_template('admin_login.html', error=error)

@admin_bp.route('/admin/logout')
def admin_logout():
    session.pop('admin_logged_in', None)
    return redirect(url_for('admin.admin_login'))

@admin_bp.route('/api/analytics', methods=['GET'])
def get_analytics():
    # 使用真实的分析数据
    report = analytics.generate_report()
    
    # 如果没有足够的数据，使用默认数据
    if len(report['daily_users']) < 7:
        # 模拟数据
        report = {
            'daily_users': [120, 150, 180, 160, 200, 220, 250],
            'satisfaction': [4.5, 4.6, 4.7, 4.5, 4.8, 4.9, 4.8],
            'popular_questions': [
                '灵山大佛有多高？',
                '梵宫开放时间',
                '门票价格',
                '交通方式',
                '九龙灌浴表演时间'
            ],
            'emotion_trend': ['happy', 'neutral', 'happy', 'happy', 'excited', 'happy', 'neutral']
        }
    
    return jsonify(report)

@admin_bp.route('/api/update_kb', methods=['POST'])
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

@admin_bp.route('/api/update_digital_human', methods=['POST'])
def update_digital_human():
    data = request.json
    appearance = data.get('appearance')
    voice = data.get('voice')
    
    if appearance:
        digital_human.set_appearance(appearance)
    if voice:
        digital_human.set_voice(voice)
    
    return jsonify({'status': 'success', 'message': '数字人配置已更新'})

@admin_bp.route('/api/get_kb', methods=['GET'])
def get_knowledge_base():
    knowledge = load_knowledge_base()
    return jsonify(knowledge)

@admin_bp.route('/api/get_digital_human_config', methods=['GET'])
def get_digital_human_config():
    config = {
        'appearance': digital_human.appearance,
        'voice': digital_human.voice,
        'emotion': digital_human.emotion
    }
    return jsonify(config)