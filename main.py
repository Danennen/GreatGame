
import sys
from player import *
from enemy_generate import *

# 窗口初始化位于constant中
pygame.display.set_caption('SKYWARRIOR')  # 设置标题
clock = pygame.time.Clock()
#添加玩家



# 设置字体

is_paused = False


# 菜单选项
def draw_fading_text(screen, text, font, color, position, alpha):
    # 创建一个文本表面
    text_surface = font.render(text, True, color)
    # 创建一个与文本表面相同大小的透明表面
    text_surface_with_alpha = pygame.Surface(text_surface.get_size(), pygame.SRCALPHA)
    # 设置透明度
    text_surface_with_alpha.set_alpha(alpha)
    # 将文本绘制到透明表面上
    text_surface_with_alpha.blit(text_surface, (0, 0))
    rect=text_surface_with_alpha.get_rect(center=position)
    # 将透明表面绘制到屏幕上
    screen.blit(text_surface_with_alpha, rect)
class Button:
    def __init__(self, text, pos):
        self.text = text
        self.text1=font.render(text, True, (100,100,100))
        self.rect = self.text1.get_rect(center=pos)
        self.surface = pygame.Surface((self.rect.width, self.rect.height))
        self.surface.blit(self.text1, (0,0))
    def show(self):
        # 检测鼠标是否悬停在按钮上
        if self.is_hovered():
            self.text1 = font.render(self.text, True, (255, 255, 255))
        else:
            self.text1 = font.render(self.text, True, (100, 100, 100))
        screen.blit(self.text1, self.rect)

    def is_hovered(self):
        x, y = pygame.mouse.get_pos()
        return self.rect.collidepoint(x, y)

    def click(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.is_hovered():
                click_sound.play()
                return True
        return False




def draw_player_info():
    if player_group:
        bombs = player_group.sprites()[0].bombs
        bombs_text = font2.render(f"闪电漩涡: {bombs}", True, (255, 255, 255))
        bombs_rect = bombs_text.get_rect(bottomleft=(10, SCREEN_HEIGHT -50))
        screen.blit(bombs_text, bombs_rect)
        bombs_text = font2.render(f"等级: {player_group.sprites()[0].level}", True, (255, 255, 255))
        bombs_rect = bombs_text.get_rect(bottomleft=(10, SCREEN_HEIGHT-100))
        screen.blit(bombs_text, bombs_rect)
        bombs_text = font2.render(f"当前波数: {enemy_generate.current_wave}/30", True, (255, 255, 255))
        bombs_rect = bombs_text.get_rect(topleft=(0,0))
        screen.blit(bombs_text, bombs_rect)

        if gamemode == 2  and len(player_group)==2:
            # 在屏幕上绘制文本
            bombs = player_group.sprites()[1].bombs
            bombs_text = font2.render(f"闪电漩涡: {bombs}", True, (255, 255, 255))
            # 获取文本的矩形区域

            bombs_rect = bombs_text.get_rect(bottomright=(SCREEN_WIDTH-50, SCREEN_HEIGHT - 50))


            screen.blit(bombs_text, bombs_rect)
            bombs_text = font2.render(f"等级: {player_group.sprites()[1].level}", True, (255, 255, 255))
            bombs_rect = bombs_text.get_rect(bottomright=(SCREEN_WIDTH-50, SCREEN_HEIGHT -100))
            screen.blit(bombs_text, bombs_rect)

def draw_instruction_screen():
    screen.fill((0, 0, 0))  # 清屏
    
    # 创建一个半透明的背景
    overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    overlay.set_alpha(128)
    overlay.fill((0, 0, 0))
    screen.blit(overlay, (0, 0))
    exit_button_instruction.show()
    
    # 游戏说明文本
    instructions = [
        "游戏说明",
        "",
        "玩家一/玩家二 移动: WASD / 方向键",
        "发射: 自动",
        "暂停: ESC",
        "玩家一/玩家二 使用闪电漩涡: Q/L",
        "",
        "收集绿色能量提升等级",
        "躲避敌人的攻击",
        "",
        "提升等级时可以选择升级"
        "玩家一/玩家二 切换升级选项：'1' '2' / ','  '.' ",
        "玩家一/玩家二 选择升级选项：空格/“/”",
        "按 ESC 返回主菜单"
        "作者：未来2405曹洪睿，任何bug或意见请联系15309818019"
        ,
    ]
    
    # 绘制说明文本
    y_offset = 100
    for line in instructions:
        if line == "游戏说明":  # 标题使用大号字体
            text = font3.render(line, True, (255, 255, 255))
        else:  # 其他文本使用小号字体
            text = font2.render(line, True, (255, 255, 255))
        text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
        screen.blit(text, text_rect)
        y_offset += 40

def show_instructions():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if exit_button_instruction.click(event):
                return  # 返回主菜
        draw_instruction_screen()
        pygame.display.flip()

def main_menu():
    while True:

        screen.blit(BACKGROUND1,(0,0))
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)  # 设置透明度（0-255）
        overlay.fill((0, 0, 0))  # 填充为黑色
        screen.blit(overlay, (0, 0))
        # 清屏

        color = (255, 0, 0)
        text = font3.render("SkyWarrior", True, color)
        text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 200))

        screen.blit(text, text_rect)
        highscore = font.render(f"最高得分: {max_score}", True, (255, 255, 255))
        screen.blit(highscore, highscore.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2-400)))
        
        # 显示所有按钮
        start_single_player_button.show()
        start_two_player_button.show()
        quit_button.show()
        continue_button_main.show()
        instruction_button.show()  # 添加说明按钮
        
        for event in pygame.event.get():
            if start_single_player_button.click(event):
                for sprite in enemy_group:
                    sprite.kill()
                for sprite in all_sprites:
                    sprite.kill()
                start_single_player_mode()
            elif start_two_player_button.click(event):
                for sprite in enemy_group:
                    sprite.kill()
                for sprite in all_sprites:
                    sprite.kill()
                start_two_player_mode()
            elif quit_button.click(event):
                pygame.quit()
                sys.exit()
            elif continue_button_main.click(event):
                if player_group:
                    main()
            elif instruction_button.click(event):  # 处理说明按钮点击
                show_instructions()

        pygame.display.flip()
def show_game_over_screen(y1,y2,text):
    if player_group_died:
        for player in player_group_died:
            player.kill()
    font = pygame.font.Font(None, 100)
    color = (255, 255, 255)
    alpha = 0
    background_image = BACKGROUND1
    score =f"Finalscore:{current_score[0]}"
    global max_score
    save_high_score(max(current_score[0],max_score))
    max_score=max(current_score[0],max_score)
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif exit_button.click(event):

                return

        # 更新背景位置
        y1 += (255-alpha)/255
        y2 += (255-alpha)/255

        # 如果背景完全滚出屏幕，则重置位置
        if y1 >= bg_height:
            y1 = -bg_height
        if y2 >= bg_height:
            y2 = -bg_height



        # 绘制背景
        screen.blit(background_image, (0, y1))
        screen.blit(background_image, (0, y2))
        exit_button.show()

        all_sprites.update()
        all_sprites.draw(screen)
        # 绘制逐渐浮现的文字
        if alpha < 255:
            alpha += 1  # 增加透明度
        draw_fading_text(screen, text, font, color, (screen.get_width() // 2, screen.get_height() // 2-200), alpha)
        draw_fading_text(screen, score, font, color, (screen.get_width() // 2, screen.get_height() // 2-100), alpha)
        pygame.display.flip()
        pygame.time.Clock().tick(60)
def draw_pause_menu():
    # 创建一个半透明的覆盖层
    overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    overlay.set_alpha(128)  # 设置透明度（0-255）
    overlay.fill((0, 0, 0))  # 填充为黑色
    screen.blit(overlay, (0, 0))  # 绘制覆盖层

    # 绘制按钮
    continue_button.show()
    exit_button.show()



def start_single_player_mode():
    print("启动单人模式")


    player = Player(PLAYER_IMAGE, 30, (SCREEN_WIDTH // 3,SCREEN_HEIGHT*2/3))
    player_group.add([player])

    global enemy_generate
    enemy_generate = Enemy_generater()
    global gamemode
    gamemode=1

    main()
    return

    # 在这里初始化和启动单人模式游戏
def start_two_player_mode():

    print("启动双人模式")
    player = Player(PLAYER_IMAGE, 30,(SCREEN_WIDTH // 3,SCREEN_HEIGHT*2/3))
    player2 = Player(PLAYER_IMAGE, 30, (SCREEN_WIDTH * 2 // 3,SCREEN_HEIGHT*2/3))
    player2.scheme = UDLR
    player2.all_image = [PLAYER2_IMAGE, PLAYER2_IMAGE_LEFT, PLAYER2_IMAGE_RIGHT, PLAYER2_IMAGE_ACC]
    player_group.add([player, player2])
    global enemy_generate
    enemy_generate = Enemy_generater()
    global gamemode
    gamemode = 2
    main()
    return

def display_end_message(screen):
    end_font = pygame.font.SysFont('Arial', 50)
    end_text = end_font.render('游戏通关', True, (255, 255, 255))
    text_rect = end_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
    screen.blit(end_text, text_rect)
    pygame.display.flip()
    pygame.time.wait(3000)


def main():
    global is_paused
    is_paused=False
    scroll_speed = 1
    background_image = BACKGROUND1
    global bg_width, bg_height
    bg_width, bg_height = background_image.get_size()
  # 初始化背景位置
    y1 = 0

    y2 = bg_height

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if continue_button.click(event):
                is_paused = not is_paused
            if exit_button.click(event):
                return
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE  :
                    is_paused = not is_paused

                # 处理升级选择
                for player in player_group:
                    if player.choosing_upgrade:
                        player.handle_upgrade_choice(event.key)

        # 检查是否有玩家正在慢动作状态
        slow_motion = any(player.slow_motion_duration > 0 for player in player_group)

        if len(player_group)==0:

            show_game_over_screen(y1,y2,"Game over")
            return

        else:
            if is_paused:
                screen.blit(background_image, (0, y1))
                screen.blit(background_image, (0, y2))
                all_sprites.draw(screen)
                draw_pause_menu()
            else:
                y1 += scroll_speed
                y2 += scroll_speed

                # 如果背景完全滚出屏幕，则重置位置
                if y1 >= bg_height:
                    y1 = -bg_height
                if y2 >= bg_height:
                    y2 = -bg_height

                # 绘制背景
                screen.blit(background_image, (0, y1))
                screen.blit(background_image, (0, y2))
                all_sprites.update()
                enemy_generate.update()
                draw_player_info()
                all_sprites.draw(screen)
                for player in player_group:
                    player.draw_upgrade_options(screen)
                if player_group:
                    if player_group.sprites()[0].boss_defeated:
                        # 玩家飞机向上飞出屏幕
                        for player in player_group:
                            player.rect.centery -= 5
                            if player.rect.centery < -100:
                                show_game_over_screen(y1, y2,"You win")
                                return
                            else:
                                screen.blit(PLAYER_IMAGE, player.rect)


            pygame.display.flip()
            # 根据是否在慢动作状态设置不同的帧率


            if slow_motion:
                clock.tick(FPS // 2)  # 降低帧率到一半
            else:
                clock.tick(FPS)  # 正常帧率
pygame.mixer.init()

pygame.mixer.music.load('data/sounds/bachtoccataandfugueindminor.mp3')
pygame.mixer.music.set_volume(0.3)
  # 设置环境音效音量
space_sound.play(-1)
    # 播放背景音乐，-1 表示无限循环
pygame.mixer.music.play(-1)
continue_button = Button("继续", (SCREEN_WIDTH // 2 , SCREEN_HEIGHT // 2 - 50))
exit_button = Button("返回主菜单", (SCREEN_WIDTH // 2 , SCREEN_HEIGHT // 2 + 50))
exit_button_instruction = Button("返回主菜单", (SCREEN_WIDTH // 2 , SCREEN_HEIGHT // 2 + 150))
start_single_player_button=Button("单人模式", (SCREEN_WIDTH // 2 , SCREEN_HEIGHT // 2 - 80))
start_two_player_button=Button("双人模式", (SCREEN_WIDTH // 2 , SCREEN_HEIGHT // 2 ))
quit_button=Button("结束游戏", (SCREEN_WIDTH //2 , SCREEN_HEIGHT // 2 +240))
continue_button_main = Button("继续游戏", (SCREEN_WIDTH // 2 , SCREEN_HEIGHT // 2 + 80))
instruction_button = Button("游戏说明", (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 160))
if __name__ == "__main__":


    main_menu()