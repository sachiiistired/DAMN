import pygame
import os
import sys

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 420
IMAGE_SIZE = (100, 100)
INITIAL_VELOCITY = [5, 5]

BLACK = (0, 0, 0)
BLUE = (0, 0, 255)

class BouncingSprite:
    def __init__(self, image_path, sound_path, initial_pos):
        try:
            self.image = pygame.image.load(image_path).convert_alpha()
            self.image = pygame.transform.scale(self.image, IMAGE_SIZE)
            self.sound = pygame.mixer.Sound(sound_path)
        except pygame.error as e:
            print(f"Error loading assets: {e}")
            print("\nPlease make sure you have a folder named 'assets' in the same directory as this script.")
            print("The 'assets' folder must contain 'image.png' and 'DAMN.mp3'.")
            pygame.quit()
            sys.exit()
            
        self.rect = self.image.get_rect(topleft=initial_pos)
        self.velocity = INITIAL_VELOCITY.copy()
        
    def update(self, screen_dims):
        screen_width, screen_height = screen_dims
        
        self.rect.x += self.velocity[0]
        self.rect.y += self.velocity[1]
        
        hit_left = self.rect.left <= 0
        hit_right = self.rect.right >= screen_width
        hit_top = self.rect.top <= 0
        hit_bottom = self.rect.bottom >= screen_height
        
        if hit_left or hit_right:
            self.sound.play()
            self.velocity[0] *= -1
        
        if hit_top or hit_bottom:
            self.sound.play()
            self.velocity[1] *= -1
                
        self.rect.clamp_ip(pygame.Rect(0, 0, screen_width, screen_height))
        
    def draw(self, screen):
        screen.blit(self.image, self.rect)
        
def main():
    pygame.init()
    pygame.mixer.init()
    
    screen_dims = (SCREEN_WIDTH, SCREEN_HEIGHT)
    screen = pygame.display.set_mode(screen_dims)
    pygame.display.set_caption("DAMMNNNN!!!")
    
    assets_dir = os.path.join(os.path.dirname(__file__), 'assets')
    image_path = os.path.join(assets_dir, 'image.png')
    sound_path = os.path.join(assets_dir, 'DAMN.mp3')
    
    bouncing_logo = BouncingSprite(image_path, sound_path, initial_pos=(50, 50))
    
    clock = pygame.time.Clock()
    running = True
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
        bouncing_logo.update(screen_dims)
        
        screen.fill(BLUE)
        bouncing_logo.draw(screen)
        pygame.display.flip()
        
        clock.tick(FPS)
        
    pygame.quit()
    sys.exit()
    
if __name__ == "__main__":
    main()
