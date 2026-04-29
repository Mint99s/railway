# -*- coding: utf-8 -*-
"""
信号控制系统
"""

import pygame
import os
import sys

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.font_utils import get_chinese_font


class SignalSystem:
    """信号控制系统"""
    
    def __init__(self):
        """初始化信号系统"""
        # 信号状态：站点ID -> 信号状态 (True: 绿灯, False: 红灯)
        self.signals = {}
        
        # 默认所有信号都是绿灯
        self.default_green = True
        
        # 全局信号状态（用于切换所有信号）
        self._global_green = True
        
        # 加载图片
        self.green_image = None
        self.red_image = None
        self._load_images()
    
    def _load_images(self):
        """加载信号灯图片"""
        green_path = os.path.join("assets", "signal_green.png")
        red_path = os.path.join("assets", "signal_red.png")
        
        if os.path.exists(green_path):
            try:
                original = pygame.image.load(green_path).convert_alpha()
                self.green_image = pygame.transform.scale(original, (20, 20))
            except:
                self.green_image = None
        
        if os.path.exists(red_path):
            try:
                original = pygame.image.load(red_path).convert_alpha()
                self.red_image = pygame.transform.scale(original, (20, 20))
            except:
                self.red_image = None
    
    def reset(self):
        """重置信号系统"""
        self.signals.clear()
        self._global_green = True
    
    def init_for_stations(self, stations):
        """
        为站点初始化信号状态 - 随机设置一些红灯增加挑战性
        
        参数:
            stations: 站点列表
        """
        import random
        # 随机选择1/3的站点设置为红灯
        num_red = max(1, len(stations) // 3)
        red_stations = random.sample(stations, num_red)
        
        for station in red_stations:
            self.signals[station.station_id] = False  # 红灯
    
    def get_global_state(self):
        """获取全局信号状态"""
        return self._global_green
    
    def set_signal(self, station, is_green):
        """
        设置特定站点的信号
        
        参数:
            station: 站点对象
            is_green: 是否绿灯
        """
        self.signals[station.station_id] = is_green
    
    def get_signal(self, station):
        """
        获取特定站点的信号状态
        
        参数:
            station: 站点对象
        
        返回:
            True: 绿灯, False: 红灯
        """
        return self.signals.get(station.station_id, self.default_green)
    
    def is_signal_green(self, train, station):
        """
        检查列车是否可以通过站点
        
        参数:
            train: 列车对象
            station: 站点对象
        
        返回:
            True: 可以通过, False: 需要等待
        """
        return self.get_signal(station)
    
    def toggle_signal(self, station):
        """
        切换特定站点的信号
        
        参数:
            station: 站点对象
        """
        current = self.get_signal(station)
        self.set_signal(station, not current)
    
    def toggle_all_signals(self):
        """切换所有信号"""
        # 这里简化处理，实际应该根据游戏逻辑
        self.default_green = not self.default_green
        
        # 同时更新所有已设置的信号
        for station_id in self.signals:
            self.signals[station_id] = not self.signals[station_id]
    
    def render(self, screen, stations):
        """
        渲染信号灯
        
        参数:
            screen: Pygame屏幕对象
            stations: 站点列表
        """
        for station in stations:
            # 信号灯位置（站点旁边）
            signal_x = station.x + 40
            signal_y = station.y - 40
            
            is_green = self.get_signal(station)
            
            if is_green:
                # 使用绿灯图片或绘制绿灯
                if self.green_image:
                    image_rect = self.green_image.get_rect(center=(signal_x, signal_y))
                    screen.blit(self.green_image, image_rect)
                else:
                    pygame.draw.circle(screen, (0, 255, 0), (signal_x, signal_y), 8)
                    pygame.draw.circle(screen, (0, 0, 0), (signal_x, signal_y), 8, 2)
            else:
                # 使用红灯图片或绘制红灯
                if self.red_image:
                    image_rect = self.red_image.get_rect(center=(signal_x, signal_y))
                    screen.blit(self.red_image, image_rect)
                else:
                    pygame.draw.circle(screen, (255, 0, 0), (signal_x, signal_y), 8)
                    pygame.draw.circle(screen, (0, 0, 0), (signal_x, signal_y), 8, 2)
            
            # 绘制信号标签
            font = get_chinese_font(14)
            label = "绿灯" if is_green else "红灯"
            text_surface = font.render(label, True, (0, 0, 0))
            text_rect = text_surface.get_rect(center=(signal_x, signal_y + 15))
            screen.blit(text_surface, text_rect)
