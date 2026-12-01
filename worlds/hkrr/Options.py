from dataclasses import dataclass
from .Items import (FILLERS)
from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle, OptionCounter

class StartingZone(Choice):
    """
    Determines which zone Niko starts in.
    Barrens: Default start.
    Glen: Skip the Barrens entirely.
    Refuge: Skip both Barrens and Glen.
    """
    display_name = "Starting Zone"
    option_barrens = 1
    option_glen = 2
    option_refuge = 3
    default = 1

"""
    #TODO: Edit this once ready to add in Solstice. I do not believe the original plans for a "Leave" ending make sense as it's no real resolution and there's little extra gameplay to consider.
    class GameGoal(Choice):
    
    Determines your game goal.
    Leave: Leave Niko sleeping after reaching the Tower.
    Normal: Reach the top of the Tower and make the final choice.
    Solstice: Complete a Solstice run.
    
    display_name = "Goal Ending"
    option_leave = 0
    option_normal = 1
    option_solstice = 2
    default = 1
"""
class IncludeCrafts(Toggle):
    """Whether or not to include crafted items as checks."""
    display_name = "Include Craftable Items"


class IncludeThemes(Toggle):
    """Whether or not to include desktop themes as checks."""
    display_name = "Include Themes"


class IncludeFriends(Toggle):
    """Whether or not to include friend profiles as checks."""
    display_name = "Include Friends"


class IncludeWallpapers(Toggle):
    """Whether or not to include collectible wallpapers as checks."""
    display_name = "Include Wallpapers"


class IncludeExternalFiles(Toggle):
    """Whether or not to include external TWM files as checks."""
    display_name = "Include External Files"


class IncludeBadges(Toggle):
    """Whether or not to include Steam achievement badges as checks."""
    display_name = "Include Badges"

class FillerWeights(OptionCounter):
    """
    Lets you adjust the weights of filler/trap items in the multiworld.
    """
    display_name = "Filler Weights"
    valid_keys = FILLERS
    min = 0
    default = {filler_name: 1 for filler_name in FILLERS}
    
@dataclass
class OneShotOptions(PerGameCommonOptions):
    starting_zone: StartingZone
    filler_weights: FillerWeights
    include_crafts: IncludeCrafts
    include_friends: IncludeFriends
    include_wallpapers: IncludeWallpapers
    include_themes: IncludeThemes
    include_externalfiles: IncludeExternalFiles
    include_badges: IncludeBadges