import pygame
import os
def sc(img, factor1,factor2):
    size = img.get_width() * factor1, img.get_height() * factor2
    return pygame.transform.scale(img, size)
def load(I, SCALE=1):
    file_path = I
    return sc(pygame.image.load(file_path).convert_alpha(), OVERALL_SCALE * SCALE,OVERALL_SCALE * SCALE)
def load2(I, width=1,length=1):
    file_path = I
    return sc(pygame.image.load(file_path).convert_alpha(), OVERALL_SCALE * width,OVERALL_SCALE * length)
def load_images_from_folder(folder_path):
    images = []
    # 获取文件夹中的所有文件名并排序
    filenames = sorted(os.listdir(folder_path))
    for filename in filenames:

        image_path = os.path.join(folder_path, filename)
        image = load(image_path,0.9) # 加载图像
        images.append(image)

    return images
def load_high_score():

    if os.path.exists(score_file):
        with open(score_file, "r") as file:
            high_score = int(file.read())
            if not high_score:
                high_score=0
            return high_score
def save_high_score(score):
    with open(score_file, "w") as file:
        file.write(str(score))
WHITE1,GREEN1,BLUE1,BLUE,PURPLE,YELLOW,BLACK=(248,248,255),(160,238,160),(150,150,225),(100, 150, 220),(180,80,240),(255,215,0),(20, 20, 20)

#开始
pygame.init()
info = pygame.display.Info()
SCREEN_HEIGHT = info.current_h
OVERALL_SCALE = SCREEN_HEIGHT / 1600
SCREEN_WIDTH = 1600 * OVERALL_SCALE
score_file = "high_score.txt"
font = pygame.font.Font("data/Deng.ttf", 50)
font2 = pygame.font.Font("data/Deng.ttf", 30)
font3 = pygame.font.Font("data/Deng.ttf", 80)
FPS = 60
all_sprites = pygame.sprite.Group()
enemy_group=pygame.sprite.Group()
player_group=pygame.sprite.Group()
player_list=[]
player_group_died=pygame.sprite.Group()
ally_group =pygame.sprite.Group()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
max_score=load_high_score()
current_score=[0]



#声音
click_sound = pygame.mixer.Sound('data/sounds/button.mp3')
click_sound.set_volume(0.5)
space_sound = pygame.mixer.Sound('data/sounds/space.mp3')
space_sound.set_volume(2)
laser_sound=pygame.mixer.Sound('data/sounds/laser.mp3')
laser_sound.set_volume(0.01)
upgrade_sound=pygame.mixer.Sound('data/sounds/upgrade.mp3')
upgrade_sound.set_volume(0.5)
coin_pick=pygame.mixer.Sound('data/sounds/coin_pick_up.mp3')
coin_pick.set_volume(0.1)
lighting=pygame.mixer.Sound('data/sounds/electric.mp3')
bomb=pygame.mixer.Sound('data/sounds/bomb.mp3')
small_explosion=pygame.mixer.Sound('data/sounds/small_explosion.mp3')
big_explosion=pygame.mixer.Sound('data/sounds/big_explosion.mp3')
hit=pygame.mixer.Sound('data/sounds/hit.mp3')
shell_sound=pygame.mixer.Sound('data/sounds/shell.mp3')
shell_sound.set_volume(0.3)
shell_sound2=pygame.mixer.Sound('data/sounds/shell2.mp3')
elec=pygame.mixer.Sound('data/sounds/elec.mp3')
elec.set_volume(0.5)
#玩家图片
PLAYER_IMAGE = load("data/images/warroir2.png")
PLAYER_IMAGE_ACC = load("data/images/warroir2_acc.png")
PLAYER_IMAGE_LEFT = load("data/images/warroir2_left.png")
PLAYER_IMAGE_RIGHT = load("data/images/warroir2_right.png")
PLAYER2_IMAGE = load("data/images/warroir2_pink.png")
PLAYER2_IMAGE_ACC = load("data/images/warroir2_acc_pink.png")
PLAYER2_IMAGE_LEFT = load("data/images/warroir2_left_pink.png")
PLAYER2_IMAGE_RIGHT = load("data/images/warroir2_right_pink.png")
PLAYER_IMAGE_UPGRADE = load("data/images/warroir_upgrade.png")
PLAYER_IMAGE_LEFT_UPGRADE = load("data/images/warroir2_left_upgrade.png")
PLAYER_IMAGE_RIGHT_UPGRADE = load("data/images/warroir2_right_upgrade.png")
#玩家操控
WSAD = [pygame.K_w, pygame.K_s, pygame.K_a, pygame.K_d,pygame.K_q]
UDLR = [pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT, pygame.K_RIGHT,pygame.K_l]
#火焰动画
FLAMES = [load("data/images/huouan_1.png"), load("data/images/huouan_2.png"), load("data/images/huouan_3.png")]
FLAMES_EMENY = [load("data/images/huouan1.png"), load("data/images/huouan2.png"), load("data/images/huouan3.png")]
#敌人图片
ENEMY_IMAGE = load("data/images/enemy_medium.png")
ENEMY_IMAGE4 = load("data/images/enemy_tiny.png",1.5)
ENEMY_IMAGE2 = load("data/images/enemy_small.png")
ENEMY_IMAGE3 = load("data/images/enemy_big.png",1.2)
ENEMY_FLAMES=[pygame.transform.flip(i, False, True) for i in FLAMES_EMENY]
#敌人子弹
BULLET_LASER2 = load("data/images/lase2r.png", 1.5)
BULLET_LASER2_ENEMY = load("data/images/laser_up2_enemy.png",1.5 )
BOSS_BULLET1=load("data/images/bossbullet1.png", 1.5)
BOSS_BULLET2=load("data/images/bossbullet2.png", 2.5)
BOSS_LASER=load2("data/images/bosslaser.png",3,14)
#BOSS
BOSS_BODY=load("data/images/boss_body.png",3)
BOSS_EARS=load("data/images/boss_ears.png",3)
BOSS_ARMS1=load("data/images/boss_arms.png",3)
BOSS_ARMS2=load("data/images/boss_arms2.png",3)
BOSS_ARMS3=load("data/images/boss_arms3.png",3)
BOSS_HANDS=load("data/images/boss_hands.png",3)
#玩家子弹
BULLET_LASER1 = load("data/images/laser1.png", 1.5)
BULLET_LASER_UP1=load("data/images/laser_up1.png", 1.5)
BULLET_LASER_UP2=load("data/images/laser_up2.png", 1.5)
BULLET_LASER_UP3=load("data/images/laser_up3.png", 1.5)
BULLET_LASER_UP4=load("data/images/laser_up3.png", 2.5)
BULLET_SHIELD=load("data/images/laser_shield.png", 1.5)
PIERCING_SHELL=load("data/images/piercing_shells.png",1)
PIERCING_SHELL_UP1=load("data/images/piercing_shells_up1.png",1)
PIERCING_SHELL_UP2=load("data/images/piercing_shells_up2.png",1)
PIERCING_SHELL_OUTLINE=load("data/images/piercing_shells_outline.png",1.5)
PIERCING_SHELL_OUTLINE2=load("data/images/piercing_shells_outline2.png",1.5)

#爆炸效果
EXPLOSION1=load_images_from_folder('data/images/explosion1')
EXPLOSION2=load_images_from_folder('data/images/explosion2')
#拾取物图片
SHIELD=load_images_from_folder('data/images/shield')
LIFE_COIN=load("data/images/life_coin.png",2)
SHIELD_COIN=load("data/images/shield_coin.png",2)
ALLY_COIN=load("data/images/ally_coin.png",2)
BOMB_IMAGE_THUMBNAIL=load("data/images/Plasma balls_thumbnail.png",0.8)
#背景
BACKGROUND0=load("data/images/background1.png")
BACKGROUND1=pygame.transform.scale(BACKGROUND0,( SCREEN_WIDTH,BACKGROUND0.get_height()*SCREEN_WIDTH/BACKGROUND0.get_width()))
#聚变闪电
BOMB_IMAGE = [load("data/images/Plasmaball/Plasma balls1.png",2),load("data/images/Plasmaball/Plasma balls2.png",2),load("data/images/Plasmaball/Plasma balls3.png",2),load("data/images/Plasmaball/Plasma balls4.png",2)\
              ,load("data/images/Plasmaball/Plasma balls5.png",2),load("data/images/Plasmaball/Plasma balls6.png",2),load("data/images/Plasmaball/Plasma balls7.png",2.5),load("data/images/Plasmaball/Plasma balls8.png",3)\
                ,load("data/images/Plasmaball/Plasma balls9.png",3.5),load("data/images/Plasmaball/Plasma balls10.png",4)]

