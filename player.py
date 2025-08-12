from weapons import *
from math import cos

import random
class Player(pygame.sprite.Sprite):
    def __init__(self,image,life,location=(SCREEN_WIDTH // 2,SCREEN_HEIGHT*2/3)):
        super().__init__()
        self.current_chosen = 0
        self.boss_defeated=False

        self.dps_timer=0
        self.dps = 0
        self.options=2
        # 添加group
        self.bars = pygame.sprite.Group()
        self.bullets = pygame.sprite.Group()
        self.allys=pygame.sprite.Group()
        self.allyposition={(50,-50):0,(-50,-50):0,(-50,50):0,(50,50):0}
        # 基本属性
        self.image = image
        self.length = self.image.get_height()
        self.width = self.image.get_width()
        self.rect = self.image.get_rect(center=pygame.Vector2(location[0], SCREEN_HEIGHT))
        self.max_life = life
        self.life = life
        self.shield=0
        self.location=location

        # 添加敌人
        self.enemy_group = pygame.sprite.Group()
        all_sprites.add(self)

        self.position = pygame.Vector2(self.rect.center)
        #初始化图片
        self.all_image=[PLAYER_IMAGE,PLAYER_IMAGE_LEFT,PLAYER_IMAGE_RIGHT,PLAYER_IMAGE_ACC]
        self.alive_count=600
        self.initmove=True
        self.red=1
        #经验
        self.xp=0
        self.max_xp = 15
        self.animation_init()
        self.heal_rate=0
        self.level=1

        #初始化速度
        self.speed=pygame.Vector2(0,0)
        self.acceleration = 1
        self.resistance_rate= 0.95

        #初始化武器冷却
        self.attack_speed = 0.1
        self.attack_speed2=1
        self.cooldown = 0
        self.cooldown2 = 0
        self.Secondary_cooldown=1

        self.weapons=[Laser_Emitter(2),Lighting_Emitter(0),shell_Emitter(2)]
        self.weapon=self.weapons[0]
        self.weapon2=None

        # Weapon(bullet_image=BULLET_LASER1, bullet_speed=20, bullet_count=2)
        #键盘控制
        self.scheme=WSAD


        #添加聚变炸弹
        self.bombs=1
        self.bombs_timer = 1
        #添加所有元素到all
        #泛光效果
        self.blink_duration = 0
        self.glow_duration = 0
        #图片切换
        self.flying_state=0
        self.all_upgrades={
            "laser_emitter":{"effect": self.laser_emitter,"number":3,"available":True,"text":["主武器：瓦解射线","主武器：粒子枪+","主武器：粒子枪","主武器：光束射线"],
             "color":[PURPLE,GREEN1,GREEN1,WHITE1]},
            "health":{ "effect": self.upgrade_health,"number":3,"available":True,"text":["生命提升到75","生命提升到60","生命提升到45"],
            "color":[WHITE1,WHITE1,WHITE1]},
            "speed":{ "effect": self.upgrade_speed,"number":1,"available":True,"text":["速度最大值提升I到24"],"color":[GREEN1]},
            "attack_speed":{ "effect": self.upgrade_attack_speed,"number":2,"available":True,"text":["主武器射速提升到10.8发/秒","主武器射速提升到8.4发/秒"],
            "color":[BLUE1,GREEN1]}}

        self.other_upgrades={
            "shell_emitter": {"effect": self.shell_emitter, "number": 2, "available": True,
                                 "text": ["副武器:贫铀弹", "副武器:碳化钨弹"],
                                 "color": [PURPLE, BLUE1]},
            "lighting_emitter":{ "effect": self.lighting_emitter, "number": 2,"available":True,"text": ["副武器:连锁闪电","副武器:高压闪电"],
             "color": [PURPLE, BLUE1]},
            "heal_rate":{"effect": self.upgrade_heal_rate, "number": 2,"available":True,"text": ["自愈合装甲II", "自愈合装甲I"],
            "color": [PURPLE, BLUE1]},
            "attack_speed2":{"effect": self.upgrade_attack2_speed, "number": 2,"available":True,
             "text": ["副武器快速冷却II", "副武器快速冷却I"],
             "color": [BLUE1,GREEN1]},
        }

        self.other_upgrades2 = {
            "shell_emitter": { "effect": self.shell_emitter, "number":1,"available":True,
             "text": ["副武器:中子弹"], "color": [YELLOW]},
            "lighting_emitter":{ "effect": self.lighting_emitter, "number":1,"available":True,
             "text": ["副武器:裂变闪电"], "color": [YELLOW]},
            "laser_emitter":{"effect": self.laser_emitter, "number": 2, "available":True,"text":
                ["主武器：聚合射线+","主武器：聚合射线"],"color": [YELLOW, YELLOW]},
            "attack_speed": {"effect": self.upgrade_attack_speed, "number":1, "available": True,
                             "text": ["主武器射速提升到13.2发/秒"],
                             "color": [PURPLE]}}


        self.upgrade_options = []  # 存储当前的升级选项
        self.choosing_upgrade = False  # 是否正在选择升级
        self.font = pygame.font.Font("data/Deng.ttf", 20)  # 用于显示升级选项的字体
        self.upgrade_keys = [pygame.K_1, pygame.K_2, pygame.K_3]  # 默认为玩家1的按键
        self.slow_motion_duration = 0  # 慢动作持续时间（帧数）
        self.slow_motion_frames = 120  # 5秒 * 60帧 = 300帧
    def update(self):
        #玩家控制
        if self.life < self.max_life * 0.3:  # 血量低于30%时闪烁
            overlay = pygame.Surface((SCREEN_WIDTH,SCREEN_HEIGHT))
            overlay.set_alpha(30-30*cos(self.red))
            self.red+=0.2# 设置透明度
            overlay.fill((255, 0, 0))  # 红色
            screen.blit(overlay, (0, 0))
        self.dps_timer+=1
        if self.dps_timer==120:
            self.dps_timer = 0
            print(self.dps*0.5,self.level,5*self.level*(self.level-1)//2)
            self.dps=0

        if self in player_group:
            if self.initmove==True:
                self.rect.center+=pygame.Vector2(0,-10)
                if self.position.y<self.location[1]:
                    self.initmove=False
            if not self.initmove:
                self.player_control(self.scheme)
            
            # 移动控制
            self.speed *= self.resistance_rate
            self.rect.center += self.speed
            self.position = pygame.Vector2(self.rect.center)
            if self.rect.left < 0:
                self.rect.left = 0
            if self.rect.right > SCREEN_WIDTH:
                self.rect.right = SCREEN_WIDTH
            if self.rect.bottom > SCREEN_HEIGHT:
                self.rect.bottom = SCREEN_HEIGHT
            if self.rect.top < 0 and not self.boss_defeated:
                self.rect.top = 0

            self.Flying_state()
            # 攻击控制
            self.cooldown += self.attack_speed

            self.Secondary_cooldown+=1
            if self.cooldown >self.weapon.cool_down:
                self.weapon.shoot(self,-90)
                self.cooldown=0
                if self.shield>3:
                    for i in range(45,361,90):
                        bullet=Bullet(4, BULLET_SHIELD, self, 0, 20, i)
                        all_sprites.add(bullet)

            if self.weapon2:
                if self.Secondary_cooldown > 60*self.attack_speed2:
                    if self.cooldown2 > self.weapon2.cool_down:
                        self.weapon2.shoot(self, -90)
                        self.cooldown2 = 0
                    else:
                        self.cooldown2 += 0.2
                    if self.Secondary_cooldown > 120:
                        self.Secondary_cooldown = 0
            # 升级
            if self.xp >= self.max_xp:
                self.upgrade()

                self.xp = 0
                self.max_xp += 4*self.level
            if self.life<self.max_life:
                self.life+=self.heal_rate/60

            # 释放聚变炸弹冷却
            self.bombs_timer -= 0.1

            # 绘制炸弹图标

            # 发光效果计时
            if self.glow_duration > 0:
                self.glow_duration -= 1
                if self.glow_duration % 8 == 0:
                    Glow(self)
            # 在屏幕上绘制光晕图片

            if self.blink_duration > 0:
                self.blink_duration -= 1
                self.image.set_alpha(255 * ((self.blink_duration // 10) % 2))  # 闪烁效果
            else:
                self.image.set_alpha(255)
                # 恢复正常透明度
        else:
            self.image.set_alpha(0)
            self.alive_count-=1
            if self.alive_count<=0:

                player_group_died.remove(self)

                player_group.add(self)
                self.life=self.max_life/2
                self.alive_count=600
                self.animation_init()
        # 更新慢动作计时器
        if self.slow_motion_duration > 0:
            self.slow_motion_duration -= 1
    def Flying_state(self):
        if self.flying_state==1:
            self.image=self.all_image[1].copy()
        elif self.flying_state==2:
            self.image=self.all_image[2].copy()
        elif self.flying_state==3:
            self.image=self.all_image[3].copy()
            self.flames[0].alpha = 256
            self.flames[1].alpha = 256
        elif self.flying_state==0:
            self.image = self.all_image[0].copy()
        if self.flying_state==3:
            self.flames[0].alpha = 256
            self.flames[1].alpha = 256
        else:
            self.flames[0].alpha = 0
            self.flames[1].alpha = 0
    def upgrade(self):
        upgrade_sound.play()
        self.level += 1
        self.show_upgrade_options()
    def player_control(self, scheme):
        keys = pygame.key.get_pressed()

        # WASD 控制
        if keys[scheme[0]]:  # W 键向上移动
            self.speed.y -= self.acceleration
            self.flying_state=3


        elif keys[scheme[1]]:  # S 键向下移动
            self.speed.y += self.acceleration
            self.flying_state = 0
        elif keys[scheme[2]]:  # A 键向左移动
            self.speed.x -= self.acceleration
            self.flying_state=1
        elif keys[scheme[3]]:  # D 键向右移动
            self.speed.x += self.acceleration
            self.flying_state=2
        else:
            self.flying_state=0
        if keys[scheme[4]]:
            if self.bombs and self.bombs_timer < 0:
                self.drop_bomb()
                self.bombs -= 1
                self.bombs_timer = 1
    def animation_init(self):
        # 添加火焰
        self.bars.empty()
        self.flames = []
        self.flames.append(AnimatedSprite(FLAMES, 100, 0, self, (-10, self.length / 2 + 5)))
        self.flames.append(AnimatedSprite(FLAMES, 100, 0, self, (10, self.length / 2 + 5)))
        self.flames.append(AnimatedSprite(FLAMES, 5, 0, self, (0, self.length / 2 + 5), 2))
        self.life_bar = HealthBar(self,self.width)
        self.label = Label(self, "score")
        self.Xpbar = XpBar(self)


        # 显示击杀数量


    def show_upgrade_options(self):
        # 定义所有可能的升级选项
        if self.level == 3:
            self.options += 1
        if self.level == 5:
            self.options += 1

        # 检查上级群升级是否完成
        def is_upgrade_complete(upgrade,upgrade_group):
            if upgrade not in upgrade_group.keys():
                return True
            elif  not upgrade_group[upgrade]["available"]:
                return True
            return False


        # 获取可用的升级选项
        available_upgrades = [
            self.all_upgrades[upgrade]
            for upgrade in self.all_upgrades.keys()
            if self.all_upgrades[upgrade]["available"]
        ]

        # 添加其他升级选项，前提是上级群升级已完成
        if self.level > 4:
            for upgrade in self.other_upgrades.keys():
                if is_upgrade_complete(upgrade,self.all_upgrades) and self.other_upgrades[upgrade]["available"]:
                    available_upgrades.append(self.other_upgrades[upgrade])

        if self.level > 8:
            for upgrade in self.other_upgrades2.keys():
                print(is_upgrade_complete(upgrade,self.all_upgrades))
                print(is_upgrade_complete(upgrade,self.other_upgrades))
                if is_upgrade_complete(upgrade,self.all_upgrades) and is_upgrade_complete(upgrade,self.other_upgrades) and self.other_upgrades2[upgrade]["available"]:
                    available_upgrades.append(self.other_upgrades2[upgrade])

        # 随机选择可用的升级选项
        self.upgrade_options = random.sample(available_upgrades, min(self.options, len(available_upgrades)))
        self.slow_motion_duration = self.slow_motion_frames  # 设置慢动作持续时间
        self.choosing_upgrade = True

    def draw_upgrade_options(self, screen):

        if not self.choosing_upgrade:
            return
        # 根据玩家类型显示不同的按键提示
        # 在飞机右侧显示升级选项
        x = self.rect.right + 20
        y = self.rect.centery - 60
        
        for i, option in enumerate(self.upgrade_options):
            text = f"{i+1}.{option['text'][option['number']-1]}"

            text_surface = self.font.render(text, True, option['color'][option['number']-1])

            if i != self.current_chosen:
                text_surface.set_alpha(150)

            screen.blit(text_surface, (x, y + i * 20))
    def drop_bomb(self):
        Bomb(shooter=self)
    def handle_upgrade_choice(self, key):
        if not self.choosing_upgrade:
            return

        # 根据不同的玩家使用不同的按键
        if self.scheme == WSAD:  # 玩家1
            keys = [pygame.K_1, pygame.K_2, pygame.K_SPACE]
        else:  # 玩家2
            keys = [pygame.K_COMMA, pygame.K_PERIOD, pygame.K_SLASH]  # 对应键盘上的 , . /

        # 检查按键是否在对应玩家的按键列表中
        if key in keys:

            choice = keys.index(key)

            if choice==0:
                self.current_chosen-=1

            if choice == 1:
                self.current_chosen += 1

            self.current_chosen=self.current_chosen%self.options
            if choice == 2:
                # 获取按键在列表中的索引
                selected_upgrade = self.upgrade_options[self.current_chosen]
                # 执行选择的升级效果
                selected_upgrade["effect"]()
                fading_text(self,selected_upgrade["text"][selected_upgrade['number']-1],selected_upgrade['color'][selected_upgrade['number']-1])
                # 从卡池中移除该卡片
                selected_upgrade["number"] -= 1
                if selected_upgrade["number"]==0:
                    selected_upgrade["available"]=False
                upgrade_sound.play()
                self.choosing_upgrade = False
                self.upgrade_options = []
                self.slow_motion_duration=0
    def addally(self):
        L=len(self.allys)
        if L<=3:
            for key in self.allyposition:
                if not self.allyposition[key]:
                    ally = Ally1(self.image, self.life, key, self)
                    self.allyposition[key]=1
                    break
            ally_group.add(ally)
            self.allys.add(ally)

    def upgrade_health(self):
        self.max_life += 15
        self.life = self.max_life
        self.glow_duration = 60

    def upgrade_speed(self):
        self.acceleration *= 1.2

        self.glow_duration = 60

    def upgrade_bombs(self):
        self.bombs += 1
        self.glow_duration = 60

    def upgrade_attack_speed(self):
        self.attack_speed += 0.04
        self.glow_duration = 60

    def upgrade_heal_rate(self):
        self.heal_rate +=0.4
        self.glow_duration = 60
    def lighting_emitter(self):
        self.weapons[1].bullet_count+=2
        if not isinstance(self.weapon2,Lighting_Emitter):
            self.weapon2=self.weapons[1]
        self.glow_duration = 60
    def shell_emitter(self):
        self.weapons[2].upgrade()
        if not isinstance(self.weapon2,shell_Emitter):
            self.weapon2=self.weapons[2]
        self.glow_duration = 60
    def laser_emitter(self):
        self.weapons[0].upgrade()
        if not isinstance(self.weapon, Laser_Emitter):
            self.weapon = self.weapons[0]
        self.glow_duration = 60

    def upgrade_attack2_speed(self):
        self.attack_speed2 -= 0.5
        self.glow_duration = 60

    def kill(self):
        Explosion(self.rect.center)
        super().kill()

class Ally1(pygame.sprite.Sprite):
    def __init__(self,image,life,offset,owner):
        super().__init__()
        self.shield=0
        self.offset=offset
        self.owner=owner
        self.bars = pygame.sprite.Group()
        self.bullets =owner.bullets
        self.image = image
        self.length = self.image.get_height()
        self.rect = self.image.get_rect(center=owner.position+offset)
        self.max_life = life
        self.life = life
        self.life_bar = HealthBar(self)
        self.bars.add(self.life_bar)
        self.all_image=self.owner.all_image
        self.enemy_group = pygame.sprite.Group()
        all_sprites.add(self)
        all_sprites.add(self.bars)
        self.position = pygame.Vector2(self.rect.center)
        self.attack_speed = 0.2
        self.cooldown = 0
        self.weapons = [Laser_Emitter(2), Lighting_Emitter(0)]
        self.weapon = self.weapons[0]
        self.weapon2 = None
        self.xp = 0
        self.max_xp = 5
        self.heal_rate = 0
        self.level = 1
    def update(self):
        self.cooldown+=self.attack_speed
        self.rect = self.image.get_rect(center=self.owner.position + self.offset)
        if self.owner.life <= 0 or self.life<=0:
            self.kill()
        self.image=self.owner.image
        if self.cooldown > 2:
            self.weapon.shoot(self, -90)
            self.cooldown = 0
        if self.xp > self.max_xp:
            self.upgrade()
            self.level+=1
            self.xp = 0
            self.max_xp += 5*self.level

    def kill(self):
        self.owner.allyposition[self.offset]=0
        Explosion(self.rect.center)
        super().kill()

    def upgrade(self):
        if self.weapon.bullet_count<4:
             self.weapon.upgrade()



