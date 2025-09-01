"""
WinUI3 with Python!
"""

__version__ = "6.0.0"

import pythoncom
from win32more.Microsoft.UI.Xaml.Controls import Button, TextBlock
from win32more.Microsoft.UI.Xaml import Window
from win32more.Xaml import XamlApplication
from win32more.Microsoft.UI.Xaml.Media import MicaBackdrop

class App(XamlApplication):
    def __init__(self):
        pythoncom.CoInitialize()
        super().__init__()
        self.win = None
        self.roster = []

    def OnLaunched(self, args):
        # Create the window here after COM/WinUI is initialized
        self.win = Window()

        # Add all items in roster
        if self.roster:
            # For simplicity, just show the first item
            self.win.Content = self.roster[0]

        self.win.Activate()

class ApplicationWindow:
    def __init__(self):
        self.app = App()

    def add(self, item):
        self.app.roster.append(item)

    def run(self):
        # Start XamlApplication — OnLaunched will handle window creation and showing
        XamlApplication.Start(self.app)

    def set_title(self, title):
        if self.app.win:
            self.app.win.Title = str(title)

    def set_mica(self, mode=True):
        if self.app.win:
            self.app.win.SystemBackdrop = MicaBackdrop() if mode else None
