"""
贪吃蛇游戏 - 食物类
负责食物的生成、位置管理等
"""

import random
import pygame
from config import (
    BLOCK_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT,
    RED, DARK_RED, WHITE
)

class Food:
    """
    食物类 - 管理食物的所有行为
    
    属性:
        x: 食物的x坐标
        y: 食物的y坐标
    """
    
    def __init__(self, snake_body=None):
        """
        初始化食物
        
        参数:
            snake_body: 蛇的身体坐标列表（用于防止食物生成在蛇身上）
        """
        self.x = 0
        self.y = 0
        self.generate(snake_body)
    
    def generate(self, snake_body=None):
        """
        生成新的食物位置
        
        参数:
            snake_body: 蛇的身体坐标列表
        """
        while True:
            # 生成随机位置，确保对齐到网格
            # round(x / BLOCK_SIZE) * BLOCK_SIZE 确保坐标是 BLOCK_SIZE 的倍数
            self.x = round(random.randrange(0, SCREEN_WIDTH - BLOCK_SIZE) / BLOCK_SIZE) * BLOCK_SIZE
            self.y = round(random.randrange(0, SCREEN_HEIGHT - BLOCK_SIZE) / BLOCK_SIZE) * BLOCK_SIZE
            
            # 如果提供了蛇的身体，检查食物是否生成在蛇身上
            if snake_body is None:
                break
            
            # 检查食物位置是否与蛇身重叠
            collision = False
            for segment in snake_body:
                if self.x == segment[0] and self.y == segment[1]:
                    collision = True
                    break
            
            # 如果没有碰撞，就使用这个位置
            if not collision:
                break
    
    def get_position(self):
        """
        获取食物坐标
        
        返回:
            tuple: (x, y) 食物坐标
        """
        return (self.x, self.y)
    
    def check_collision(self, snake_head):
        """
        检测蛇头是否吃到食物
        
        参数:
            snake_head: 蛇头坐标 [x, y]
        
        返回:
            bool: True表示吃到食物，False表示没有
        """
        return snake_head[0] == self.x and snake_head[1] == self.y
    
    def draw(self, screen):
        """
        绘制食物
        
        参数:
            screen: Pygame的屏幕对象
        """
        # 绘制食物主体（红色圆形）
        pygame.draw.circle(
            screen,
            RED,
            (self.x + BLOCK_SIZE // 2, self.y + BLOCK_SIZE // 2),
            BLOCK_SIZE // 2 - 1
        )
        
        # 绘制食物边框
        pygame.draw.circle(
            screen,
            DARK_RED,
            (self.x + BLOCK_SIZE // 2, self.y + BLOCK_SIZE // 2),
            BLOCK_SIZE // 2 - 1,
            2
        )
        
        # 绘制高光效果
        pygame.draw.circle(
            screen,
            WHITE,
            (self.x + BLOCK_SIZE // 2 - 4, self.y + BLOCK_SIZE // 2 - 4),
            3
        )
