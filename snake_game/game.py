"""
贪吃蛇游戏 - 游戏核心逻辑类
负责游戏的主循环、状态管理、事件处理等
"""

import pygame
from config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, FPS,
    INITIAL_SPEED, SPEED_INCREMENT, SCORE_FOR_SPEED_UP,
    SCORE_PER_FOOD, WHITE
)
from snake import Snake
from food import Food
from ui import UIManager

class Game:
    """
    游戏主类 - 管理整个游戏流程
    
    游戏状态:
        - "menu": 主菜单
        - "playing": 游戏进行中
        - "paused": 游戏暂停
        - "game_over": 游戏结束
    
    属性:
        screen: Pygame屏幕对象
        clock: Pygame时钟对象
        ui_manager: UI管理器
        snake: 蛇对象
        food: 食物对象
        score: 当前分数
        speed: 当前速度
        level: 当前关卡
        game_state: 当前游戏状态
    """
    
    def __init__(self):
        """初始化游戏"""
        # 初始化Pygame
        pygame.init()
        
        # 创建屏幕
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("贪吃蛇 - 多文件版")
        
        # 时钟（用于控制帧率）
        self.clock = pygame.time.Clock()
        
        # UI管理器
        self.ui_manager = UIManager()
        
        # 游戏对象（在start_game中初始化）
        self.snake = None
        self.food = None
        
        # 游戏数据
        self.score = 0
        self.speed = INITIAL_SPEED
        self.level = 1
        
        # 游戏状态
        self.game_state = "menu"  # menu, playing, paused, game_over
        
        # 鼠标状态
        self.mouse_pos = (0, 0)
        self.mouse_click = (False, False, False)
    
    def start_game(self):
        """
        开始新游戏
        初始化蛇、食物、分数等
        """
        # 创建蛇对象
        self.snake = Snake()
        
        # 创建食物对象（传入蛇的身体，确保食物不会生成在蛇身上）
        self.food = Food(self.snake.body)
        
        # 重置分数和速度
        self.score = 0
        self.speed = INITIAL_SPEED
        self.level = 1
        
        # 切换到游戏状态
        self.game_state = "playing"
    
    def restart_game(self):
        """
        重新开始游戏
        """
        self.start_game()
    
    def handle_events(self):
        """
        处理事件（键盘、鼠标、窗口等）
        """
        for event in pygame.event.get():
            # 窗口关闭事件
            if event.type == pygame.QUIT:
                return False
            
            # 键盘按下事件
            elif event.type == pygame.KEYDOWN:
                self._handle_key_down(event)
            
            # 鼠标移动事件
            elif event.type == pygame.MOUSEMOTION:
                self.mouse_pos = pygame.mouse.get_pos()
            
            # 鼠标点击事件
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self.mouse_click = pygame.mouse.get_pressed()
                self._handle_mouse_click()
            
            # 鼠标释放事件
            elif event.type == pygame.MOUSEBUTTONUP:
                self.mouse_click = (False, False, False)
        
        return True
    
    def _handle_key_down(self, event):
        """
        处理键盘按下事件
        
        参数:
            event: Pygame事件对象
        """
        # 游戏进行中的按键处理
        if self.game_state == "playing":
            # 方向键控制蛇的移动
            if event.key == pygame.K_LEFT:
                self.snake.change_direction(-1)  # 向左
            elif event.key == pygame.K_RIGHT:
                self.snake.change_direction(1)   # 向右
            elif event.key == pygame.K_UP:
                self.snake.change_direction(2)   # 向上
            elif event.key == pygame.K_DOWN:
                self.snake.change_direction(-2)  # 向下
            
            # WASD键也可以控制
            elif event.key == pygame.K_a:
                self.snake.change_direction(-1)
            elif event.key == pygame.K_d:
                self.snake.change_direction(1)
            elif event.key == pygame.K_w:
                self.snake.change_direction(2)
            elif event.key == pygame.K_s:
                self.snake.change_direction(-2)
            
            # P键暂停
            elif event.key == pygame.K_p:
                self.game_state = "paused"
            
            # ESC键返回菜单
            elif event.key == pygame.K_ESCAPE:
                self.game_state = "menu"
        
        # 暂停状态的按键处理
        elif self.game_state == "paused":
            # P键继续游戏
            if event.key == pygame.K_p:
                self.game_state = "playing"
            
            # ESC键返回菜单
            elif event.key == pygame.K_ESCAPE:
                self.game_state = "menu"
    
    def _handle_mouse_click(self):
        """
        处理鼠标点击事件
        """
        if self.game_state == "menu":
            action = self.ui_manager.handle_menu_click(self.mouse_pos, self.mouse_click)
            if action == "start":
                self.start_game()
            elif action == "quit":
                pygame.quit()
                exit()
        
        elif self.game_state == "game_over":
            action = self.ui_manager.handle_game_over_click(self.mouse_pos, self.mouse_click)
            if action == "restart":
                self.restart_game()
            elif action == "menu":
                self.game_state = "menu"
        
        elif self.game_state == "paused":
            action = self.ui_manager.handle_pause_click(self.mouse_pos, self.mouse_click)
            if action == "resume":
                self.game_state = "playing"
            elif action == "menu":
                self.game_state = "menu"
    
    def update(self):
        """
        更新游戏逻辑
        """
        if self.game_state == "playing":
            # 移动蛇
            self.snake.move()
            
            # 检测是否吃到食物
            snake_head = self.snake.get_head()
            if self.food.check_collision(snake_head):
                # 蛇增长
                self.snake.grow()
                
                # 增加分数
                self.score += SCORE_PER_FOOD
                
                # 检查是否升级（加速）
                if self.score % SCORE_FOR_SPEED_UP == 0:
                    self.level += 1
                    self.speed += SPEED_INCREMENT
                
                # 生成新的食物（确保不会在蛇身上）
                self.food.generate(self.snake.body)
            
            # 检测撞墙
            if self.snake.check_wall_collision():
                self.game_state = "game_over"
            
            # 检测撞到自己
            if self.snake.check_self_collision():
                self.game_state = "game_over"
    
    def draw(self):
        """
        绘制游戏画面
        """
        if self.game_state == "menu":
            # 绘制主菜单
            self.ui_manager.draw_main_menu(self.screen, self.mouse_pos)
        
        elif self.game_state == "playing":
            # 绘制背景
            self.ui_manager.draw_background(self.screen)
            
            # 绘制食物
            self.food.draw(self.screen)
            
            # 绘制蛇
            self.snake.draw(self.screen)
            
            # 绘制分数和关卡信息
            self.ui_manager.draw_score(self.screen, self.score)
            self.ui_manager.draw_level_info(self.screen, self.level, self.speed)
        
        elif self.game_state == "paused":
            # 先绘制游戏画面
            self.ui_manager.draw_background(self.screen)
            self.food.draw(self.screen)
            self.snake.draw(self.screen)
            self.ui_manager.draw_score(self.screen, self.score)
            self.ui_manager.draw_level_info(self.screen, self.level, self.speed)
            
            # 绘制暂停菜单
            self.ui_manager.draw_pause_menu(self.screen, self.mouse_pos)
        
        elif self.game_state == "game_over":
            # 先绘制游戏画面
            self.ui_manager.draw_background(self.screen)
            self.food.draw(self.screen)
            self.snake.draw(self.screen)
            
            # 绘制游戏结束界面
            self.ui_manager.draw_game_over(self.screen, self.score, self.mouse_pos)
        
        # 更新显示
        pygame.display.flip()
    
    def run(self):
        """
        游戏主循环
        """
        running = True
        
        while running:
            # 处理事件
            running = self.handle_events()
            
            # 更新游戏逻辑
            self.update()
            
            # 绘制画面
            self.draw()
            
            # 控制帧率
            self.clock.tick(self.speed if self.game_state == "playing" else FPS)
        
        # 退出游戏
        pygame.quit()
