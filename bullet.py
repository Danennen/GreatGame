
from AnimatedSprite import *
import random
class Bullet(pygame.sprite.Sprite):
    def __init__(self, damage, image, shooter, offset, speed, direction,add=True):
        super().__init__()
        laser_sound.play()
        if shooter in player_group:
            shooter.dps+=damage
        self.timer=0
        self.damage=damage
        self.offset=pygame.Vector2(offset)
        self.shooter = shooter  # 记录子弹的发射者
        self.direction=direction
        self.image = pygame.transform.rotate(image,-direction+90) # 加载子弹图片
        self.rect = self.image.get_rect(center=self.shooter.rect.center+ self.offset)
        self.position=pygame.Vector2(self.rect.center)
        self.x=50
        self.speed=speed*pygame.Vector2(1,0).rotate(direction)
        if add:
            all_sprites.add(self)
        shooter.bullets.add(self)
    def update(self):
        self.position+=self.speed
        self.rect.center=self.position
        self.detect_conlision()

        if self.rect.bottom < 0 or self.rect.top > SCREEN_HEIGHT:
            self.kill()
    def detect_conlision(self):
        bullet_collision_rect = self.rect.inflate(-50, -self.x)
        if self.shooter in player_group or self.shooter in ally_group :
            for enemy in enemy_group:
                if bullet_collision_rect.colliderect(enemy.rect.inflate(-50, 0)):
                    # 处理碰撞
                    if enemy.shield > 0:
                        enemy.shield -= self.damage
                    else:
                        enemy.life -= self.damage
                    hit.play()
                    self.kill()
        else:
            for player in player_group:
                if bullet_collision_rect.colliderect(player.rect.inflate(-50, -50)):
                    # 处理碰撞
                    if player.blink_duration == 0:
                        if player.shield > 0:
                            player.shield -= 1
                        else:
                            player.life -= self.damage
                            player.blink_duration = 60
                        if player.life <= 0:


                            player_group.remove(player)
                            player_group_died.add(player)
                    small_explosion.play()

                    self.kill()

            for player in ally_group:
                if bullet_collision_rect.colliderect(player.rect.inflate(-50, -50)):
                    player.life -= self.damage
                    if player.life <= 0:
                        player.kill()
                    small_explosion.play()
                    self.kill()
class shell(Bullet):
    def update(self):
        self.timer+=1
        if self.damage>=25 and self.timer%3==0:
            Shell_Glow(self,self.direction)

        self.position+=self.speed
        self.rect.center=self.position
        self.detect_conlision()
        if self.rect.bottom < 0 or self.rect.top > SCREEN_HEIGHT or self.damage<=0:

            Explosion(self.position)
            self.kill()
    def detect_conlision(self):
        bullet_collision_rect = self.rect.inflate(-50, -self.x)
        for enemy in enemy_group:
            if bullet_collision_rect.colliderect(enemy.rect.inflate(-50, 0)):
                if enemy.shield > 0:
                    enemy.shield -= self.damage
                    if enemy.shield<0:
                        enemy.life += enemy.shield
                        enemy.shield=0

                else:
                    enemy.life -= self.damage
                    small_explosion.play()

                Explosion(self.position)
                self.kill()
            for bullets in enemy.bullets:
                if bullet_collision_rect.colliderect(bullets.rect):
                    self.damage -=6*bullets.damage
                    bullets.kill()

                    Explosion(self.position)







def draw_lighting(screen, light_pos_start,light_pos_end, color,width):
    v=light_pos_start-light_pos_end
    l=(v.x)**2+(v.y)**2
    if l<=1000:
        pygame.draw.line(screen,color,light_pos_start,light_pos_end,2+width)
        return
    else:
        mid=(light_pos_start+light_pos_end)/2
        mid.x+=random.uniform(-l/8000+10,l/8000-10)
        mid.y += random.uniform(-l / 8000 + 10, l / 8000 - 10)
        draw_lighting(screen,light_pos_start,mid,color,width)
        draw_lighting(screen,mid,light_pos_end,color,width)
class Lighting(pygame.sprite.Sprite):
    def __init__(self, shooter,chain_count):
        super().__init__()
        self.damage=2+chain_count
        if shooter in player_group:
            shooter.dps+=self.damage
        self.shooter = shooter
        self.current = shooter
        self.chain_count = chain_count
        self.width=chain_count
        self.image = pygame.Surface((1000, 1000), pygame.SRCALPHA)  # 创建一个透明的Surface
        self.rect = self.image.get_rect()
        all_sprites.add(self)
        shooter.bullets.add(self)
    def update(self):
        if self.chain_count > 0 and enemy_group:
            enemy=None
            for i in enemy_group:
                if enemy:
                    a = pygame.Vector2(self.current.rect.center).distance_to(pygame.Vector2(enemy.rect.center))
                else:
                    a=-float("inf")
                V= pygame.Vector2(self.current.rect.center)-pygame.Vector2(i.rect.center)
                b=V.distance_to((0,0))
                if enemy:
                    if b > a and b < 300:
                        enemy = i
                else:
                    if V.y>0:
                        enemy = i
            self.chain_count -= 1
            if enemy:
                if self.current==self.shooter:
                    draw_lighting(self.image, pygame.Vector2(self.current.rect.center)+(-10,-40),
                                  pygame.Vector2(enemy.rect.center), (200, 200, 255, 255),self.width)
                    draw_lighting(self.image, pygame.Vector2(self.current.rect.center)+(+10,-40),
                                  pygame.Vector2(enemy.rect.center), (150, 150, 255, 170),self.width)
                else:
                    draw_lighting(self.image, pygame.Vector2(self.current.rect.center),
                                  pygame.Vector2(enemy.rect.center), (200, 200, 255, 255),self.width)
                    draw_lighting(self.image, pygame.Vector2(self.current.rect.center),
                                  pygame.Vector2(enemy.rect.center), (150, 150, 255, 170),self.width)
                if enemy.shield>0:
                    enemy.shield-= self.damage
                else:
                    enemy.life -= self.damage
                elec.play()
                self.current = enemy

        else:
            self.kill()





