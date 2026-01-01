
import pygame
import sys

# =====================
# INITIALIZATION
# =====================
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mares Malditos: El Secreto de Quisqueya")
clock = pygame.time.Clock()

# =====================
# COLORS
# =====================
GREEN = (34, 139, 34)
BLUE = (0, 120, 200)
WHITE = (255, 255, 255)
RED = (200, 50, 50)
BROWN = (139, 69, 19)

# =====================
# FONT
# =====================
font = pygame.font.SysFont("arial", 22)

def draw_text(text, x, y, color=WHITE):
    img = font.render(text, True, color)
    screen.blit(img, (x, y))

# =====================
# PLAYER
# =====================
class Player:
    def __init__(self):
        self.rect = pygame.Rect(100, 400, 40, 60)
        self.speed = 5
        self.vel_y = 0
        self.gravity = 0.8
        self.jump_force = -15
        self.on_ground = False

        self.has_double_jump = False
        self.can_double_jump = False

    def move(self, keys):
        if keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_d]:
            self.rect.x += self.speed

    def jump(self):
        if self.on_ground:
            self.vel_y = self.jump_force
            self.on_ground = False
            self.can_double_jump = True
        elif self.has_double_jump and self.can_double_jump:
            self.vel_y = self.jump_force
            self.can_double_jump = False

    def apply_gravity(self):
        self.vel_y += self.gravity
        self.rect.y += self.vel_y

        # Ground
        if self.rect.y >= 400:
            self.rect.y = 400
            self.vel_y = 0
            self.on_ground = True

    def draw(self):
        pygame.draw.rect(screen, WHITE, self.rect)

# =====================
# GUARDIAN
# =====================
class Guardian:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 50, 80)
        self.speed = 2
        self.direction = 1  # 1 for right, -1 for left
        self.patrol_range = 200
        self.start_x = x

    def update(self):
        self.rect.x += self.speed * self.direction
        
        # Reverse direction at patrol boundaries
        if self.rect.x >= self.start_x + self.patrol_range:
            self.direction = -1
        elif self.rect.x <= self.start_x - self.patrol_range:
            self.direction = 1

    def draw(self):
        pygame.draw.rect(screen, RED, self.rect)

# =====================
# PLATFORMS
# =====================
class Platform:
    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)
    
    def draw(self):
        pygame.draw.rect(screen, BROWN, self.rect)

# =====================
# GAME OBJECTS
# =====================
player = Player()
guardian = Guardian(300, 350)
platforms = [
    Platform(200, 300, 100, 20),
    Platform(400, 250, 150, 20),
    Platform(600, 200, 100, 20),
]

# =====================
# MAIN GAME LOOP
# =====================
def main():
    running = True
    
    while running:
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    player.jump()
                if event.key == pygame.K_ESCAPE:
                    running = False
        
        # Input handling
        keys = pygame.key.get_pressed()
        player.move(keys)
        
        # Update game state
        player.apply_gravity()
        guardian.update()
        
        # Collision detection with platforms
        player.on_ground = False
        if player.rect.y >= 400:  # Ground collision
            player.rect.y = 400
            player.vel_y = 0
            player.on_ground = True
        
        for platform in platforms:
            if player.rect.colliderect(platform.rect):
                if player.vel_y > 0:  # Falling onto platform
                    player.rect.bottom = platform.rect.top
                    player.vel_y = 0
                    player.on_ground = True
        
        # Guardian collision
        if player.rect.colliderect(guardian.rect):
            draw_text("¡Has sido capturado por el guardián!", 250, 100, RED)
        
        # Drawing
        screen.fill(BLUE)  # Sky/background
        
        # Draw ground
        pygame.draw.rect(screen, GREEN, (0, 400, WIDTH, HEIGHT - 400))
        
        # Draw platforms
        for platform in platforms:
            platform.draw()
        
        # Draw characters
        player.draw()
        guardian.draw()
        
        # Draw UI text
        draw_text("Mares Malditos: El Secreto de Quisqueya", 250, 20)
        draw_text("Controles: A - Izquierda, D - Derecha, Espacio - Saltar", 200, 50)
        draw_text("ESC - Salir", 350, 80)
        
        if player.has_double_jump:
            draw_text("Doble salto disponible", 20, 550)
        else:
            draw_text("Doble salto NO disponible", 20, 550)
        
        # Update display
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
