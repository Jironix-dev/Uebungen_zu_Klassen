import pygame
from vektor import Vektor2D

# Pygame initialisieren
pygame.init()

# Fenster erstellen
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# Farben
WHITE = (255, 255, 255)
RED = (255, 0, 0)


# Spielerposition und Geschwindigkeit
player_pos_x = 400
player_pos_y = 150
spieler_pos = Vektor2D(400,150)

move_x = 0
move_y = 0
bewegungs_vektor = Vektor2D(0,0)

STEPS = 5

running = True
while running:
    clock.tick(60)  # 60 FPS
    screen.fill(WHITE)

    # Bewegung zurücksetzen
    # move_x = 0
    # move_y = 0
    # bewegungs_vektor.x = 0
    # bewegungs_vektor.y = 0
    bewegungs_vektor.reset()
    
    # Tasten abfragen
    keys = pygame.key.get_pressed()

    if keys[pygame.K_a]:
        # move_x = -STEPS
        bewegungs_vektor.x = -STEPS 
    if keys[pygame.K_d]:
        # move_x = STEPS
        bewegungs_vektor.x = STEPS
    if keys[pygame.K_w]:
        # move_y = -STEPS
        bewegungs_vektor.y = -STEPS
    if keys[pygame.K_s]:
        # move_y = STEPS
        bewegungs_vektor.y = STEPS

    # Spielerposition aktualisieren
    # player_pos_x += move_x
    # player_pos_y += move_y
    spieler_pos.add(bewegungs_vektor)

    # Begrenzung innerhalb des Fensters
    spieler_pos.x = max(0, min(WIDTH, spieler_pos.x))
    spieler_pos.y = max(0, min(HEIGHT, spieler_pos.y))

    # Spieler zeichnen
    pygame.draw.circle(screen, RED, (int(spieler_pos.x), int(spieler_pos.y)), 15)

    # Ereignisse prüfen (z. B. Fenster schließen)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.flip()

pygame.quit()
