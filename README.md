# HalfCraft 2

**Полное руководство по запуску на русском: [GUIDE.md](GUIDE.md).**

Half-Life 2 played by Minecraft's rules. A real Minecraft runs hidden in the background and handles your
movement, inventory, blocks and combat. Half-Life 2 draws the world around you and runs its maps, NPCs and story.

**You can break Half-Life 2's own world block by block:** take a pickaxe to a wall, floor or ceiling and dig
straight through it. The idea comes from [SkyCraft](https://github.com/chasmlol/SkyCraft), the mod that does the
same with Skyrim and Minecraft.

<p align="center">
  <img src=".github/assets/halfcraft2.gif" alt="Digging through a wall in Half-Life 2 with a Minecraft pickaxe" width="100%">
</p>

## What you can do

- Break Half-Life 2's walls, floors and ceilings and walk through the holes. Digging needs the Half-Life 2:
  Deathmatch engine; see Requirements.
- Build anything on Half-Life 2's maps with Minecraft blocks, and light City 17 with torches.
- Fight the Combine with a diamond sword, a bow or Half-Life's own weapons, which sit in your hotbar.
- Play all of Half-Life 2, Episode One, Episode Two and Lost Coast from one New Game menu, each with its own
  character animations and cutscenes.
- Load a Half-Life save and the Minecraft blocks and inventory go back to that moment too.
- Use the launcher in English or Russian.

## Requirements

- Windows 10 or 11, 64-bit.
- [Half-Life 2](https://store.steampowered.com/app/220/) on Steam. Episode One and Episode Two come with it.
- [Half-Life 2: Deathmatch](https://store.steampowered.com/app/320/) on Steam, optional. Its 64-bit engine is
  the only one where digging through walls works.
- A Microsoft account that owns Minecraft: Java Edition.
- About 1 GB of free space. Minecraft and Java download on first launch.

## Install and play

1. Download `HalfCraft-<version>.zip` from [Releases](https://github.com/Robert-Govard/halfcraft2/releases/latest).
2. Unpack it anywhere, for example `C:\Games\HalfCraft`. A path with Latin letters only is safest.
3. Run `HalfCraft EN.cmd`, or `HalfCraft RU.cmd` for Russian.
   - If Windows warns about an unknown publisher, click **More info**, then **Run anyway**.
   - If you have Half-Life 2: Deathmatch, HalfCraft runs on its engine: digging works only there. To play on
     Half-Life 2's own engine, hold Shift while starting `HalfCraft.exe`, or run `HalfCraft.exe --engine hl2`.
   - If you don't have it, HalfCraft offers to open Steam to get it. Say no to play on Half-Life 2's engine.
4. The first time, Prism Launcher opens: sign in with your Microsoft account. After that it stays signed in.
5. Wait for Minecraft to download and connect. The line at the top of the screen shows progress. Then start a
   New Game or load a save.

**On a Mac (experimental, untried):** everything HalfCraft runs is Windows software that has to share one
Windows, so on a Mac it all goes into one [CrossOver](https://www.codeweavers.com/crossover) bottle. With
CrossOver installed, run `bash "HalfCraft/mac/Install in CrossOver.command"` from the unpacked zip: it makes the
bottle, installs Windows Steam into it, copies HalfCraft to `C:\HalfCraft` there and puts `HalfCraft.command` on
the desktop. Install Half-Life 2 and Half-Life 2: Deathmatch in that Steam, then start `HalfCraft.command`.
README.txt has the details.

**Your own copy of the games:** run `HalfCraft copy games.cmd` (or `HalfCraft.exe --copy-local`) to copy
Steam's Half-Life 2 (with the episodes) and Half-Life 2: Deathmatch into `local\` next to `HalfCraft.exe`.
While `local\Half-Life 2` is there, HalfCraft plays from that copy only, so a Steam update to the games can't
break it. `local_dir=<folder>` under `[launcher]` in `HalfCraft.ini` puts the copy elsewhere. Or give the games' folders
yourself: `--hl2-dir "<folder of hl2.exe>"` and `--hl2dm-dir "<folder of hl2mp_win64.exe>"` after `HalfCraft.exe` or
a `.cmd`, or `hl2_dir=` and `hl2dm_dir=` in `HalfCraft.ini`; delete the copy to
play Steam's games again. Steam still has to run and be signed in to the account that owns them.

**Without Steam:** if your Half-Life 2 already runs on its own without Steam (open its `hl2.exe` directly to
check), add `--no-steam` (or `no_steam=1` under `[launcher]` in `HalfCraft.ini`) and point HalfCraft at the
games' folders as above. `--no-steam` only drops HalfCraft's own need for Steam; it can't make a Steam copy run
without Steam, since that copy's engine still asks Steam itself. Minecraft still signs in through its Microsoft
account in Prism Launcher, which has nothing to do with Steam.

**Update:** unpack the new zip over the old folder. Your saves and Minecraft sign-in stay.
**Uninstall:** delete the folder. Your Steam games aren't changed.

## Controls

Minecraft's own keys (WASD, mouse, E for inventory, 1–9, F5 for the camera), plus:

| Key | Action |
|---|---|
| Shift | Crouch. Crouch in the air to jump into vents. |
| G | Use: doors, buttons, chargers, ladders; pick up objects |
| Mouse, while holding an object | Left button throws it, right button drops it |
| V | Flashlight |
| Esc | Half-Life menu: save, load, options, quit |
| F6 / F9 | Quick save / quick load |

## Troubleshooting

- **Stuck on "Sign in to Minecraft in the Prism Launcher window":** switch to Prism with Alt+Tab and sign in.
- **"Minecraft isn't running":** quit and start HalfCraft again.
- **"Only one instance of the game can be running":** close any other Source game first.
- **A character looks different:** a Steam Workshop addon that replaces characters can override HalfCraft's
  models. Unsubscribe from it.
- **Logs:**
  - Half-Life: `game-hl2dm\console.log` (or `game-hl2\console.log`).
  - Minecraft: `minecraft\Prism\instances\HalfCraft\.minecraft\logs\latest.log`.
  - Prism Launcher: `minecraft\Prism\logs`.

## Known limits

- Single player only. Co-op is planned: the first parts are on the [`cooptest`](https://github.com/prolert/HalfCraft2/tree/cooptest) branch, and work is paused.
- Blended grass and sand ground isn't cut by digging. Walls, floors, ceilings and rock are.
- Near holes, some distant parts of a map can briefly fail to draw.

## Building from source

See [DEVELOPMENT.md](DEVELOPMENT.md).

## Credits

- [HalfCraft](https://github.com/whiskydumb/halfcraft) by whisky, the mod HalfCraft 2 is built on.
- [SkyCraft](https://github.com/chasmlol/SkyCraft) by chasmlol (Skyrim + Minecraft). The digging idea and much of
  the design come from it.
- [hl2dm-sp](https://github.com/hardlightbridge/hl2dm-sp): the Half-Life 2 campaigns on the 64-bit engine.
- Valve's Source SDK 2013, [Fabric](https://fabricmc.net/) and [Prism Launcher](https://prismlauncher.org/).
  See [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
- **AI disclosure:** HalfCraft 2's changes were written with [Claude Code](https://claude.com/claude-code)
  (Claude Opus 5.5 and Claude Sonnet 5.5), directed and play-tested by prolert. These changes cover digging
  through walls, the rendering fixes, the campaign animations, the launchers and the co-op groundwork. No
  AI-generated art or audio is included.

## License

MIT, see [LICENSE](LICENSE). HalfCraft 2 isn't affiliated with or endorsed by Valve, Mojang or Microsoft. You
need your own copies of Half-Life 2 and Minecraft.
