say [NEOSLAV] Building city. Keep server closed to public.
gamerule doMobSpawning false
gamerule doDaylightCycle false
gamerule doWeatherCycle false
gamerule keepInventory true
gamerule doMobLoot false
gamerule mobGriefing false
gamerule doFireTick false
gamerule doTraderSpawning false
gamerule doPatrolSpawning false
gamerule doInsomnia false
gamerule doImmediateRespawn true
gamerule spawnRadius 0
time set midnight
weather clear
worldborder center 0 0
worldborder set 352
forceload add -32 -32 31 31
schedule function neoslav:build/hub 5s replace
