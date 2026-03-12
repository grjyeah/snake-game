#!/usr/bin/env python3
"""
贪吃蛇游戏 - Snake Game
使用 pygame 库实现的基本贪吃蛇游戏
作者：管人杰的 AI 助手
"""

import pygame
import random
import sys

# 初始化 pygame
pygame.init()

# 游戏常量设置
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
CELL_SIZE = 20
FPS = 10

# 颜色定义 (R, G, B)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 200, 0)
RED = (255, 0, 0)
GRAY = (40, 40, 40)

# 方向定义
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)


class Snake:
    """蛇类"""
    
    def __init__(self):
        # 初始位置在屏幕中央
        start_x = WINDOW_WIDTH // (2 * CELL_SIZE)
        start_y = WINDOW_HEIGHT // (2 * CELL_SIZE)
        
        # 蛇身列表，每个元素是一个坐标 (x, y)
        self.body = [
            [start_x, start_y],
            [start_x - 1, start_y],
            [start_x - 2, start_y]
        ]
        self.direction = RIGHT
        self.grow = False
    
    def get_head(self):
        """获取蛇头坐标"""
        return self.body[0]
    
    def move(self):
        """移动蛇"""
        # 计算新的头部位置
        head = self.get_head()
        new_head = [head[0] + self.direction[0], head[1] + self.direction[1]]
        
        # 将新头部添加到身体前面
        self.body.insert(0, new_head)
        
        # 如果没有生长，移除尾部
        if not self.grow:
            self.body.pop()
        else:
            self.grow = False
    
    def change_direction(self, new_direction):
        """改变方向（不能直接掉头）"""
        # 检查是否是对向移动
        if (new_direction[0] * -1 != self.direction[0] or 
            new_direction[1] * -1 != self.direction[1]):
            self.direction = new_direction
    
    def check_collision(self):
        """检查是否撞墙或撞到自己"""
        head = self.get_head()
        
        # 检查撞墙
        if (head[0] < 0 or head[0] >= WINDOW_WIDTH // CELL_SIZE or
            head[1] < 0 or head[1] >= WINDOW_HEIGHT // CELL_SIZE):
            return True
        
        # 检查撞到自己（从第 4 个节开始检查，因为头不可能撞到前 3 节）
        for segment in self.body[3:]:
            if head == segment:
                return True
        
        return False
    
    def draw(self, screen):
        """绘制蛇"""
        for i, segment in enumerate(self.body):
            x = segment[0] * CELL_SIZE
            y = segment[1] * CELL_SIZE
            
            # 蛇头用深绿色，身体用浅绿色
            color = DARK_GREEN if i == 0 else GREEN
            
            # 绘制蛇身矩形
            rect = pygame.Rect(x, y, CELL_SIZE - 2, CELL_SIZE - 2)
            pygame.draw.rect(screen, color, rect)


class Food:
    """食物类"""
    
    def __init__(self):
        self.position = [0, 0]
        self.randomize_position()
    
    def randomize_position(self, snake_body=None):
        """随机生成食物位置（不与蛇身重叠）"""
        while True:
            x = random.randint(0, (WINDOW_WIDTH // CELL_SIZE) - 1)
            y = random.randint(0, (WINDOW_HEIGHT // CELL_SIZE) - 1)
            
            # 如果提供了蛇身，确保食物不在蛇身上
            if snake_body is None or [x, y] not in snake_body:
                self.position = [x, y]
                break
    
    def draw(self, screen):
        """绘制食物"""
        x = self.position[0] * CELL_SIZE
        y = self.position[1] * CELL_SIZE
        
        rect = pygame.Rect(x, y, CELL_SIZE - 2, CELL_SIZE - 2)
        pygame.draw.rect(screen, RED, rect)


class Game:
    """游戏主类"""
    
    def __init__(self):
        # 创建游戏窗口
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption('贪吃蛇游戏 - Snake Game')
        
        # 字体设置
        self.font_large = pygame.font.Font(None, 74)
        self.font_medium = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 28)
        
        # 游戏状态
        self.running = True
        self.game_over = False
        self.score = 0
        self.high_score = 0
        
        # 创建蛇和食物
        self.snake = Snake()
        self.food = Food()
    
    def handle_events(self):
        """处理事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.KEYDOWN:
                if self.game_over:
                    # 游戏结束后按空格重新开始
                    if event.key == pygame.K_SPACE:
                        self.reset_game()
                    elif event.key == pygame.K_ESCAPE:
                        self.running = False
                else:
                    # 方向控制
                    if event.key in (pygame.K_UP, pygame.K_w):
                        self.snake.change_direction(UP)
                    elif event.key in (pygame.K_DOWN, pygame.K_s):
                        self.snake.change_direction(DOWN)
                    elif event.key in (pygame.K_LEFT, pygame.K_a):
                        self.snake.change_direction(LEFT)
                    elif event.key in (pygame.K_RIGHT, pygame.K_d):
                        self.snake.change_direction(RIGHT)
    
    def update(self):
        """更新游戏状态"""
        if not self.game_over:
            # 移动蛇
            self.snake.move()
            
            # 检查是否吃到食物
            if self.snake.get_head() == self.food.position:
                self.snake.grow = True
                self.score += 10
                self.food.randomize_position(self.snake.body)
            
            # 检查游戏结束条件
            if self.snake.check_collision():
                self.game_over = True
                if self.score > self.high_score:
                    self.high_score = self.score
    
    def draw_ui(self):
        """绘制 UI（分数等）"""
        # 显示分数
        score_text = self.font_medium.render(f'Score: {self.score}', True, WHITE)
        screen.blit(score_text, (10, 10))
        
        # 显示最高分
        high_score_text = self.font_small.render(f'High Score: {self.high_score}', True, GRAY)
        screen.blit(high_score_text, (WINDOW_WIDTH - 200, 10))
    
    def draw_game_over(self):
        """绘制游戏结束界面"""
        # 半透明遮罩
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))
        
        # 游戏结束文字
        game_over_text = self.font_large.render('GAME OVER', True, RED)
        text_rect = game_over_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 50))
        screen.blit(game_over_text, text_rect)
        
        # 最终分数
        score_text = self.font_medium.render(f'Final Score: {self.score}', True, WHITE)
        score_rect = score_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 10))
        screen.blit(score_text, score_rect)
        
        # 提示文字
        restart_text = self.font_small.render('Press SPACE to Restart or ESC to Quit', True, GRAY)
        restart_rect = restart_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 60))
        screen.blit(restart_text, restart_rect)
    
    def draw_start_screen(self):
        """绘制开始界面"""
        # 半透明遮罩
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))
        
        # 游戏标题
        title_text = self.font_large.render('SNAKE GAME', True, GREEN)
        title_rect = title_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 80))
        screen.blit(title_text, title_rect)
        
        # 说明文字
        instructions = [
            'Use Arrow Keys or WASD to move',
            'Eat red food to grow and score points',
            'Don\'t hit the walls or yourself!',
            '',
            'Press SPACE to Start'
        ]
        
        for i, text in enumerate(instructions):
            instruction_text = self.font_medium.render(text, True, WHITE)
            text_rect = instruction_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + (i - 2) * 40))
            screen.blit(instruction_text, text_rect)
    
    def reset_game(self):
        """重置游戏"""
        self.game_over = False
        self.score = 0
        self.snake = Snake()
        self.food.randomize_position(self.snake.body)
    
    def run(self):
        """运行游戏主循环"""
        clock = pygame.time.Clock()
        
        # 显示开始界面
        waiting_for_start = True
        
        while self.running:
            # 清屏
            screen.fill(BLACK)
            
            if waiting_for_start and not self.game_over:
                # 显示开始界面
                self.draw_start_screen()
                
                # 等待玩家按空格键开始
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        self.running = False
                    elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                        waiting_for_start = False
            
            else:
                # 处理事件
                self.handle_events()
                
                # 更新游戏状态
                self.update()
                
                # 绘制游戏元素
                self.snake.draw(screen)
                self.food.draw(screen)
                self.draw_ui()
                
                # 如果游戏结束，显示游戏结束界面
                if self.game_over:
                    self.draw_game_over()
            
            # 刷新屏幕
            pygame.display.flip()
            
            # 控制帧率
            clock.tick(FPS)
        
        pygame.quit()


# 主程序入口
if __name__ == '__main__':
    print("🐍 贪吃蛇游戏启动中...")
    print("使用说明:")
    print("  - 方向键或 WASD 控制移动")
    print("  - 空格键开始游戏")
    print("  - 游戏结束后按空格重新开始，ESC 退出")
    print()
    
    game = Game()
    game.run()
