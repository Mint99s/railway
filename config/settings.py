# -*- coding: utf-8 -*-
"""
游戏配置和常量
"""

import pygame
import os


class Settings:
    """游戏设置类"""
    
    def __init__(self):
        """初始化游戏设置"""
        # 窗口设置
        self.WINDOW_WIDTH = 1200
        self.WINDOW_HEIGHT = 800
        self.FPS = 60
        
        # 颜色定义
        self.WHITE = (255, 255, 255)
        self.BLACK = (0, 0, 0)
        self.RED = (255, 0, 0)
        self.GREEN = (0, 255, 0)
        self.BLUE = (0, 0, 255)
        self.YELLOW = (255, 255, 0)
        self.GRAY = (128, 128, 128)
        self.LIGHT_GRAY = (200, 200, 200)
        self.DARK_GRAY = (64, 64, 64)
        
        # 地铁线路颜色
        self.LINE_COLORS = [
            (255, 0, 0),      # 红色
            (0, 128, 0),      # 绿色
            (0, 0, 255),      # 蓝色
            (255, 165, 0),    # 橙色
            (128, 0, 128),    # 紫色
        ]
        
        # 背景设置
        self.BACKGROUND_COLOR = self.LIGHT_GRAY
        
        # 线路设置
        self.ROUTE_COLOR = self.DARK_GRAY
        self.ROUTE_WIDTH = 6
        
        # 站点设置
        self.STATION_RADIUS = 25
        self.STATION_BORDER_WIDTH = 3
        
        # 列车设置
        self.TRAIN_WIDTH = 60
        self.TRAIN_HEIGHT = 20
        self.TRAIN_SPEED = 80  # 像素/秒（降低速度增加挑战性）
        self.TRAIN_CAPACITY = 30  # 最大乘客数（降低容量增加挑战性）
        self.TRAIN_STOP_TIME = 8  # 停靠时间（秒）（增加停靠时间）
        self.MAX_TRAINS = 6  # 最大列车数（减少最大列车数）
        
        # 乘客设置
        self.PASSENGER_RADIUS = 5
        self.MAX_WAIT_TIME = 90  # 最大等待时间（秒）（减少等待时间增加抱怨）
        self.PASSENGER_GROWTH_RATE = 1.5  # 每秒生成乘客的概率（增加乘客生成）
        self.MAX_WAITING_PASSENGERS = 50  # 每个站点最大等待乘客数
        
        # 信号设置
        self.SIGNAL_RADIUS = 10
        self.SIGNAL_GREEN = self.GREEN
        self.SIGNAL_RED = self.RED
        
        # 评分设置
        self.BASE_SCORE_PER_PASSENGER = 5  # 降低单次得分
        self.DELAY_PENALTY_PER_MINUTE = 100  # 增加延误惩罚
        self.CROWD_PENALTY = 30  # 增加拥挤惩罚
        self.COMPLAINT_PENALTY = 150  # 增加抱怨惩罚
        self.DISPATCH_BONUS = 30  # 降低发车奖励
        
        # 关卡配置（增加目标分数，降低初始列车）
        self.LEVELS = {
            1: {
                "name": "新手教程",
                "target_score": 800,
                "max_delay_minutes": 8,
                "initial_trains": 1,  # 降低初始列车数
                "stations": [
                    {"name": "市中心", "x": 200, "y": 400, "color": self.RED},
                    {"name": "商业街", "x": 400, "y": 300, "color": self.BLUE},
                    {"name": "科技园", "x": 600, "y": 400, "color": self.GREEN},
                    {"name": "住宅区", "x": 800, "y": 300, "color": self.YELLOW},
                ]
            },
            2: {
                "name": "初级挑战",
                "target_score": 1500,
                "max_delay_minutes": 12,
                "initial_trains": 2,
                "stations": [
                    {"name": "火车站", "x": 150, "y": 400, "color": self.RED},
                    {"name": "市政府", "x": 350, "y": 250, "color": self.BLUE},
                    {"name": "商业街", "x": 550, "y": 350, "color": self.GREEN},
                    {"name": "科技园", "x": 750, "y": 250, "color": self.YELLOW},
                    {"name": "住宅区", "x": 950, "y": 400, "color": (128, 0, 128)},
                ]
            },
            3: {
                "name": "中级挑战",
                "target_score": 3000,
                "max_delay_minutes": 15,
                "initial_trains": 3,
                "stations": [
                    {"name": "机场", "x": 100, "y": 200, "color": self.RED},
                    {"name": "会展中心", "x": 300, "y": 350, "color": self.BLUE},
                    {"name": "市政府", "x": 500, "y": 200, "color": self.GREEN},
                    {"name": "商业街", "x": 700, "y": 350, "color": self.YELLOW},
                    {"name": "科技园", "x": 900, "y": 200, "color": (128, 0, 128)},
                    {"name": "住宅区", "x": 1100, "y": 350, "color": (255, 165, 0)},
                ]
            }
        }
        
        # UI设置
        self.FONT_SIZE = 24
        self.SMALL_FONT_SIZE = 16
        self.BUTTON_WIDTH = 150
        self.BUTTON_HEIGHT = 40
        self.BUTTON_COLOR = self.BLUE
        self.BUTTON_HOVER_COLOR = (0, 100, 255)
        self.BUTTON_TEXT_COLOR = self.WHITE
        
        # 拥挤度阈值
        self.CROWD_LOW = 0.3  # 低拥挤度
        self.CROWD_MEDIUM = 0.6  # 中等拥挤度
        self.CROWD_HIGH = 0.9  # 高拥挤度
        
        # 素材路径
        self.ASSETS_DIR = "assets"
        self.STATION_IMAGE = os.path.join(self.ASSETS_DIR, "station.png")
        self.TRAIN_IMAGE = os.path.join(self.ASSETS_DIR, "train.png")
        self.PASSENGER_IMAGE = os.path.join(self.ASSETS_DIR, "passenger.png")
        self.SIGNAL_GREEN_IMAGE = os.path.join(self.ASSETS_DIR, "signal_green.png")
        self.SIGNAL_RED_IMAGE = os.path.join(self.ASSETS_DIR, "signal_red.png")
        self.BUTTON_IMAGE = os.path.join(self.ASSETS_DIR, "button.png")
        self.ROUTE_MAP_IMAGE = os.path.join(self.ASSETS_DIR, "route_map.png")
