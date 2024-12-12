# 定义玩家类
import pygame
from game.settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, WHITE, BLACK, RED, GREEN, SOUNDS, resource_path

class Hero(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        images = self.create_images()
        
        self.images = {
            'idle_right': images['idle_right'],
            'run_right': images['run_right'],
            'jump_right': images['jump_right'],
            'fall_right': images['fall_right'],
            'attack_right': images['attack_right'],
            'death_right': images['death_right'],
            'idle_left': images['idle_left'],
            'run_left': images['run_left'],
            'jump_left': images['jump_left'],
            'fall_left': images['fall_left'],
            'attack_left': images['attack_left'],
            'death_left': images['death_left']
        }
        self.image = self.images['idle_right'][0]
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        self.speed_x = 0
        self.speed_y = 0
        self.is_jumping = False
        self.on_ground = True
        
        self.frame_index = {state: 0 for state in self.images}
        self.animation_speed = {state: 4 for state in self.images}
        self.animation_speed['idle_right'] = 10
        self.animation_speed['idle_left'] = 10
        self.animation_speed['run_right'] = 20
        self.animation_speed['run_left'] = 20
        self.animation_speed['jump_right'] = 10
        self.animation_speed['jump_left'] = 10
        self.animation_speed['fall_right'] = 8
        self.animation_speed['fall_left'] = 8
        self.animation_speed['attack_right'] = 10  # 调整攻击动画的帧速
        self.animation_speed['attack_left'] = 10  # 调整攻击动画的帧速
        self.animation_speed['death_right'] = 50  # 增加到 30
        self.animation_speed['death_left'] = 50   # 增加到 30
        self.animation_timer = {state: 0 for state in self.images}
        
        self.health = 100
        self.is_dead = False  # 记录死亡状态
        self.death_start_time = 0  # 死亡计时器
        self.death_duration = 2500  # 增加到 250 毫秒
        
        # 伤害
        self.attack_damage = 10
        self.attacking = False
        self.current_state = 'idle_right'
        self.last_direction = 'right'  # 记录最后一次的方向
        
        self.attack_start_time = 0
        self.attack_duration = 300  # 攻击持续时间（毫秒）
        
        # 是否受到攻击
        self.attacked_by_enemy = False
        
        # 地面高度
        self.ground_level = SCREEN_HEIGHT 

    def update(self):
        current_animation_speed = self.animation_speed[self.current_state]
        self.animation_timer[self.current_state] += 1
        
        if self.animation_timer[self.current_state] >= current_animation_speed:
            self.frame_index[self.current_state] = (self.frame_index[self.current_state] + 1) % len(self.images[self.current_state])
            self.image = self.images[self.current_state][self.frame_index[self.current_state]]
            self.animation_timer[self.current_state] = 0

        self.speed_y += 0.3  # 重力加速度
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

        if self.rect.right > SCREEN_WIDTH + 200:  # 角色范围检测
            self.rect.right = SCREEN_WIDTH + 200 
        if self.rect.left < -200:
            self.rect.left = -200
        if self.rect.bottom > self.ground_level:
            self.rect.bottom = self.ground_level
            self.speed_y = 0
            self.on_ground = True
            self.is_jumping = False

        keys = pygame.key.get_pressed()

        # 检查按键并更新方向状态
        # 死亡后不再进行按键检测
        if self.is_dead:
            self.speed_x = 0

        if self.is_dead is False:
            if keys[pygame.K_LEFT]:
                self.speed_x = -5
                if not self.attacking:
                    self.current_state = 'run_left'

                self.last_direction = 'left'  # 更新最后一次的方向
            elif keys[pygame.K_RIGHT]:
                self.speed_x = 5
                if not self.attacking:
                    self.current_state = 'run_right'

                self.last_direction = 'right'  # 更新最后一次的方向
            elif keys[pygame.K_SPACE] and not self.attacking:
                self.attack_start_time = pygame.time.get_ticks()  # 记录攻击开始时间
                self.attacking = True
                SOUNDS['attack1'].play()
                if self.last_direction == 'left':
                    self.current_state = 'attack_left'
                else:
                    self.current_state = 'attack_right'
            elif keys[pygame.K_UP] and self.on_ground:
                self.speed_y = -8
                self.on_ground = False
                self.is_jumping = True
                if not self.attacking:
                    if self.last_direction == 'left':
                        self.current_state = 'jump_left'
                    else:
                        self.current_state = 'jump_right'
                        
            # elif keys[pygame.K_d]:  # 按下 d 键死亡
            #     self.death_start_time = pygame.time.get_ticks()  # 记录死亡开始时间
            #     self.is_dead = True
            #     if self.last_direction == 'left':
            #         self.current_state = 'death_left'
            #     else:
            #         self.current_state = 'death_right'
            else:
                self.speed_x = 0
                if not self.attacking:
                    if self.last_direction == 'left':
                        self.current_state = 'idle_left'
                    else:
                        self.current_state = 'idle_right'

        # 使用定时器检测攻击是否完成
        if self.attacking:
            current_time = pygame.time.get_ticks()
            if current_time - self.attack_start_time >= self.attack_duration:
                self.attacking = False
                
                # # 攻击完成
                # self.enemy.attacked_by_hero = False
                
                if self.last_direction == 'left':
                    self.current_state = 'idle_left'
                else:
                    self.current_state = 'idle_right'
                
        # 使用定时器检测死亡是否完成
        if self.is_dead:
            current_time = pygame.time.get_ticks()
            if current_time - self.death_start_time >= self.death_duration:
                # 死亡执行完毕，可以在这里添加跳转到其他页面的逻辑
                
                return self.jump_to_next_page() # 返回MAIN_MENU

        # 检查血量是否为 0
        if self.health <= 0:
            if self.death_start_time == 0: 
                self.death_start_time = pygame.time.get_ticks()
            
            self.is_dead = True
            if self.last_direction == 'left':
                self.current_state = 'death_left'
            else:
                self.current_state = 'death_right'

        if self.speed_y > 0 and not self.on_ground and not self.attacking:
            if self.last_direction == 'left':
                self.current_state = 'fall_left'
            else:
                self.current_state = 'fall_right'
        
    def draw_health_bar(self, surface):
        bar_width = 200
        bar_height = 20
        health_ratio = self.health / 100
        # # 血条在英雄头上
        # bar_x = self.rect.x + 145
        # bar_y = self.rect.y + 110
        
        bar_x = 10
        bar_y = 100
        pygame.draw.rect(surface, RED, (bar_x, bar_y, bar_width, bar_height))
        pygame.draw.rect(surface, GREEN, (bar_x, bar_y, bar_width * health_ratio, bar_height))

    def get_attack_rect(self):
            if self.last_direction == 'right':
                return pygame.Rect(self.rect.right, self.rect.top, 50, self.rect.height)  # 假设攻击范围向右延伸50像素
            else:
                return pygame.Rect(self.rect.left - 50, self.rect.top, 50, self.rect.height)  # 假设攻击范围向左延伸50像素
    
    def jump_to_next_page(self):
        # 这里可以添加跳转到其他页面的逻辑
        # print("跳转到其他页面")
        
        return "MAIN_MENU"
        # pygame.quit()
        # sys.exit()

    # 计算伤害
    def take_damage(self, damage):
        if not self.attacked_by_enemy:
            # print(f"Hero takes {damage} damage")
            self.health -= damage
            if self.health < 0:
                self.health = 0
            self.attacked_by_enemy = True



    def load_images(self, image_path, width, height, num_frames, flip=False, scale_factor=2.0):  # 添加缩放
        sheet = pygame.image.load(image_path).convert_alpha()
        if flip:
            sheet = pygame.transform.flip(sheet, True, False)
        images = []
        for i in range(num_frames):
            rect = pygame.Rect(i * width, 0, width, height)
            image = pygame.Surface(rect.size, pygame.SRCALPHA)
            image.blit(sheet, (0, 0), rect)
            scaled_image = pygame.transform.scale(image, (int(width * scale_factor), int(height * scale_factor)))
            images.append(scaled_image)
        return images

    def create_images(self):
        # 加载不同状态的图片集
        image_paths = {
            'idle_right': resource_path(r"assets\images\Sprites\Idle.png"),
            'run_right': resource_path(r"assets\images\Sprites\Run.png"),
            'jump_right': resource_path(r"assets\images\Sprites\Jump.png"),
            'fall_right': resource_path(r"assets\images\Sprites\Fall.png"),
            'attack_right': resource_path(r"assets\images\Sprites\Attack1.png"),
            'death_right': resource_path(r"assets\images\Sprites\Death.png")
        }
        # 定义帧图片的大小
        image_sizes = {
            'idle_right': (200, 200),
            'run_right': (200, 200),
            'jump_right': (200, 200),
            'fall_right': (200, 200),
            'attack_right': (200, 200),
            'death_right': (200, 200)
        }
        # 帧数
        num_frames = {
            'idle_right': 4,
            'run_right': 8,
            'jump_right': 2,
            'fall_right': 2,
            'attack_right': 4,  # 确保攻击动画有足够的帧数
            'death_right': 7
        }
        # 完成所有图片的加载工作
        images = {}
        for state, path in image_paths.items():
            width, height = image_sizes[state]
            images[state] = self.load_images(path, width, height, num_frames[state], flip=False)
            images[state.replace('_right', '_left')] = self.load_images(path, width, height, num_frames[state], flip=True)

        return images