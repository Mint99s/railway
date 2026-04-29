# -*- coding: utf-8 -*-
"""
地铁调度模拟游戏 - 主入口文件
"""

import pygame
import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config.settings import Settings
from models.station import Station
from models.train import Train
from models.passenger import Passenger
from systems.signal_system import SignalSystem
from systems.score_system import ScoreSystem
from ui.game_ui import GameUI


class MetroSimulatorGame:
    """地铁调度模拟游戏主类"""
    
    def __init__(self):
        """初始化游戏"""
        # 初始化Pygame
        pygame.init()
        pygame.font.init()
        
        # 加载配置
        self.settings = Settings()
        
        # 设置窗口
        self.screen = pygame.display.set_mode(
            (self.settings.WINDOW_WIDTH, self.settings.WINDOW_HEIGHT)
        )
        pygame.display.set_caption("地铁调度模拟游戏")
        
        # 时钟
        self.clock = pygame.time.Clock()
        
        # 游戏状态
        self.game_state = "menu"  # menu, playing, paused, game_over
        self.current_level = 1
        self.game_time = 0
        
        # 初始化系统
        self.signal_system = SignalSystem()
        self.score_system = ScoreSystem(self.settings)
        
        # UI系统
        self.game_ui = GameUI(self.screen, self.settings)
        
        # 游戏对象
        self.stations = []
        self.trains = []
        self.passengers = []
        
        # 初始化关卡
        self._init_level()
    
    def _init_level(self):
        """初始化关卡"""
        # 清空现有对象
        self.stations.clear()
        self.trains.clear()
        self.passengers.clear()
        self.signal_system.reset()
        self.score_system.reset()
        self.game_time = 0
        
        # 根据关卡创建站点
        level_config = self.settings.LEVELS.get(self.current_level, self.settings.LEVELS[1])
        
        # 创建站点
        for i, station_config in enumerate(level_config["stations"]):
            station = Station(
                station_id=f"S{i+1}",
                name=station_config["name"],
                x=station_config["x"],
                y=station_config["y"],
                color=station_config["color"],
                max_waiting=self.settings.MAX_WAITING_PASSENGERS
            )
            self.stations.append(station)
        
        # 连接站点（形成环线）
        for i in range(len(self.stations)):
            next_idx = (i + 1) % len(self.stations)
            prev_idx = (i - 1) % len(self.stations)
            self.stations[i].next_station = self.stations[next_idx]
            self.stations[i].prev_station = self.stations[prev_idx]
        
        # 初始化信号系统 - 随机设置一些红灯增加挑战性
        self.signal_system.init_for_stations(self.stations)
        
        # 创建初始列车
        for i in range(level_config["initial_trains"]):
            start_station = self.stations[i % len(self.stations)]
            train = Train(
                train_id=f"T{i+1}",
                start_station=start_station,
                capacity=self.settings.TRAIN_CAPACITY,
                speed=self.settings.TRAIN_SPEED
            )
            self.trains.append(train)
        
        # 重置评分系统
        self.score_system.set_target_score(level_config["target_score"])
        self.score_system.set_max_delay(level_config["max_delay_minutes"])
    
    def run(self):
        """运行游戏主循环"""
        while True:
            self._handle_events()
            
            if self.game_state == "playing":
                self._update()
            
            self._render()
            self.clock.tick(self.settings.FPS)
    
    def _handle_events(self):
        """处理事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self._handle_click(event.pos)
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and self.game_state == "playing":
                    self.game_state = "paused"
                elif event.key == pygame.K_SPACE and self.game_state == "paused":
                    self.game_state = "playing"
                elif event.key == pygame.K_r:
                    self._init_level()
                    self.game_state = "playing"
    
    def _handle_click(self, pos):
        """处理点击事件"""
        if self.game_state == "menu":
            # 检查开始按钮
            if self.game_ui.is_start_button_clicked(pos):
                self.game_state = "playing"
        
        elif self.game_state == "playing":
            # 检查UI按钮
            button_clicked = self.game_ui.handle_click(pos)
            if button_clicked == "pause":
                self.game_state = "paused"
            elif button_clicked == "dispatch":
                self._dispatch_train()
            elif button_clicked == "signal":
                self._toggle_signal()
            
            # 检查列车点击
            for train in self.trains:
                if train.is_clicked(pos):
                    # 可以在这里实现列车选择等功能
                    pass
        
        elif self.game_state == "paused":
            button_clicked = self.game_ui.handle_click(pos)
            if button_clicked == "resume":
                self.game_state = "playing"
            elif button_clicked == "restart":
                self._init_level()
                self.game_state = "playing"
        
        elif self.game_state == "game_over":
            button_clicked = self.game_ui.handle_click(pos)
            if button_clicked == "restart":
                self._init_level()
                self.game_state = "playing"
            elif button_clicked == "menu":
                self.game_state = "menu"
    
    def _dispatch_train(self):
        """调度列车 - 发送新列车"""
        if len(self.trains) < self.settings.MAX_TRAINS:
            start_station = self.stations[0]  # 从第一个站点发车
            train = Train(
                train_id=f"T{len(self.trains)+1}",
                start_station=start_station,
                capacity=self.settings.TRAIN_CAPACITY,
                speed=self.settings.TRAIN_SPEED
            )
            self.trains.append(train)
            self.score_system.add_dispatch_bonus()
    
    def _toggle_signal(self):
        """切换信号"""
        # 这里简化处理，实际应该选择特定信号灯
        self.signal_system.toggle_all_signals()
    
    def _update(self):
        """更新游戏状态"""
        dt = self.clock.get_time() / 1000.0  # 转换为秒
        self.game_time += dt
        
        # 更新列车
        for train in self.trains:
            train.update(dt, self.settings)
            
            # 检查列车到达站点
            if train.is_arrived():
                station = train.current_station
                if station:
                    # 乘客上下车
                    self._handle_passenger_exchange(train, station)
        
        # 检查停靠中的列车是否可以发车
        for train in self.trains:
            if train.is_stopped and train.current_station:
                # 检查是否已经完成停靠
                if train.stop_time >= train.max_stop_time:
                    # 检查信号
                    if self.signal_system.is_signal_green(train, train.current_station):
                        # 信号绿灯，可以发车
                        train.depart()
                    else:
                        # 信号红灯，继续等待并增加延误
                        self.score_system.add_delay_penalty(dt / 60)  # 按秒计算延误
        
        # 生成乘客
        self._generate_passengers(dt)
        
        # 更新乘客
        for passenger in self.passengers[:]:
            passenger.update(dt)
            
            # 检查乘客是否等待太久
            if passenger.wait_time > self.settings.MAX_WAIT_TIME:
                self.score_system.add_passenger_complaint()
                self.passengers.remove(passenger)
        
        # 更新评分系统
        self.score_system.update(dt)
        
        # 检查游戏结束条件
        self._check_game_over()
    
    def _generate_passengers(self, dt):
        """生成乘客"""
        # 根据客流增长速率生成乘客
        for station in self.stations:
            # 简化的客流生成逻辑
            passenger_chance = self.settings.PASSENGER_GROWTH_RATE * dt
            import random
            if random.random() < passenger_chance:
                # 选择一个目的地（不是当前站）
                possible_destinations = [s for s in self.stations if s != station]
                if possible_destinations:
                    destination = random.choice(possible_destinations)
                    passenger = Passenger(
                        start_station=station,
                        destination=destination,
                        max_wait_time=self.settings.MAX_WAIT_TIME
                    )
                    station.add_waiting_passenger(passenger)
                    self.passengers.append(passenger)
                    
                    # 更新站点拥挤度
                    station.update_crowd_level()
    
    def _handle_passenger_exchange(self, train, station):
        """处理乘客上下车"""
        # 乘客下车
        passengers_alighting = train.get_passengers_for_station(station)
        for passenger in passengers_alighting:
            train.remove_passenger(passenger)
            self.score_system.add_passenger_served()
        
        # 乘客上车
        passengers_waiting = station.get_waiting_passengers()
        for passenger in passengers_waiting[:]:
            if train.can_accept_passenger():
                # 检查乘客目的地方向
                if train.is_direction_matching(passenger.destination):
                    train.add_passenger(passenger)
                    station.remove_waiting_passenger(passenger)
                    self.passengers.remove(passenger)
            else:
                # 列车已满，乘客抱怨
                self.score_system.add_crowd_complaint()
                break
        
        # 更新列车拥挤度
        train.update_crowd_level()
    
    def _check_game_over(self):
        """检查游戏结束条件"""
        level_config = self.settings.LEVELS.get(self.current_level, self.settings.LEVELS[1])
        
        # 检查是否达到目标分数
        if self.score_system.get_score() >= level_config["target_score"]:
            # 进入下一关
            self.current_level += 1
            if self.current_level > len(self.settings.LEVELS):
                self.game_state = "game_over"
                self.score_system.set_victory(True)
            else:
                self._init_level()
        
        # 检查是否超过最大延误时间
        if self.score_system.get_total_delay() > level_config["max_delay_minutes"]:
            self.game_state = "game_over"
            self.score_system.set_victory(False)
    
    def _render(self):
        """渲染游戏画面"""
        # 填充背景
        self.screen.fill(self.settings.BACKGROUND_COLOR)
        
        if self.game_state == "menu":
            self.game_ui.render_menu()
        
        else:
            # 渲染线路图
            self._render_route()
            
            # 渲染站点
            for station in self.stations:
                station.render(self.screen, self.settings)
            
            # 渲染信号灯
            self.signal_system.render(self.screen, self.stations)
            
            # 渲染列车
            for train in self.trains:
                train.render(self.screen, self.settings)
            
            # 渲染乘客
            for passenger in self.passengers:
                passenger.render(self.screen)
            
            # 渲染UI
            self.game_ui.render_game_ui(
                self.score_system,
                self.game_state,
                self.current_level,
                self.game_time,
                self.signal_system,
                self.stations
            )
        
        # 更新显示
        pygame.display.flip()
    
    def _render_route(self):
        """渲染线路"""
        # 绘制站点之间的连接
        for i in range(len(self.stations)):
            start_station = self.stations[i]
            end_station = self.stations[(i + 1) % len(self.stations)]
            
            # 绘制线路
            pygame.draw.line(
                self.screen,
                self.settings.ROUTE_COLOR,
                (start_station.x, start_station.y),
                (end_station.x, end_station.y),
                self.settings.ROUTE_WIDTH
            )


if __name__ == "__main__":
    game = MetroSimulatorGame()
    game.run()
