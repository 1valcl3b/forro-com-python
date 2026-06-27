import vlc
import time


class Player:
    def __init__(self):
        self.instance = vlc.Instance()
        self.player = self.instance.media_player_new()
        self.playlist = []
        self.index = 0
        self.is_playing = False
        self.media_end_callback = None

    def load(self, playlist):
        self.playlist = playlist
        self.index = 0

    def play(self):
        if not self.playlist:
            return
        media = self.instance.media_new(self.playlist[self.index])
        self.player.set_media(media)
        self.player.play()
        self.is_playing = True

    def pause(self):
        self.player.pause()
        self.is_playing = not self.is_playing

    def stop(self):
        self.player.stop()
        self.is_playing = False

    def next(self):
        if self.index < len(self.playlist) - 1:
            self.index += 1
            self.play()
        else:
            # Se for a última, volta pro início
            self.index = 0
            self.play()

    def prev(self):
        if self.index > 0:
            self.index -= 1
            self.play()
        else:
            # Se for a primeira, vai pra última
            self.index = len(self.playlist) - 1
            self.play()

    def current_name(self):
        if not self.playlist:
            return ""
        return self.playlist[self.index].split("/")[-1]

    def get_length(self):
        """Retorna a duração da música em segundos"""
        if not self.playlist:
            return 0
        media = self.instance.media_new(self.playlist[self.index])
        media.parse()
        return media.get_duration() / 1000 

    def get_time(self):
        """Retorna a posição atual em segundos"""
        return self.player.get_time() / 1000 if self.player.get_time() >= 0 else 0

    def is_finished(self):
        """Verifica se a música acabou"""
        if not self.is_playing:
            return False
    
        state = self.player.get_state()
        return state == vlc.State.Ended