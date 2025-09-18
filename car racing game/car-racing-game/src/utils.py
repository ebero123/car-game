def load_image(file_path):
    """Load an image from the specified file path."""
    try:
        image = pygame.image.load(file_path)
        return image
    except pygame.error as e:
        print(f"Unable to load image: {file_path}. Error: {e}")
        return None

def check_collision(rect1, rect2):
    """Check for collision between two rectangles."""
    return rect1.colliderect(rect2)

def update_score(score, increment=1):
    """Update the score by a specified increment."""
    return score + increment

def reset_game():
    """Reset the game state for a new game."""
    return 0  # Reset score to 0 or any other game state variables as needed.