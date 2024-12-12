# game.py 定义游戏的主要逻辑，包括事件处理、更新和绘制。

import pygame
from game.settings import  FPS, SOUNDS, BACKGROUNDS
from game.player import Hero
from game.enemy import EnemyManager
from game.start_menu import Panel

class Game:  # 游戏主体不包括主菜单
    def __init__(self, screen):  # game主体先执行
        self.screen = screen
        self.clock = pygame.time.Clock()
        self.running = True

        self.all_sprites = pygame.sprite.Group()  # 精灵组
        
        self.hero = Hero(100, 300)  # 实例化一个英雄
        self.all_sprites.add(self.hero)
        
        # 测试关数 
        self.level = 1
        
        self.enemy_manager = EnemyManager(self.all_sprites, self.hero, self.level)  # 实例化敌人管理器
        # 设置关卡数
        
    # 通过实例调用下面的函数
    def run(self):
        current_state = "GAME_PLAY"
        while self.running:
            self.clock.tick(FPS)
            
            self.events()
            current_state = self.update()
            
            # 绘制背景和人物
            self.draw()

            # 跳转到主菜单时执行Panel
            if current_state == "MAIN_MENU":
                
                # print('Main menu')
                break

        return current_state


    def events(self): # 监测事件
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update(self): # 更新
        self.all_sprites.update()
        self.enemy_manager.update()
        
        # 检查敌人是否攻击英雄
        for enemy in self.enemy_manager.enemies:
            if enemy.attacking and pygame.sprite.collide_rect(enemy, self.hero):
                self.hero.take_damage(enemy.attack_damage)
        
        # 英雄攻击敌人
        for enemy in self.enemy_manager.enemies:
            if self.hero.attacking:
                attack_rect = self.hero.get_attack_rect()
                # 根据攻击范围判断敌人是否受到攻击
                if attack_rect.colliderect(enemy.rect):
                    enemy.take_damage(self.hero.attack_damage)
                    # 敌人受到攻击
                    enemy.attacked_by_hero = True
            # 攻击结束时 把敌人受到攻击标致 置为 False
            if self.hero.attacking is False:
                enemy.attacked_by_hero = False
        

        # 英雄死了
        if self.hero.update() == "MAIN_MENU":
            death_panel = Panel("GAME OVER", self.screen)
            SOUNDS['lose'].play()
            death_panel.fade_next()
            return "MAIN_MENU"
        
        # 敌人全部死亡 进入下一关卡
        if not self.enemy_manager.enemies:
            self.level += 1
            # 敌人死亡后创建敌人
            self.enemy_manager = EnemyManager(self.all_sprites, self.hero, self.level)  # 实例化敌人管理器
            
            return self.next_level(self.level)
            
            

    def draw(self):
        if self.level == 1:
            self.screen.blit(pygame.image.load(BACKGROUNDS['bg1']).convert(), (0, 83))  # 添加变换成不同背景，进入下一个回合
        # 添加背景 当根据leve不同选择不同的背景
        elif self.level == 2:
            self.screen.blit(pygame.image.load(BACKGROUNDS['bg2']).convert(), (0, 83))  
        elif self.level == 3:
            self.screen.blit(pygame.image.load(BACKGROUNDS['bg3']).convert(), (0, 83))  
        
        # 绘制英雄
        self.all_sprites.draw(self.screen)
        self.hero.draw_health_bar(self.screen)

        # 绘制敌人
        for enemy in self.enemy_manager.enemies:
            enemy.draw(self.screen)
            enemy.draw_health_bar(self.screen)
        
        pygame.display.flip()
    
    def next_level(self, level):
        # print("跳转到下一关卡")
        # 在这里添加跳转到下一关卡的逻辑
        # self.cleanup()
    # mmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmm
        # level <= 2  更换背景 敌人
        if level <= 3:
            # print('进入下一关')
            panel = Panel(f"ROUND{level}", self.screen)
            panel.fade_next()

        
        # level 3 先展示胜利 然后跳到菜单
        elif level == 4: # 添加
            # print('第三关结束')
            panel = Panel("VICTORY", self.screen)
            SOUNDS['victory'].play()
            panel.fade_next()
            
            return "MAIN_MENU"
        
        # 可以重新初始化游戏或加载新的关卡
        # 例如：self.initialize_level(level_number)
        # 结束并退出
    
    def cleanup(self):
        pygame.quit()