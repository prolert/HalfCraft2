@echo off
rem copies Steam's Half-Life 2 (with its episodes) and Half-Life 2: Deathmatch into HalfCraft's own
rem folder (local\, or HalfCraft.ini's local_dir): HalfCraft.exe then plays from that copy and never
rem from Steam's install, so Steam's updates don't change it. Steam still has to run and be signed in.
rem HalfCraft.exe asks first and shows Windows' copy progress. ascii only: cmd misreads a batch file's
rem other bytes under some code pages.
setlocal
start "" "%~dp0HalfCraft.exe" --copy-local
