class Game:
    def __init__(self):
        pygame.init() #it can help to initialize the pygame package
        pygame.mixer.init()
        self.suface=pygame.display.set_mode((1000,800)) ## it helps creat a screen where the snake is move
        self.Snak=snake(self.suface,1)##here we an object of snake and through this we call a default constructor
        self.Snak.draw()## here we call draw function for draw the snake
        self.apple=Apple(self.suface)## creating an object of apple
    def score(self):
        font=pygame.font.SysFont('arial',30)
        score=font.render(f"score : {self.Snak.length-1}",True,(255,255,255))
        self.suface.blit(score,(850,10))
    def cross(self,x1,y1,x2,y2):
        if x1>=x2 and x1<x2 + size:
            if y1>=y2 and y1<y2 + size:
                return True
        return False
    
    def show_game_over(self):
        self.suface.fill((118,181,197))
        Font=pygame.font.SysFont('arial',30)
        line1=Font.render(f"Game is over  : your score is  : {self.Snak.length-1}",True,(255,255,255))
        self.suface.blit(line1,(200,300))
        line2=Font.render(f"To play again press enter  : To exit press Escape  :",True,(255,255,255))
        self.suface.blit(line2,(200,350))
        pygame.display.flip()      
                
    def reser(self):
        self.Snak=snake(self.suface,1)
        self.apple=Apple(self.suface)
        
    def run(self):
        running=True
        pause=False
        while running:
            for event in pygame.event.get():
                if event.type==KEYDOWN:
                    if event.key==K_ESCAPE:
                        running=False
                    if event.key==K_RETURN:
                        pause=False
                    if not pause:
                        if event.key==K_UP:
                            self.Snak.move_up()     
                        if event.key==K_DOWN:
                            self.Snak.move_down()
                        if event.key==K_LEFT:
                            self.Snak.move_Left()
                        if event.key==K_RIGHT:
                            self.Snak.move_Right()
                elif event.type==QUIT:
                    running=False
            try:
                if not pause:
                    self.play()
            except Exception as e:
                self.show_game_over()
                pause=True
                self.reser()
            time.sleep(0.2)
    
    def play_sound(self,sound):
        if sound =="ding":
            sound=pygame.mixer.Sound("ding.mp3")       
        elif sound=="crash":
            sound=pygame.mixer.Sound("crash.mp3")
        pygame.mixer.Sound.play(sound)     
             
    def play(self):
        self.Snak.walk()
        self.apple.draw()
        #snake coliding with apple 
        if self.cross(self.Snak.x[0],self.Snak.y[0],self.apple.x,self.apple.y):
            self.play_sound("ding")
            self.Snak.increment_length()
            self.apple.move()
        self.score()
        pygame.display.flip()
        #snake coliding with itself 
        for i in range(2,self.Snak.length):
            if self.cross(self.Snak.x[0],self.Snak.y[0],self.Snak.x[i],self.Snak.y[i]):
                self.play_sound("crash")
                raise "Game over"
               
class Apple:
    def __init__(self,suface):
        self.image=pygame.image.load("apple.jpg")
        self.x=60
        self.y=60
        self.surface=suface
        
    def draw(self):
        self.surface.blit(self.image,(self.x,self.y))
        pygame.display.flip()
    def move(self):
        self.x=random.randint(1,24)*size
        self.y=random.randint(1,19)*size
        
size=40
      
class snake:
    
    def __init__(self,screen,length):
        self.length=length
        self.display=screen
        self.block=pygame.image.load("block.jpg")
        self.x=[40]*length
        self.y=[40]*length
        self.direction="Down"
        
    def increment_length(self):
        self.length+=1
        self.x.append(-1)
        self.y.append(-1)
     
    def move_up(self):
        self.direction="Up"
    def move_down(self):
        self.direction="Down"
    def move_Right(self):
        self.direction="Right"
    def move_Left(self):
        self.direction="Left"
    def walk(self):
        for i in range (self.length-1,0,-1):
            self.x[i]=self.x[i-1] 
            self.y[i]=self.y[i-1]
        if self.direction == 'Left':
            self.x[0] -= size
        if self.direction == 'Right':
            self.x[0] += size
        if self.direction == 'Up':
            self.y[0] -= size
        if self.direction == 'Down':
            self.y[0] += size

        self.draw()
          
    def draw(self):
        self.display.fill((118,181,197))
        for i in range(self.length):
            self.display.blit(self.block,(self.x[i],self.y[i]))
            pygame.display.flip()
               
import pygame
import time
import random
from pygame.locals import *
game=Game()
game.run()

