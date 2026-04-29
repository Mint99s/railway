# -*- coding: utf-8 -*-
"""
游戏UI界面
"""

import pygame
import os


class GameUI:
    """游戏UI类"""
    
    def __init__(self, screen, settings):
        """
        初始化游戏UI
        
        参数:
            screen: Pygame屏幕对象
            settings: 游戏设置
        """
        self.screen = screen
        self.settings = settings
        
        # 按钮列表
        self.buttons = []
        
        # 加载按钮图片
        self.button_image = None
        self._load_button_image()
        
        # 初始化字体
        self._init_fonts()
    
    def _init_fonts(self):
        """初始化字体"""
        try:
            # 尝试使用系统中文字体
            self.title_font = pygame.font.Font("C:/Windows/Fonts/simhei.ttf", 48)
            self.large_font = pygame.font.Font("C:/Windows/Fonts/simhei.ttf", 32)
            self.medium_font = pygame.font.Font("C:/Windows/Fonts/simhei.ttf", 24)
            self.small_font = pygame.font.Font("C:/Windows/Fonts/simhei.ttf", 16)
        except:
            # 如果失败，使用默认字体
            self.title_font = pygame.font.Font(None, 48)
            self.large_font = pygame.font.Font(None, 32)
            self.medium_font = pygame.font.Font(None, 24)
            self.small_font = pygame.font.Font(None, 16)
    
    def _load_button_image(self):
        """加载按钮图片"""
        button_path = os.path.join("assets", "button.png")
        if os.path.exists(button_path):
            try:
                original = pygame.image.load(button_path).convert_alpha()
                self.button_image = pygame.transform.scale(
                    original,
                    (self.settings.BUTTON_WIDTH, self.settings.BUTTON_HEIGHT)
                )
            except:
                self.button_image = None
    
    def create_button(self, x, y, text, action):
        """
        创建按钮
        
        参数:
            x: X坐标
            y: Y坐标
            text: 按钮文本
            action: 按钮动作标识符
        
        返回:
            按钮字典
        """
        button = {
            "rect": pygame.Rect(x, y, self.settings.BUTTON_WIDTH, self.settings.BUTTON_HEIGHT),
            "text": text,
            "action": action,
            "hovered": False
        }
        self.buttons.append(button)
        return button
    
    def clear_buttons(self):
        """清除所有按钮"""
        self.buttons.clear()
    
    def is_start_button_clicked(self, pos):
        """
        检查开始按钮是否被点击（菜单界面）
        
        参数:
            pos: 点击位置
        
        返回:
            是否被点击
        """
        # 菜单界面的开始按钮
        start_rect = pygame.Rect(
            (self.settings.WINDOW_WIDTH - self.settings.BUTTON_WIDTH) // 2,
            self.settings.WINDOW_HEIGHT // 2,
            self.settings.BUTTON_WIDTH,
            self.settings.BUTTON_HEIGHT
        )
        return start_rect.collidepoint(pos)
    
    def handle_click(self, pos):
        """
        处理点击事件
        
        参数:
            pos: 点击位置
        
        返回:
            被点击按钮的动作，如果没有则返回None
        """
        for button in self.buttons:
            if button["rect"].collidepoint(pos):
                return button["action"]
        return None
    
    def render_button(self, button):
        """
        渲染单个按钮
        
        参数:
            button: 按钮字典
        """
        rect = button["rect"]
        
        # 按钮颜色
        if button["hovered"]:
            color = self.settings.BUTTON_HOVER_COLOR
        else:
            color = self.settings.BUTTON_COLOR
        
        # 渲染按钮
        if self.button_image:
            # 使用图片
            image_rect = self.button_image.get_rect(center=rect.center)
            self.screen.blit(self.button_image, image_rect)
        else:
            # 使用矩形
            pygame.draw.rect(self.screen, color, rect)
            pygame.draw.rect(self.screen, self.settings.BLACK, rect, 2)
        
        # 渲染按钮文本
        text_surface = self.medium_font.render(
            button["text"],
            True,
            self.settings.BUTTON_TEXT_COLOR
        )
        text_rect = text_surface.get_rect(center=rect.center)
        self.screen.blit(text_surface, text_rect)
    
    def render_menu(self):
        """渲染菜单界面"""
        self.clear_buttons()
        
        # 背景
        self.screen.fill(self.settings.BACKGROUND_COLOR)
        
        # 标题
        title_text = "地铁调度模拟游戏"
        title_surface = self.title_font.render(title_text, True, self.settings.DARK_GRAY)
        title_rect = title_surface.get_rect(
            center=(self.settings.WINDOW_WIDTH // 2, self.settings.WINDOW_HEIGHT // 4)
        )
        self.screen.blit(title_surface, title_rect)
        
        # 副标题
        subtitle_text = "管理地铁线路，服务乘客，获得高分！"
        subtitle_surface = self.medium_font.render(subtitle_text, True, self.settings.GRAY)
        subtitle_rect = subtitle_surface.get_rect(
            center=(self.settings.WINDOW_WIDTH // 2, self.settings.WINDOW_HEIGHT // 4 + 60)
        )
        self.screen.blit(subtitle_surface, subtitle_rect)
        
        # 开始按钮
        start_rect = pygame.Rect(
            (self.settings.WINDOW_WIDTH - self.settings.BUTTON_WIDTH) // 2,
            self.settings.WINDOW_HEIGHT // 2,
            self.settings.BUTTON_WIDTH,
            self.settings.BUTTON_HEIGHT
        )
        
        # 渲染按钮
        if self.button_image:
            image_rect = self.button_image.get_rect(center=start_rect.center)
            self.screen.blit(self.button_image, image_rect)
        else:
            pygame.draw.rect(self.screen, self.settings.BUTTON_COLOR, start_rect)
            pygame.draw.rect(self.screen, self.settings.BLACK, start_rect, 2)
        
        # 按钮文本
        start_text = self.large_font.render("开始游戏", True, self.settings.WHITE)
        start_text_rect = start_text.get_rect(center=start_rect.center)
        self.screen.blit(start_text, start_text_rect)
        
        # 操作提示
        tips = [
            "空格键: 暂停/继续",
            "点击按钮: 发车/切换信号",
            "目标: 在时间内达到目标分数"
        ]
        
        for i, tip in enumerate(tips):
            tip_surface = self.small_font.render(tip, True, self.settings.DARK_GRAY)
            tip_rect = tip_surface.get_rect(
                center=(self.settings.WINDOW_WIDTH // 2, self.settings.WINDOW_HEIGHT * 3 // 4 + i * 25)
            )
            self.screen.blit(tip_surface, tip_rect)
    
    def render_game_ui(self, score_system, game_state, current_level, game_time):
        """
        渲染游戏UI
        
        参数:
            score_system: 评分系统
            game_state: 游戏状态
            current_level: 当前关卡
            game_time: 游戏时间（秒）
        """
        self.clear_buttons()
        
        # 顶部信息栏
        self._render_top_bar(score_system, current_level, game_time)
        
        # 根据游戏状态渲染不同内容
        if game_state == "paused":
            self._render_pause_overlay()
        elif game_state == "game_over":
            self._render_game_over_overlay(score_system)
        else:
            # 游戏控制按钮
            self._render_control_buttons()
    
    def _render_top_bar(self, score_system, current_level, game_time):
        """
        渲染顶部信息栏
        
        参数:
            score_system: 评分系统
            current_level: 当前关卡
            game_time: 游戏时间
        """
        # 背景
        bar_height = 80
        bar_rect = pygame.Rect(0, 0, self.settings.WINDOW_WIDTH, bar_height)
        pygame.draw.rect(self.screen, self.settings.DARK_GRAY, bar_rect)
        pygame.draw.line(
            self.screen,
            self.settings.BLACK,
            (0, bar_height),
            (self.settings.WINDOW_WIDTH, bar_height),
            2
        )
        
        # 关卡信息
        level_text = f"关卡 {current_level}"
        level_surface = self.large_font.render(level_text, True, self.settings.WHITE)
        self.screen.blit(level_surface, (20, 10))
        
        # 游戏时间
        minutes = int(game_time // 60)
        seconds = int(game_time % 60)
        time_text = f"时间: {minutes:02d}:{seconds:02d}"
        time_surface = self.medium_font.render(time_text, True, self.settings.WHITE)
        self.screen.blit(time_surface, (20, 45))
        
        # 分数
        score_text = f"分数: {score_system.get_score()}"
        score_surface = self.large_font.render(score_text, True, self.settings.GREEN)
        self.screen.blit(score_surface, (250, 10))
        
        # 目标分数
        target_text = f"目标: {score_system.get_target_score()}"
        target_surface = self.medium_font.render(target_text, True, self.settings.YELLOW)
        self.screen.blit(target_surface, (250, 45))
        
        # 进度条
        progress_width = 200
        progress_height = 20
        progress_x = 450
        progress_y = 25
        
        # 进度条背景
        pygame.draw.rect(
            self.screen,
            self.settings.GRAY,
            (progress_x, progress_y, progress_width, progress_height)
        )
        
        # 进度条填充
        progress_percentage = score_system.get_progress_percentage()
        fill_width = int(progress_width * progress_percentage)
        pygame.draw.rect(
            self.screen,
            score_system.get_rating_color(),
            (progress_x, progress_y, fill_width, progress_height)
        )
        
        # 进度条边框
        pygame.draw.rect(
            self.screen,
            self.settings.BLACK,
            (progress_x, progress_y, progress_width, progress_height),
            2
        )
        
        # 延误时间
        delay_text = f"延误: {score_system.get_total_delay()}分钟"
        delay_percentage = score_system.get_delay_percentage()
        
        if delay_percentage > 0.8:
            delay_color = self.settings.RED
        elif delay_percentage > 0.5:
            delay_color = self.settings.YELLOW
        else:
            delay_color = self.settings.WHITE
        
        delay_surface = self.medium_font.render(delay_text, True, delay_color)
        self.screen.blit(delay_surface, (700, 25))
        
        # 评级
        rating_text = f"评级: {score_system.get_rating()}"
        rating_surface = self.large_font.render(rating_text, True, score_system.get_rating_color())
        self.screen.blit(rating_surface, (900, 10))
        
        # 已服务乘客
        served_text = f"已服务: {score_system.get_passengers_served()}人"
        served_surface = self.medium_font.render(served_text, True, self.settings.WHITE)
        self.screen.blit(served_surface, (900, 45))
    
    def _render_control_buttons(self):
        """渲染控制按钮"""
        # 暂停按钮
        pause_button = self.create_button(
            self.settings.WINDOW_WIDTH - 170,
            self.settings.WINDOW_HEIGHT - 60,
            "暂停 (空格)",
            "pause"
        )
        self.render_button(pause_button)
        
        # 发车按钮
        dispatch_button = self.create_button(
            self.settings.WINDOW_WIDTH - 340,
            self.settings.WINDOW_HEIGHT - 60,
            "发车",
            "dispatch"
        )
        self.render_button(dispatch_button)
        
        # 信号按钮
        signal_button = self.create_button(
            self.settings.WINDOW_WIDTH - 510,
            self.settings.WINDOW_HEIGHT - 60,
            "切换信号",
            "signal"
        )
        self.render_button(signal_button)
    
    def _render_pause_overlay(self):
        """渲染暂停覆盖层"""
        # 半透明覆盖
        overlay = pygame.Surface(
            (self.settings.WINDOW_WIDTH, self.settings.WINDOW_HEIGHT)
        )
        overlay.set_alpha(128)
        overlay.fill(self.settings.BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # 暂停文本
        pause_text = "游戏暂停"
        pause_surface = self.title_font.render(pause_text, True, self.settings.WHITE)
        pause_rect = pause_surface.get_rect(
            center=(self.settings.WINDOW_WIDTH // 2, self.settings.WINDOW_HEIGHT // 3)
        )
        self.screen.blit(pause_surface, pause_rect)
        
        # 继续按钮
        resume_button = self.create_button(
            (self.settings.WINDOW_WIDTH - self.settings.BUTTON_WIDTH) // 2,
            self.settings.WINDOW_HEIGHT // 2,
            "继续游戏",
            "resume"
        )
        self.render_button(resume_button)
        
        # 重新开始按钮
        restart_button = self.create_button(
            (self.settings.WINDOW_WIDTH - self.settings.BUTTON_WIDTH) // 2,
            self.settings.WINDOW_HEIGHT // 2 + 60,
            "重新开始",
            "restart"
        )
        self.render_button(restart_button)
    
    def _render_game_over_overlay(self, score_system):
        """
        渲染游戏结束覆盖层
        
        参数:
            score_system: 评分系统
        """
        # 半透明覆盖
        overlay = pygame.Surface(
            (self.settings.WINDOW_WIDTH, self.settings.WINDOW_HEIGHT)
        )
        overlay.set_alpha(192)
        overlay.fill(self.settings.BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # 标题
        if score_system.is_victory:
            title_text = "恭喜通关！"
            title_color = self.settings.GREEN
        else:
            title_text = "游戏结束"
            title_color = self.settings.RED
        
        title_surface = self.title_font.render(title_text, True, title_color)
        title_rect = title_surface.get_rect(
            center=(self.settings.WINDOW_WIDTH // 2, self.settings.WINDOW_HEIGHT // 5)
        )
        self.screen.blit(title_surface, title_rect)
        
        # 最终分数
        final_score_text = f"最终分数: {score_system.get_score()}"
        final_score_surface = self.large_font.render(final_score_text, True, self.settings.WHITE)
        final_score_rect = final_score_surface.get_rect(
            center=(self.settings.WINDOW_WIDTH // 2, self.settings.WINDOW_HEIGHT // 4 + 20)
        )
        self.screen.blit(final_score_surface, final_score_rect)
        
        # 最终评级
        rating_text = f"最终评级: {score_system.get_rating()}"
        rating_surface = self.large_font.render(rating_text, True, score_system.get_rating_color())
        rating_rect = rating_surface.get_rect(
            center=(self.settings.WINDOW_WIDTH // 2, self.settings.WINDOW_HEIGHT // 4 + 60)
        )
        self.screen.blit(rating_surface, rating_rect)
        
        # 统计信息
        stats = [
            f"已服务乘客: {score_system.get_passengers_served()}人",
            f"总延误时间: {score_system.get_total_delay()}分钟",
            f"乘客抱怨: {score_system.get_complaints()}次",
            f"拥挤抱怨: {score_system.get_crowd_complaints()}次",
            f"发车奖励: {score_system.get_dispatch_bonuses()}次"
        ]
        
        for i, stat in enumerate(stats):
            stat_surface = self.medium_font.render(stat, True, self.settings.WHITE)
            stat_rect = stat_surface.get_rect(
                center=(self.settings.WINDOW_WIDTH // 2, self.settings.WINDOW_HEIGHT // 2 + i * 30)
            )
            self.screen.blit(stat_surface, stat_rect)
        
        # 重新开始按钮
        restart_button = self.create_button(
            (self.settings.WINDOW_WIDTH - self.settings.BUTTON_WIDTH) // 2 - 100,
            self.settings.WINDOW_HEIGHT * 3 // 4,
            "重新开始",
            "restart"
        )
        self.render_button(restart_button)
        
        # 返回菜单按钮
        menu_button = self.create_button(
            (self.settings.WINDOW_WIDTH - self.settings.BUTTON_WIDTH) // 2 + 100,
            self.settings.WINDOW_HEIGHT * 3 // 4,
            "返回菜单",
            "menu"
        )
        self.render_button(menu_button)
