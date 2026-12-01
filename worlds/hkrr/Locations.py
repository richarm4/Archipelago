from typing import Dict, TYPE_CHECKING
from .Types import LocData, OneShotLocation, OneShotItem
from .Regions import REGIONS

if TYPE_CHECKING:
    from .world import OneShotWorld

LOC_ID_BASE = 7_771_000

def create_all_locations(world: "OneShotWorld") -> None:
    create_regular_locations(world)
    create_events(world)

def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}

def create_regular_locations(world: "OneShotWorld") -> None:
    location_list = {**starter_house_locations, **barrens_locations, **glen_locations, **refuge_locations}
    if world.options.include_crafts:
        location_list.update(crafts_locations)
    if world.options.include_themes:
        location_list.update(themes_locations)
    if world.options.include_wallpapers:
        location_list.update(wallpapers_locations)
    if world.options.include_friends:
        location_list.update(friends_locations)
    if world.options.include_externalfiles:
        location_list.update(files_locations)
    if world.options.include_badges:
        location_list.update(badges_locations)
    regions = {x: world.get_region(x) for x in REGIONS}
    for x in REGIONS:
        curr_regional_locations = {}
        for y in location_list:
            if location_list[y].region == x:
                curr_regional_locations[y] = location_list[y].ap_code
        regions[x].add_locations({loc: curr_regional_locations[loc] for loc in curr_regional_locations}, OneShotLocation)


def create_events(world: "OneShotWorld") -> None:
    endgame = world.get_region("Endgame")
    endgame.add_event(
        "Victory?", "Victory", location_type=OneShotLocation, item_type=OneShotItem
    )

def get_location_names() -> Dict[str, int]:
    return {name: data.ap_code for name, data in location_table.items()
            if data.ap_code is not None}

# ── Starter House ─────────────────────────────────────────────────────────────
starter_house_locations = {
    "PC Room Floor":                LocData(LOC_ID_BASE + 5,  "Starter House"),
    "Dry Branch":                   LocData(LOC_ID_BASE + 1,  "Starter House"),
    "Bottle of Alcohol":            LocData(LOC_ID_BASE + 2,  "Starter House"),
    "Basement Key":                 LocData(LOC_ID_BASE + 3,  "Starter House"),
    "Lightbulb":                    LocData(LOC_ID_BASE + 4,  "Starter House"),
}

# ── Barrens ───────────────────────────────────────────────────────────────────
barrens_locations = {
    "Metal Rod":                    LocData(LOC_ID_BASE + 10, "The Barrens"),
    "Broken Battery":               LocData(LOC_ID_BASE + 11, "The Barrens"),
    "Screwdriver":                  LocData(LOC_ID_BASE + 12, "The Barrens"),
    "Camera":                       LocData(LOC_ID_BASE + 13, "The Barrens"),
    "Strange Journal":              LocData(LOC_ID_BASE + 14, "The Barrens"),
    "Gas Mask":                     LocData(LOC_ID_BASE + 15, "The Barrens"),
    "Rubber Gloves":                LocData(LOC_ID_BASE + 16, "The Barrens"),
    "Sponge":                       LocData(LOC_ID_BASE + 17, "The Barrens"),
    "Empty Syringe":                LocData(LOC_ID_BASE + 18, "The Barrens"),
    "Amber":                        LocData(LOC_ID_BASE + 19, "The Barrens"),
}

# ── Glen ──────────────────────────────────────────────────────────────────────
glen_locations = {
    "Seed":                         LocData(LOC_ID_BASE + 30, "The Glen"),
    "Wool":                         LocData(LOC_ID_BASE + 31, "The Glen"),
    "Bottle of Dye":                LocData(LOC_ID_BASE + 32, "The Glen"),
    "Novelty T-Shirt":              LocData(LOC_ID_BASE + 33, "The Glen"),
    "Tube of Water":                LocData(LOC_ID_BASE + 34, "The Glen"),
    "Feather":                      LocData(LOC_ID_BASE + 35, "The Glen"),
}

# ── Refuge ────────────────────────────────────────────────────────────────────
refuge_locations = {
    "Scissors":                     LocData(LOC_ID_BASE + 50, "The Refuge (Catwalks)"),
    "Dirt":                         LocData(LOC_ID_BASE + 51, "The Refuge (Catwalks)"),
    "Magnets":                      LocData(LOC_ID_BASE + 52, "The Refuge (Catwalks)"),
    "Metal Can":                    LocData(LOC_ID_BASE + 54, "The Refuge (Catwalks)"),
    "Weird Film":                   LocData(LOC_ID_BASE + 55, "The Refuge (Catwalks)"),
    "Concave Lens":                 LocData(LOC_ID_BASE + 56, "The Refuge (Surface)"),
    "Convex Lens":                  LocData(LOC_ID_BASE + 57, "The Refuge (Surface)"),
    "Thin Lens":                    LocData(LOC_ID_BASE + 58, "The Refuge (Surface)"),
    "Thick Lens":                   LocData(LOC_ID_BASE + 59, "The Refuge (Surface)"),
    "Glitter Glue":                 LocData(LOC_ID_BASE + 60, "The Refuge (Surface)"),
    "Kip's Library Card":           LocData(LOC_ID_BASE + 61, "The Refuge (Surface)"),
    "Photo of Niko (1)":            LocData(LOC_ID_BASE + 62, "The Refuge (Surface)"),
    "Photo of Niko (2)":            LocData(LOC_ID_BASE + 63, "The Refuge (Surface)"),
    "Photo of Niko (3)":            LocData(LOC_ID_BASE + 64, "The Refuge (Surface)"),
    "Photo of Niko (4)":            LocData(LOC_ID_BASE + 65, "The Refuge (Surface)"),
    "Photo of Niko (5)":            LocData(LOC_ID_BASE + 66, "The Refuge (Surface)"),
    "Photo of Niko (6)":            LocData(LOC_ID_BASE + 67, "The Refuge (Surface)"),
    "Photo of Niko (Blink)":        LocData(LOC_ID_BASE + 68, "The Refuge (Surface)"),
    "Photo of Niko (7)":            LocData(LOC_ID_BASE + 69, "The Refuge (Surface)"),
    "Photo of Niko (8)":            LocData(LOC_ID_BASE + 70, "The Refuge (Surface)"),
    "Photo of Niko (9)":            LocData(LOC_ID_BASE + 71, "The Refuge (Surface)"),
    "Water Pill":                   LocData(LOC_ID_BASE + 73, "The Refuge (Surface)"),
    "Die":                          LocData(LOC_ID_BASE + 74, "The Refuge (Surface)"),
}

solstice_locations = {
        "Memory Disk":              LocData(LOC_ID_BASE + 80, "Solstice"),
        "Memory Disk (Backup)":     LocData(LOC_ID_BASE + 81, "Solstice"),
        "Charged Battery (Green)":  LocData(LOC_ID_BASE + 82, "Solstice"),
        "Music Box":                LocData(LOC_ID_BASE + 83, "Solstice"),
        }

# ── Crafts ────────────────────────────────────────────────────────────────────
crafts_locations = {
    "Wet Branch":                   LocData(LOC_ID_BASE + 100, "Starter House"),
    "Torch":                        LocData(LOC_ID_BASE + 101, "Starter House"),
    "Empty Bottle":                 LocData(LOC_ID_BASE + 102, "Starter House"),
    "Crowbar":                      LocData(LOC_ID_BASE + 103, "The Barrens"),
    "Filled Syringe":               LocData(LOC_ID_BASE + 105, "The Barrens"),
    "Bottle of Smoke":              LocData(LOC_ID_BASE + 106, "The Barrens"),
    "Bottle of Acid":               LocData(LOC_ID_BASE + 107, "The Barrens"),
    "Wet Sponge":                   LocData(LOC_ID_BASE + 108, "The Barrens"),
    "Lens":                         LocData(LOC_ID_BASE + 109, "The Barrens"),
    "Empty Battery":                LocData(LOC_ID_BASE + 110, "The Barrens"),
    "Charged Battery":              LocData(LOC_ID_BASE + 111, "The Barrens"),
    "Feather Pen":                  LocData(LOC_ID_BASE + 112, "The Glen"),
    "Button (?)":                   LocData(LOC_ID_BASE + 113, "The Refuge (Catwalks)"),
    "Magnetized (?) Button":            LocData(LOC_ID_BASE + 114, "The Refuge (Catwalks)"),
    "Taped Button":                 LocData(LOC_ID_BASE + 115, "The Refuge (Catwalks)"),
    "Niko's Library Card":          LocData(LOC_ID_BASE + 116, "The Refuge (Surface)"),
#    "Sticky Photo":                 LocData(LOC_ID_BASE + 117, "The Refuge (Surface)"),
    "Medicated Water":              LocData(LOC_ID_BASE + 118, "The Refuge (Surface)"),
}

# ── External TWM files ────────────────────────────────────────────────────────
files_locations = {
    "Outpost PC File":             LocData(LOC_ID_BASE + 200, "The Barrens"),
    "Clover App":                   LocData(LOC_ID_BASE + 201, "Tower"),
#    "Prototype File":               LocData(LOC_ID_BASE + 202, "Solstice"),
#    "Cedric File":                  LocData(LOC_ID_BASE + 203, "Solstice"),
#    "Rue File":                     LocData(LOC_ID_BASE + 204, "Solstice"),
}

# ── Wallpapers ────────────────────────────────────────────────────────────────
wallpapers_locations = {
    "Wallpaper: Outpost":           LocData(LOC_ID_BASE + 300, "The Barrens"),
    "Wallpaper: Factory":           LocData(LOC_ID_BASE + 301, "The Barrens"),
    "Wallpaper: Navigate":          LocData(LOC_ID_BASE + 302, "The Glen"),
    "Wallpaper: Courtyard":         LocData(LOC_ID_BASE + 303, "The Glen"),
    "Wallpaper: Calamus and Alula": LocData(LOC_ID_BASE + 304, "The Glen"),
    "Wallpaper: Catwalks":          LocData(LOC_ID_BASE + 305, "The Refuge (Catwalks)"),
    "Wallpaper: Library Stroll":    LocData(LOC_ID_BASE + 306, "The Refuge (Surface)"),
    "Wallpaper: Secret RAM Club":   LocData(LOC_ID_BASE + 307, "The Refuge (Surface)"),
    "Wallpaper: Lamplighter":       LocData(LOC_ID_BASE + 308, "The Refuge (Surface)"),
    "Wallpaper: Cafe":              LocData(LOC_ID_BASE + 309, "The Refuge (Surface)"),
    "Wallpaper: Maize":             LocData(LOC_ID_BASE + 310, "The Refuge (Surface)"),
    "Wallpaper: Tower":             LocData(LOC_ID_BASE + 311, "Tower"),
#    "Wallpaper: Prophets":          LocData(LOC_ID_BASE + 312, "Solstice"),
#    "Wallpaper: Memory":            LocData(LOC_ID_BASE + 313, "Solstice"),
#    "Wallpaper: Reflection":        LocData(LOC_ID_BASE + 314, "Solstice"),
#    "Wallpaper: From Niko":         LocData(LOC_ID_BASE + 315, "Solstice"),
}

# ── Friend profiles ───────────────────────────────────────────────────────────
friends_locations = {
    "Profile: ProphetBot":        LocData(LOC_ID_BASE + 400, "The Barrens"),
    "Profile: Silver":            LocData(LOC_ID_BASE + 401, "The Barrens"),
    "Profile: Rowbot":            LocData(LOC_ID_BASE + 402, "The Glen"), 
    "Profile: Magpie":            LocData(LOC_ID_BASE + 403, "The Glen"),
    "Profile: Alula":             LocData(LOC_ID_BASE + 404, "The Glen"),
    "Profile: Calamus":           LocData(LOC_ID_BASE + 405, "The Glen"),
    "Profile: Maize":             LocData(LOC_ID_BASE + 406, "The Glen"),
    "Profile: Mason":             LocData(LOC_ID_BASE + 407, "The Refuge (Catwalks)"),
    "Profile: Watcher":           LocData(LOC_ID_BASE + 408, "The Refuge (Catwalks)"),
    "Profile: Kelvin":            LocData(LOC_ID_BASE + 409, "The Refuge (Surface)"),
    "Profile: Shepherd":          LocData(LOC_ID_BASE + 410, "The Refuge (Surface)"),
    "Profile: Kip":               LocData(LOC_ID_BASE + 411, "The Refuge (Surface)"),
    "Profile: George":            LocData(LOC_ID_BASE + 412, "The Refuge (Surface)"),
    "Profile: Ling":              LocData(LOC_ID_BASE + 413, "The Refuge (Surface)"),
#    "Profile: Prototype":         LocData(LOC_ID_BASE + 413, "Solstice"),
#    "Profile: Cedric":            LocData(LOC_ID_BASE + 414, "Solstice"),
#    "Profile: Rue":               LocData(LOC_ID_BASE + 415, "Solstice"),
#    "Profile: The World Machine": LocData(LOC_ID_BASE + 416, "Solstice"),
#    "Profile: The Author":        LocData(LOC_ID_BASE + 417, "Solstice"),
#    "Profile: Niko":              LocData(LOC_ID_BASE + 418, "Solstice"),
}

# ── Desktop themes ────────────────────────────────────────────────────────────
themes_locations = {
    "Theme: Blue":                LocData(LOC_ID_BASE + 500, "The Barrens"),
    "Theme: Cyan":                LocData(LOC_ID_BASE + 501, "The Barrens"),
    "Theme: Yellow":              LocData(LOC_ID_BASE + 502, "The Glen"),
    "Theme: Green":               LocData(LOC_ID_BASE + 503, "The Glen"),
    "Theme: Red":                 LocData(LOC_ID_BASE + 504, "The Refuge (Catwalks)"),
    "Theme: Pink":                LocData(LOC_ID_BASE + 505, "The Refuge (Surface)"),
    "Theme: Orange":              LocData(LOC_ID_BASE + 506, "The Refuge (Surface)"),
    "Theme: White":               LocData(LOC_ID_BASE + 507, "The Refuge (Surface)"),
    "Theme: Rainbow":             LocData(LOC_ID_BASE + 508, "Tower"),
}

# ── Badges ────────────────────────────────────────────────────────────────────
badges_locations = {
    "Badge: Chaotic Evil":        LocData(LOC_ID_BASE + 600, "The Barrens"),
    "Badge: Shock":               LocData(LOC_ID_BASE + 601, "The Barrens"),
#    "Badge: Extreme Bartering":   LocData(LOC_ID_BASE + 602, "The Glen"),
    "Badge: Ram Whisperer":       LocData(LOC_ID_BASE + 603, "The Glen"),
    "Badge: We Ride at Dawn":     LocData(LOC_ID_BASE + 604, "The Refuge (Catwalks)"),
    "Badge: Secret":              LocData(LOC_ID_BASE + 605, "The Refuge (Surface)"),
    "Badge: Bookworm":            LocData(LOC_ID_BASE + 606, "The Refuge (Surface)"),
    "Badge: Pancakes":            LocData(LOC_ID_BASE + 607, "The Refuge (Surface)"),
    "Badge: Rebirth":             LocData(LOC_ID_BASE + 608, "Endgame"),
    "Badge: OneShot":             LocData(LOC_ID_BASE + 609, "Endgame"),
    "Badge: Color Coordinator":   LocData(LOC_ID_BASE + 610, "Endgame"),
#    "Badge: Return":              LocData(LOC_ID_BASE + 611, "Solstice"),
}

# ── Event locations ───────────────────────────────────────────────────────────
event_locations = {
    "Leave":    LocData(None, "Tower"),
    "Victory?": LocData(None, "Endgame"),
#    "Solstice": LocData(None, "Solstice"),
}

location_table = {
    **starter_house_locations,
    **barrens_locations,
    **glen_locations,
#    **solstice_locations,
    **refuge_locations,
    **crafts_locations,
    **files_locations,
    **wallpapers_locations,
    **friends_locations,
    **themes_locations,
    **badges_locations,
    **event_locations,
}

LOCATION_NAME_TO_ID = {x: location_table[x].ap_code for x in location_table}