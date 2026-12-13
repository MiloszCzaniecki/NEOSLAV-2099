say [NEOSLAV] Building city. Keep server closed to public.
gamerule minecraft:spawn_mobs false
gamerule minecraft:advance_time false
gamerule minecraft:advance_weather false
gamerule minecraft:keep_inventory true
gamerule minecraft:mob_drops false
gamerule minecraft:mob_griefing false
gamerule minecraft:fire_spread_radius_around_player 0
gamerule minecraft:spawn_wandering_traders false
gamerule minecraft:spawn_patrols false
gamerule minecraft:spawn_phantoms false
gamerule minecraft:immediate_respawn true
gamerule minecraft:respawn_radius 0
gamerule minecraft:pvp false
time set midnight
weather clear
worldborder center 0 0
worldborder set 352
forceload add -32 -32 31 31
schedule function neoslav:build/hub 5s replace
