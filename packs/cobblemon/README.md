# cobblemon

Server-oriented Cobblemon pack: Cobblemon 1.8.x on Fabric / Minecraft 1.21.1
with gyms, raids, Mega/Dynamax/Z-Move/Tera battles, a Safari, Ultra Wormhole events, an economy, a GTS, NPC trainers, breeding, homes/teleports/waystones, starter kits, plushies and furniture, Pokémon fusion, Pokédex rewards and voice chat, with LuckPerms for permissions. Built to replace the
Cobblemon Delta client pack, which does not ship any of its server features.

| Mod | Why |
|---|---|
| Cobblemon | The Pokémon mod. 1.8 includes native TMs. |
| Rad Gyms | Gym leaders and badges. Requires RCT API 0.16.2 or newer |
| Cobblemon: Mega Showdown | Mega Evolution, Dynamax/Gigantamax, Z-Moves, Terastallization; datapack-driven (pulls oωo, Accessories, Architectury) |
| Wild Battle API | Library required by Ultra Wormholes but undeclared on Modrinth (server-side only) |
| Cobblemon Ultra Wormholes | Timed Ultra Beast invasion events with a shared boss HP pool; `config/ultra_wormholes.json`, `/wormhole start\|stop\|status\|reload` (server-side only; optional client visuals) |
| Cobblemon Raid Dens | Raid dens with Mega and Dynamax raid bosses. Requires Asymmetric Battles API and GeckoLib |
| CobbleSafari | Safari Zone and dungeon dimensions. The bundled `datapacks/cobblesafari-plant-drops` fixes the Buzzwole and Pheromosa plant loot tables in 0.4.1 by using string values for block ages on Minecraft 1.21.1 |
| Cobblemon Economy | PokéDollars, battle rewards and shops. Keep the world’s `main_currency` set to `cobeco` |
| CobbleDollars | Required by the new Poké Marts. Cobblemon Economy supplies its balance. `config/cobbledollars/common.json` disables duplicate battle payouts |
| Cobblemon GTS | Server-side trading. CobbleDollars registers its GTS provider at highest priority and credits offline sellers when they rejoin |
| Impactor | Economy API and fallback GTS provider. Cobblemon Economy 0.0.19 also needs its classes on clients |
| Starter Kit | First-join kit defined in `config/starterkit/kits/Default.txt`: 64 Poké Balls, 10 each Quick/Great/Ultra Balls, 64 torches, Rotom Phone (CobbleSafari), Poké Rod, PokéNav, Pokédex, diamond pickaxe and axe, netherite-tier Traveler's Backpack; pulls Collective |
| Cobblemon Poke Fusion | Fuse two or three Pokémon into a configured result; author states Cobblemon 1.7+/1.8 support |
| Cobblemon: Pokedex Rewards | Rewards for Pokédex milestones via chest menus; built for Cobblemon 1.8.1 (server-side only) |
| Fabric Essentials | `/home`, `/sethome`, `/tpa`, `/tpaccept`, `/back`, `/warp`, `/spawn` and more (server-side only) |
| LuckPerms | Permission groups; controls who may use admin commands (server-side only) |
| Simple Voice Chat | Proximity voice; each server needs its own UDP port in the 24454-24470 range |
| Terralith | Overworld biome overhaul using vanilla blocks; Cobblemon's spawn data targets its biomes. Same worldgen Cobbleverse uses |
| Tectonic | Larger-scale terrain: taller mountains, deeper valleys and caves; layers on top of Terralith |
| Cobblemon Cities & Structures | Kanto cities, Gym Leaders, Poké Marts and the Indigo Plateau. New buildings generate in unexplored chunks. `datapacks/cities-compat` keeps the old town NPC classes and fixes the water structure tag. The original client skin pack still supplies the old NPC textures |
| Radical Cobblemon Trainers | 1,500+ NPC trainers roaming the world (Radical Red, Unbound, BDSP); requires Cobblemon 1.8 since 0.19.0 (pulls RCT API, Forge Config API Port) |
| Cobbreeding | Pokémon breeding through pastures. Requires Cloth Config and Architectury |
| Cobblemon Capture XP | Team gains XP on capture; 1.8.4 build (pulls Tim Core; server-side only) |
| Cobblemon: SafePastures | Pastured Pokémon cannot be killed or stolen; 1.8 build (server-side only) |
| Cobblemon Spawn Notification | Chat announcements for legendary/shiny/rare spawns; 1.8.4 build. Installed on clients too, purely so the message translations resolve (otherwise chat shows raw keys). `datapacks/spawn-notification-quiet` overrides its despawn broadcast so "it left" lines are not sent |
| Hidden Ability Spawns | Configurable chance of wild hidden abilities; 1.8 build (server-side only) |
| Cobblemon PokeNav | PokéNav device for tracking spawns and party info |
| Waystones | Teleport network via waystone blocks (pulls Balm) |
| Repurposed Structures | More vanilla-structure variants (pulls MidnightLib; server-side only) |
| MobsBeGone | Blocks vanilla mob spawns; blocklist in `config/mobsbegone-blacklist.json` (copied from Cobbleverse: all hostile mobs and vanilla animals, villagers kept) (server-side only) |
| AllTheMons x Mega Showdown (addon) | Community merge of missing Pokémon addons. Global Packs loads the v5.0 zip in `addons/` as both data and resources. Requires Mega Showdown 1.3.1 or newer |
| Laser's Fakemon Pack | Original Fakemon, regional variants and convergent species. Requires Mega Showdown and includes client models, textures and translations |
| Patch's Extra Eevees | Ten missing-type Eeveelutions: Bug, Fighting, Rock, Ground, Normal, Steel, Dragon, Flying, Ghost and Poison. Version 4.1 for Cobblemon 1.8, using the NoEVO build so normal Espeon/Umbreon keep their friendship evolutions. Loaded from `addons/` on both sides; includes Pokédex entries, natural spawns and Xaero icons |
| Global Packs | Loads the bundled `datapacks/` and `addons/` on every world and client; `datapacks/no-hunger` keeps the hunger bar full and `datapacks/spawn-notification-quiet` silences despawn notices, `datapacks/keep-inventory` sets `keepInventory` and `playersSleepingPercentage 1` (one sleeper skips the night) on world load (server-side only) |
| Pokeblocks | Placeable Pokémon dolls/plushies (pulls GeckoLib) |
| CobbleFurnies | Poké Ball chairs, PC-style desks and other furniture. Version 1.2.1 requires Fabric Loader 0.20.1 and Fabric API 0.116.18 or newer |
| Handcrafted | General furniture: tables, chairs, benches, shelves, kitchen blocks |
| Nava's ZA Megas | All Pokémon Legends: Z-A Megas on top of Mega Showdown; 1.8 build |
| Cobble Café Forms | Café ReMix outfits/costumes for Pokémon; 1.8 build |
| Cobblemon Smartphone | In-game phone for party, PC and Pokédex shortcuts and route navigation |
| Cobblemon Counter | KO/capture streaks per species (shiny chaining); 1.8.4 build |
| Cobblemon PlayerXP | Players earn Minecraft XP from battles |
| Catch Indicator | Unseen, seen and caught icons on wild Pokémon (client only). Requires OS Cobblemon Library on both sides |
| Catch Rate Display | Live catch percentage per ball in battle (client only) |
| Ok Zoomer | Zoom key (default C) with scroll-to-adjust; chosen over Zoomify, which crashes on Steam Deck (client-side only) |
| Xaero's Minimap | Corner minimap with waypoints and entity radar (client-side only) |
| Xaero's World Map | Full-screen explored-world map, shares waypoints with the minimap (client-side only) |
| E19 Cobblemon Minimap Icons | Pokémon head icons on Xaero's minimap and world map. Global Packs enables the upstream 1.5.10 zip in `addons-client/`. Its models and posers work with Cobblemon 1.8.4 without the old compatibility build |
| Default Options | Ships default keybinds (`config/defaultoptions/keybindings.txt`) and first-run configs (`config/defaultoptions/extra/`) without overwriting player changes on updates (client-side only) |
| Controlify | Controller / Steam Deck support with in-game button prompts and a virtual cursor for menus (pulls YACL). Also installed server-side so clients get analogue stick movement without a whitelist prompt and Bedrock-style reach-around placement; policies in `config/controlify/server.json` |
| Sodium, ImmediatelyFast, Entity Culling, ModernFix, Dynamic FPS | Client performance; the set the Steam Deck needs (client-side only) |
| FerriteCore | Lower memory use for block states (both sides) |
| Iris + Complementary Reimagined / Unbound | Shader support with both Complementary variants in `shaderpacks/`; off until a player picks one under Video Settings → Shader Packs, K toggles (client-side only) |
| Neruina | Removes entities that throw ticking exceptions instead of crashing the server (server-side only; pulls Configurable) |
| Krypton | Network stack optimisation (server-side only) |
| spark | Profiler: `/spark tps`, `/spark profiler` (server-side only) |
| Chunky | Chunk pre-generation, e.g. `/chunky radius 2000` then `/chunky start` (server-side only) |
| Ping Wheel | Hold the ping key and click to drop a marker everyone sees |
| Emotecraft | Emote wheel; server side relays emotes between players |
| Better Third Person | Free-look third-person camera (client-side only) |
| Mod Menu | In-game mod list with config screens (client-side only; pulls Text Placeholder API) |
| Jade + Cobblemon Integrations | Hover info for blocks and entities; Integrations adds Pokémon name/level, apricorn growth, healer charge, berry bushes, and a Pokémon teleport-to-Waystone option (1.8 build) |
| EMI | Recipe viewer, R on any item (client-side only) |
| Traveler's Backpack | Wearable backpacks (pulls Cloth Config and its own lib) |
| Tom's Simple Storage | Storage terminal that searches every linked chest |
| 3D Skin Layers, Mouse Tweaks, Not Enough Crashes | Client QoL: layered skins, drag-stacking in inventories, return to title screen on client crash (client-side only) |
| Falling Leaves, Visuality | Ambience particles (client-side only) |
| Distant Horizons | Level-of-detail terrain far beyond render distance. Installed on the server too, so it generates and streams LODs and clients only render; toggle on the client via its settings. Server data lives in `world/data/DistantHorizons.sqlite`. Tune with `/dh config` (generation rate limit, max request distance, real-time updates); `/dh pregen` pre-builds LODs, but not while Chunky is running |
| Lithium | Server performance |
| Fabric API, Fabric Language Kotlin | Libraries |

Requires Java 21 (Cobblemon refuses 25).

## Client requirements

| | PC | Steam Deck |
|---|---|---|
| Max memory (`-Xmx`) | 8 GB | 6 GB |
| Shaders | optional | leave off, or Complementary Reimagined on Low |
| Distant Horizons | on | on, lower its render distance if frames drop |

The `.mrpack` format cannot carry launcher settings, so set memory yourself:

- **Prism Launcher**: Settings → Java → *Maximum memory allocation* sets the
  default for new instances; per instance it is Edit → Settings → Java →
  Memory. Launchers default to 4 GB, which is too little for this pack.
- **Modrinth App**: Settings → Java and memory, or per instance under the
  instance's Options.


**Worldgen note.** Terralith and Tectonic only affect chunks generated after
they are installed. A world created before pack 1.6.0 keeps vanilla terrain in
explored chunks with hard seams at the edge of new generation; regenerate the
world (delete `world/` while the server is stopped) for a clean result.

## Upgrading from Towns & Structures

Back up the stopped server before upgrading. Install the full pack on the
server and clients. Existing towns retain their original buildings and NPCs.
Explore new chunks to find the new shops and gyms. City Gym Leaders use
Cobblemon's battle system and record wins through advancements. Radical Trainers
keeps its own free-roam progression and Rad Gyms keeps its own gym templates.

The included `mods/family-balance-guard.jar` prevents an absent or outdated
CobbleDollars player tag from overwriting the Cobblemon Economy database at
login. Keep it installed with these versions. See the [source and test
procedure](../../compat/cobblemon-economy/) before changing economy mods.

## Radical Trainers settings

Forge Config API Port stores server configs per world, so the pack ships
`rctmod-server.toml` twice: `world/serverconfig/` for the existing world (assumes
`level-name=world`) and `defaultconfigs/` as the template for new worlds. Both
are pack-managed; edit them in the repo, not on the server.

| Setting | Mod default | Pack |
|---|---|---|
| `globalSpawnChance` | 0.85 | 0.5 |
| `spawnIntervalTicks` | 180 | 600 |
| `maxTrainersPerPlayer` | 12 | 4 |
| `maxTrainersTotal` | 60 | 24 |
| `forceBattleOnSight` | true | false (right-click a trainer to battle) |
| `initialLevelCap` | 15 | 100 |
| `allowOverLeveling` | false | true |
| `initialSeries` | empty | freeroam |
| `freeroamRequiresCompletedSeries` | true | false |

Net effect: about a fifth of the trainers, no ambushes, and no level cap or
story gating. Players who joined before this config keep their series state,
but the cap no longer applies to anyone.

## Default keybinds

Several mods ship the same default keys (B was Emotecraft, Traveler's Backpack,
Tom's Storage and Xaero's new-waypoint at once). `config/defaultoptions/keybindings.txt`
resolves the clashes; Default Options applies it as the *default*, so players can
still rebind. Cobblemon's debug portrait keys are unbound.

| Key | Action |
|---|---|
| M / R / N / O | Cobblemon summary / throw Pokémon / PokéNavigator / hide party |
| V, G, . | Voice chat menu, group, mute mic (push-to-talk: Caps Lock) |
| K | Iris shader toggle |
| P, ; | Smartphone open, scanner |
| C | Zoom |
| X | Emotes |
| B | Backpack |
| Y | Storage terminal |
| H | Accessories |
| I, U, Z, J, `,`, keypad + | Xaero minimap settings, waypoints, enlarge, world map, new waypoint, instant waypoint |
| F6 / F7 | Raid accept / deny |
| Mouse 5 | Ping |

The minimap defaults come from `config/defaultoptions/extra/config/`: top-right
corner, entity radar on with every category displayed with icons (so Pokémon show
up), hidden while any GUI screen is open (which includes Cobblemon's battle
screen). Default Options only seeds these on a fresh instance; on an existing
client use Xaero's *Change Position* button, or delete `config/xaerominimap.txt`
and relaunch.

## Permissions

LuckPerms runs with YAML storage (`config/luckperms/luckperms.conf`) so the
groups ship with the pack. On Fabric, LuckPerms reads its config from
`config/luckperms/` but keeps *storage* under `mods/luckperms/`, so the group
files live in `mods/luckperms/yaml-storage/groups/` (pack 1.27.0 put them under
`config/`, where they were silently ignored):

- `default` (everyone): `/pc`, and Fabric Essentials' `/home`, `/sethome`,
  `/delhome`, `/homes`, `/warp`, `/warps`, `/tpa`, `/tpahere`, `/tpaccept`,
  `/tpdeny`, `/back`. `/setwarp` and `/delwarp` stay admin-only.
- `admin`: everything (`*`).

Make someone an admin from the Crafty console:

```text
lp user <name> parent set admin
```

User assignments are written to `mods/luckperms/yaml-storage/users/` on the server and are not
part of the pack. The group files are pack-managed, so edits made with `lp group
default …` are reverted on the next pack update; change them in the repo.

If the server previously ran LuckPerms on the default H2 database (any `lp`
commands run before pack 1.27.0), that data is not migrated automatically: run
`lp export before` on the old version, then `lp import before` after updating,
or simply re-run the parent-set command for each admin.

## Not included, and why

- **Area Zero / Paradox Pokémon**: Cobblemon Delta's Area Zero is custom to
  their server; no Modrinth mod provides it.
- **Habitats**: the only match is `cobblemon-pokopia-habitats` (Pokopia-style
  habitat spawning), a tiny experimental mod from August 2026 with no
  Cobblemon 1.8 statement. Revisit if it matures.

- **Fight or Flight Reborn** (wild Pokémon attack outside battle): works on
  1.8 per its author but deliberately left out.
- **Cobblethemes** (battle music): removed in 1.21.0. Its mixin config is named
  plain `mixins.json`, the same as PlayerXP's, and Fabric Loader refuses to
  launch a client with two mods sharing that name. It is an unmaintained
  pre-1.8 beta, so PlayerXP stays. `scripts/check-deps.py` now flags this.
- **Fusion alternative**: `starlightfusion` adds bespoke fusion models
  (Sylvevoir and friends) rather than configurable recipes; it is
  client-required and its Cobblemon 1.8 status is unstated.
- **Dex rewards alternatives**: `dex-rewards` and `cobblemon-simpledexrewards`
  target Cobblemon 1.6 and have not been updated since early 2025.

## Checking dependencies before a release

Modrinth metadata is not always right: Athena is listed client-only but
CobbleFurnies needs it on the server, and Ultra Wormholes does not declare Wild
Battle API at all. Before tagging, download every jar and compare each mod's
`fabric.mod.json` `depends` (including nested jars) against the mod ids present
on each side. `scripts/check-deps.py` does this for a pack directory, and also rejects duplicate mixin config names.

## Candidates not yet included

These have not published a Cobblemon 1.8 build as of September 2026. Re-check
before adding:

- `cobblemon-wonder-trade` (last release March 2026)
- `simpletms-tms-and-trs-for-cobblemon` (last release December 2025; likely
  redundant now that Cobblemon 1.8 has TMs)
