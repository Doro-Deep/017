"""
贪吃蛇游戏 - UI界面管理类
负责所有界面元素的绘制：按钮、分数、菜单等
"""

import pygame
from config import (
    SCREEN_WIDTH, SCREEN_HEIGHT,
    WHITE, BLACK, GREEN, RED, BLUE, GRAY, DARK_GRAY, YELLOW, LIGHT_BLUE,
    title_font, menu_font, score_font, game_over_font, button_font
)

class Button:
    """
    按钮类 - 可交互的按钮组件
    
    属性:
        rect: 按钮的矩形区域
        text: 按钮显示的文本
        color: 按钮正常颜色
        hover_color: 鼠标悬停时的颜色
        text_color: 文本颜色
        is_hovered: 是否被鼠标悬停
    """
    
    def __init__(self, x, y, width, height, text, color, hover_color, text_color=WHITE):
        """
        初始化按钮
        
        参数:
            x, y: 按钮左上角坐标
            width, height: 按钮宽高
            text: 按钮文本
            color: 正常颜色
            hover_color: 悬停颜色
            text_color: 文本颜色
        """
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.text_color = text_color
        self.is_hovered = False
    
    def draw(self, screen):
        """
        绘制按钮
        
        参数:
            screen: Pygame屏幕对象
        """
        # 根据是否悬停选择颜色
        color = self.hover_color if self.is_hovered else self.color
        
        # 绘制按钮背景（圆角矩形）
        pygame.draw.rect(screen, color, self.rect, border_radius=10)
        
        # 绘制按钮边框
        pygame.draw.rect(screen, WHITE, self.rect, 2, border_radius=10)
        
        # 绘制按钮文本
        text_surface = button_font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)
    
    def check_hover(self, mouse_pos):
        """
        检查鼠标是否悬停在按钮上
        
        参数:
            mouse_pos: 鼠标位置 (x, y)
        """
        self.is_hovered = self.rect.collidepoint(mouse_pos)
    
    def is_clicked(self, mouse_pos, mouse_click):
        """
        检查按钮是否被点击
        
        参数:
            mouse_pos: 鼠标位置
            mouse_click: 鼠标点击状态 (left, middle, right)
        
        返回:
            bool: True表示被点击
        """
        return self.rect.collidepoint(mouse_pos) and mouse_click[0]


class UIManager:
    """
    UI管理器 - 管理所有界面元素
    
    负责绘制：
    - 背景
    - 分数显示
    - 主菜单
    - 游戏结束界面
    - 暂停界面
    """
    
    def __init__(self):
        """初始化UI管理器"""
        # 创建按钮
        self._create_buttons()
    
    def _create_buttons(self):
        """创建所有按钮"""
        button_width = 200
        button_height = 60
        center_x = SCREEN_WIDTH // 2 - button_width // 2
        
        # 主菜单按钮
        self.start_button = Button(
            center_x, 250, button_width, button_height,
            "开始游戏", GREEN, (0, 200, 0)
        )
        
        self.quit_button = Button(
            center_x, 350, button_width, button_height,
            "退出游戏", DARK_GRAY, GRAY
        )
        
        # 游戏结束按钮
        self.restart_button = Button(
            center_x, 350, button_width, button_height,
            "重新开始", GREEN, (0, 200, 0)
        )
        
        self.game_over_quit_button = Button(
            center_x, 430, button_width, button_height,
            "返回主菜单", BLUE, LIGHT_BLUE
        )
        
        # 暂停按钮
        self.resume_button = Button(
            center_x, 250, button_width, button_height,
            "继续游戏", GREEN, (0, 200, 0)
        )
        
        self.pause_quit_button = Button(
            center_x, 330, button_width, button_height,
            "返回主菜单", DARK_GRAY, GRAY
        )
    
    def draw_background(self, screen):
        """
        绘制游戏背景
        
        参数:
            screen: Pygame屏幕对象
        """
        # 渐变背景
        for y in range(SCREEN_HEIGHT):
            # 从深蓝到深绿的渐变
            color = (
                max(0, 20 - y // 30),      # R
                max(0, 40 - y // 20),      # G
                max(0, 80 - y // 15)       # B
            )
            pygame.draw.line(screen, color, (0, y), (SCREEN_WIDTH, y))
        
        # 绘制网格线
        from config import BLOCK_SIZE
        for x in range(0, SCREEN_WIDTH, BLOCK_SIZE):
            pygame.draw.line(screen, (30, 30, 60), (x, 0), (x, SCREEN_HEIGHT))
        for y in range(0, SCREEN_HEIGHT, BLOCK_SIZE):
            pygame.draw.line(screen, (30, 30, 60), (0, y), (SCREEN_WIDTH, y))
    
    def draw_score(self, screen, score):
        """
        绘制分数
        
        参数:
            screen: Pygame屏幕对象
            score: 当前分数
        """
        # 分数面板背景
        panel_rect = pygame.Rect(10, 10, 180, 50)
        pygame.draw.rect(screen, DARK_GRAY, panel_rect, border_radius=8)
        pygame.draw.rect(screen, WHITE, panel_rect, 2, border_radius=8)
        
        # 分数文本
        score_text = score_font.render(f"分数: {score}", True, WHITE)
        screen.blit(score_text, (25, 18))
    
    def draw_level_info(self, screen, level, speed):
        """
        绘制关卡和速度信息
        
        参数:
            screen: Pygame屏幕对象
            level: 当前关卡
            speed: 当前速度
        """
        # 关卡面板
        panel_rect = pygame.Rect(SCREEN_WIDTH - 200, 10, 190, 50)
        pygame.draw.rect(screen, DARK_GRAY, panel_rect, border_radius=8)
        pygame.draw.rect(screen, WHITE, panel_rect, 2, border_radius=8)
        
        # 关卡文本
        level_text = score_font.render(f"关卡: {level}", True, YELLOW)
        speed_text = score_font.render(f"速度: {speed}", True, GRAY)
        
        screen.blit(level_text, (SCREEN_WIDTH - 190, 18))
        screen.blit(speed_text, (SCREEN_WIDTH - 90, 18))
    
    def draw_main_menu(self, screen, mouse_pos):
        """
        绘制主菜单
        
        参数:
            screen: Pygame屏幕对象
            mouse_pos: 鼠标位置
        """
        # 绘制背景
        self.draw_background(screen)
        
        # 游戏标题
        title_text = title_font.render("🐍 贪吃蛇 🐍", True, GREEN)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 120))
        screen.blit(title_text, title_rect)
        
        # 副标题
        subtitle_text = menu_font.render("经典休闲游戏", True, GRAY)
        subtitle_rect = subtitle_text.get_rect(center=(SCREEN_WIDTH // 2, 190))
        screen.blit(subtitle_text, subtitle_rect)
        
        # 更新按钮悬停状态
        self.start_button.check_hover(mouse_pos)
        self.quit_button.check_hover(mouse_pos)
        
        # 绘制按钮
        self.start_button.draw(screen)
        self.quit_button.draw(screen)
        
        # 操作说明
        instructions = [
            "操作说明:",
            "↑ ↓ ← → 方向键移动",
            "P 键暂停游戏",
            "ESC 键返回菜单"
        ]
        
        for i, instruction in enumerate(instructions):
            text = menu_font.render(instruction, True, GRAY)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 150 + i * 35))
            screen.blit(text, text_rect)
    
    def draw_game_over(self, screen, score, mouse_pos):
        """
        绘制游戏结束界面
        
        参数:
            screen: Pygame屏幕对象
            score: 最终分数
            mouse_pos: 鼠标位置
        """
        # 半透明覆盖层
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))
        
        # 游戏结束标题
        game_over_text = game_over_font.render("游戏结束!", True, RED)
        game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, 150))
        screen.blit(game_over_text, game_over_rect)
        
        # 最终分数
        score_text = menu_font.render(f"最终得分: {score}", True, WHITE)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, 230))
        screen.blit(score_text, score_rect)
        
        # 更新按钮悬停状态
        self.restart_button.check_hover(mouse_pos)
        self.game_over_quit_button.check_hover(mouse_pos)
        
        # 绘制按钮
        self.restart_button.draw(screen)
        self.game_over_quit_button.draw(screen)
    
    def draw_pause_menu(self, screen, mouse_pos):
        """
        绘制暂停菜单
        
        参数:
            screen: Pygame屏幕对象
            mouse_pos: 鼠标位置
        """
        # 半透明覆盖层
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        screen.blit(overlay, (0, 0))
        
        # 暂停标题
        pause_text = title_font.render("游戏暂停", True, YELLOW)
        pause_rect = pause_text.get_rect(center=(SCREEN_WIDTH // 2, 150))
        screen.blit(pause_text, pause_rect)
        
        # 提示文本
        hint_text = menu_font.render("按 P 继续游戏", True, WHITE)
        hint_rect = hint_text.get_rect(center=(SCREEN_WIDTH // 2, 200))
        screen.blit(hint_text, hint_rect)
        
        # 更新按钮悬停状态
        self.resume_button.check_hover(mouse_pos)
        self.pause_quit_button.check_hover(mouse_pos)
        
        # 绘制按钮
        self.resume_button.draw(screen)
        self.pause_quit_button.draw(screen)
    
    def handle_menu_click(self, mouse_pos, mouse_click):
        """
        处理主菜单按钮点击
        
        参数:
            mouse_pos: 鼠标位置
            mouse_click: 鼠标点击状态
        
        返回:
            str: "start" 或 "quit" 或 None
        """
        if self.start_button.is_clicked(mouse_pos, mouse_click):
            return "start"
        if self.quit_button.is_clicked(mouse_pos, mouse_click):
            return "quit"
        return None
    
    def handle_game_over_click(self, mouse_pos, mouse_click):
        """
        处理游戏结束按钮点击
        
        参数:
            mouse_pos: 鼠标位置
            mouse_click: 鼠标点击状态
        
        返回:
            str: "restart" 或 "menu" 或 None
        """
        if self.restart_button.is_clicked(mouse_pos, mouse_click):
            return "restart"
        if self.game_over_quit_button.is_clicked(mouse_pos, mouse_click):
            return "menu"
        return None
    
    def handle_pause_click(self, mouse_pos, mouse_click):
        """
        处理暂停菜单按钮点击
        
        参数:
            mouse_pos: 鼠标位置
            mouse_click: 鼠标点击状态
        
        返回:
            str: "resume" 或 "menu" 或 None
        """
        if self.resume_button.is_clicked(mouse_pos, mouse_click):
            return "resume"
        if self.pause_quit_button.is_clicked(mouse_pos, mouse_click):
            return "menu"
        return None
