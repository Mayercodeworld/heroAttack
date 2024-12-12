import pygame
import sys
from game.settings import SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, BLACK,BLUE,LIGHT_BLUE, FONT1, FONT2, FONT3,FONT4, BACKGROUNDS

class Button:
    def __init__(self, x, y, width, height, text, screen):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.text = text
        self.screen=screen
    def draw(self):
        # 悬停效果
        if self.handle_click(pygame.mouse.get_pos()):
            color = (34, 37, 43, 0.4)
        else:
            color = (54, 53, 72)
        
        # 绘制边框
        pygame.draw.rect(self.screen, color, (self.x, self.y, self.width, self.height))
        
        text_surface, _ = FONT4.render(self.text,  BLACK)
        
        # print(type(text_surface))
        text_rect = text_surface.get_rect() 
        text_rect.center = (self.x + self.width // 2, self.y + self.height // 2)
        self.screen.blit(text_surface, text_rect)
        # self.screen.blit(text_surface, (100,200)) # 测试

    def handle_click(self, mouse_pos):
        if self.x <= mouse_pos[0] <= self.x + self.width and \
           self.y <= mouse_pos[1] <= self.y + self.height: # 判断鼠标是否在当前按钮内 
            return True 
        return False


class StartMenu:
    def __init__(self, screen):
        self.screen=screen
        # 创建按钮实例
        self.start_button = Button(750, 550, 200, 70, "开始", screen)
        self.exit_button = Button(750, 650, 200, 70, "退出", screen)
        
        self.running = True

    # 事件处理
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
                # self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN: # 如果按动鼠标，检测当前鼠标位置，给出判断
                mouse_pos = pygame.mouse.get_pos() # 鼠标位置
                if self.exit_button.handle_click(mouse_pos): # 判断鼠标位置在退出按钮内
                    pygame.quit() 
                    sys.exit()
                if self.start_button.handle_click(mouse_pos): # 判断鼠标在开始按钮内
                    self.fade_out_and_in() 
                    return "GAME_PLAY" 
                
                return "MAIN_MENU"
        return "MAIN_MENU" # 如果没有操作则一直保留在主菜单
                # self.exit_button.handle_click(mouse_pos)

    def run(self): # 绘制主菜单
        while self.running:
            # 替换其他背景
            self.screen.fill(WHITE)
            self.screen.blit(pygame.image.load(BACKGROUNDS['start']).convert(),(0, 0))  
            FONT1.render_to(self.screen, (240,200), "勇士决斗：屠魔之旅", fgcolor='black') # 显示标题
            
            self.start_button.draw() # 绘制按钮
            self.exit_button.draw()
            pygame.display.flip()
            new_state = self.handle_events()
            if new_state != "MAIN_MENU": # 不等于主菜单状态
                return new_state

    
    # def on_button_click(self ,button_text): # 返回点击按钮后执行的功能
    #     # print(f"按钮 {button_text} 被点击了！")
    #     if button_text == "退出":
    #         pygame.quit()  # 直接退出
    #         sys.exit()

    #     elif button_text == "开始": # 如果点击开始
    #         self.fade_out_and_in()
    #         # return "GAME_PLAY" 
        
    #     # return "MAIN_MENU"  # 点击其他地方此时返回仍然是主菜单状态

    # 渐变过渡(主菜单里的方法)
    def fade_out_and_in(self):
        fade_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        # 可添加背景
        fade_surface.fill(BLACK)
        alpha = 0
        fade_surface.set_alpha(alpha)

        while alpha < 255:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            alpha += 1
            fade_surface.set_alpha(alpha)
            self.screen.blit(fade_surface, (0, 0))
            pygame.display.flip()
            pygame.time.delay(10)

        # 显示加载文字
        loading_text1 = FONT2.render("Loading...", True, WHITE)
        loading_text2 = FONT3.render("↑ 跳跃 ← → 左右移动 SPACE 攻击", True, WHITE)
        loading_rect1 = loading_text1.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        loading_rect2 = loading_text2.get_rect(center=(500, 700))
        self.screen.blit(loading_text1, loading_rect1)
        self.screen.blit(loading_text2, loading_rect2)
        
        pygame.display.flip()
        pygame.time.delay(3000) # 延迟

class Panel:
    def __init__(self, text, screen):
        self.text = text
        self.screen = screen

    def fade_next(self):
        fade_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        # 可添加背景
        fade_surface.fill(BLACK)
        
        alpha = 0
        fade_surface.set_alpha(alpha)

        while alpha < 255:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            alpha += 1
            fade_surface.set_alpha(alpha)
            self.screen.blit(fade_surface, (0, 0))
            pygame.display.flip()
            pygame.time.delay(10)

        # 显示加载文字
        loading_text = FONT2.render(self.text, True, WHITE)
        loading_rect = loading_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(loading_text, loading_rect)
        pygame.display.flip()
        pygame.time.delay(2000) # 延迟
    