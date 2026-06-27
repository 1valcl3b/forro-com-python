from textual.app import App, ComposeResult
from textual.widgets import ListView, ListItem, Static, Footer, Button
from textual.containers import Horizontal, Vertical
import os


class MusicApp(App):
    CSS = """
    Screen {
        background: black;
    }
    
    #main-container {
        height: 100%;
        width: 100%;
    }
    
    #header {
        height: 3;
        width: 100%;
        background: black;
        border-bottom: solid green;
        padding: 0 2;
    }
    
    #watermark {
        color: darkgreen;
        text-align: right;
        padding: 0 2;
        background: black;
    }
    
    #content {
        height: 70%;
        width: 100%;
    }
    
    #controls {
        height: 25%;
        width: 100%;
        padding: 1;
        border: solid green;
        background: black;
    }
    
    #controls Button {
        margin: 0 1;
        padding: 0 2;
        background: black;
        color: green;
        border: solid green;
        height: 3;
        min-width: 8;
    }
    
    #controls Button:hover {
        background: green;
        color: black;
    }
    
    #controls Button:focus {
        background: darkgreen;
        color: black;
    }
    
    .button-container {
        align: center middle;
        width: auto;
        margin: 0 1;
    }
    
    .button-label {
        color: darkgreen;
        text-align: center;
        margin-top: 0;
        background: black;
        padding: 0 1;
    }
    
    ListView {
        width: 60%;
        border: solid green;
        background: black;
        color: green;
    }
    
    ListView:focus {
        border: solid green;
    }
    
    ListItem {
        padding: 1;
    }
    
    ListItem:hover {
        background: green;
        color: black;
    }
    
    ListItem:focus {
        background: darkgreen;
        color: black;
    }

    #info {
        width: 40%;
        padding: 2;
        border: solid green;
        background: black;
        color: green;
        text-align: center;
        height: 100%;
    }
    
    #shortcuts {
        color: darkgreen;
        text-align: center;
        background: black;
        border: none;
        margin: 0;
        padding: 0;
    }
    
    .key-indicator {
        color: green;
        text-style: bold;
    }
    
    Footer {
        background: black;
        color: green;
    }
    """

    def __init__(self, player, playlist):
        super().__init__()
        self.player = player
        self.playlist = playlist

    def compose(self) -> ComposeResult:
        with Vertical(id="main-container"):
            with Horizontal(id="header"):
                yield Static("", id="watermark")
            
            # Conteúdo principal
            with Horizontal(id="content"):
                yield ListView(
                    *[ListItem(Static(f"> {os.path.basename(p)}")) for p in self.playlist]
                )
                yield Static("Music Player\n\n[ Aguardando musica ]", id="info")
            
            with Horizontal(id="controls"):
                with Vertical(classes="button-container"):
                    yield Button("[<<]", id="prev-btn")
                    yield Static("   B   ", classes="button-label")
                
                with Vertical(classes="button-container"):
                    yield Button("[||]", id="pause-btn")
                    yield Static("   P   ", classes="button-label")
                
                with Vertical(classes="button-container"):
                    yield Button("[  ]", id="stop-btn")
                    yield Static("   S   ", classes="button-label")
                
                with Vertical(classes="button-container"):
                    yield Button("[>>]", id="play-btn")
                    yield Static("   Enter   ", classes="button-label")
                
                with Vertical(classes="button-container"):
                    yield Button("[>|]", id="next-btn")
                    yield Static("   N   ", classes="button-label")
        
        yield Footer()

    def on_mount(self):
        watermark = self.query_one("#watermark")
        watermark.update("Cl3bMusic Player v2.0 (c) 2026")
        
        self.query_one(ListView).index = 0
        self.player.load(self.playlist)
        self.player.play()
        self.set_interval(0.5, self.check_and_update) 

    def check_and_update(self):
        if self.player.is_finished():
            self.player.next()
            self.show_status("NEXT")
            self.query_one(ListView).index = self.player.index
        

        self.refresh_info()

    def refresh_info(self):
        info = self.query_one("#info")
        current = self.player.current_name()
        if current:
            current_time = self.player.get_time()
            total_time = self.player.get_length()
            if total_time > 0:
                progress = int((current_time / total_time) * 20)  
                progress_bar = "[" + "=" * progress + ">" + "." * (19 - progress) + "]"
                time_str = f"{int(current_time//60)}:{int(current_time%60):02d}"
                total_str = f"{int(total_time//60)}:{int(total_time%60):02d}"
                info.update(f"Music Player\n\n[ NOW PLAYING ]\n\n{current}\n\n{time_str} {progress_bar} {total_str}\n\n[{self.player.index + 1}/{len(self.playlist)}]")
            else:
                info.update(f"Music Player\n\n[ NOW PLAYING ]\n\n{current}\n\n[{self.player.index + 1}/{len(self.playlist)}]")
        else:
            info.update("Music Player\n\n[ Aguardando musica ]")

    def on_list_view_selected(self, event):
        self.player.index = event.index
        self.player.play()
        self.show_status("PLAYING")

    def on_button_pressed(self, event):
        button_id = event.button.id
        
        if button_id == "prev-btn":
            self.player.prev()
            self.show_status("PREV")
        elif button_id == "pause-btn":
            self.player.pause()
            self.show_status("PAUSED")
        elif button_id == "stop-btn":
            self.player.stop()
            self.show_status("STOPPED")
        elif button_id == "play-btn":
            self.player.play()
            self.show_status("PLAYING")
        elif button_id == "next-btn":
            self.player.next()
            self.show_status("NEXT")

    def key_p(self):
        self.player.pause()
        self.show_status("PAUSED")

    def key_n(self):
        self.player.next()
        self.show_status("NEXT")

    def key_b(self):
        self.player.prev()
        self.show_status("PREV")

    def key_s(self):
        self.player.stop()
        self.show_status("STOPPED")
        
    def key_escape(self):
        self.exit()

    def show_status(self, status):
        info = self.query_one("#info")
        current = self.player.current_name()
        if current:
            info.update(f"Music Player\n\n[ {status} ]\n\n{current}\n\n[{self.player.index + 1}/{len(self.playlist)}]")
        else:
            info.update(f"Music Player\n\n[ {status} ]\n\n[ Aguardando musica ]")