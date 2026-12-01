from BaseClasses import Tutorial
from worlds.AutoWorld import WebWorld

class OneShotWebWorld(WebWorld):
    game = "OneShot: World Machine Edition"
    theme = "ocean"
    setup_en = Tutorial(
        "Multiworld Setup Guide",
        "A guide to setting up OneShot: World Machine Edition for Archipelago.",
        "English",
        "setup_en.md",
        "setup/en",
        ["JustAUser", "SeesawEffect"],
    )
    tutorials = [setup_en]
