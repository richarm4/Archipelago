from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Entrance, Region

if TYPE_CHECKING:
    from .world import OneShotWorld
from rule_builder.options import OptionFilter
from rule_builder.rules import Has, HasAll, Rule

def create_and_connect_regions(world: OneShotWorld) -> None:
    create_all_regions(world)
    connect_regions(world)

#TODO: Add Solstice Regions(or maybe as one region?)
REGIONS = ["The World Machine",
            "Starter House",
            "The Barrens",
            "The Glen",
            "The Refuge (Catwalks)",
            "The Refuge (Surface)",
            "Tower",
            "Endgame"]

def create_all_regions(world: OneShotWorld) -> None:

    regions = [Region(x, world.player, world.multiworld) for x in REGIONS]
    world.multiworld.regions += regions

def connect_regions(world: OneShotWorld) -> None:
    region_list = {x: world.get_region(x) for x in REGIONS}
    world.create_entrance(region_list["The World Machine"], region_list["Starter House"])
    world.create_entrance(region_list["Starter House"], region_list["The Barrens"], HasAll("Lightbulb", "Barrens Key"))
    world.create_entrance(region_list["Starter House"], region_list["The Glen"], HasAll("Lightbulb", "Glen Key"))
    world.create_entrance(region_list["Starter House"], region_list["The Refuge (Catwalks)"], HasAll("Lightbulb", "Refuge Key"))
    if world.options.include_crafts: world.create_entrance(region_list["The Refuge (Catwalks)"], region_list["The Refuge (Surface)"], Has("Weird Film") & (Has("Taped Button")))
    else: world.create_entrance(region_list["The Refuge (Catwalks)"], region_list["The Refuge (Surface)"], HasAll("Magnets", "Scissors", "Metal Can"))
    if world.options.include_externalfiles: world.create_entrance(region_list["The Refuge (Surface)"], region_list["Tower"], HasAll("Amber", "Die", "Feather", "Clover App"))
    else: world.create_entrance(region_list["The Refuge (Surface)"], region_list["Tower"], HasAll("Amber", "Die", "Feather"))
    world.create_entrance(region_list["Tower"], region_list["Endgame"])
    
