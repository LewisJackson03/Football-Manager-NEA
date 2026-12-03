
import pygame

# Start Pygame
pygame.init()

# Create the window
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Hello World Test")

# Colours
WHITE = (255, 255, 255)
BLUE = (0, 100, 255)

# Create the text
font = pygame.font.Font(None, 60)
text = font.render("HELLO WORLD!", True, BLUE)

# Position the text in the centre
text_rect = text.get_rect(center=(300, 200))

# Main loop
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # White background
    screen.fill(WHITE)

    # Display the text
    screen.blit(text, text_rect)

    pygame.display.flip()

# Close Pygame
pygame.quit()
