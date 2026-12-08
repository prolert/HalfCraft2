HalfCraft {VERSION}
==================

По-русски: README_RU.txt

Half-Life 2, played with Minecraft. Real Minecraft runs hidden and does your physics, inventory,
blocks and combat; Half-Life 2 runs its world, NPCs and story around you. Build on its maps, fight
the Combine with a diamond sword, light City 17 with torches. Episode One, Episode Two and Lost
Coast are in too: their chapters follow Half-Life 2's in New Game.


YOU NEED

- Windows 10 or 11, 64-bit
- Steam, with Half-Life 2 installed, and its two episodes for their chapters (they come with
  Half-Life 2; HalfCraft.exe offers to install them if Steam hasn't)
- optional: Half-Life 2: Deathmatch. HalfCraft can run on its engine too, which is 64-bit (it can
  use more memory than Half-Life 2's own 32-bit one) and the only one where you can dig through
  Half-Life's walls
- a Microsoft account that owns Minecraft: Java Edition
- about 1 GB of free space for Minecraft and Java, which download on the first start


PLAY

1. Unpack the zip anywhere, e.g. C:\Games\HalfCraft. A path with only English letters is safest.
   Ticking Unblock in the zip's Properties (right-click, Properties) before unpacking keeps
   Windows from warning when you start it.
2. Start HalfCraft.exe. It speaks Windows' language (Russian on a Russian Windows, English
   otherwise); HalfCraft EN.cmd starts it in English, HalfCraft RU.cmd in Russian. Windows may warn
   about an unknown publisher: click More info, then Run anyway (or just Run).
   If you have Half-Life 2: Deathmatch, HalfCraft runs on its engine: only it digs through
   Half-Life's walls. To play on Half-Life 2's own engine, hold Shift while starting
   HalfCraft.exe until the question appears, or run HalfCraft.exe --engine hl2.
   If you don't have it, HalfCraft offers to open Steam to get it; say no to play on
   Half-Life 2's engine.
3. The first time, Prism Launcher opens: sign in with your Microsoft account. Half-Life 2 starts
   once you're signed in. Minecraft downloads (a few minutes the first time) and joins by itself;
   a line at the top of the screen says how far along it is.
4. Start a new game, or load a save.

Arguments for Half-Life 2 go after HalfCraft.exe (or a .cmd), e.g. a shortcut to
   HalfCraft.exe -windowed -w 1920 -h 1080


CONTROLS

Minecraft's, as you set them in Minecraft (WASD, mouse, E for the inventory, 1-9, F5 for the
camera, ...), plus Half-Life's own:

  Shift      Minecraft's sneak is Half-Life's crouch: vents and crawlspaces; crouch in the
             air to pull your legs up (Half-Life's crouch jump)
  G          use: doors, buttons, chargers, ladders, picking up props
             (or whatever key Half-Life's keyboard options bind to Use)
  mouse      while carrying a prop: left throws it, right drops it
  V          flashlight
  Esc        Half-Life's menu: save, load, options, quit
  F6 / F9    quick save / quick load


SAVES

Half-Life's saves are in game-hl2\save, or game-hl2dm\save on Deathmatch's engine: each engine
keeps its own. Minecraft's world is in
minecraft\Prism\instances\HalfCraft\.minecraft\saves\HalfCraft.
Loading a Half-Life save rolls Minecraft's blocks and your inventory back to that save too.


ON A MAC (CROSSOVER, EXPERIMENTAL)

HalfCraft is Windows software, all of it: Half-Life 2 and Deathmatch from Windows Steam, Minecraft
through the Windows Prism Launcher, and HalfCraft.exe, which have to share one Windows. On a Mac
they share one CrossOver bottle (https://www.codeweavers.com/crossover). Untried so far: it may not
work yet.

1. Install CrossOver and start it once.
2. Unpack this zip on the Mac. Open Terminal and run (drag the file into Terminal to type its path):
      bash "<the unpacked folder>/HalfCraft/mac/Install in CrossOver.command"
   It makes a CrossOver bottle called HalfCraft, installs Windows Steam into it, copies HalfCraft
   to C:\HalfCraft there, puts HalfCraft.command on your desktop and starts Steam.
3. In that Steam, sign in and install Half-Life 2 and Half-Life 2: Deathmatch (the Mac's own
   Steam can't lend them: the bottle needs the Windows ones).
4. Start HalfCraft.command on the desktop (double click; if macOS refuses, right-click it, Open,
   or run it in Terminal with bash).

To update, unpack the new zip and run step 2 again: saves and the Minecraft sign-in stay. If
Half-Life shows a black or broken screen, pick another Graphics setting for the HalfCraft bottle
in CrossOver (DXVK, D3DMetal or Wine). A Mac with 8 GB gets Minecraft 3 GB of memory instead of 4.


YOUR OWN COPY OF THE GAMES

HalfCraft can play Half-Life 2 and Half-Life 2: Deathmatch from a copy in its own folder instead of
Steam's install, so a Steam update to them can't change or break it:

1. Run "HalfCraft copy games.cmd". It asks first, then copies Steam's Half-Life 2 (with the
   episodes) and Half-Life 2: Deathmatch into local\ next to HalfCraft.exe. That takes as much
   disk space as the games take in Steam.
2. Start HalfCraft as usual. While local\Half-Life 2 is there, it plays from the copy only.

Or play the games from a folder of your own: give the folder hl2.exe is in, and the one
hl2mp_win64.exe is in, after HalfCraft.exe or a .cmd file (e.g. in a shortcut):
   "HalfCraft RU.cmd" --hl2-dir "D:\Games\Half-Life 2" --hl2dm-dir "D:\Games\Half-Life 2 Deathmatch"
or in HalfCraft.ini next to HalfCraft.exe:
   [launcher]
   hl2_dir=D:\Games\Half-Life 2
   hl2dm_dir=D:\Games\Half-Life 2 Deathmatch
A game not given comes from the copy in local\, or else from Steam.

To keep the copy on another drive, put these lines into HalfCraft.ini next to HalfCraft.exe
before copying (a path with only English letters):
   [launcher]
   local_dir=D:\HalfCraft-games
To play Steam's games again, delete the copy (and local_dir). Steam still has to run and be signed
in to the account that owns the games: the game asks it, copy or not.


UPDATING

Unpack the new zip over this folder and overwrite. Your saves, your Minecraft account and the
downloaded Minecraft stay.


IF SOMETHING'S WRONG

- The line at the top of the screen says what Minecraft is doing. If it asks you to sign in to
  Minecraft in the Prism Launcher window, switch to that window with Alt+Tab. If it says
  Minecraft isn't running, quit and start HalfCraft again.
- Logs: game-hl2\console.log or game-hl2dm\console.log (Half-Life, by engine),
  minecraft\Prism\instances\HalfCraft\.minecraft\logs\latest.log (Minecraft), minecraft\Prism\logs
  (Prism Launcher).


HalfCraft is MIT-licensed (LICENSE.txt) and based on SkyCraft by chasmlol. What it bundles is
listed in THIRD-PARTY-NOTICES.md. It isn't affiliated with or endorsed by Valve, Mojang or Microsoft.
