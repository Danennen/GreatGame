from bullet import *
class Laser_Emitter:
    def __init__(self,bullet_count):
        self.cool_down=1
        self.bullet_image = BULLET_LASER1
        self.bullet_speed = 20
        self.bullet_count = bullet_count
        self.damage=4
    def shoot(self, shooter, direction):
        if self.bullet_count<=5:
            for offset in range(-self.bullet_count // 2 + 1, self.bullet_count // 2 + 1):
                bullet_offset_x = offset * 20 - (10 if self.bullet_count % 2 == 0 else 0)
                Bullet(self.damage,self.bullet_image, shooter,(bullet_offset_x, -shooter.length // 2 + 1.2 * abs(bullet_offset_x)), self.bullet_speed,direction)
        else:
            for offset in range(-self.bullet_count // 2 + 1, self.bullet_count // 2 + 1):
                bullet_offset_x = offset * 20 - (10 if self.bullet_count % 2 == 0 else 0)
                Bullet(self.damage,self.bullet_image, shooter,(bullet_offset_x, -shooter.length // 2 + 1.2 * abs(bullet_offset_x)), self.bullet_speed,direction-offset*3)
    def upgrade(self):
        self.bullet_count += 1
        self.damage+=0.2
        if self.bullet_count ==3:
            self.bullet_image=BULLET_LASER_UP1
        if self.bullet_count ==4:
            self.bullet_image=BULLET_LASER_UP2
        if self.bullet_count ==5:
            self.bullet_image=BULLET_LASER_UP3
        if self.bullet_count ==6:
            self.bullet_image=BULLET_LASER_UP4
class shell_Emitter:
    def __init__(self,bullet_count):
        self.cool_down = 6
        self.bullet_image = PIERCING_SHELL
        self.bullet_speed = 20
        self.bullet_count = bullet_count
        self.damage=15
    def shoot(self, shooter, direction):
        shell_sound.play()
        for offset in range(0,2):
            bullet_offset_x = offset * 60 - 30
            shell(self.damage,self.bullet_image, shooter,(bullet_offset_x, -shooter.length + 1.2 * abs(bullet_offset_x)), self.bullet_speed,direction+offset*6-3)
        if self.damage>=25:
            for offset in range(0,2):
                bullet_offset_x = offset * 90 - 45
                shell(self.damage, self.bullet_image, shooter,
                      (bullet_offset_x, -shooter.length/2 + 1.2 * abs(bullet_offset_x)), self.bullet_speed, direction+offset*10-5)
        if self.damage>=30:
            for offset in range(0,2):
                bullet_offset_x = offset * 120 - 60
                shell(self.damage, self.bullet_image, shooter,
                      (bullet_offset_x, -shooter.length/2 + 1.2 * abs(bullet_offset_x)), self.bullet_speed, direction+offset*14-7)

    def upgrade(self):
        self.damage+=5
        self.bullet_speed +=5
        if self.damage ==25:
            self.bullet_image=PIERCING_SHELL_UP1
        if self.damage ==30:
            self.bullet_image = PIERCING_SHELL_UP2

class Lighting_Emitter():
    def __init__(self,bullet_count):
        self.cool_down = 1
        self.bullet_count = bullet_count
    def shoot(self, shooter,direction):

        Lighting(shooter,self.bullet_count)
class Bomb(pygame.sprite.Sprite):
    def __init__(self,shooter):
        super().__init__()
        bomb.play()
        self.animation=BOMB_IMAGE
        self.shooter=shooter
        self.timer = 0
        self.frame_index=0
        self.speed=pygame.Vector2(0,-15)
        self.image = self.animation[self.frame_index]
        self.position=shooter.rect.center
        self.rect = self.image.get_rect(center=self.position)
        all_sprites.add(self)
    def update(self):
        self.timer += 1
        max_duration = 5
        if self.timer >= max_duration:
            if self.speed.y <= -3:
                self.speed.y += 1
                self.timer = 0
                self.frame_index += 1
                if self.frame_index >= 4:
                    self.frame_index = 0
            else:
                self.timer = 0
                self.frame_index += 1
        self.image = self.animation[self.frame_index]
        self.rect = self.image.get_rect(center=self.position)

        self.position += self.speed
        if self.position.y<0:
            self.position.y=0

        if self.frame_index==9:
            for enemy in enemy_group:
                damage1=min(enemy.shield,200)
                enemy.shield-=damage1
                enemy.life-=200-damage1
            self.kill()











