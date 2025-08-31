import pygame

pygame.init()

width = 700
height = 500

screen = pygame.display.set_mode((width,height))

GRAVITY = 2000
# the 200 means 2thousand pixels per second

FPS = 60

clock = pygame.time.Clock()

class Circle():
    def __init__(self, radius, color, x, y):
        self.radius = radius
        self.__surface = screen
        self.color = color
        self.x = x
        self.y  = y
        #self.center_coordinates = (x,y)
        self.vy = 0
        self.vx = 200
        
    
    def display(self):
        self.draw_circ = pygame.draw.circle(self.__surface, self.color, (int(self.x), int(self.y)), self.radius)
    
    def bounce(self, dt):
        # Gravity effect 
        my = self.vy 
        self.vy += GRAVITY*dt
        self.y += (my + self.vy)* 0.5 * dt
        if self.y > height - self.radius:
            self.y = height - self.radius
            self.vy = -self.vy * 0.9
        
        if self.x < self.radius or self.x > width - self.radius:
            self.vx = -self.vx
        self.x += self.vx * dt




pink_circle = Circle(40, (255, 192, 203), 80, 120)

yellow_circle = Circle(70, (255, 215, 0),200, 50)

white_circle = Circle(90,(255,255,255),400, 300)

while True:
    dt = clock.tick(FPS)/1000.0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit(0)
        if event.type == pygame.MOUSEBUTTONDOWN:
            yellow_circle.vy = -750
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                yellow_circle.vy = -500
        """elif event.type == pygame.MOUSEBUTTONUP:
            screen.fill((0, 0, 0))
            yellow_circle.display()
            pygame.display.update()
        else:
            screen.fill((0, 0, 0))
            white_circle.display()
            pygame.display.update()"""
    screen.fill((0,0,0))
    pink_circle.display()
    pink_circle.bounce(dt)
    yellow_circle.display()
    yellow_circle.bounce(dt)
    pygame.display.update()




    









