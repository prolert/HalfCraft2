#!/bin/bash
# HalfCraft 2 on a Mac, in CrossOver (https://www.codeweavers.com/crossover). everything HalfCraft runs is Windows
# software that has to share one Windows: half-life 2 and deathmatch from Windows Steam, Minecraft through the
# Windows Prism Launcher (the mod reaches Half-Life's shared memory through kernel32), and HalfCraft.exe. so this
# puts them all in one CrossOver bottle:
#
#   1. makes the bottle (HalfCraft, Windows 10 64-bit; HALFCRAFT_BOTTLE names another) unless it's there
#   2. installs Windows Steam into it unless it's there
#   3. copies this HalfCraft folder (the one this script's mac folder is in) to C:\HalfCraft in the bottle. run it
#      again from a newer release's folder to update: saves, Minecraft's sign-in and world stay
#   4. on a Mac with 8 GB or less, gives Minecraft 3 GB instead of 4 (Half-Life and Steam need the rest)
#   5. puts "HalfCraft.command" on the desktop (mac/Play HalfCraft.command), which starts the game
#   6. starts Steam in the bottle: sign in, install Half-Life 2 and Half-Life 2: Deathmatch, then play
#
# Steam still checks the account owns the games; nothing here goes around that.
set -euo pipefail

BOTTLE="${HALFCRAFT_BOTTLE:-HalfCraft}"
MAC="$(cd "$(dirname "$0")" && pwd)"
HALFCRAFT="$(dirname "$MAC")"
STEAM_SETUP_URL="https://cdn.cloudflare.steamstatic.com/client/installer/SteamSetup.exe"

case "$(defaults read -g AppleLanguages 2>/dev/null | tr -d ' \n"(' | cut -c1-2)" in
ru) RU=1 ;;
*) RU= ;;
esac
# say <english> <russian>
say() { if [ -n "$RU" ]; then printf '\n== %s\n' "$2"; else printf '\n== %s\n' "$1"; fi; }
die() {
	if [ -n "$RU" ]; then printf '\nОШИБКА: %s\n' "$2" >&2; else printf '\nERROR: %s\n' "$1" >&2; fi
	read -r -p "Enter..." _ || true
	exit 1
}

# CrossOver, or its preview build, in /Applications or ~/Applications, else wherever spotlight knows it is
BIN=
while IFS= read -r app; do
	if [ -n "$app" ] && [ -x "$app/Contents/SharedSupport/CrossOver/bin/wine" ]; then
		BIN="$app/Contents/SharedSupport/CrossOver/bin"
		break
	fi
done < <(
	for folder in /Applications "$HOME/Applications"; do
		printf '%s\n' "$folder/CrossOver.app" "$folder/CrossOver Preview.app"
	done
	mdfind 'kMDItemCFBundleIdentifier == "com.codeweavers.CrossOver"' 2>/dev/null
)
[ -n "$BIN" ] || die "CrossOver isn't installed. Get it from https://www.codeweavers.com/crossover, start it once, then run this again." \
	"CrossOver не установлен. Скачайте его с https://www.codeweavers.com/crossover, запустите один раз и снова запустите этот файл."
[ -f "$HALFCRAFT/HalfCraft.exe" ] && [ -d "$HALFCRAFT/game-hl2dm" ] || die "This script has to stay in the mac folder of the unpacked HalfCraft zip." \
	"Этот файл должен лежать в папке mac внутри распакованного архива HalfCraft."
wine() { "$BIN/wine" --bottle "$BOTTLE" "$@"; }

if [ ! -d "$HOME/Library/Application Support/CrossOver/Bottles/$BOTTLE" ]; then
	say "Making the CrossOver bottle $BOTTLE (Windows 10 64-bit)..." "Создаю бутылку CrossOver $BOTTLE (Windows 10 64-bit)..."
	"$BIN/cxbottle" --bottle "$BOTTLE" --create --template win10_64 --description "HalfCraft 2" ||
		die "Couldn't make the bottle. Make one named $BOTTLE (Windows 10 64-bit) in CrossOver, then run this again." \
			"Не удалось создать бутылку. Создайте в CrossOver бутылку $BOTTLE (Windows 10 64-bit) и снова запустите этот файл."
fi
# the bottle's C: drive, wherever CrossOver keeps bottles
DRIVE="$(wine winepath -u "C:\\" 2>/dev/null | tr -d '\r' | tail -n 1)"
DRIVE="${DRIVE%/}"
[ -d "$DRIVE" ] || die "Can't find the bottle's C: drive." "Не удаётся найти диск C: в бутылке."

STEAM_EXE="$DRIVE/Program Files (x86)/Steam/steam.exe"
if [ ! -f "$STEAM_EXE" ]; then
	say "Installing Windows Steam into the bottle..." "Устанавливаю Windows-версию Steam в бутылку..."
	SETUP="$(mktemp -d)/SteamSetup.exe"
	curl -fL --retry 3 -o "$SETUP" "$STEAM_SETUP_URL" || die "Couldn't download Steam's installer." "Не удалось скачать установщик Steam."
	wine --wait-children "$SETUP" /S || true
	[ -f "$STEAM_EXE" ] || die "Steam didn't install. Install Steam into the $BOTTLE bottle from CrossOver, then run this again." \
		"Steam не установился. Установите Steam в бутылку $BOTTLE через CrossOver и снова запустите этот файл."
fi

say "Copying HalfCraft to C:\\HalfCraft in the bottle..." "Копирую HalfCraft в C:\\HalfCraft в бутылке..."
mkdir -p "$DRIVE/HalfCraft"
# no --delete: the game's saves, Minecraft's sign-in and its downloads stay
rsync -a --exclude "/mac/" "$HALFCRAFT/" "$DRIVE/HalfCraft/"

INSTANCE="$DRIVE/HalfCraft/minecraft/Prism/instances/HalfCraft/instance.cfg"
if [ "$(sysctl -n hw.memsize)" -le $((8 * 1024 * 1024 * 1024)) ] && [ -f "$INSTANCE" ]; then
	sed -i '' 's/^MaxMemAlloc=.*/MaxMemAlloc=3072/' "$INSTANCE"
fi

PLAY="$HOME/Desktop/HalfCraft.command"
sed "s/^BOTTLE=.*/BOTTLE=\"\${HALFCRAFT_BOTTLE:-$BOTTLE}\"/" "$MAC/Play HalfCraft.command" >"$PLAY"
chmod +x "$PLAY"
xattr -d com.apple.quarantine "$PLAY" 2>/dev/null || true

say "Starting Steam in the bottle. Sign in, then install Half-Life 2 and Half-Life 2: Deathmatch in it.
   When they're installed, start HalfCraft.command on your desktop." \
	"Запускаю Steam в бутылке. Войдите в аккаунт и установите в нём Half-Life 2 и Half-Life 2: Deathmatch.
   Когда они установятся, запустите HalfCraft.command на рабочем столе."
(wine 'C:\Program Files (x86)\Steam\steam.exe' >/dev/null 2>&1 &)
say "Done." "Готово."
