# -*- coding: utf-8 -*-
"""
字体工具模块
提供统一的中文字体支持
"""

import pygame
import os


# 全局字体缓存
_font_cache = {}


def get_chinese_font(size):
    """
    获取支持中文的字体
    
    参数:
        size: 字体大小
    
    返回:
        字体对象
    """
    global _font_cache
    
    # 检查缓存
    if size in _font_cache:
        return _font_cache[size]
    
    # 尝试多种中文字体
    font_names = [
        "simhei", "msyh", "simsun", "microsoftyahei",
        "SimHei", "Microsoft YaHei", "SimSun",
        "DengXian", "FangSong", "KaiTi"
    ]
    
    font_paths = [
        "C:/Windows/Fonts/simhei.ttf",
        "C:/Windows/Fonts/msyh.ttc",
        "C:/Windows/Fonts/simsun.ttc",
        "C:/Windows/Fonts/msyhbd.ttc",
        "C:/Windows/Fonts/simkai.ttf",
        "C:/Windows/Fonts/simfang.ttf",
        "C:/Windows/Fonts/Deng.ttf",
    ]
    
    font = None
    
    # 方法1: 尝试SysFont
    for font_name in font_names:
        try:
            font = pygame.font.SysFont(font_name, size)
            # 测试字体是否能渲染中文
            test_surface = font.render("测试地铁", True, (0, 0, 0))
            if test_surface.get_width() > 20:
                _font_cache[size] = font
                print(f"成功加载字体: {font_name} (大小: {size})")
                return font
        except:
            continue
    
    # 方法2: 尝试直接加载字体文件
    if font is None:
        for font_path in font_paths:
            if os.path.exists(font_path):
                try:
                    font = pygame.font.Font(font_path, size)
                    _font_cache[size] = font
                    print(f"成功加载字体文件: {font_path} (大小: {size})")
                    return font
                except:
                    continue
    
    # 方法3: 使用默认字体（可能无法显示中文）
    if font is None:
        print(f"警告: 未找到中文字体，使用默认字体 (大小: {size})，中文可能显示为乱码")
        font = pygame.font.Font(None, size)
        _font_cache[size] = font
    
    return font


def clear_font_cache():
    """清除字体缓存"""
    global _font_cache
    _font_cache.clear()
