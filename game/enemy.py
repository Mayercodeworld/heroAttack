import pygame
from game.settings import SCREEN_WIDTH, SCREEN_HEIGHT, RED, GREEN, resource_path

class Enemy(pygame.sprite.Sprite):
    def __init__(self, hero, x, y, sprite_sheets, frame_width, frame_height, frames_per_state, attack_range, scale, level, animation_speeds, ground):
        super().__init__()
        self.frames = self.load_frames(sprite_sheets, frame_width, frame_height, frames_per_state, scale) # 调用自身的图片加载函数
        
        self.image = self.frames['walk_right'][0] # 初始图片 为向右
        self.rect = self.image.get_rect() # 图片的位置
        self.rect.x = x # 初始图片位置
        self.rect.y = y
        
        self.speed_x = 0
        self.speed_y = 0
        
        self.health = 100  # 默认健康属性
        self.level = level  # 关卡级别
        
        self.ground_level = SCREEN_HEIGHT - ground # 地面高度
        # 根据关卡级别设置不同的属性
        
        self.hero = hero
        # 记录是否被英雄攻击
        self.attacked_by_hero = False
        
        if self.level == 1:
            self.health = 100
            self.attack_damage = 6
        elif self.level == 2:
            self.health = 150
            self.attack_damage = 10
        elif self.level == 3:
            self.health = 200
            self.attack_damage = 16
        
        self.or_health = self.health
        self.is_dead = False # 死亡标记
        self.death_start_time = 0 # 死亡开始时间
        self.death_duration = 300  # 死亡持续时间（毫秒）
        
        self.attacking = False # 攻击标记
        self.attack_start_time = 0 # 攻击开始标记
        self.attack_duration = 300  # 攻击持续时间（毫秒）

        self.attack_range = attack_range
        
        self.frame_index = {state: 0 for state in self.frames}
        self.animation_speed = animation_speeds # 动画速度 （定义敌人时传参给出）
        self.animation_timer = {state: 0 for state in self.frames} # 动画计时器
        
        self.current_state = 'walk_right' # 当前状态
        self.last_direction = 'right'  # 记录最后一次的方向（ 用于保留敌人最后一次方向）
        
        self.hero_x = 0
        self.hero_y = 0
        
        self.on_ground = False  # 初始化 on_ground 属性

    # 帧图片加载
    # 返回一个以 状态为索引 元素为帧一组图片 的列表  
    def load_frames(self, sprite_sheets, frame_width, frame_height, frames_per_state, scale):
        frames = {}
        for state, path in sprite_sheets.items():
            images = []
            sheet = pygame.image.load(path).convert_alpha()
            num_frames = frames_per_state[state]
            for i in range(num_frames):
                rect = pygame.Rect(i * frame_width, 0, frame_width, frame_height)
                image = pygame.Surface(rect.size, pygame.SRCALPHA)
                image.blit(sheet, (0, 0), rect)
                scaled_image = pygame.transform.scale(image, (int(frame_width * scale), int(frame_height * scale)))
                images.append(scaled_image)
            frames[state] = images
            if '_right' in state:
                frames[state.replace('_right', '_left')] = [pygame.transform.flip(img, True, False) for img in images]
            elif '_left' in state:
                frames[state.replace('_left', '_right')] = [pygame.transform.flip(img, True, False) for img in images]
        return frames

    # 更新函数
    # 更新并检测当前敌人状态
    def update(self):
        # 约束动画时长
        current_animation_speed = self.animation_speed[self.current_state]
        self.animation_timer[self.current_state] += 1
        if self.animation_timer[self.current_state] >= current_animation_speed:
            self.frame_index[self.current_state] = (self.frame_index[self.current_state] + 1) % len(self.frames[self.current_state])
            self.image = self.frames[self.current_state][self.frame_index[self.current_state]]
            self.animation_timer[self.current_state] = 0

        self.speed_y += 0.3  # 重力加速度
        self.rect.x += self.speed_x # 计算 当前位置 原位置 + 水平方向速度
        self.rect.y += self.speed_y
        
        # # 检查图片位置
        # # print(f'right:{self.rect.right}, left:{self.rect.left}')
        # print(f'bottom:{self.rect.bottom}')
        
        # width,height = self.image.get_size()
        # print(f'width:{width}, heigth:{height}')
        
        if self.rect.right > SCREEN_WIDTH + 200:  # 敌人活动范围控制
            self.rect.right = SCREEN_WIDTH + 200 
        if self.rect.left < -200:
            self.rect.left = -200
        if self.rect.bottom >= self.ground_level:
            self.rect.bottom = self.ground_level
            self.speed_y = 0
            self.on_ground = True
        else:
            self.on_ground = False
            
        if self.is_dead is False:
            # 检查是否在攻击范围内
            if abs(self.hero_x - self.rect.centerx) < self.attack_range and abs(self.hero_y - self.rect.centery) < self.attack_range:
                if not self.attacking:
                    self.attack_start_time = pygame.time.get_ticks() # 攻击动画开始时刻
                    self.attacking = True
                    if self.hero_x < self.rect.centerx: # 英雄在左边时
                        self.current_state = 'attack_left'
                    else:
                        self.current_state = 'attack_right'

                    # 新增：调用英雄的 take_damage 方法
                    self.hero.take_damage(self.attack_damage)
                    self.hero.attacked_by_enemy = True

            else: # 不在攻击范围内
                self.attacking = False
                if self.hero_x < self.rect.centerx: # 英雄在左边
                    self.speed_x = -1
                    self.current_state = 'walk_left'
                else: # 英雄在右边
                    self.speed_x = 1
                    self.current_state = 'walk_right'

        # 使用定时器检测攻击是否完成
        if self.attacking:
            current_time = pygame.time.get_ticks()
            if current_time - self.attack_start_time >= self.attack_duration:
                self.attacking = False
                # 攻击结束后把英雄正在受到攻击置为False
                self.hero.attacked_by_enemy = False
                if self.hero_x < self.rect.centerx:
                    self.current_state = 'walk_left'
                else:
                    self.current_state = 'walk_right'

        # 处理死亡状态
        if self.health <= 0:
            self.is_dead = True
            if self.death_start_time == 0:
                self.death_start_time = pygame.time.get_ticks() # 死亡动画开始时刻
            if self.last_direction == 'right':
                self.current_state = 'death_right'
            else:
                self.current_state = 'death_left'
        
        # 检查死亡动画是否结束
        if self.is_dead:
            current_time = pygame.time.get_ticks()
            if current_time - self.death_start_time >= self.death_duration: # 死亡动画结束 清除敌人
                self.kill()  # 删除敌人

    
    def take_damage(self, damage):
        if not self.attacked_by_hero:
            # print(f"Enemy takes {damage} damage")
            self.health -= damage
            if self.health < 0:
                self.health = 0
            self.attacked_by_hero = True

    def draw_health_bar(self, surface):
        # 计算血条的位置和大小
        bar_width = self.or_health * 1.5
        bar_height = 20
        health_ratio = self.health / self.or_health
        # bar_x = self.rect.x 
        # bar_y = self.rect.y - bar_height - 5  
        # 让血条固定在一个位置
        bar_x = 970 - bar_width
        bar_y = 100
        
        pygame.draw.rect(surface, RED, (bar_x, bar_y, bar_width, bar_height))
        pygame.draw.rect(surface, GREEN, (bar_x + bar_width * (1 - health_ratio), bar_y, bar_width * health_ratio, bar_height))
    
    def draw(self, surface):
        surface.blit(self.image, self.rect)

    def set_hero_position(self, hero_x, hero_y):
        self.hero_x = hero_x
        self.hero_y = hero_y

    # def set_attack_damage(self, damage): # 设置敌人伤害
    #     self.attack_damage = damage


class EnemyManager:
    def __init__(self, all_sprites, hero, level):
        self.all_sprites = all_sprites
        self.hero = hero
        self.level = level
        self.enemies = pygame.sprite.Group()
        self.spawn_enemies()

    def spawn_enemies(self):

        # 第一关的敌人
        if self.level == 1:
            enemy1 = Enemy(
                # 英雄实例
                self.hero,
                # 初始位置
                400, 300, 
                
                # 图片地址
                {
                    'walk_right': resource_path(r'assets\images\Enemy\enemy1\walk.png'),
                    'attack_right': resource_path(r'assets\images\Enemy\enemy1\attack.png'),
                    'death_right': resource_path(r'assets\images\Enemy\enemy1\death.png')
                },
                # 图片大小
                128, 128, {
                    'walk_right': 8,
                    'walk_left': 8,
                    'attack_right': 4,
                    'attack_left': 4,
                    'death_right': 20,
                    'death_left': 20
                },
                100,
                # 放大倍数
                4.0,
                # 关卡数
                1,
                # 动画速度
                {
                    'walk_right': 10,
                    'walk_left': 10,
                    'attack_right': 15,
                    'attack_left': 15,
                    'death_right': 7,
                    'death_left': 7
                },
                -50
            )
            # enemy1.set_attack_damage(1)  # 设置敌人的攻击力
            self.enemies.add(enemy1)
            self.all_sprites.add(enemy1)

        # 第二关的敌人
        if self.level == 2:
            enemy2 = Enemy(
                # 英雄实例
                self.hero,
                400, 300, {
                    'walk_right': resource_path(r'assets\images\Enemy\enemy2\walk.png'),
                    'attack_right': resource_path(r'assets\images\Enemy\enemy2\attack.png'),
                    'death_right': resource_path(r'assets\images\Enemy\enemy2\death.png')
                },
                96, 64, {
                    'walk_right': 10,
                    'walk_left': 10,
                    'attack_right': 10,
                    'attack_left': 10,
                    'death_right': 13,
                    'death_left': 13
                },
                100, 2.5, 2,
                {
                    'walk_right': 10,
                    'walk_left': 10,
                    'attack_right': 15,
                    'attack_left': 15,
                    'death_right': 7,
                    'death_left': 7
                },
                140
            )
            # enemy1.set_attack_damage(2)  # 设置敌人的攻击力
            self.enemies.add(enemy2)
            self.all_sprites.add(enemy2)

        # 第三关的敌人
        if self.level == 3:
            enemy3 = Enemy(
                # 英雄实例
                self.hero,
                400, 300, {
                    'walk_left': resource_path(r'assets\images\Enemy\enemy3\walk.png'),
                    'attack_left': resource_path(r'assets\images\Enemy\enemy3\attack.png'),
                    'death_left': resource_path(r'assets\images\Enemy\enemy3\death.png')
                },
                79, 69, {
                    'walk_right': 4,
                    'walk_left': 4,
                    'attack_right': 9,
                    'attack_left': 9,
                    'death_right': 6,
                    'death_left': 6
                },
                100, 4.0, 3,
                {
                    'walk_right': 10,
                    'walk_left': 10,
                    'attack_right': 9,
                    'attack_left': 9,
                    'death_right': 6,
                    'death_left': 6
                },
                140
            )
            # enemy1.set_attack_damage(3)  # 设置敌人的攻击力
            self.enemies.add(enemy3)
            self.all_sprites.add(enemy3)

    # 更新所有敌人
    def update(self):
        for enemy in self.enemies:
            enemy.set_hero_position(self.hero.rect.centerx, self.hero.rect.centery)
            enemy.update()
    # 绘制所有敌人
    def draw(self, surface):
        for enemy in self.enemies:
            enemy.draw(surface)