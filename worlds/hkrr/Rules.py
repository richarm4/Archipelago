from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import CollectionState
from worlds.generic.Rules import add_rule, set_rule
from rule_builder.options import OptionFilter
from rule_builder.rules import Has, HasAll, Rule, CanReachRegion

if TYPE_CHECKING:
    from .world import OneShotWorld


def set_all_rules(world: OneShotWorld) -> None:
    set_all_location_rules(world)
    set_completion_condition(world)

def set_all_location_rules(world: OneShotWorld) -> None:
    world.set_rule(world.get_location("Victory?"), CanReachRegion("Endgame"))
    # Item logic in Starter House
    ## Obtaining
    world.set_rule(world.get_location("Basement Key"), HasAll("Dry Branch", "Bottle of Alcohol"))
    world.set_rule(world.get_location("Lightbulb"), Has("Basement Key"))

    ## Crafting
    if world.options.include_crafts:
        world.set_rule(world.get_location("Basement Key"), Has("Torch")) 
        world.set_rule(world.get_location("Wet Branch"), HasAll("Dry Branch", "Bottle of Alcohol"))
        world.set_rule(world.get_location("Empty Bottle"), HasAll("Dry Branch", "Bottle of Alcohol"))
        world.set_rule(world.get_location("Torch"), Has("Wet Branch"))


    # Barrens
    ## Obtaining
    world.set_rule(world.get_location("Rubber Gloves"), Has("Gas Mask"))
    world.set_rule(world.get_location("Empty Syringe"), Has("Gas Mask"))
    world.set_rule(world.get_location("Broken Battery"), Has("Metal Rod"))
    world.set_rule(world.get_location("Sponge"), HasAll("Gas Mask", "Metal Rod"))
    world.set_rule(world.get_location("Rubber Gloves"), Has("Gas Mask"))
    world.set_rule(world.get_location("Amber"), HasAll("Wet Sponge", "Charged Battery") | HasAll("Empty Syringe", "Sponge", "Rubber Gloves", "Dry Branch", "Bottle of Alcohol", "Broken Battery", "Screwdriver", "Camera"))

    ## Crafting
    if world.options.include_crafts:
        world.set_rule(world.get_location("Amber"), HasAll("Wet Sponge", "Charged Battery"))
        world.set_rule(world.get_location("Sponge"), HasAll("Gas Mask", "Crowbar"))
        world.set_rule(world.get_location("Broken Battery"), Has("Crowbar"))
        world.set_rule(world.get_location("Crowbar"), Has("Metal Rod"))
        world.set_rule(world.get_location("Lens"), HasAll("Screwdriver", "Camera"))
        world.set_rule(world.get_location("Empty Battery"), HasAll("Lens", "Broken Battery"))
        world.set_rule(world.get_location("Charged Battery"), HasAll("Empty Battery", "Lightbulb"))
        world.set_rule(world.get_location("Bottle of Smoke"), HasAll("Empty Bottle", "Gas Mask"))
        world.set_rule(world.get_location("Filled Syringe"), HasAll("Empty Syringe", "Gas Mask"))
        world.set_rule(world.get_location("Bottle of Acid"), HasAll("Filled Syringe", "Bottle of Smoke"))
        world.set_rule(world.get_location("Wet Sponge"), HasAll("Bottle of Acid", "Sponge", "Rubber Gloves"))

    ## Files
    if world.options.include_externalfiles:
        world.set_rule(world.get_location("Gas Mask"), Has("Outpost PC File"))
        world.set_rule(world.get_location("Strange Journal"), Has("Outpost PC File"))
        world.set_rule(world.get_location("Outpost PC File"), HasAll("Broken Battery", "Camera", "Screwdriver"))
        if world.options.include_crafts:
            world.set_rule(world.get_location("Outpost PC File"), Has("Charged Battery"))
    ## Themes
    if world.options.include_themes:
        world.set_rule(world.get_location("Theme: Cyan"), Has("Gas Mask"))

    ## Wallpapers
    if world.options.include_wallpapers:
        world.set_rule(world.get_location("Wallpaper: Factory"), Has("Gas Mask"))

    ## Friends
    if world.options.include_friends:
        world.set_rule(world.get_location("Profile: Silver"), HasAll("Empty Syringe", "Sponge", "Rubber Gloves", "Dry Branch", "Bottle of Alcohol", "Broken Battery", "Screwdriver", "Camera"))
        if world.options.include_crafts:
            world.set_rule(world.get_location("Profile: Silver"), HasAll("Wet Sponge", "Charged Battery"))
    ## Badges
    if world.options.include_badges:
        world.set_rule(world.get_location("Badge: Shock"), HasAll("Broken Battery", "Camera", "Screwdriver"))
        if world.options.include_crafts:
             world.set_rule(world.get_location("Badge: Shock"), Has("Charged Battery"))


    # Glen
    ## Obtaining
    world.set_rule(world.get_location("Bottle of Dye"), Has("Wool"))
    world.set_rule(world.get_location("Novelty T-Shirt"), Has("Wool"))

    ## Crafting
    if world.options.include_crafts:
        world.set_rule(world.get_location("Feather Pen"), HasAll("Feather", "Bottle of Dye"))


    # Refuge Upper
    ## Obtaining
    world.set_rule(world.get_location("Dirt"), Has("Seed"))

    ## Crafting
    if world.options.include_crafts:
        world.set_rule(world.get_location("Button (?)"), HasAll("Metal Can", "Scissors"))
        world.set_rule(world.get_location("Magnetized (?) Button"), HasAll("Button (?)", "Magnets"))
        world.set_rule(world.get_location("Taped Button"), Has("Magnetized (?) Button"))

    ## Friends
    if world.options.include_friends:
        world.set_rule(world.get_location("Profile: Mason"), Has("Seed"))


    # Refuge Lower
    ## Obtaining
    world.set_rule(world.get_location("Photo of Niko (1)"), HasAll("Concave Lens", "Convex Lens", "Thin Lens", "Thick Lens"))
    world.set_rule(world.get_location("Photo of Niko (2)"), HasAll("Concave Lens", "Convex Lens", "Thin Lens", "Thick Lens"))
    world.set_rule(world.get_location("Photo of Niko (3)"), HasAll("Concave Lens", "Convex Lens", "Thin Lens", "Thick Lens"))
    world.set_rule(world.get_location("Photo of Niko (4)"), HasAll("Concave Lens", "Convex Lens", "Thin Lens", "Thick Lens"))
    world.set_rule(world.get_location("Photo of Niko (5)"), HasAll("Concave Lens", "Convex Lens", "Thin Lens", "Thick Lens"))
    world.set_rule(world.get_location("Photo of Niko (6)"), HasAll("Concave Lens", "Convex Lens", "Thin Lens", "Thick Lens"))
    world.set_rule(world.get_location("Photo of Niko (7)"), HasAll("Concave Lens", "Convex Lens", "Thin Lens", "Thick Lens"))
    world.set_rule(world.get_location("Photo of Niko (8)"), HasAll("Concave Lens", "Convex Lens", "Thin Lens", "Thick Lens"))
    world.set_rule(world.get_location("Photo of Niko (9)"), HasAll("Concave Lens", "Convex Lens", "Thin Lens", "Thick Lens"))
    world.set_rule(world.get_location("Photo of Niko (Blink)"), HasAll("Concave Lens", "Convex Lens", "Thin Lens", "Thick Lens"))
    world.set_rule(world.get_location("Die"), HasAll("Glitter Glue", "Photo of Niko", "Kip's Library Card"))

    ## Crafting
    if world.options.include_crafts:
        world.set_rule(world.get_location("Die"), HasAll("Niko's Library Card", "Strange Journal"))
        world.set_rule(world.get_location("Niko's Library Card"), HasAll("Glitter Glue", "Photo of Niko", "Kip's Library Card"))
        world.set_rule(world.get_location("Medicated Water"), HasAll("Tube of Water", "Water Pill"))

    ## Wallpapers
    if world.options.include_wallpapers:
        world.set_rule(world.get_location("Wallpaper: Cafe"), HasAll("Glitter Glue", "Photo of Niko", "Kip's Library Card", "Strange Journal"))
        world.set_rule(world.get_location("Wallpaper: Maize"), HasAll("Dirt", "Seed", "Tube of Water", "Water Pill"))
        world.set_rule(world.get_location("Wallpaper: Secret RAM Club"), Has("Novelty T-Shirt"))
        if world.options.include_crafts:
            world.set_rule(world.get_location("Wallpaper: Cafe"), HasAll("Niko's Library Card", "Strange Journal"))
            world.set_rule(world.get_location("Wallpaper: Maize"), HasAll("Dirt", "Seed", "Medicated Water"))

    ## Friends
    if world.options.include_friends:
        world.set_rule(world.get_location("Profile: Shepherd"), Has("Novelty T-Shirt"))
        world.set_rule(world.get_location("Profile: Kip"), Has("Amber"))
        world.set_rule(world.get_location("Profile: George"), HasAll("Glitter Glue", "Photo of Niko", "Kip's Library Card", "Strange Journal"))
        world.set_rule(world.get_location("Profile: Ling"), HasAll("Glitter Glue", "Photo of Niko", "Kip's Library Card", "Strange Journal"))
        if world.options.include_crafts:
            world.set_rule(world.get_location("Profile: George"), HasAll("Niko's Library Card", "Strange Journal"))
            world.set_rule(world.get_location("Profile: Ling"), HasAll("Niko's Library Card", "Strange Journal"))

    ## Badges
    if world.options.include_badges:
        world.set_rule(world.get_location("Badge: Secret"), Has("Novelty T-Shirt"))
        world.set_rule(world.get_location("Badge: Bookworm"), HasAll("Glitter Glue", "Photo of Niko", "Kip's Library Card"))
        world.set_rule(world.get_location("Badge: Pancakes"), HasAll("Glitter Glue", "Photo of Niko", "Kip's Library Card", 'Strange Journal'))
        # Additional
        world.set_rule(world.get_location("Badge: Rebirth"), HasAll("Dirt", "Seed", "Tube of Water", "Water Pill"))
        if world.options.include_crafts:
            world.set_rule(world.get_location("Badge: Bookworm"), Has("Niko's Library Card"))
            world.set_rule(world.get_location("Badge: Pancakes"), HasAll("Niko's Library Card", "Strange Journal"))
        # Additional
            world.set_rule(world.get_location("Badge: Rebirth"), HasAll("Seed", "Dirt", "Medicated Water"))

def set_completion_condition(world: OneShotWorld) -> None:
    world.set_completion_rule(Has("Victory"))