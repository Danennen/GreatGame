import math

from math import atan,degrees
from bullet import *


class Enemy(pygame.sprite.Sprite):
    def __init__(self,image,life,shield,spawn_location,speed,drop):
        super().__init__()

        # 添加group
        all_sprites.add(self)
        self.bars = pygame.sprite.Group()
        self.bullets = pygame.sprite.Group()
        # 基本属性
        self.image = image
        self.length = self.image.get_height()
        self.width=self.image.get_width()
        self.max_life = life
        self.life = life
        self.shield=shield
        self.score = 0
        self.life_bar = HealthBar(self,self.width)
        self.bars.add(self.life_bar)
        self.enemy_group = pygame.sprite.Group()
        self.path = False
        self.rect = self.image.get_rect(center=pygame.Vector2(spawn_location[0], -10))
        self.target_position = pygame.Vector2(spawn_location)
        self.position = self.rect.center
        self.speed = speed
        self.timer=0
        self.cooldown = 0
        self.drop_collectable_rate = drop

    def move_to_location(self,position):
        direction = (position - self.rect.center)
        if direction.length()<2:
            self.target_position =pygame.Vector2(random.uniform(0, SCREEN_WIDTH),random.uniform(0, SCREEN_HEIGHT/2))
        else:
            direction.normalize_ip()
        return pygame.Vector2(direction) # 归一化向量
    def update(self):
        pass
    def fire(self):
        pass
    def drop_upgrade_coin(self):
        pass
    def drop_collectable(self):
        drop_chance = random.random()

        for i in self.drop_collectable_rate.keys():

            drop_chance-=i
            if drop_chance<=0:
                self.drop_collectable_rate[i](self.position)
                break

    def kill(self,drop=True):
        if drop:

            current_score[0]+=1
            if isinstance(self, Boss):
                Explosion(self.rect.center - pygame.Vector2(-50, 0))
                Explosion(self.rect.center - pygame.Vector2(50, 0))
            Explosion(self.rect.center)
            self.drop_upgrade_coin()
            self.drop_collectable()
            big_explosion.play()
        super().kill()
        for bar in self.bars:bar.kill()
    def setpath(self,start,end):
        self.position=pygame.Vector2(start)
        self.end=pygame.Vector2(end)

        self.path=True
        self.move=self.speed*(end-start).normalize()
    def detect_conlision(self):
        rect = self.rect.inflate(-50, -50)
        for player in player_group:
            if rect.colliderect(player.rect.inflate(-50, -50)):
                # 处理碰撞
                if player.blink_duration == 0:
                    player.life -= self.conlision_damage
                    player.blink_duration = 60
                    if player.life <= 0:
                        player_group.remove(player)
                        player_group_died.add(player)
                self.kill()
        for player in ally_group:
            if rect.colliderect(player.rect.inflate(-50, -50)):
                if player.life <= 0:
                    player.kill()
                self.kill()
class enemy_tiny(Enemy):
    def __init__(self,spawn_location,difficulty):
        super().__init__(ENEMY_IMAGE4,20 ,difficulty*30,spawn_location,25+8*difficulty,{0.005: Shield, 0.01: HealthPack, 0.004: Bomb, 0.003: Ally_coin})
        self.respawntime=3
        self.conlision_damage=8+2*difficulty

    def update(self):
        self.detect_conlision()
        if self.life <= 0:
            self.kill()
        if self.path:
            self.position += self.move*0.2
            if pygame.Vector2(self.rect.center).distance_to(self.end) < 2:
                self.kill(False)
        else:
            self.position+= self.speed * pygame.Vector2(0,1)*0.2
        self.rect.center=self.position

        if self.rect.top>SCREEN_HEIGHT:
            if self.respawntime:
                self.position.y=-500
                self.respawntime-=1
            else:
                self.kill(False)
    def drop_upgrade_coin(self):
        for i in range(5):
            if random.random() < 0.5:
                UpgradeCoin(self.position)
    def rotate(self):
        self.image=pygame.transform.rotate(self.image,90-degrees(atan(self.move[1]/self.move[0])))
class enemy_small(Enemy):
    def __init__(self,spawn_location,difficulty,target=False):
        super().__init__(ENEMY_IMAGE2,25,difficulty*35,spawn_location,15,{0.005: Shield, 0.01: HealthPack, 0.003: Bomb, 0.002: Ally_coin})
        self.conlision_damage = 8 + 2 * difficulty
        self.damage=4+difficulty
        self.bullet_count=3
        self.target=target
        self.count_down=60
        self.flames=AnimatedSprite(ENEMY_FLAMES, 5, 0, self, (0, -self.length / 2 - 10), 1.5)
        self.bars.add(self.flames)
    def update(self):
        if self.count_down>0:
            self.count_down-=1
        else:
            self.cooldown+=1
        self.detect_conlision()
        if self.life <= 0:
            self.kill()
        if self.path:
            self.position += self.move*0.2
            if pygame.Vector2(self.rect.center).distance_to(self.end) < 2:
                self.kill(False)
        else:
            self.position+= self.speed * pygame.Vector2(0,1)*0.2
        self.rect.center=self.position

        if self.cooldown >40 and self.bullet_count and player_group:
            self.fire()
            self.cooldown = 0
            self.bullet_count-=1
        if self.rect.top>SCREEN_HEIGHT:
            self.kill(False)

    def fire(self):
        if not self.target:
            Bullet(self.damage, BULLET_LASER2, self, (0, 0), 5, 90)
        else:
            direction = random.choice(list(player_group)).position - self.position
            angle = math.degrees(math.atan2(direction.y, direction.x))
            Bullet(self.damage, BULLET_LASER2, self, (0,0), 3, angle)
    def drop_upgrade_coin(self):
        for i in range(5):
            if random.random() < 0.5:
                UpgradeCoin(self.position)
class enemy_medium(Enemy):
    def __init__(self,spawn_location,difficulty):
        super().__init__(ENEMY_IMAGE,120,difficulty*80,spawn_location,10,{0.04: Shield, 0.05: HealthPack, 0.01: Bomb, 0.02: Ally_coin})
        self.damage=4+difficulty
        self.flames = []
        self.flames.append(AnimatedSprite(ENEMY_FLAMES, 100, 0, self, (-10, -self.length / 2 - 5)))
        self.flames.append(AnimatedSprite(ENEMY_FLAMES, 100, 0, self, (10, -self.length / 2 - 5)))
        self.flames.append(AnimatedSprite(ENEMY_FLAMES, 5, 0, self, (0, -self.length / 2 - 10), 2))
        self.bars.add(self.flames)
    def update(self):
        if self.life <= 0:
            self.kill()
        self.rect.center += self.speed * self.move_to_location(self.target_position) * 0.2
        self.position = pygame.Vector2(self.rect.center)
        self.cooldown += 1
        if self.cooldown > 100 and player_group:
            self.fire()
            self.cooldown = 0
    def fire(self):
        direction = random.choice(list(player_group)).position - self.position
        angle = math.degrees(math.atan2(direction.y, direction.x))
        Bullet(self.damage, BULLET_LASER2, self, (30, 10), 3, angle+5)
        Bullet(self.damage, BULLET_LASER2, self, (-30, 10), 3, angle-5)


    def drop_upgrade_coin(self):
        for i in range(10):
            if random.random() < 0.5:
                UpgradeCoin(self.position)
class enemy_big(Enemy):
    def __init__(self,spawn_location,difficulty):
        super().__init__(ENEMY_IMAGE3,800,difficulty*800,spawn_location,5,{0.1: Shield, 0.3: HealthPack, 0.05: Bomb, 0.06: Ally_coin})
        self.flames=AnimatedSprite(ENEMY_FLAMES, 5, 0, self, (4, -self.length / 2), 1.5)
        self.damage=8+2*difficulty
        self.firetime=0
        self.time_span=0
        self.fire=[self.fire1,self.fire2]
        self.index = 0
    def update(self):
        if self.life <= 0:
            self.kill()
        self.rect.center += self.speed * self.move_to_location(self.target_position) * 0.2
        self.position = pygame.Vector2(self.rect.center)
        self.cooldown += 1
        if self.firetime>0:
            self.time_span += 1
        if self.time_span  > 20 and self.firetime > 0:
            self.fire1()
            self.firetime -= 1
            self.time_span = 0
        if self.cooldown > 200 and player_group:
            self.fire[self.index]()
            self.index+=1
            if self.index>=2:
                self.index=0
            self.cooldown=0
    def fire1(self):
        if self.firetime==0:
            self.firetime=2
            direction = random.choice(list(player_group)).position - self.position
            self.angle = math.degrees(math.atan2(direction.y, direction.x))
        for i in range(-1,2):
            Bullet(self.damage, BULLET_LASER2_ENEMY, self, (40, 10), 6, self.angle + 20*i+(self.firetime-1)*5)
            Bullet(self.damage, BULLET_LASER2_ENEMY, self, (-40, 10), 6, self.angle + 20*i+(self.firetime-1)*10)
    def fire2(self):
        for i in range(0,361,15):
            Bullet(self.damage, BULLET_LASER2_ENEMY, self, (0,0),5 , i)
    def drop_upgrade_coin(self):
        for i in range(40):
            if random.random() < 0.5:
                UpgradeCoin(self.position)
class Boss(Enemy):
    def __init__(self, spawn_location):
        super().__init__(BOSS_BODY, 6000,6000, spawn_location, 1,{})
        self.attack_patterns = [self.attack_pattern_1, self.attack_pattern_2, self.attack_pattern_3, self.attack_pattern_4]
        self.attacking=0
        self.cooldown = 0 # 每种攻击之间的间隔
        self.firetime=0
        self.time_span=0
        self.time_span2 = 1
        self.flames = AnimatedSprite(ENEMY_FLAMES, 5, 0, self, (self.width/2, -50), 3)
        self.flames = AnimatedSprite(ENEMY_FLAMES, 5, 0, self, (-self.width/2, -50), 3)
        all_sprites.add(self.flames)
        self.transformed = False
        self.move_ears=0
        self.choice=self.attack_pattern_1
        self.not_chosen=True
        self.arm=BOSS_ARMS1
        self.hands= BOSS_HANDS
        self.ears= BOSS_EARS
        self.duration = 240

    def update(self):
        if self.life <= 0:
            self.trigger_victory()
            self.kill()

        self.position = pygame.Vector2(self.rect.center)
        if not self.transformed and self.shield<=0:
            Explosion(self.rect.center)
            self.transform()
        if self.transformed:
            if self.move_hands>0:
                self.move_hands-=1
            self.time_span2+=1
            hands_rect= self.hands.get_rect(center=self.rect.center+pygame.Vector2(0,self.length/2-self.move_hands))
            screen.blit(self.hands,hands_rect)
        self.rect.center += self.speed * self.move_to_location(self.target_position) * 1

        arms_rect= self.arm.get_rect(center=self.rect.center+pygame.Vector2(1,0))

        screen.blit(self.arm, arms_rect)
        ears_rect = self.ears.get_rect(center=self.rect.center+pygame.Vector2(0,-self.move_ears))
        screen.blit(BOSS_EARS,ears_rect)
        if self.attacking==0:
            self.cooldown += 1
            if self.cooldown>self.duration*3/4:
                if self.not_chosen:
                    self.choice = random.choice(self.attack_patterns)
                    self.not_chosen = not self.not_chosen
                    print(self.not_chosen)

                self.move_ears+=0.3
                if self.transformed:
                    self.move_hands += 1.6


                if self.choice==self.attack_pattern_4:
                    self.arm = BOSS_ARMS3
                if self.choice==self.attack_pattern_3:
                    self.arm = BOSS_ARMS2
            else:
                if self.move_ears > 0:
                    self.move_ears -= 1
        else:
            self.time_span += 1
        if self.time_span2%80==0:
            self.attack_pattern_5()
        if self.time_span  > 5 and self.attacking==1:
            self.attack_pattern_1()
            self.firetime -= 1
            self.time_span = 0
        if self.time_span  > 2 and self.attacking==2:
            self.attack_pattern_2()
            self.firetime -= 1
            self.time_span = 0
        if self.time_span  > 0.5 and self.attacking==4:
            self.attack_pattern_4()
            self.firetime -= 1
            self.time_span = 0
        if self.firetime==0:
            self.attacking=0
        if self.cooldown > self.duration:
            self.not_chosen = not self.not_chosen
            self.arm = BOSS_ARMS1
            if player_group:
                self.choice()
            self.cooldown=0

    def attack_pattern_1(self):
        # 发射一圈子弹

        if self.firetime == 0:
            self.firetime = 30
            self.attacking=1
        for angle in range(0, 361, 45):
            Bullet(10,  BOSS_BULLET1, self, (0, -10), 5, angle+self.firetime*3)
    def attack_pattern_2(self):
        # 发射三排子弹
        if self.firetime == 0:
            self.firetime = 90
            self.attacking=2
        i=math.sin(self.firetime )
        if player_group:
            direction = random.choice(list(player_group)).position - self.position
            angle = math.degrees(math.atan2(direction.y, direction.x)) + i * 10
            Bullet(10, BOSS_BULLET1, self, (0, -10), 8, angle + 2 * i)


    def attack_pattern_3(self):
        if player_group:
            direction = random.choice(list(player_group)).position - self.position
            angle = math.degrees(math.atan2(direction.y, direction.x))
            for i in range(-2, 3):
                Bullet(15, BOSS_BULLET2, self, (0, 0), 12, angle + i * 5)
    def attack_pattern_4(self):
        if self.firetime == 0:
            self.firetime = 180
            self.attacking=4

        bullet = Bullet(15, BOSS_LASER, self, (2, 70), 100,90,False)
        bullet.x=500
        all_sprites.add(bullet)
    def attack_pattern_5(self):

        for i in range(-30,31,20):
            Bullet(15,BOSS_BULLET1, self, (self.length/3, 40), 2,i)

        for i in range(-30,31,20):
            Bullet(15,BOSS_BULLET1, self, (-self.length/3, 40), 2,i+180)

    def drop_collectable(self):
        # Boss死亡时掉落更多的道具
        for _ in range(5):
            drop_chance = random.random()
            if drop_chance < 0.25:
                shield = Shield(self.rect.center)
                all_sprites.add(shield)
            elif drop_chance < 0.5:
                health_pack = HealthPack(self.rect.center)
                all_sprites.add(health_pack)
            elif drop_chance < 0.75:
                bomb = Bomb(self.rect.center)
                all_sprites.add(bomb)
            elif drop_chance < 0.9:
                Ally_coin1 = Ally_coin(self.rect.center)
                all_sprites.add(Ally_coin1)

    def transform(self):
        # 切换形态的逻辑
        self.transformed = True

        self.speed *= 3
        self.duration*=3/4
        # 你可以在这里更改 BOSS 的图像或其他属性
        self.move_hands=50
        self.drop_collectable()

    def trigger_victory(self):
        # 这里可以放置任何需要在BOSS死亡时触发的逻辑
        for player in player_group:
            player.boss_defeated=True



