# -*- coding: utf-8 -*-
"""
站点模型类
"""

import pygame
import random
import os
import sys

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.font_utils import get_chinese_font


class Station:
    """站点类"""
    
    def __init__(self, station_id, name, x, y, color, max_waiting=30):
        """
        初始化站点
        
        参数:
            station_id: 站点ID
            name: 站点名称
            x: X坐标
            y: Y坐标
            color: 站点颜色
            max_waiting: 最大等待乘客数
        """
        self.station_id = station_id
        self.name = name
        self.x = x
        self.y = y
        self.color = color
        self.max_waiting = max_waiting
        
        # 等待的乘客
        self.waiting_passengers = []
        
        # 拥挤度 (0.0 - 1.0)
        self.crowd_level = 0.0
        
        # 相邻站点
        self.next_station = None
        self.prev_station = None
        
        # 加载图片（如果存在）
        self.image = None
        self._load_image()
    
    def _load_image(self):
        """加载站点图片"""
        image_path = os.path.join("assets", "station.png")
        if os.path.exists(image_path):
            try:
                original_image = pygame.image.load(image_path).convert_alpha()
                # 调整图片大小
                self.image = pygame.transform.scale(original_image, (50, 50))
            except:
                self.image = None
    
    def add_waiting_passenger(self, passenger):
        """
        添加等待乘客
        
        参数:
            passenger: 乘客对象
        """
        if len(self.waiting_passengers) < self.max_waiting:
            self.waiting_passengers.append(passenger)
            self.update_crowd_level()
            return True
        return False
    
    def remove_waiting_passenger(self, passenger):
        """
        移除等待乘客
        
        参数:
            passenger: 乘客对象
        """
        if passenger in self.waiting_passengers:
            self.waiting_passengers.remove(passenger)
            self.update_crowd_level()
    
    def get_waiting_passengers(self):
        """获取等待的乘客列表"""
        return self.waiting_passengers
    
    def update_crowd_level(self):
        """更新拥挤度"""
        self.crowd_level = len(self.waiting_passengers) / self.max_waiting
    
    def get_crowd_color(self):
        """
        根据拥挤度获取颜色
        
        返回:
            拥挤度颜色
        """
        if self.crowd_level < 0.3:
            return (0, 255, 0)  # 绿色
        elif self.crowd_level < 0.6:
            return (255, 255, 0)  # 黄色
        else:
            return (255, 0, 0)  # 红色
    
    def render(self, screen, settings):
        """
        渲染站点
        
        参数:
            screen: Pygame屏幕对象
            settings: 游戏设置
        """
        # 如果有图片，使用图片渲染
        if self.image:
            # 计算图片位置（居中）
            image_rect = self.image.get_rect(center=(self.x, self.y))
            screen.blit(self.image, image_rect)
        else:
            # 绘制站点圆形
            pygame.draw.circle(
                screen,
                self.color,
                (self.x, self.y),
                settings.STATION_RADIUS
            )
            # 绘制边框
            pygame.draw.circle(
                screen,
                settings.BLACK,
                (self.x, self.y),
                settings.STATION_RADIUS,
                settings.STATION_BORDER_WIDTH
            )
        
        # 绘制拥挤度指示器
        crowd_color = self.get_crowd_color()
        pygame.draw.circle(
            screen,
            crowd_color,
            (self.x, self.y - settings.STATION_RADIUS - 10),
            6
        )
        
        # 绘制站点名称
        font = get_chinese_font(settings.FONT_SIZE)
        text_surface = font.render(self.name, True, settings.BLACK)
        text_rect = text_surface.get_rect(center=(self.x, self.y + settings.STATION_RADIUS + 15))
        screen.blit(text_surface, text_rect)
        
        # 绘制等待乘客数量
        count_font = get_chinese_font(settings.SMALL_FONT_SIZE)
        count_text = f"等待: {len(self.waiting_passengers)}"
        count_surface = count_font.render(count_text, True, settings.DARK_GRAY)
        count_rect = count_surface.get_rect(center=(self.x, self.y + settings.STATION_RADIUS + 30))
        screen.blit(count_surface, count_rect)
        
        # 绘制等待的乘客（简化显示）
        for i, passenger in enumerate(self.waiting_passengers[:10]):  # 最多显示10个
            px = self.x - 40 + (i % 5) * 15
            py = self.y + settings.STATION_RADIUS + 40 + (i // 5) * 12
            passenger.render_at(screen, px, py)
