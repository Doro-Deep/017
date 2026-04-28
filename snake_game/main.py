"""
贪吃蛇游戏 - 主入口文件
运行此文件来启动游戏
"""

import sys
import os

# 将当前目录添加到Python路径，确保可以正确导入其他模块
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from game import Game

def main():
    """
    主函数
    创建游戏实例并运行
    """
    print("=" * 50)
    print("🐍 贪吃蛇游戏 - 多文件版")
    print("=" * 50)
    print()
    print("操作说明:")
    print("  - 方向键 ↑ ↓ ← → : 控制蛇的移动")
    print("  - 或使用 W A S D 键")
    print("  - P 键: 暂停游戏")
    print("  - ESC 键: 返回主菜单")
    print()
    print("游戏规则:")
    print("  - 吃掉红色食物获得分数并增长身体")
    print("  - 每得50分速度增加")
    print("  - 撞墙或撞到自己游戏结束")
    print()
    print("=" * 50)
    print("游戏已启动，请在游戏窗口中操作")
    print("=" * 50)
    
    # 创建游戏实例
    game = Game()
    
    # 运行游戏
    game.run()

if __name__ == "__main__":
    main()
