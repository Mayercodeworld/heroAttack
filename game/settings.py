import pygame
import pygame.freetype
# 打包需要
import os
import sys

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

# 游戏窗口大小
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 800

# 模块初始化
pygame.freetype.init()
pygame.font.init()
pygame.mixer.init()
pygame.display.init()

# 资源文件路径
FONT1 = pygame.freetype.Font(resource_path(r'assets/fonts/Kaishu.ttf'), 60)
FONT4 = pygame.freetype.Font(resource_path(r'assets/fonts/Kaishu.ttf'), 45)
FONT2 = pygame.font.Font(resource_path(r'assets/fonts/Kaishu.ttf'), 36)
FONT3 = pygame.font.Font(resource_path(r'assets/fonts/Kaishu.ttf'), 24)

SOUNDS = {
    'attack1': pygame.mixer.Sound(resource_path(r"assets/sounds/剑挥舞音效.mp3")),
    'victory': pygame.mixer.Sound(resource_path(r"assets/sounds/胜利.mp3")),
    'lose': pygame.mixer.Sound(resource_path(r"assets/sounds/失败.mp3")),
    'bgm': resource_path(r"assets\sounds\背景音乐.mp3"),
}

BACKGROUNDS = {
    'bg1': resource_path(r'assets/images/background/Reference.png'),
    'bg2': resource_path(r'assets/images/background/bgBamboo.png'),
    'bg3': resource_path(r'assets/images/background/Preview.png'),
    'start': resource_path(r'assets/images/background/start_menu.png'),
}

# 颜色
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
LIGHT_BLUE = (0, 128, 255)  # 高亮颜色
RED = (255, 0, 0)
GREEN = (0, 255, 0)

# 帧率
FPS = 60