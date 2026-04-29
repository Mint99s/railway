# -*- coding: utf-8 -*-
"""
列车模型类
"""

import pygame
import math
import os
import sys

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.font_utils import get_chinese_font


class Train:
    """列车类"""
    
    def __init__(self, train_id, start_station, capacity=100, speed=100):
        """
        初始化列车
        
        参数:
            train_id: 列车ID
            start_station: 起始站点
            capacity: 列车容量
            speed: 列车速度（像素/秒）
        """
        self.train_id = train_id
        self.current_station = start_station
        self.capacity = capacity
        self.speed = speed
        
        # 乘客列表
        self.passengers = []
        
        # 位置和移动
        self.x = start_station.x
        self.y = start_station.y
        self.destination_station = start_station.next_station
        self.is_moving = False
        self.is_stopped = True
        
        # 停靠时间
        self.stop_time = 0
        self.max_stop_time = 5  # 秒
        
        # 拥挤度 (0.0 - 1.0)
        self.crowd_level = 0.0
        
        # 方向（顺时针）
        self.direction = 1  # 1: 顺时针, -1: 逆时针
        
        # 加载图片
        self.image = None
        self._load_image()
        
        # 矩形区域（用于点击检测）
        self.rect = pygame.Rect(
            self.x - 30,
            self.y - 10,
            60,
            20
        )
    
    def _load_image(self):
        """加载列车图片"""
        image_path = os.path.join("assets", "train.png")
        if os.path.exists(image_path):
            try:
                original_image = pygame.image.load(image_path).convert_alpha()
                # 调整图片大小
                self.image = pygame.transform.scale(original_image, (60, 20))
            except:
                self.image = None
    
    def update(self, dt, settings):
        """
        更新列车状态
        
        参数:
            dt: 时间增量（秒）
            settings: 游戏设置
        """
        # 更新矩形位置
        self.rect.center = (self.x, self.y)
        
        if self.is_stopped:
            # 列车停靠中
            self.stop_time += dt
            if self.stop_time >= self.max_stop_time:
                # 停靠时间到，准备发车
                self.depart()
            return
        
        if self.is_moving and self.destination_station:
            # 计算到目的地的方向和距离
            dx = self.destination_station.x - self.x
            dy = self.destination_station.y - self.y
            distance = math.sqrt(dx * dx + dy * dy)
            
            if distance > 0:
                # 移动列车
                move_distance = self.speed * dt
                
                if move_distance >= distance:
                    # 到达站点
                    self.x = self.destination_station.x
                    self.y = self.destination_station.y
                    self.arrive()
                else:
                    # 继续移动
                    self.x += (dx / distance) * move_distance
                    self.y += (dy / distance) * move_distance
    
    def depart(self):
        """列车发车"""
        self.is_stopped = False
        self.stop_time = 0
        
        # 设置下一个目的地
        if self.current_station:
            if self.direction > 0:
                self.destination_station = self.current_station.next_station
            else:
                self.destination_station = self.current_station.prev_station
        
        self.is_moving = True
    
    def arrive(self):
        """列车到达站点"""
        self.is_moving = False
        self.is_stopped = True
        self.current_station = self.destination_station
        self.stop_time = 0
    
    def stop(self):
        """紧急停止"""
        self.is_moving = False
        self.is_stopped = True
    
    def is_arrived(self):
        """检查是否到达站点"""
        return self.is_stopped and self.stop_time < 0.1  # 刚刚到达
    
    def add_passenger(self, passenger):
        """
        添加乘客
        
        参数:
            passenger: 乘客对象
        
        返回:
            是否成功添加
        """
        if len(self.passengers) < self.capacity:
            self.passengers.append(passenger)
            self.update_crowd_level()
            return True
        return False
    
    def remove_passenger(self, passenger):
        """
        移除乘客
        
        参数:
            passenger: 乘客对象
        """
        if passenger in self.passengers:
            self.passengers.remove(passenger)
            self.update_crowd_level()
    
    def get_passengers_for_station(self, station):
        """
        获取要在特定站点下车的乘客
        
        参数:
            station: 目标站点
        
        返回:
            乘客列表
        """
        return [p for p in self.passengers if p.destination == station]
    
    def can_accept_passenger(self):
        """检查是否还能接受乘客"""
        return len(self.passengers) < self.capacity
    
    def is_direction_matching(self, destination):
        """
        检查列车方向是否匹配乘客目的地
        
        参数:
            destination: 乘客目的站
        
        返回:
            是否匹配
        """
        if not self.current_station:
            return False
        
        # 简单的方向匹配逻辑
        # 在实际游戏中可能需要更复杂的路径检查
        return True
    
    def update_crowd_level(self):
        """更新拥挤度"""
        self.crowd_level = len(self.passengers) / self.capacity
    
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
    
    def is_clicked(self, pos):
        """
        检查是否被点击
        
        参数:
            pos: 点击位置
        
        返回:
            是否被点击
        """
        return self.rect.collidepoint(pos)
    
    def render(self, screen, settings):
        """
        渲染列车
        
        参数:
            screen: Pygame屏幕对象
            settings: 游戏设置
        """
        # 如果有图片，使用图片渲染
        if self.image:
            # 旋转图片以匹配方向
            if self.direction < 0:
                rotated_image = pygame.transform.flip(self.image, True, False)
            else:
                rotated_image = self.image
            
            image_rect = rotated_image.get_rect(center=(self.x, self.y))
            screen.blit(rotated_image, image_rect)
        else:
            # 绘制列车矩形
            train_rect = pygame.Rect(
                self.x - 30,
                self.y - 10,
                60,
                20
            )
            
            # 列车颜色
            if self.is_moving:
                train_color = settings.BLUE
            else:
                train_color = settings.GRAY
            
            pygame.draw.rect(screen, train_color, train_rect)
            pygame.draw.rect(screen, settings.BLACK, train_rect, 2)
            
            # 绘制车头方向指示
            if self.direction > 0:
                # 向右的箭头
                pygame.draw.polygon(
                    screen,
                    settings.RED,
                    [(self.x + 30, self.y), (self.x + 20, self.y - 5), (self.x + 20, self.y + 5)]
                )
            else:
                # 向左的箭头
                pygame.draw.polygon(
                    screen,
                    settings.RED,
                    [(self.x - 30, self.y), (self.x - 20, self.y - 5), (self.x - 20, self.y + 5)]
                )
        
        # 绘制拥挤度指示器
        crowd_color = self.get_crowd_color()
        pygame.draw.circle(
            screen,
            crowd_color,
            (self.x, self.y - 20),
            5
        )
        
        # 绘制列车ID
        font = pygame.font.Font(None, settings.SMALL_FONT_SIZE)
        text_surface = font.render(self.train_id, True, settings.WHITE)
        text_rect = text_surface.get_rect(center=(self.x, self.y))
        screen.blit(text_surface, text_rect)
        
        # 绘制乘客数量
        count_font = pygame.font.Font(None, settings.SMALL_FONT_SIZE)
        count_text = f"{len(self.passengers)}/{self.capacity}"
        count_surface = count_font.render(count_text, True, settings.BLACK)
        count_rect = count_surface.get_rect(center=(self.x, self.y + 15))
        screen.blit(count_surface, count_rect)
        
        # 如果停靠中，显示停靠时间
        if self.is_stopped and self.stop_time > 0:
            stop_font = get_chinese_font(settings.SMALL_FONT_SIZE)
            stop_text = f"停靠: {self.stop_time:.1f}s"
            stop_surface = stop_font.render(stop_text, True, settings.RED)
            stop_rect = stop_surface.get_rect(center=(self.x, self.y - 25))
            screen.blit(stop_surface, stop_rect)
