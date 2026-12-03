import pygame
class Start:
  def __init__(self):
    self.running = True
    self.clock = pygame.time.Clock()
    self.longueur_ecran =1200
    self.hauteur_ecran =600

    pygame.mouse.set_visible(False)
