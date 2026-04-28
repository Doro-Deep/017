"""
贪吃蛇游戏 - 配置文件
存放所有游戏常量和配置参数
"""

import pygame

pygame.init()

# ==================== 屏幕配置 ====================
SCREEN_WIDTH = 800          # 屏幕宽度
SCREEN_HEIGHT = 600         # 屏幕高度
BLOCK_SIZE = 20              # 蛇和食物的方块大小

# ==================== 速度配置 ====================
INITIAL_SPEED = 10           # 初始速度
SPEED_INCREMENT = 2          # 每次升级速度增加量
SCORE_FOR_SPEED_UP = 50      # 每得多少分加速一次

# ==================== 颜色配置 ====================
WHITE = (255, 255, 255)     # 白色
BLACK = (0, 0, 0)            # 黑色
GREEN = (0, 255, 0)          # 绿色（蛇身）
DARK_GREEN = (0, 150, 0)     # 深绿色（蛇头）
RED = (255, 0, 0)            # 红色（食物）
DARK_RED = (200, 0, 0)       # 深红色
YELLOW = (255, 255, 0)       # 黄色
BLUE = (0, 0, 255)           # 蓝色
GRAY = (128, 128, 128)       # 灰色
DARK_GRAY = (64, 64, 64)     # 深灰色
LIGHT_BLUE = (100, 149, 237) # 浅蓝色

# ==================== 分数配置 ====================
SCORE_PER_FOOD = 10          # 每个食物的分数

# ==================== 字体配置 ====================
# 加载系统字体
title_font = pygame.font.SysFont('simhei', 60, bold=True)    # 标题字体
menu_font = pygame.font.SysFont('simhei', 35)                 # 菜单字体
score_font = pygame.font.SysFont('simhei', 28, bold=True)    # 分数字体
game_over_font = pygame.font.SysFont('simhei', 50, bold=True) # 游戏结束字体
button_font = pygame.font.SysFont('simhei', 30)               # 按钮字体
