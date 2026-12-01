from collections.abc import Mapping
from typing import Any

from worlds.AutoWorld import World

from . import Items, Locations, Options, Regions, Rules, web_world, Types

class OneShotWorld(World):
    """
    OneShot: World Machine Edition is a puzzle adventure game in which you
    guide a child named Niko through a broken world to restore its sun.
    You only have One Shot to do it. The sun can only be destroyed once.
    """
    game = "OneShot: World Machine Edition"


    web = web_world.OneShotWebWorld()


    options_dataclass = Options.OneShotOptions
    options: Options.OneShotOptions

    origin_region_name = "The World Machine"
    location_name_to_id = Locations.LOCATION_NAME_TO_ID
    item_name_to_id = Items.ITEM_NAME_TO_ID

    def create_regions(self) -> None:
        Regions.create_and_connect_regions(self)
        Locations.create_all_locations(self)


    def set_rules(self) -> None:
        Rules.set_all_rules(self)


    def create_items(self) -> None:
        Items.create_all_items(self)


    def create_item(self, name: str) -> Items.OneShotItem:
        return Items.create_item_with_correct_classification(self, name)


    def get_filler_item_name(self) -> str:
        return Items.get_random_filler_item_name(self)

    def fill_slot_data(self) -> Mapping[str, Any]:
        return self.options.as_dict("starting_zone", "filler_weights", 
                                    "include_crafts", "include_friends", 
                                    "include_wallpapers", "include_themes", 
                                    "include_externalfiles", "include_badges")
            

    def generate_early(self) -> None:
        re_gen_passthrough = getattr(self.multiworld, "re_gen_passthrough", {})
        if re_gen_passthrough:
            slot_data: dict[str, Any] = re_gen_passthrough[self.game]
            for key, value in slot_data.items():
                opt: Optional[Option] = getattr(self.options, key, None)
                setattr(self.options, key, opt.from_any(value))
    
    ut_can_gen_without_yaml = True