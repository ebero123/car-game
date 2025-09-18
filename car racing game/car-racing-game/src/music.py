import pygame
import os

def load_music(file_path):
    pygame.mixer.music.load(file_path)
    pygame.mixer.music.set_volume(0.5)

def play_music(loop=-1):
    pygame.mixer.music.play(loop)

def stop_music():
    pygame.mixer.music.stop()

def play_sound_effect(sound_path):
    sound = pygame.mixer.Sound(sound_path)
    sound.play()

def play_bg_music():
    try:
        if os.path.exists("background.mp3"):
            pygame.mixer.music.load("background.mp3")
            pygame.mixer.music.play(-1)
    except Exception as e:
        print("Background music error:", e)

def play_collision_sound():
    try:
        if os.path.exists("collision.wav"):
            sound = pygame.mixer.Sound("collision.wav")
            sound.play()
    except Exception as e:
        print("Collision sound error:", e)