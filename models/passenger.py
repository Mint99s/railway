# -*- coding: utf-8 -*-
"""
乘客模型类
"""

import pygame
import os


class Passenger:
    """乘客类"""
    
    def __init__(self, start_station, destination, max_wait_time=120):
        """
        初始化乘客
        
        参数:
            start_station: 起始站点
            destination: 目的站点
            max_wait_time: 最大等待时间（秒）
        """
        self.start_station = start_station
        self.destination = destination
        self.max_wait_time = max_wait_time
        
        # 等待时间
        self.wait_time = 0
        
        # 位置（相对于站点）
        self.x = start_station.x
        self.y = start_station.y
        
        # 状态：waiting, in_train, arrived
        self.state = "waiting"
        
        # 随机颜色
        import random
        self.color = (
            random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255)
        )
        
        # 加载图片
        self.image = None
        self._load_image()
    
    def _load_image(self):
        """加载乘客图片"""
        image_path = os.path.join("assets", "passenger.png")
        if os.path.exists(image_path):
            try:
                original_image = pygame.image.load(image_path).convert_alpha()
                # 调整图片大小
                self.image = pygame.transform.scale(original_image, (10, 12))
            except:
                self.image = None
    
    def update(self, dt):
        """
        更新乘客状态
        
        参数:
            dt: 时间增量（秒）
        """
        if self.state == "waiting":
            self.wait_time += dt
    
    def get_waiting_percentage(self):
        """
        获取等待时间百分比
        
        返回:
            0.0 - 1.0 的百分比
        """
        return min(self.wait_time / self.max_wait_time, 1.0)
    
    def get_urgency_color(self):
        """
        根据等待时间获取紧急程度颜色
        
        返回:
            颜色元组
        """
        percentage = self.get_waiting_percentage()
        if percentage < 0.3:
            return (0, 255, 0)  # 绿色 - 耐心
        elif percentage < 0.6:
            return (255, 255, 0)  # 黄色 - 有些着急
        elif percentage < 0.9:
            return (255, 165, 0)  # 橙色 - 很着急
        else:
            return (255, 0, 0)  # 红色 - 即将抱怨
    
    def render(self, screen):
        """
        渲染乘客（在站点等待时）
        
        参数:
            screen: Pygame屏幕对象
        """
        # 乘客太小，通常在站点中一起渲染
        # 这个方法可以用于特殊渲染需求
        pass
    
    def render_at(self, screen, x, y):
        """
        在指定位置渲染乘客
        
        参数:
            screen: Pygame屏幕对象
            x: X坐标
            y: Y坐标
        """
        # 如果有图片，使用图片渲染
        if self.image:
            image_rect = self.image.get_rect(center=(x, y))
            screen.blit(self.image, image_rect)
        else:
            # 绘制乘客圆形
            pygame.draw.circle(
                screen,
                self.get_urgency_color(),
                (x, y),
                4
            )
            pygame.draw.circle(
                screen,
                (0, 0, 0),
                (x, y),
                4,
                1
            )
    
    def render_on_train(self, screen, train_x, train_y, index):
        """
        在列车上渲染乘客
        
        参数:
            screen: Pygame屏幕对象
            train_x: 列车X坐标
            train_y: 列车Y坐标
            index: 乘客在列车中的索引
        """
        # 在列车内部显示乘客（简化显示）
        # 可以根据拥挤程度调整显示密度
        pass
