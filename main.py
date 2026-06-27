from player import Player
from app import MusicApp
import os


def load_music():
    base = "musics"
    return [
        os.path.join(base, f)
        for f in os.listdir(base)
        if f.endswith((".mp3", ".wav", ".ogg"))
    ]


if __name__ == "__main__":
    playlist = load_music()

    if not playlist:
        print("Nenhuma música encontrada")
        exit()

    player = Player()

    app = MusicApp(player, playlist)
    app.run()