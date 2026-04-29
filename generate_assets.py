# -*- coding: utf-8 -*-
"""
素材生成脚本
使用PIL库生成游戏所需的所有PNG素材
"""

import os
from PIL import Image, ImageDraw, ImageFont


def create_station_image():
    """创建站点图片"""
    size = (50, 50)
    image = Image.new("RGBA", size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(image)
    
    # 绘制圆形站点
    center = (25, 25)
    radius = 20
    
    # 外圈
    draw.ellipse(
        [center[0]-radius, center[1]-radius, center[0]+radius, center[1]+radius],
        fill=(100, 150, 200),
        outline=(50, 100, 150),
        width=3
    )
    
    # 内圈
    inner_radius = 12
    draw.ellipse(
        [center[0]-inner_radius, center[1]-inner_radius, center[0]+inner_radius, center[1]+inner_radius],
        fill=(200, 220, 240),
        outline=(150, 180, 210),
        width=2
    )
    
    # 站点标记
    draw.ellipse(
        [center[0]-5, center[1]-5, center[0]+5, center[1]+5],
        fill=(50, 100, 150)
    )
    
    return image


def create_train_image():
    """创建列车图片"""
    size = (60, 20)
    image = Image.new("RGBA", size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(image)
    
    # 列车主体
    train_color = (70, 130, 180)
    outline_color = (40, 80, 120)
    
    # 车身
    draw.rectangle([5, 3, 55, 17], fill=train_color, outline=outline_color, width=2)
    
    # 车窗
    window_color = (200, 230, 255)
    window_outline = (150, 180, 200)
    
    # 左侧车窗
    draw.rectangle([10, 6, 25, 14], fill=window_color, outline=window_outline, width=1)
    
    # 中间车窗
    draw.rectangle([27, 6, 42, 14], fill=window_color, outline=window_outline, width=1)
    
    # 右侧车窗
    draw.rectangle([44, 6, 52, 14], fill=window_color, outline=window_outline, width=1)
    
    # 车头指示灯（右侧）
    draw.rectangle([55, 8, 58, 12], fill=(255, 200, 0), outline=(200, 150, 0), width=1)
    
    # 车尾指示灯（左侧）
    draw.rectangle([2, 8, 5, 12], fill=(255, 50, 50), outline=(200, 0, 0), width=1)
    
    return image


def create_passenger_image():
    """创建乘客图片"""
    size = (10, 12)
    image = Image.new("RGBA", size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(image)
    
    # 头部
    head_color = (255, 220, 180)
    draw.ellipse([3, 0, 7, 4], fill=head_color, outline=(200, 170, 140), width=1)
    
    # 身体
    body_color = (100, 150, 200)
    draw.rectangle([3, 4, 7, 10], fill=body_color, outline=(70, 120, 170), width=1)
    
    # 腿
    leg_color = (70, 70, 100)
    draw.rectangle([3, 10, 5, 12], fill=leg_color)
    draw.rectangle([5, 10, 7, 12], fill=leg_color)
    
    return image


def create_signal_green_image():
    """创建绿灯信号灯图片"""
    size = (20, 20)
    image = Image.new("RGBA", size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(image)
    
    # 外框
    draw.rectangle([2, 2, 18, 18], fill=(50, 50, 50), outline=(30, 30, 30), width=2)
    
    # 绿灯（亮）
    draw.ellipse([5, 5, 15, 15], fill=(0, 255, 0), outline=(0, 200, 0), width=2)
    
    # 光晕效果
    draw.ellipse([7, 7, 13, 13], fill=(100, 255, 100))
    
    return image


def create_signal_red_image():
    """创建红灯信号灯图片"""
    size = (20, 20)
    image = Image.new("RGBA", size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(image)
    
    # 外框
    draw.rectangle([2, 2, 18, 18], fill=(50, 50, 50), outline=(30, 30, 30), width=2)
    
    # 红灯（亮）
    draw.ellipse([5, 5, 15, 15], fill=(255, 0, 0), outline=(200, 0, 0), width=2)
    
    # 光晕效果
    draw.ellipse([7, 7, 13, 13], fill=(255, 100, 100))
    
    return image


def create_button_image():
    """创建按钮图片"""
    size = (150, 40)
    image = Image.new("RGBA", size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(image)
    
    # 按钮主体颜色
    button_color = (70, 130, 180)
    highlight_color = (100, 160, 210)
    shadow_color = (40, 100, 150)
    outline_color = (30, 80, 120)
    
    # 绘制有立体感的按钮
    # 主体
    draw.rectangle([2, 2, 148, 38], fill=button_color, outline=outline_color, width=2)
    
    # 顶部高光
    draw.rectangle([4, 4, 146, 10], fill=highlight_color)
    
    # 底部阴影
    draw.rectangle([4, 30, 146, 36], fill=shadow_color)
    
    # 圆角效果（模拟）
    draw.ellipse([2, 2, 10, 10], fill=highlight_color)
    draw.ellipse([140, 2, 148, 10], fill=highlight_color)
    draw.ellipse([2, 30, 10, 38], fill=shadow_color)
    draw.ellipse([140, 30, 148, 38], fill=shadow_color)
    
    return image


def create_route_map_background():
    """创建线路图背景（可选）"""
    size = (1200, 800)
    image = Image.new("RGB", size, (240, 240, 245))
    draw = ImageDraw.Draw(image)
    
    # 添加网格线
    grid_color = (220, 220, 230)
    for x in range(0, 1200, 50):
        draw.line([(x, 0), (x, 800)], fill=grid_color, width=1)
    for y in range(0, 800, 50):
        draw.line([(0, y), (1200, y)], fill=grid_color, width=1)
    
    return image


def main():
    """主函数"""
    # 创建assets目录
    assets_dir = "assets"
    if not os.path.exists(assets_dir):
        os.makedirs(assets_dir)
        print(f"创建目录: {assets_dir}")
    
    # 生成并保存所有素材
    print("正在生成素材...")
    
    # 站点图片
    station_image = create_station_image()
    station_path = os.path.join(assets_dir, "station.png")
    station_image.save(station_path, "PNG")
    print(f"已保存: {station_path}")
    
    # 列车图片
    train_image = create_train_image()
    train_path = os.path.join(assets_dir, "train.png")
    train_image.save(train_path, "PNG")
    print(f"已保存: {train_path}")
    
    # 乘客图片
    passenger_image = create_passenger_image()
    passenger_path = os.path.join(assets_dir, "passenger.png")
    passenger_image.save(passenger_path, "PNG")
    print(f"已保存: {passenger_path}")
    
    # 绿灯图片
    green_image = create_signal_green_image()
    green_path = os.path.join(assets_dir, "signal_green.png")
    green_image.save(green_path, "PNG")
    print(f"已保存: {green_path}")
    
    # 红灯图片
    red_image = create_signal_red_image()
    red_path = os.path.join(assets_dir, "signal_red.png")
    red_image.save(red_path, "PNG")
    print(f"已保存: {red_path}")
    
    # 按钮图片
    button_image = create_button_image()
    button_path = os.path.join(assets_dir, "button.png")
    button_image.save(button_path, "PNG")
    print(f"已保存: {button_path}")
    
    # 线路图背景（可选，作为示例）
    # route_map = create_route_map_background()
    # route_map_path = os.path.join(assets_dir, "route_map.png")
    # route_map.save(route_map_path, "PNG")
    # print(f"已保存: {route_map_path}")
    
    print("\n所有素材生成完成！")
    print(f"素材保存在: {os.path.abspath(assets_dir)}")


if __name__ == "__main__":
    main()
