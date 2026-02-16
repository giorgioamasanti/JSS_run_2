import pygame

class SoundManager:
    def __init__(self):
        pygame.mixer.init()
        self.music_on = True
        self.sfx_on = True

        # Placeholder sounds - replace with real files in assets folder
        # self.lock_sound = pygame.mixer.Sound("assets/lock.wav")
        # self.clear_sound = pygame.mixer.Sound("assets/clear.wav")
        # self.gameover_sound = pygame.mixer.Sound("assets/gameover.wav")

    def play_lock(self):
        pass

    def play_clear(self):
        pass

    def play_gameover(self):
        pass
