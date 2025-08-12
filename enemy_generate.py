import json
import pygame

from enemy import *
class Enemy_generater():
    def __init__(self):
        self.time=0
        self.difficulty=0
        self.timer1=240
        self.timer2 = 0
        self.interval = 0
        self.waves ={
            1:[lambda: self.generate_enemy_random(enemy_medium, 1)],

            2:[
            lambda: self.generate_enemy_random(enemy_medium, 1),
            lambda: self.generate_enemy_at(random.choice(player_group.sprites()).position.x,enemy_tiny,3,240),
                       ]*3,
            3:[
            lambda: self.generate_linear_enemy(enemy_small,(0,0),(SCREEN_WIDTH,SCREEN_HEIGHT/2),5,2),
            lambda: self.generate_linear_enemy(enemy_small, (SCREEN_WIDTH, 0), (0, SCREEN_HEIGHT / 2), 5,2),
            lambda: self.generate_enemy_random(enemy_medium, 2,120),
                       ]*2,
            4:[lambda: self.ramdom_emeny(5),
               lambda: self.generate_enemy_at(random.choice(player_group.sprites()).position.x, enemy_small, 3, 240),
               ]*2+
            [lambda: self.generate_enemy_at(random.choice(player_group.sprites()).position.x,enemy_tiny,3,180)]*3,
            5:[lambda: self.generate_enemy_random(enemy_medium, 1),
            lambda: self.generate_enemy_random(enemy_medium, 2),
            lambda: self.generate_linear_enemy(enemy_small,(SCREEN_WIDTH,SCREEN_HEIGHT/2),(0,SCREEN_HEIGHT),10,True,360),
            ]*2,
            6:[lambda: self.generate_enemy_random(enemy_medium, 1),
            lambda: self.generate_enemy_random(enemy_medium, 2),
            lambda: self.generate_linear_enemy(enemy_small,(0,SCREEN_HEIGHT/2),(SCREEN_WIDTH,SCREEN_HEIGHT),10,True,360),
            ]*2,
            7: [lambda: self.generate_enemy_random(enemy_big, 2)],
            8: [lambda: self.ramdom_emeny(15,360),
                lambda: self.generate_linear_enemy(enemy_small, (SCREEN_WIDTH/2, 0), (SCREEN_WIDTH/3, SCREEN_HEIGHT), 20, 2),
                lambda: self.generate_linear_enemy(enemy_small, (SCREEN_WIDTH / 2, 0),(SCREEN_WIDTH *2/ 3, SCREEN_HEIGHT), 20, 2,600),
                lambda: self.difficulty_add()
                ],
            9:[lambda :self.generate_enemy_random(enemy_small,1,5)
               ]*100,
            10: [lambda: self.generate_enemy_random(enemy_medium, 3),
            lambda: self.generate_enemy_random(enemy_medium, 3),
            lambda: self.generate_linear_enemy(enemy_small,(0,SCREEN_HEIGHT/2),(SCREEN_WIDTH,SCREEN_HEIGHT),10,True,360)
            ,lambda: self.generate_linear_enemy(enemy_small,(0,0),(SCREEN_WIDTH,SCREEN_HEIGHT/2),10,True,360)
            ]*2,

            11: [lambda: self.generate_enemy_at(SCREEN_WIDTH/2, enemy_small, 15, 0),
                   lambda: self.generate_enemy_random(enemy_medium, 3),
                 lambda: self.generate_enemy_at(SCREEN_WIDTH / 2, enemy_small, 15, 0),
                lambda: self.generate_enemy_at(random.choice(player_group.sprites()).position.x, enemy_tiny, 3, 240),
                   lambda: self.generate_linear_enemy(enemy_tiny,(random.choice(player_group.sprites()).position.x+300,0), (random.choice(player_group.sprites()).position.x,SCREEN_HEIGHT), 3),
               ] * 3,
            12: [
                   lambda: self.generate_linear_enemy(enemy_small, (0, 0), (SCREEN_WIDTH, SCREEN_HEIGHT / 2), 5, True),
                   lambda: self.generate_linear_enemy(enemy_small, (0, SCREEN_HEIGHT / 2),(SCREEN_WIDTH, 0),  5, True),
                   lambda: self.generate_enemy_random(enemy_medium, 2, 120),
               ] * 2,
            13: [lambda: self.ramdom_emeny(8),
                lambda: self.generate_enemy_at(random.choice(player_group.sprites()).position.x, enemy_small, 5, 240),
                ] * 2 +
               [lambda: self.generate_enemy_at(random.choice(player_group.sprites()).position.x, enemy_tiny, 5, 180)] * 3,
            14: [lambda: self.generate_enemy_random(enemy_medium, 1),
                lambda: self.generate_enemy_random(enemy_medium, 2),
                lambda: self.generate_linear_enemy(enemy_small, (SCREEN_WIDTH, SCREEN_HEIGHT / 2), (0, SCREEN_HEIGHT),
                                                   10, True, 360),
                ] * 2,
            15: [lambda: self.generate_enemy_random(enemy_medium, 5),
                lambda: self.generate_linear_enemy(enemy_small, (0, SCREEN_HEIGHT / 2), (SCREEN_WIDTH, SCREEN_HEIGHT),
                                                   10, True, 360),
                ] * 2,
            16: [lambda: self.generate_enemy_random(enemy_big, 2),
                 lambda: self.generate_enemy_random(enemy_medium, 5)],
            17: [lambda: self.ramdom_emeny(15, 360),
                 lambda: self.generate_enemy_random(enemy_big, 2,360),
                 lambda: self.ramdom_emeny(15, 360),
                 lambda: self.difficulty_add(),
                ],
            18: [
                    lambda: self.generate_enemy_random(enemy_small, 1, 5)
                ] * 100,
            19: [lambda: self.generate_enemy_random(enemy_medium, 3),
                 lambda: self.generate_enemy_random(enemy_medium, 3),
                 lambda: self.generate_linear_enemy(enemy_small, (0, SCREEN_HEIGHT / 2), (SCREEN_WIDTH, SCREEN_HEIGHT),10, True, 360),
                 lambda: self.generate_linear_enemy(enemy_small, (0, 0), (SCREEN_WIDTH, SCREEN_HEIGHT / 2), 10, True,
                                                    360)
                 ] * 2,

            20: [
                    lambda: self.generate_enemy_random(enemy_medium, 1),
                    lambda: self.generate_enemy_at(random.choice(player_group.sprites()).position.x, enemy_tiny, 3, 240),
                    lambda: self.generate_linear_enemy(enemy_tiny, (random.choice(player_group.sprites()).position.x + 300, 0),
                                                       (random.choice(player_group.sprites()).position.x, SCREEN_HEIGHT), 3),
                ] * 3,
            21: [
                    lambda: self.generate_linear_enemy(enemy_small, (0, 0), (SCREEN_WIDTH, SCREEN_HEIGHT / 2), 5, True),
                    lambda: self.generate_linear_enemy(enemy_small, (SCREEN_WIDTH, 0), (0, SCREEN_HEIGHT / 2), 5, True),
                    lambda: self.generate_linear_enemy(enemy_small, (0, SCREEN_HEIGHT / 2),(SCREEN_WIDTH, SCREEN_HEIGHT),  5, True),
                    lambda: self.generate_linear_enemy(enemy_small, (SCREEN_WIDTH, SCREEN_HEIGHT / 2),(0, SCREEN_HEIGHT),  5, True),
                    lambda: self.generate_enemy_random(enemy_medium, 2, 120),
                ] * 2,
            22: [lambda: self.ramdom_emeny(8),
                 lambda: self.generate_enemy_at(random.choice(player_group.sprites()).position.x, enemy_small, 5, 240),
                 ] * 2 +
                [lambda: self.generate_enemy_at(random.choice(player_group.sprites()).position.x, enemy_tiny, 5, 180)] * 3,
            23: [lambda: self.generate_enemy_random(enemy_medium, 1),
                 lambda: self.generate_enemy_random(enemy_medium, 2),
                 lambda: self.generate_linear_enemy(enemy_small, (SCREEN_WIDTH, SCREEN_HEIGHT / 2), (0, SCREEN_HEIGHT),
                                                    10, True, 360),
                 ] * 2,
            24: [lambda: self.generate_enemy_random(enemy_medium, 5)]+[
                    lambda: self.generate_enemy_random(enemy_tiny, 1, 5)
                ] * 50,

            25: [lambda: self.generate_enemy_random(enemy_big, 4),
                 lambda: self.generate_enemy_random(enemy_medium, 5)],
            26: [lambda: self.ramdom_emeny(15, 360),
                 lambda: self.generate_enemy_random(enemy_big, 2, 360),
                 lambda: self.ramdom_emeny(15, 360),
                 lambda: self.difficulty_add(),
                 ],
            27: [
                    lambda: self.generate_enemy_random(enemy_small, 1, 5)
                ] * 100,
            28:[lambda: self.generate_enemy_random(enemy_big, 3, 360)],
            29:[lambda :self.ramdom_emeny(1,20)]*100+[lambda: self.generate_enemy_random(enemy_big, 1, 60)]*2,
            30:[lambda :self.boss(1800)]+[lambda :self.ramdom_emeny(1,20)]*5
        }
        self.current_wave=0
        self.enemy_queue=[]




    def update(self):
        self.time+=1

        self.timer2+=1
        if self.timer1>600:
            self.current_wave+=1
            if self.current_wave in self.waves:
                for func in self.waves[self.current_wave]:
                    self.enemy_queue.append(func)

            self.timer1=0
        if len(enemy_group)<=self.difficulty+1:
            self.timer1+=1
        if self.timer2>self.interval:
            self.timer2=0
            if self.enemy_queue:
                self.interval = 0
                func = self.enemy_queue.pop(0)
                func()

    def set_interval(self, interval):
        self.interval = interval
    def difficulty_add(self):
        self.difficulty+=1
    def generate_enemy_random(self,enemy,number=1,interval=60):
        for i in range(number):
            position = (random.uniform(0, SCREEN_WIDTH),random.uniform(0, SCREEN_HEIGHT / 5))
            E= enemy(position,self.difficulty)
            enemy_group.add(E)
        self.set_interval(interval)
    def generate_enemy_at(self,x,enemy,num=1,interval=60):
        for i in range(num):
            position = (x+(i-num//2)*60,random.uniform(0,SCREEN_HEIGHT/2))
            E= enemy(position,self.difficulty)
            enemy_group.add(E)
        self.set_interval(interval)
    def generate_linear_enemy(self,enemy,start,end,number=1,target=False,interval=60):
        start=pygame.Vector2(start)
        end= pygame.Vector2(end)
        for i in range(number):
            E = enemy((SCREEN_WIDTH,0),self.difficulty)
            offset=i*100*(end-start).normalize()
            E.setpath(start-offset,end)
            if isinstance(E,enemy_small):
                if target:
                    if target==2:
                        E.bullet_count=0
                    E.target=True
            else:
                E.rotate()
            enemy_group.add(E)


        self.set_interval(interval)
    def ramdom_emeny(self,number,interval=60):
        for i in range(number):
            c=random.choice([enemy_tiny,enemy_small,enemy_medium])
            self.generate_enemy_random(c,1)
        self.set_interval(interval)
    def boss(self,interval):
        BOSS=Boss((SCREEN_WIDTH/2,SCREEN_HEIGHT/3))
        enemy_group.add(BOSS)
        self.set_interval(interval)

