from flask import Flask, render_template, request, redirect, url_for, jsonify, session 
import os 
import json 

app = Flask(__name__)
app.secret_key = 'your-secret-key-for-session'

# 导入蓝图
from digital_human import digital_human_bp
from knowledge_base import kb_bp
from admin import admin_bp

# 注册蓝图
app.register_blueprint(digital_human_bp)
app.register_blueprint(kb_bp)
app.register_blueprint(admin_bp)

# 不需要数据库配置，不存储用户信息




@app.route('/')
def index():
    return render_template('index.html')


@app.route('/digital_human')
def digital_human():
    return render_template('digital_human.html')

@app.route('/voice_call')
def voice_call():
    return render_template('voice_call.html')


@app.route('/knowledge_base')
def knowledge_base():
    return render_template('knowledge_base.html')

@app.route('/digital_human_video')
def digital_human_video():
    return render_template('digital_human_video.html')


# admin相关路由已移至admin.py蓝图


@app.route('/second')
def second_page():
    return render_template('f.html')


@app.route('/success')
def success():
    return render_template('1.html')


@app.route('/third')
def third():
    return render_template('2.html')


@app.route('/fourth')
def fourth():
    return render_template('3.html')


@app.route('/fifth')
def fifth():
    return render_template('4.html')


if __name__ == '__main__':
    app.run(debug=True, port=5001)