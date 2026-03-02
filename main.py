import pygame
import sys
from player import Player
from enemy import Enemy
from bullet import Bullet
from utils import resource_path

WIDTH = 800
HEIGHT = 600
FPS = 60
COLOR = (0,0,0)


def main():
    pygame.init()
    pygame.mixer.init()

    shoot_sound = pygame.mixer.Sound(resource_path("sounds/shot_sound.wav"))
    explosion_sound = pygame.mixer.Sound(resource_path("sounds/explosion.wav"))
    shoot_sound.set_volume(0.5)
    explosion_sound.set_volume(0.5)

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("MY FIRST GAME")
    background = pygame.image.load(resource_path("assets/space background.jpg")).convert()
    background = pygame.transform.scale(background, (WIDTH, HEIGHT))
    bg_1 = 0
    bg_2 = -HEIGHT
    bg_speed = 2
    clock = pygame.time.Clock()

    score = 0
    font = pygame.font.SysFont(None, 36)

    # Player creation
    player = Player("HECTOR", WIDTH, HEIGHT)
    # Enemies creation
    enemies = []
    last_spawn = 0
    spawn_delay = 1000
    # Bullet creation
    bullets = []
    last_shot = 0
    shot_delay = 200  # milliseconds

    game_state = "playing"
    button_rect = pygame.Rect(WIDTH / 2 - 50, HEIGHT / 2 + 20, 50, 50)

    running = True
    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if game_state == "Game over":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if button_rect.collidepoint(event.pos):
                        enemies.clear()
                        bullets.clear()
                        score = 0
                        player.x = WIDTH/2 - player.width/2
                        player.y = HEIGHT/2 - player.height/2
                        player.rect.center = (player.x, player.y)
                        game_state = "playing"

        bg_1 += bg_speed
        bg_2 += bg_speed
        if bg_1 >= HEIGHT:
            bg_1 = -HEIGHT
        if bg_2 >= HEIGHT:
            bg_2 = -HEIGHT
        screen.blit(background, (0, bg_1))
        screen.blit(background, (0, bg_2))

        if game_state == "playing":

            # Player drawing
            player.draw(screen)

            # Player's Movements
            keys = pygame.key.get_pressed()
            if keys[pygame.K_UP] or keys[pygame.K_z]:
                player.move(dy=-1)
            if keys[pygame.K_DOWN] or keys[pygame.K_s]:
                player.move(dy=1)
            if keys[pygame.K_LEFT] or keys[pygame.K_q]:
                player.move(dx=-1)
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                player.move(dx=1)

            # Enemies spawn every second
            current_time = pygame.time.get_ticks()
            if current_time - last_spawn > spawn_delay :
                enemy = Enemy(WIDTH, HEIGHT, player)
                enemies.append(enemy)
                last_spawn = current_time

            # Bullets spawns
            mouse_x, mouse_y = pygame.mouse.get_pos()
            current_time = pygame.time.get_ticks()
            if current_time - last_shot > shot_delay:
                bullet = Bullet(
                    player.rect.x + player.width/2,
                    player.rect.y + player.height/2,
                    mouse_x,
                    mouse_y
                )
                bullets.append(bullet)
                last_shot = current_time

            for bullet in bullets[:]:
                bullet.draw(screen)
                bullet.move()
                shoot_sound.play()
                if bullet.is_off_screen(WIDTH, HEIGHT):
                    bullets.remove(bullet)

            for enemy in enemies:
                enemy.draw(screen)
                enemy.move(player)

        score_text = font.render(f"Score : {score}", True, (255,255,255))
        screen.blit(score_text, (10, 10))

        for bullet in bullets[:]:
            for enemy in enemies[:]:
                if bullet.get_rect().colliderect(enemy.get_rect()):
                    bullets.remove(bullet)
                    enemies.remove(enemy)
                    score += 10
                    break

        difficulty_level = score // 200 + 1
        spawn_delay = max(100, 1000 - (difficulty_level - 1) * 100)
        difficulty_level_text = font.render(f"Level {difficulty_level}", True, (255,255,255))
        screen.blit(difficulty_level_text, (10,40))

        for enemy in enemies:
            if player.get_rect().colliderect(enemy.get_rect()):
                explosion_sound.play()
                game_state = "Game over"

        if game_state == "Game over":
            # GAME OVER display
            text = font.render("GAME OVER", True, (0,0,255))
            screen.blit(text, (WIDTH/2 - 100, HEIGHT/2 - 50))
            # REPLAY display
            pygame.draw.rect(screen, (255,255,255), button_rect)
            button_text_1 = font.render("REP", True, (0, 0, 0))
            screen.blit(button_text_1, (WIDTH / 2 - 50, HEIGHT / 2 + 20))
            button_text_2 = font.render("LAY", True, (0, 0, 0))
            screen.blit(button_text_2, (WIDTH / 2 - 50, HEIGHT / 2 + 45))

        # Screen refresh
        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()

