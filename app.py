from textual.app import App, ComposeResult
from textual.containers import Container, Horizontal, Vertical
from textual.widgets import Header, Footer, Static, Button, Label
from textual.reactive import reactive
from datetime import datetime

# Import our new manager
from save_manager import SaveManager

class DashboardStatus(Static):
    """Displays the current connection status and character info."""
    
    char_name = reactive("Unknown")
    char_level = reactive(0)
    connection_type = reactive("Searching...")

    def compose(self) -> ComposeResult:
        yield Label("🔌 CONNECTION STATUS", classes="box-title")
        yield Label(f"Source: {self.connection_type}", id="status-source")
        yield Label(f"Name:   {self.char_name}", id="status-name")
        yield Label(f"Level:  {self.char_level}", id="status-level")

    def on_mount(self) -> None:
        self.call_later(self.update_status)

    def watch_char_name(self, new_name: str) -> None:
        if self.is_mounted:
            self.query_one("#status-name", Label).update(f"Name:   {new_name}")

    def watch_char_level(self, new_level: int) -> None:
        if self.is_mounted:
            self.query_one("#status-level", Label).update(f"Level:  {new_level}")

    def watch_connection_type(self, new_type: str) -> None:
        if self.is_mounted:
            self.query_one("#status-source", Label).update(f"Source: {new_type}")

    def update_status(self) -> None:
        manager = SaveManager()
        stats = manager.get_status()
        
        self.char_name = stats.name
        self.char_level = stats.level
        
        if manager.is_mock_data:
            self.connection_type = "SIMULATION (Dev Mode)"
            self.add_class("simulation")
        else:
            self.connection_type = "LIVE SAVE FILE"
            self.add_class("connected")

class MainMenu(Static):
    """The main navigation menu."""
    def compose(self) -> ComposeResult:
        yield Label("📜 JOURNAL MENU", classes="box-title")
        yield Button("Status", id="btn-status", variant="primary")
        yield Button("Questlines", id="btn-quests")
        yield Button("Inventory", id="btn-inventory")
        yield Button("Calculator", id="btn-calc")
        yield Button("Settings", id="btn-settings")

class WelcomeBanner(Static):
    """ASCII Art Banner."""
    def render(self) -> str:
        return """
      .                                                      .
        .n                   .                 .                  n.
  .   .dP                  dP                   9b                 9b.    .
 4    qXb         .       dX                     Xb       .        dXp     t
dX.    9Xb      .dXb    __                     __    dXb.     dXP     .Xb
9XXb._       _.dXXXXb dXXXXbo.               .odXXXXb dXXXXb._       _.dXXP
 9XXXXXXXXXXXXXXXXXXXVXXXXXXXXOo.           .oOXXXXXXXXVXXXXXXXXXXXXXXXXXXXP
  `9XXXXXXXXXXXXXXXXXXXXX'~   ~`OOO8b   d8OOO'~   ~`XXXXXXXXXXXXXXXXXXXXXP'
    `9XXXXXXXXXXXP' `9XX'   DIE    `98v8P'  PREPARE  `XXP' `9XXXXXXXXXXXP'
        ~~~~~~~       9X.          .db|db.          .XP       ~~~~~~~
                        )b.  .dbo.dP'`v'`9b.odb.  .dX(
                      ,dXXXXXXXXXXXb     dXXXXXXXXXXXb.
                     dXXXXXXXXXXXP'   .   `9XXXXXXXXXXXb
                    dXXXXXXXXXXXXb   d|b   dXXXXXXXXXXXXb
                    9XXb'   `XXXXXb.dX|Xb.dXXXXX'   `dXXP
                     `'      9XXXXXX(   )XXXXXXP      `'
                              XXXX X.`v'.X XXXX
                              XP^X'`b   d'`X^XX
                              X. 9  `   '  P )X
                              `b  `       '  d'
                               `             '
        """

class TarnishedTerminal(App):
    """The main TUI Application."""
    
    CSS = """
    Screen {
        background: #1a1a1a;
        color: #c0c0c0;
    }
    
    Header {
        background: #2e2e2e;
        color: #d4af37; /* Gold */
        dock: top;
    }

    Footer {
        background: #2e2e2e;
        color: #888888;
        dock: bottom;
    }

    #banner {
        height: auto;
        content-align: center middle;
        color: #d4af37;
        margin-bottom: 1;
    }

    .box-title {
        background: #333;
        color: #d4af37;
        padding: 0 1;
        text-style: bold;
        width: 100%;
    }

    DashboardStatus {
        background: #262626;
        border: solid #444;
        padding: 1;
        margin: 1;
        height: auto;
    }

    DashboardStatus.connected {
        border: solid #4f8f00;
    }

    DashboardStatus.simulation {
        border: solid #d4af37; /* Gold border for Dev Mode */
    }

    MainMenu {
        width: 30%;
        dock: left;
        height: 100%;
        background: #222;
        border-right: solid #333;
    }

    Button {
        width: 100%;
        margin-bottom: 1;
        background: #333;
        color: #eee;
        border: none;
    }

    Button:hover {
        background: #d4af37;
        color: #000;
    }
    """

    TITLE = "Tarnished Terminal"
    SUB_TITLE = "Official Companion"

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        yield Horizontal(
            MainMenu(),
            Vertical(
                WelcomeBanner(id="banner"),
                DashboardStatus(),
                id="main-content"
            )
        )
        yield Footer()

if __name__ == "__main__":
    app = TarnishedTerminal()
    app.run()