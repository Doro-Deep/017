"""
贪吃蛇游戏 - 蛇类
负责蛇的移动、增长、碰撞检测等逻辑
"""

import pygame
from config import (
    BLOCK_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT,
    GREEN, DARK_GREEN, BLACK
)

class Snake:
    """
    蛇类 - 管理蛇的所有行为
    
    属性:
        body: 蛇身体的坐标列表，每个元素是 [x, y]
        direction: 当前移动方向 (1=右, -1=左, 2=上, -2=下)
        x_change: x轴方向的变化量
        y_change: y轴方向的变化量
        head_x: 蛇头的x坐标
        head_y: 蛇头的y坐标
        length: 蛇的长度
    """
    
    def __init__(self):
        """初始化蛇"""
        # 蛇的初始位置（屏幕中心）
        self.head_x = SCREEN_WIDTH // 2
        self.head_y = SCREEN_HEIGHT // 2
        
        # 蛇身体列表，存储每个身体段的坐标 [x, y]
        # 初始时只有蛇头
        self.body = [
            [self.head_x, self.head_y]
        ]
        
        # 方向控制
        # 1=右, -1=左, 2=上, -2=下
        # 使用绝对值不同的数来防止180度转向
        self.direction = 1  # 初始向右移动
        
        # 移动变化量
        self.x_change = BLOCK_SIZE
        self.y_change = 0
        
        # 蛇的长度
        self.length = 1
    
    def move(self):
        """
        移动蛇
        根据当前方向更新蛇头位置，并移动整个身体
        """
        # 更新蛇头位置
        self.head_x += self.x_change
        self.head_y += self.y_change
        
        # 创建新的蛇头
        snake_head = [self.head_x, self.head_y]
        
        # 将新蛇头添加到身体列表末尾
        self.body.append(snake_head)
        
        # 如果蛇的长度没有增加，删除尾部（保持长度不变）
        if len(self.body) > self.length:
            del self.body[0]
    
    def change_direction(self, new_direction):
        """
        改变移动方向
        
        参数:
            new_direction: 新方向 (1=右, -1=左, 2=上, -2=下)
        
        规则:
            - 不能180度转向（如向右时不能直接向左）
            - 通过判断方向绝对值是否不同来实现
        """
        # 检查是否可以转向（不能180度转向）
        # 例如：当前向右(1)，不能直接向左(-1)
        # 当前向上(2)，不能直接向下(-2)
        if abs(new_direction) != abs(self.direction):
            self.direction = new_direction
            
            # 根据方向设置移动变化量
            if new_direction == 1:      # 向右
                self.x_change = BLOCK_SIZE
                self.y_change = 0
            elif new_direction == -1:   # 向左
                self.x_change = -BLOCK_SIZE
                self.y_change = 0
            elif new_direction == 2:    # 向上
                self.x_change = 0
                self.y_change = -BLOCK_SIZE
            elif new_direction == -2:   # 向下
                self.x_change = 0
                self.y_change = BLOCK_SIZE
    
    def grow(self):
        """
        蛇增长
        吃到食物后调用此方法，增加蛇的长度
        """
        self.length += 1
    
    def check_wall_collision(self):
        """
        检测是否撞墙
        
        返回:
            bool: True表示撞墙，False表示没有撞墙
        """
        # 检查蛇头是否超出屏幕边界
        if (self.head_x < 0 or 
            self.head_x >= SCREEN_WIDTH or
            self.head_y < 0 or
            self.head_y >= SCREEN_HEIGHT):
            return True
        return False
    
    def check_self_collision(self):
        """
        检测是否撞到自己
        
        返回:
            bool: True表示撞到自己，False表示没有
        """
        # 检查蛇头是否与身体其他部分重叠
        # 注意：蛇头是body列表的最后一个元素
        # 所以只需要检查蛇头是否与body[:-1]中的任何一段重叠
        for segment in self.body[:-1]:
            if self.head_x == segment[0] and self.head_y == segment[1]:
                return True
        return False
    
    def check_collision_with_point(self, x, y):
        """
        检测蛇是否与某个点碰撞
        
        【预留扩展接口】
        此方法可用于检测任意点是否与蛇身碰撞，
        例如：检测道具位置、检测其他游戏对象与蛇的碰撞等。
        
        参数:
            x: 点的x坐标
            y: 点的y坐标
        
        返回:
            bool: True表示碰撞，False表示没有
        """
        for segment in self.body:
            if segment[0] == x and segment[1] == y:
                return True
        return False
    
    def get_head(self):
        """
        获取蛇头坐标
        
        返回:
            list: [x, y] 蛇头坐标
        """
        return [self.head_x, self.head_y]
    
    def reset(self):
        """
        重置蛇的状态（游戏重新开始时调用）
        
        【预留扩展接口】
        此方法可用于重置现有蛇实例的状态，
        作为"创建新Snake实例"的替代方案。
        
        使用场景：
        - 游戏重新开始时，重置蛇而不是创建新对象
        - 需要保留Snake实例的其他状态时
        """
        self.head_x = SCREEN_WIDTH // 2
        self.head_y = SCREEN_HEIGHT // 2
        
        self.body = [
            [self.head_x, self.head_y]
        ]
        
        self.direction = 1
        self.x_change = BLOCK_SIZE
        self.y_change = 0
        self.length = 1
    
    def draw(self, screen):
        """
        绘制蛇
        
        参数:
            screen: Pygame的屏幕对象
        """
        # 遍历身体的每个部分进行绘制
        for i, segment in enumerate(self.body):
            # 蛇头使用不同的颜色
            if i == len(self.body) - 1:
                # 绘制蛇头（深绿色）
                pygame.draw.rect(
                    screen, 
                    DARK_GREEN, 
                    [segment[0], segment[1], BLOCK_SIZE - 1, BLOCK_SIZE - 1],
                    border_radius=3
                )
                # 蛇头边框
                pygame.draw.rect(
                    screen, 
                    BLACK, 
                    [segment[0], segment[1], BLOCK_SIZE - 1, BLOCK_SIZE - 1],
                    1,
                    border_radius=3
                )
            else:
                # 绘制蛇身（绿色）
                pygame.draw.rect(
                    screen, 
                    GREEN, 
                    [segment[0], segment[1], BLOCK_SIZE - 1, BLOCK_SIZE - 1],
                    border_radius=2
                )
                # 蛇身边框
                pygame.draw.rect(
                    screen, 
                    BLACK, 
                    [segment[0], segment[1], BLOCK_SIZE - 1, BLOCK_SIZE - 1],
                    1,
                    border_radius=2
                )
