from physic_models import DoublePendulum
import pygame
import numpy as np
import math


class DoublePendulumBar(pygame.sprite.Sprite):
    def __init__(self, *groups, length=1):
        super().__init__(*groups)  
        self.init_image = pygame.Surface((10, length * SCALE * 2), pygame.SRCALPHA)  
        pygame.draw.rect(self.init_image, (0, 0, 0), (0, length * SCALE, 10, length * SCALE))
        self.image = self.init_image
        self.rect = self.image.get_rect()
        
    def update(self, pos_x, pos_y, theta):
        self.image = pygame.transform.rotate(self.init_image, math.degrees(theta))
        self.rect = self.image.get_rect(center=(pos_x, pos_y))
        
        
class DoublePendulumJoint(pygame.sprite.Sprite):
    def __init__(self, *groups, radius=10):
        super().__init__(*groups)
        self.image = pygame.Surface((radius*2, radius*2), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (255, 0, 0), (radius, radius), radius)
        self.rect = self.image.get_rect() 
    
    def update(self, pos_x, pos_y):
        self.rect.center = (pos_x, pos_y)


pygame.init()

WIDTH, HEIGHT = SIZE = 800, 600
CENTER = WIDTH // 2, HEIGHT // 2
FPS = 100
SCALE = 100
screen = pygame.display.set_mode(SIZE)
clock = pygame.time.Clock()
running = True


pendulum = DoublePendulum(1, 1, 1, 1, 9.81)

all_sprites = pygame.sprite.Group()
bar1, bar2 = DoublePendulumBar(all_sprites, length=pendulum.l1), DoublePendulumBar(all_sprites, length=pendulum.l2)
joint1, joint2 = DoublePendulumJoint(all_sprites), DoublePendulumJoint(all_sprites)

t, theta1, theta2, coords = pendulum.get_coords(
    theta1_0=np.pi/2,  # начальный угол 90°
    theta2_0=np.pi/2,  # начальный угол 90°
    t_end=100,          # время моделирования 100 сек
    dt=0.01            # шаг 0.01 сек
)

frame = 0
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    bar1.update(CENTER[0], CENTER[1], theta1[frame])
    bar2.update(CENTER[0] + coords[frame][0] * SCALE, CENTER[1] - coords[frame][1] * SCALE, theta2[frame])
    joint1.update(CENTER[0] + coords[frame][0] * SCALE, CENTER[1] - coords[frame][1] * SCALE)
    joint2.update(CENTER[0] + coords[frame][2] * SCALE, CENTER[1] - coords[frame][3] * SCALE)
    screen.fill('white')
    all_sprites.draw(screen)

    pygame.display.flip()
    
    clock.tick(FPS)
    frame = (frame + 1) % len(coords)

pygame.quit()