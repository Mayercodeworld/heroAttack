# main.py
import pygame
from game.game import Game
from game.start_menu import StartMenu
from game.settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, WHITE, BLACK, RED, GREEN, SOUNDS

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("勇士决斗-1")

# 定义状态常量（区分目前游戏阶段）
MAIN_MENU = "MAIN_MENU"
GAME_PLAY = "GAME_PLAY"

# 初始状态（当前阶段）
current_state = MAIN_MENU

# 游戏即将开始
pygame.mixer.music.load(SOUNDS['bgm'])
pygame.mixer.music.set_volume(0.3)  
pygame.mixer.music.play(-1)
# 主游戏循环
running = True
while running:
    if current_state == MAIN_MENU:
        start_menu = StartMenu(screen)
        current_state = start_menu.run()
    
    elif current_state == GAME_PLAY:
        game_play = Game(screen)
        current_state = game_play.run()
    
    else:
        running = False

# 退出 Pygame
pygame.quit()