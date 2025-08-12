import random

import pygame.sprite

from constant import *
class Explosion(pygame.sprite.Sprite):
    def __init__(self, position):
        super().__init__()
        self.images = random.choice([EXPLOSION2,EXPLOSION1])
        self.convert=random.randint(0,1)
        self.index = 0
        self.image = self.images[self.index]
        self.rect = self.image.get_rect(center=position)
        self.animation_speed = 5  # 控制动画速度
        self.counter = 0
        all_sprites.add(self)

    def update(self):
        self.counter += 1
        if self.counter >= self.animation_speed:
            self.counter = 0
            self.index += 1
            if self.index >= len(self.images):
                self.kill()  # 动画结束后移除爆炸
            else:
                if self.convert:
                    self.image =pygame.transform.flip(self.images[self.index],True,False)
                else:
                    self.image = self.images[self.index]
class AnimatedSprite(pygame.sprite.Sprite):
    def __init__(self, frame_images, frame_durations, initial_frame=0,player=None,offset=(0,0),scale=1):
        super().__init__()
        self.frames = frame_images  # 所有动画帧,应为一个列表，每个元素都是一个图片
        self.frame_durations = frame_durations  # 每帧持续时间，传入一个数字
        self.frame_index = initial_frame  # 当前帧索引，默认是0
        self.timer = 0  # 计时器，用于追踪当前帧已显示的时间
        self.image = self.frames[self.frame_index]
        self.player=player#如果要跟踪到一个目标就传入它
        self.offset=pygame.Vector2(offset)#跟踪目标的偏移量，传入一个数对
        self.scale=scale# 设置初始帧图像放大比例
        self.rect = self.image.get_rect(center=self.player.rect.center + self.offset)  # 获取图像的矩形区域
        self.alpha=256
        all_sprites.add(self)
    def update(self):
        self.timer += 1
        max_duration = self.frame_durations
        if self.timer >= max_duration:
            self.timer = 0
            self.frame_index += 1
            if self.frame_index >= len(self.frames):
                self.frame_index = 0
        self.image = scale_image(self.frames[self.frame_index], self.scale)
        self.image.set_alpha(self.alpha)
        self.rect = self.image.get_rect(center=self.player.rect.center + self.offset)
        if self.player.life<=0 or not self.player.life:
            self.kill()
class shield_effect(pygame.sprite.Sprite):
    def __init__(self,player=None):
        super().__init__()
        self.frames =SHIELD # 所有动画帧,应为一个列表，每个元素都是一个图片
        self.frame_durations = 3  # 每帧持续时间，传入一个数字
        self.frame_index =0 # 当前帧索引，默认是0
        self.timer = 0  # 计时器，用于追踪当前帧已显示的时间
        self.image = self.frames[self.frame_index]
        self.player=player#如果要跟踪到一个目标就传入它
        self.rect = self.image.get_rect(center=self.player.rect.center)  # 获取图像的矩形区域
        all_sprites.add(self)


    def update(self):
        self.timer += 1
        if self.timer >=self.frame_durations:
            self.timer = 0
            self.frame_index += 1

            if self.frame_index >= len(self.frames):
                self.frame_index = 36
        self.image = self.frames[self.frame_index]
        self.rect = self.image.get_rect(center=self.player.rect.center)
        if self.player.shield<=0:
            self.kill()
class Glow(pygame.sprite.Sprite):
    def __init__(self,player):
        super().__init__()
        self.timer = 180
        self.player=player
        self.image=PLAYER_IMAGE_UPGRADE
        self.rect = self.image.get_rect(center=self.player.position)
        if self.player.flying_state==1:
            self.image =PLAYER_IMAGE_LEFT_UPGRADE.copy()
            self.rect.center = self.player.position+(20,0)
        elif self.player.flying_state==2:
            self.image = PLAYER_IMAGE_RIGHT_UPGRADE.copy()
            self.rect.center = self.player.position+(20,0)
        else:
            self.image = PLAYER_IMAGE_UPGRADE.copy()
            self.rect.center = self.player.position
        all_sprites.add(self)
    def update(self):
        self.timer -= 2
        self.image.set_alpha(self.timer)
        if self.player.life<=0 or self.timer<=0:
            self.kill()
class Shell_Glow(pygame.sprite.Sprite):
    def __init__(self,player,direction):
        super().__init__()
        self.timer = 240
        self.player=player
        if player.damage>=30:
            self.image = pygame.transform.rotate(PIERCING_SHELL_OUTLINE2.copy(), -direction - 90)
        else:
            self.image = pygame.transform.rotate(PIERCING_SHELL_OUTLINE.copy(), -direction - 90)



        self.rect = self.image.get_rect(center=self.player.position)
        self.rect.center = self.player.position
        all_sprites.add(self)
    def update(self):
        self.timer -= 5
        self.image.set_alpha(self.timer)
        if self.player.damage<=0 or self.timer<=0:
            self.kill()
def scale_image(img, factor):
    size = img.get_width() * factor, img.get_height() * factor
    return pygame.transform.scale(img, size)
class Collectible(pygame.sprite.Sprite):
    def __init__(self, position, timer, color, size=(5, 5)):
        super().__init__()
        self.timer = timer
        self.image = pygame.Surface(size)
        self.image.fill(color)
        self.rect = self.image.get_rect(center=position)
        self.target_position = pygame.Vector2(random.uniform(0, SCREEN_WIDTH), random.uniform(0, SCREEN_HEIGHT / 3))
        self.direction = pygame.Vector2(0, 1)
        all_sprites.add(self)

    def update(self):
        self.detect_collision()
        self.timer -= 1

        self.move_to_location(self.target_position)
        flag=1
        for player in player_group:
            if pygame.Vector2(self.rect.center).distance_to(player.position)<100:
                self.rect.center +=(player.position-pygame.Vector2(self.rect.center))/3
                flag=0
        if flag:
            self.rect.center += self.direction * 2
        if self.timer <= 256:
            self.image.set_alpha(self.timer)
        if self.timer <= 0:
            self.kill()

    def detect_collision(self):
        for player in player_group:
            if self.rect.colliderect(player.rect.inflate(-50,-50)):
                coin_pick.play()
                self.effect(player)

    def move_to_location(self, position):
        direction = (position - self.rect.center)

        if direction.length() < 2:
            self.target_position = pygame.Vector2(random.uniform(0, SCREEN_WIDTH), random.uniform(0, SCREEN_HEIGHT / 3))
        else:
            direction.normalize_ip()
        self.direction = pygame.Vector2(direction)
    def effect(self):
        pass
class UpgradeCoin(Collectible):
    def __init__(self, position):
        super().__init__(position, timer=random.randint(500, 800), color=(80, 223, 80))

    def effect(self,player):
        player.xp += 1
        for i in player.allys:
            i.xp+=1
        self.kill()
class Bomb(Collectible):
    def __init__(self, position):
        super().__init__(position,timer=1000, color=(255, 255, 0), size=(10, 10))
        self.image = BOMB_IMAGE_THUMBNAIL.copy()

    def effect(self, player):
        player.bombs += 1
        self.kill()
class Shield(Collectible):
    def __init__(self, position):
        super().__init__(position,timer=1000, color=(255, 255, 0), size=(10, 10))
        self.image = SHIELD_COIN.copy()
        self.shield_value = 1  # 护盾可以抵挡的伤害次数

    def effect(self, player):
        player.shield += self.shield_value
        shield_effect(player)
        self.kill()  # 移除护盾道具
class HealthPack(Collectible):
    def __init__(self, position):
        super().__init__(position,timer=1000, color=(255, 255, 0), size=(10, 10))
        self.image = LIFE_COIN.copy()
        self.health_value = 10  # 恢复的生命值

    def effect(self, player):
        player.life = min(player.max_life, player.life + self.health_value)
        for ally in player.allys:
            ally.life = min(ally.max_life, ally.life + self.health_value)
        self.kill()  # 移除生命回复道具
class Ally_coin(Collectible):
    def __init__(self, position):
        super().__init__(position,timer=1000, color=(255, 255, 0), size=(10, 10))
        self.image = ALLY_COIN.copy()
        self.health_value = 10  # 恢复的生命值

    def effect(self, player):
        player.addally()
        self.kill()  # 移除生命回复道具
class Bar(pygame.sprite.Sprite):
    def __init__(self, entity, width, height, offset_y, color,max_value_attr, current_value_attr):
        super().__init__()
        self.entity = entity
        self.width = width
        self.height = height
        self.offset_y = offset_y
        self.color = color
        self.max_value_attr = max_value_attr
        self.current_value_attr = current_value_attr
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        all_sprites.add(self)


    def update(self):
        # 更新条的位置
        self.rect.x = self.entity.rect.x
        self.rect.y = self.entity.rect.y - self.offset_y
        # 更新image以反映当前的值
        self.image.fill((0, 0, 0))  # 背景条
        max_value = getattr(self.entity, self.max_value_attr)
        current_value = getattr(self.entity, self.current_value_attr)
        current_width = self.width * (current_value / max_value)
        pygame.draw.rect(self.image, self.color, (0, 0, current_width, self.height))
        if self.entity.life<=0:
            self.kill()

class HealthBar(Bar):
    def __init__(self, entity,width=50, height=5, offset_y=10):
        super().__init__(entity, width, height, offset_y, (0, 255, 0),'max_life', 'life')
    def update(self):
        # 更新条的位置
        self.rect.x = self.entity.rect.x
        self.rect.y = self.entity.rect.y - self.offset_y
        # 更新image以反映当前的值
        self.image.fill((200, 0, 0))  # 背景条
        mid_value = getattr(self.entity, self.max_value_attr)
        max_value =mid_value+getattr(self.entity, "shield")
        mid_width=self.width*mid_value/max_value
        current_value = getattr(self.entity, self.current_value_attr)+getattr(self.entity, "shield")
        current_width = self.width * (current_value / max_value)
        if self.entity.life<=0:
            self.kill()
        if current_width<=mid_width:

            pygame.draw.rect(self.image, self.color, (0, 0, current_width, self.height))# 当前值条
        else:
            pygame.draw.rect(self.image, YELLOW, (mid_width, 0, current_width, self.height))
            pygame.draw.rect(self.image, self.color, (0, 0,mid_width, self.height))
class XpBar(Bar):
    def __init__(self, entity, width=50, height=5, offset_y=20):
        super().__init__(entity, width, height, offset_y, (255, 223, 0), 'max_xp', 'xp')
class Label(pygame.sprite.Sprite):
    def __init__(self,entity,content,width=50, height=5,offset_y=10):
        super().__init__()
        self.width = width
        self.height = height
        self.content=content
        self.entity = entity
        self.offset_y = offset_y
        self.font = pygame.font.Font(None, 24)
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        all_sprites.add(self)

    def update(self):

        self.text=current_score[0]
        self.image = self.font.render(f"{self.content}:{self.text}", True, YELLOW)
        self.rect.x = self.entity.rect.x
        self.rect.y = self.entity.rect.y - self.offset_y
        if self.entity.life<=0:
            self.kill()
class fading_text(pygame.sprite.Sprite):
    def __init__(self,entity,text,color,time=60,width=50, height=5):
        super().__init__()
        self.width = width
        self.height = height
        self.text = text
        self.entity = entity
        self.color=color
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.offset=0
        self.time=time
        self.font=pygame.font.Font("data/Deng.ttf",30)
        all_sprites.add(self)
    def update(self):
        self.image =self.font.render(f"{self.text}", True, self.color)
        self.rect.x = self.entity.rect.x
        self.rect.y = self.entity.rect.y - self.offset
        self.offset+=1
        self.time-=1
        self.image.set_alpha(100+self.time*2)
        if self.entity.life<=0 or self.time<=0:
            self.kill()