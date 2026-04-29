# -*- coding: utf-8 -*-
"""
评分系统
"""

import pygame


class ScoreSystem:
    """评分系统"""
    
    def __init__(self, settings):
        """
        初始化评分系统
        
        参数:
            settings: 游戏设置
        """
        self.settings = settings
        
        # 当前分数
        self.score = 0
        
        # 目标分数
        self.target_score = 0
        
        # 总延误时间（分钟）
        self.total_delay = 0
        
        # 最大允许延误时间
        self.max_delay = 0
        
        # 已服务乘客数
        self.passengers_served = 0
        
        # 乘客抱怨次数
        self.complaints = 0
        
        # 拥挤抱怨次数
        self.crowd_complaints = 0
        
        # 发车奖励次数
        self.dispatch_bonuses = 0
        
        # 游戏时长
        self.game_duration = 0
        
        # 胜利状态
        self.is_victory = False
        self.is_game_over = False
        
        # 评分历史（用于图表显示）
        self.score_history = []
        self.max_history_length = 100
    
    def reset(self):
        """重置评分系统"""
        self.score = 0
        self.total_delay = 0
        self.passengers_served = 0
        self.complaints = 0
        self.crowd_complaints = 0
        self.dispatch_bonuses = 0
        self.game_duration = 0
        self.is_victory = False
        self.is_game_over = False
        self.score_history.clear()
    
    def set_target_score(self, target):
        """
        设置目标分数
        
        参数:
            target: 目标分数
        """
        self.target_score = target
    
    def set_max_delay(self, max_delay):
        """
        设置最大允许延误时间
        
        参数:
            max_delay: 最大延误时间（分钟）
        """
        self.max_delay = max_delay
    
    def set_victory(self, is_victory):
        """
        设置胜利状态
        
        参数:
            is_victory: 是否胜利
        """
        self.is_victory = is_victory
        self.is_game_over = True
    
    def update(self, dt):
        """
        更新评分系统
        
        参数:
            dt: 时间增量（秒）
        """
        self.game_duration += dt
        
        # 记录分数历史
        if len(self.score_history) < self.max_history_length:
            self.score_history.append(self.score)
        else:
            # 简单的滚动更新
            self.score_history.pop(0)
            self.score_history.append(self.score)
    
    def add_passenger_served(self):
        """添加已服务乘客奖励"""
        self.passengers_served += 1
        self.score += self.settings.BASE_SCORE_PER_PASSENGER
    
    def add_delay_penalty(self, minutes):
        """
        添加延误惩罚
        
        参数:
            minutes: 延误分钟数
        """
        self.total_delay += minutes
        penalty = minutes * self.settings.DELAY_PENALTY_PER_MINUTE
        self.score = max(0, self.score - penalty)
    
    def add_passenger_complaint(self):
        """添加乘客抱怨惩罚"""
        self.complaints += 1
        self.score = max(0, self.score - self.settings.COMPLAINT_PENALTY)
    
    def add_crowd_complaint(self):
        """添加拥挤抱怨惩罚"""
        self.crowd_complaints += 1
        self.score = max(0, self.score - self.settings.CROWD_PENALTY)
    
    def add_dispatch_bonus(self):
        """添加发车奖励"""
        self.dispatch_bonuses += 1
        self.score += self.settings.DISPATCH_BONUS
    
    def get_score(self):
        """获取当前分数"""
        return self.score
    
    def get_target_score(self):
        """获取目标分数"""
        return self.target_score
    
    def get_total_delay(self):
        """获取总延误时间"""
        return self.total_delay
    
    def get_passengers_served(self):
        """获取已服务乘客数"""
        return self.passengers_served
    
    def get_complaints(self):
        """获取抱怨次数"""
        return self.complaints
    
    def get_crowd_complaints(self):
        """获取拥挤抱怨次数"""
        return self.crowd_complaints
    
    def get_dispatch_bonuses(self):
        """获取发车奖励次数"""
        return self.dispatch_bonuses
    
    def get_game_duration(self):
        """获取游戏时长（秒）"""
        return self.game_duration
    
    def get_progress_percentage(self):
        """
        获取目标完成百分比
        
        返回:
            0.0 - 1.0 的百分比
        """
        if self.target_score <= 0:
            return 0.0
        return min(self.score / self.target_score, 1.0)
    
    def get_delay_percentage(self):
        """
        获取延误时间百分比
        
        返回:
            0.0 - 1.0 的百分比
        """
        if self.max_delay <= 0:
            return 0.0
        return min(self.total_delay / self.max_delay, 1.0)
    
    def get_rating(self):
        """
        获取运营评级
        
        返回:
            评级字符串 (A, B, C, D, F)
        """
        percentage = self.get_progress_percentage()
        
        if percentage >= 1.0:
            return "S"
        elif percentage >= 0.8:
            return "A"
        elif percentage >= 0.6:
            return "B"
        elif percentage >= 0.4:
            return "C"
        elif percentage >= 0.2:
            return "D"
        else:
            return "F"
    
    def get_rating_color(self):
        """
        获取评级颜色
        
        返回:
            颜色元组
        """
        rating = self.get_rating()
        
        if rating == "S":
            return (255, 215, 0)  # 金色
        elif rating == "A":
            return (0, 255, 0)  # 绿色
        elif rating == "B":
            return (0, 191, 255)  # 蓝色
        elif rating == "C":
            return (255, 255, 0)  # 黄色
        elif rating == "D":
            return (255, 165, 0)  # 橙色
        else:
            return (255, 0, 0)  # 红色
