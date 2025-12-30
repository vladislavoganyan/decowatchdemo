import pygame
#from pygame.examples.video import backgrounds

pygame.init()
FPS = 120
clock= pygame.time.Clock()
dlina = 600
shirina = 600
run = True
amoznonakulakax = pygame.display.set_mode((dlina, shirina))
background = pygame.image.load("abasralis.jpg")
background = pygame.transform.scale(background, (dlina, shirina))

class Spike(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("тупой.jpg")
        self.image = pygame.transform.scale(self.image, (50, 100))
        self.rect = self.image.get_rect(center=(x,y))

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("тупой.jpg")
        self.visota = 100
        self.pusiko = 100
        self.speedx = 0
        self.speedy = 0
        self.image = pygame.transform.scale(self.image, (self.visota, self.pusiko))
        self.rect = self.image.get_rect(center=(x,y))
    def move(self):
        self.rect.x += self.speedx
        self.rect.y += self.speedy
player = Player(100,100)
spikes = [Spike(500, 550), Spike(200, 550)]
while run:
    amoznonakulakax.blit(player.image, (player.rect.x, player.rect.y))
    pygame.display.flip()
    player.move()
    for spike in spikes:
        amoznonakulakax.blit(spike.image, (spike.rect.x, spike.rect.y))
        if player.rect.colliderect(spike.rect):
            running = False
    amoznonakulakax.blit(background, (0, 0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_d and shirina - player.visota > player.rect.x:
                player.speedx += 2
            if  event.key == pygame.K_a and player.rect.x > 0:
                player.speedx -= 2
            if  event.key == pygame.K_w and player.rect.y > 0:
                player.speedy -= 2
            if  event.key == pygame.K_s and shirina - player.visota > player.rect.y:
                player.speedy += 2
        if event.type == pygame.KEYUP:
            if event.key in (pygame.K_a, pygame.K_d):
                player.speedx = 0
            if event.key in (pygame.K_w, pygame.K_s):
                player.speedy = 0
    clock.tick(FPS)