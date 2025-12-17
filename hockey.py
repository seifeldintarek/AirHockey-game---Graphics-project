import pygame
import time
from pygame.locals import *

pygame.init()
pygame.mixer.init()

hit_sound = pygame.mixer.Sound("hit.wav")
goal_sound = pygame.mixer.Sound("goal.mp3")
win_sound = pygame.mixer.Sound("win.mp3")

white = (255,255,255)
black = (0,0,0)
green = (0,150,0)
red = (255,0,0)
blue = (0,0,255)
light_blue = (147,251,253)

#Clock initialized
clock= pygame.time.Clock()
#Board Size
screen= pygame.display.set_mode((800,600))
#dividing line
divline1 = screen.get_width()/2, 0
divline2 = screen.get_width()/2 ,screen.get_height()
#Caption
pygame.display.set_caption('Air Hockey!')
#Font Sizes
smallfont = pygame.font.SysFont("comicsansms" , 25)
medfont = pygame.font.SysFont("comicsansms" , 45)
largefont = pygame.font.SysFont("comicsansms" , 65)

# Pad Class Definition
class Pad:
    def __init__(self, x, y, color, radius=25):
        self.x = x
        self.y = y
        self.color = color
        self.radius = radius
        self.rect = pygame.Rect(x - radius, y - radius, radius * 2, radius * 2)
    
    def draw(self, surface):
        # Draw outer circle (darker shade)
        outer_color = tuple(max(0, c - 50) for c in self.color)
        pygame.draw.circle(surface, outer_color, (int(self.x), int(self.y)), self.radius + 2)
        # Draw main circle
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.radius)
        # Draw inner highlight
        highlight_color = tuple(min(255, c + 80) for c in self.color)
        pygame.draw.circle(surface, highlight_color, (int(self.x - 3), int(self.y - 3)), self.radius // 3)
    
    def update_position(self):
        self.rect.x = self.x - self.radius
        self.rect.y = self.y - self.radius

# Disc Class Definition
class Disc:
    def __init__(self, x, y, radius=18):
        self.x = x
        self.y = y
        self.radius = radius
        self.rect = pygame.Rect(x - radius, y - radius, radius * 2, radius * 2)
    
    def draw(self, surface):
        # Draw outer dark ring
        pygame.draw.circle(surface, (50, 50, 50), (int(self.x), int(self.y)), self.radius + 2)
        # Draw main disc body (yellow/gold color)
        pygame.draw.circle(surface, (255, 215, 0), (int(self.x), int(self.y)), self.radius)
        # Draw inner ring detail
        pygame.draw.circle(surface, (200, 180, 0), (int(self.x), int(self.y)), self.radius - 3, 2)
        # Draw center highlight
        pygame.draw.circle(surface, (255, 255, 150), (int(self.x - 2), int(self.y - 2)), self.radius // 4)
    
    def update_position(self):
        self.rect.x = self.x - self.radius
        self.rect.y = self.y - self.radius

#Create Game Objects
goalheight = 50
goalwidth = 20
goal1 = pygame.Rect(0,screen.get_height()/2 - 50,10,100)
goal2 = pygame.Rect(screen.get_width()-10,screen.get_height()/2 - goalheight,10,100)

# Create Pad objects instead of rectangles
paddle1 = Pad(screen.get_width()/2 - 200, screen.get_height()/2, green)
paddle2 = Pad(screen.get_width()/2 + 200, screen.get_height()/2, red)

paddleVelocity= 4

# Create Disc object instead of rectangle
disc = Disc(screen.get_width()/2, screen.get_height()/2)

discVelocity= [5,5]

#Score
score1,score2 = 0,0
serveDirection=1

def resetPuck():
    discVelocity[0]=5*serveDirection
    discVelocity[1]=5*serveDirection
    print(score1,score2)
    disc.x= screen.get_width()/2
    disc.y= screen.get_height()/2
    disc.update_position()

def text_objects(text,color,size):
    if size == "small":
        textSurface = smallfont.render(text , True , color)
    elif size == "medium":
        textSurface = medfont.render(text , True , color)   
    elif size == "large":
        textSurface = largefont.render(text , True , color) 
    return textSurface , textSurface.get_rect()

def pause():
    paused = True
    message_to_screen("Paused",black,-100,size="large")
    message_to_screen("Press c to continue , q to quit",black,25)
    pygame.display.update()
    while paused:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_c:
                    paused = False

                elif event.key == pygame.K_q:
                    pygame.quit()
                    quit()
        clock.tick(5)    

def message_to_screen(msg,color,y_displace=0,x_displace=0,size = "small"):
    textSurf, textRect = text_objects(msg,color,size)
    textRect.center = (screen.get_width()/2+x_displace) , ((screen.get_height()/2) + y_displace)
    screen.blit(textSurf,textRect)


def gameLoop():
    win_sound.stop()
    score1,score2=0,0
    gameExit = False
    while not gameExit:
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                gameExit = True
            if event.type == pygame.KEYDOWN:
                if event.key == K_p:
                    pause()

# ---- CONTINUOUS KEY INPUT ----
        keys = pygame.key.get_pressed()

        # Player 1 (WASD)
        up2    = keys[K_w]
        down2  = keys[K_s]
        left2  = keys[K_a]
        right2 = keys[K_d]

        # Player 2 (Arrow keys)
        up     = keys[K_UP]
        down   = keys[K_DOWN]
        left   = keys[K_LEFT]
        right  = keys[K_RIGHT]

        #Update Paddle1
        paddle1.y+=(down2-up2)*paddleVelocity
        paddle1.x+=(right2-left2)*paddleVelocity
        if paddle1.y < paddle1.radius:
            paddle1.y = paddle1.radius
        elif paddle1.y > screen.get_height() - paddle1.radius:
            paddle1.y = screen.get_height() - paddle1.radius
        if paddle1.x < paddle1.radius:
            paddle1.x = paddle1.radius
        elif paddle1.x > screen.get_width()/2 - paddle1.radius:
            paddle1.x = screen.get_width()/2 - paddle1.radius
        paddle1.update_position()

        #Update Paddle2
        paddle2.y += (down-up)*paddleVelocity
        paddle2.x += (right-left)*paddleVelocity
        if paddle2.y < paddle2.radius:
            paddle2.y = paddle2.radius
        elif paddle2.y > screen.get_height() - paddle2.radius:
            paddle2.y = screen.get_height() - paddle2.radius
        if paddle2.x > screen.get_width() - paddle2.radius:
            paddle2.x = screen.get_width() - paddle2.radius
        elif paddle2.x < screen.get_width()/2 + paddle2.radius:
            paddle2.x = screen.get_width()/2 + paddle2.radius
        paddle2.update_position()

        #Update Puck
        disc.x+=discVelocity[0]
        disc.y+=discVelocity[1]
        disc.update_position()
        
        if (disc.x - disc.radius <= 0 and 
        (disc.y <= screen.get_height()/2 + goalheight) and (disc.y >= screen.get_height()/2 - goalheight)):
            goal_sound.play()
            score2+=1
            resetPuck()
            if(score2 == 5):
                message_to_screen("Player 2 Wins!",black,0,0,"large")
                win_sound.play()
                pygame.display.update()
                pygame.time.delay(10000)
                gameLoop()

        elif (disc.x + disc.radius >= screen.get_width()) and (disc.y <= screen.get_height()/2 + goalheight) and (disc.y >= screen.get_height()/2 - goalheight):
            goal_sound.play()
            score1+=1
            resetPuck()
            if(score1 == 5):
                message_to_screen("Player 1 Wins!",black,0,0,"large")
                win_sound.play()
                pygame.display.update()
                pygame.time.delay(10000)
                gameLoop()

        elif disc.x - disc.radius < 0 or disc.x + disc.radius > screen.get_width():
            hit_sound.play()
            discVelocity[0]*=-1

        if disc.y - disc.radius < 0 or disc.y + disc.radius > screen.get_height():
            hit_sound.play()
            discVelocity[1]*=-1

        if disc.rect.colliderect(paddle1.rect) or disc.rect.colliderect(paddle2.rect):
            hit_sound.play()
            discVelocity[0]*=-1
            # discVelocity[1]*=-1


        #Render Logic
        light_blue = (147, 251, 253)
        screen.fill(light_blue)
        message_to_screen("Player 1",green,-250,-150,"small")
        message_to_screen(str(score1),green,-200,-150,"small")
        message_to_screen("Player 2",red,-250,150,"small")
        message_to_screen(str(score2),red,-200,150,"small")
        
        # Draw pads using the class method
        paddle1.draw(screen)
        paddle2.draw(screen)
        
        pygame.draw.rect(screen,light_blue,goal1)
        pygame.draw.rect(screen,light_blue,goal2)  
        
        # Draw disc using the class method
        disc.draw(screen)   
        
        pygame.draw.circle(screen, white , (screen.get_width()/2, screen.get_height()/2), screen.get_width()/10,5)
        #boundaries and center line
        pygame.draw.line(screen , white , divline1, divline2 ,5 )
        pygame.draw.line(screen, green,(0,0), (screen.get_width()/2 - 5,0) ,5)
        pygame.draw.line(screen, green,(0,screen.get_height()), (screen.get_width()/2 - 5,screen.get_height()) ,5)
        pygame.draw.line(screen, red, (screen.get_width()/2+5,0), (screen.get_width() ,0) ,5)
        pygame.draw.line(screen, red, (screen.get_width()/2 + 5,screen.get_height()) , (screen.get_width(),screen.get_height()) ,5)
        pygame.draw.line(screen, green, (0,0), (0,screen.get_height()/2-goalheight) ,5)
        pygame.draw.line(screen, green, (0,screen.get_height()/2 + goalheight), (0,screen.get_height()) ,5)
        pygame.draw.line(screen, red, (screen.get_width(),0), (screen.get_width(),screen.get_height()/2-goalheight) ,5)
        pygame.draw.line(screen, red, (screen.get_width(),screen.get_height()/2 + goalheight), (screen.get_width(),screen.get_height()) ,5)
        
        pygame.display.update()
        clock.tick(50)

gameLoop()