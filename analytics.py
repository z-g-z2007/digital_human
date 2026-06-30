import os
import json
from datetime import datetime, timedelta
import re

class Analytics:
    def __init__(self):
        self.logs_dir = 'logs'
        os.makedirs(self.logs_dir, exist_ok=True)
    
    def load_interactions(self):
        """加载交互记录"""
        log_file = os.path.join(self.logs_dir, 'interactions.json')
        if os.path.exists(log_file):
            with open(log_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []
    
    def analyze_sentiment(self, text):
        """简单的情感分析"""
        positive_words = ['好', '棒', '喜欢', '满意', '美丽', '壮观', '精彩', '不错']
        negative_words = ['差', '糟', '失望', '不满', '贵', '贵', '拥挤', '不好']
        
        positive_count = sum(1 for word in positive_words if word in text)
        negative_count = sum(1 for word in negative_words if word in text)
        
        if positive_count > negative_count:
            return 'positive'
        elif negative_count > positive_count:
            return 'negative'
        else:
            return 'neutral'
    
    def analyze_emotions(self, interactions):
        """分析情感趋势"""
        emotions = []
        for interaction in interactions:
            user_input = interaction.get('user_input', '')
            emotion = self.analyze_sentiment(user_input)
            emotions.append(emotion)
        return emotions
    
    def analyze_popular_questions(self, interactions):
        """分析热门问题"""
        questions = []
        for interaction in interactions:
            user_input = interaction.get('user_input', '')
            if '?' in user_input or '？' in user_input:
                questions.append(user_input)
        
        # 统计问题频率
        question_freq = {}
        for question in questions:
            # 简单的问题归一化
            normalized_question = question.lower().strip()
            normalized_question = re.sub(r'[?？]', '', normalized_question)
            
            if normalized_question in question_freq:
                question_freq[normalized_question] += 1
            else:
                question_freq[normalized_question] = 1
        
        # 排序并返回前5个热门问题
        sorted_questions = sorted(question_freq.items(), key=lambda x: x[1], reverse=True)[:5]
        return [q[0] for q in sorted_questions]
    
    def get_daily_stats(self, days=7):
        """获取每日统计数据"""
        interactions = self.load_interactions()
        today = datetime.now()
        
        daily_stats = []
        for i in range(days):
            date = today - timedelta(days=i)
            date_str = date.strftime('%Y-%m-%d')
            
            # 统计当天的交互次数
            day_interactions = [i for i in interactions if i['timestamp'].startswith(date_str)]
            count = len(day_interactions)
            
            # 统计当天的情感分布
            emotions = self.analyze_emotions(day_interactions)
            positive_count = emotions.count('positive')
            negative_count = emotions.count('negative')
            neutral_count = emotions.count('neutral')
            
            # 计算满意度
            if count > 0:
                satisfaction = (positive_count / count) * 5
            else:
                satisfaction = 0
            
            daily_stats.append({
                'date': date_str,
                'count': count,
                'satisfaction': round(satisfaction, 1),
                'emotions': {
                    'positive': positive_count,
                    'negative': negative_count,
                    'neutral': neutral_count
                }
            })
        
        return daily_stats[::-1]  # 按日期正序返回
    
    def generate_report(self):
        """生成分析报告"""
        interactions = self.load_interactions()
        daily_stats = self.get_daily_stats()
        popular_questions = self.analyze_popular_questions(interactions)
        
        # 计算总体满意度
        total_satisfaction = sum(stat['satisfaction'] for stat in daily_stats) / len(daily_stats) if daily_stats else 0
        
        # 分析情感趋势
        emotion_trend = []
        for stat in daily_stats:
            if stat['count'] > 0:
                if stat['emotions']['positive'] > stat['emotions']['negative']:
                    emotion_trend.append('happy')
                elif stat['emotions']['negative'] > stat['emotions']['positive']:
                    emotion_trend.append('sad')
                else:
                    emotion_trend.append('neutral')
            else:
                emotion_trend.append('neutral')
        
        report = {
            'total_interactions': len(interactions),
            'average_satisfaction': round(total_satisfaction, 1),
            'daily_users': [stat['count'] for stat in daily_stats],
            'satisfaction': [stat['satisfaction'] for stat in daily_stats],
            'popular_questions': popular_questions,
            'emotion_trend': emotion_trend
        }
        
        return report

# 创建分析实例
analytics = Analytics()