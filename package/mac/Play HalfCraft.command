#!/bin/bash
# starts HalfCraft 2 in its CrossOver bottle ("Install in CrossOver.command" sets it up and puts a copy of this on the
# desktop as HalfCraft.command). HalfCraft.exe speaks the Mac's language (russian or english: HALFCRAFT_LANG=en|ru
# chooses) and runs on Half-Life 2: Deathmatch's engine; arguments go on to HalfCraft.exe, e.g. --engine hl2, or
# -windowed -w 1280 -h 800 for Half-Life 2.
set -uo pipefail

BOTTLE="${HALFCRAFT_BOTTLE:-HalfCraft}"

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
if [ -z "$BIN" ]; then
	echo "CrossOver isn't installed / CrossOver не установлен: https://www.codeweavers.com/crossover" >&2
	read -r -p "Enter..." _
	exit 1
fi

if [ -z "${HALFCRAFT_LANG:-}" ]; then
	case "$(defaults read -g AppleLanguages 2>/dev/null | tr -d ' \n"(' | cut -c1-2)" in
	ru) HALFCRAFT_LANG=ru ;;
	*) HALFCRAFT_LANG=en ;;
	esac
fi
export HALFCRAFT_LANG

# HalfCraft.exe starts Steam (signed in), Minecraft and then the game, and exits; they keep running in the bottle
"$BIN/wine" --bottle "$BOTTLE" 'C:\HalfCraft\HalfCraft.exe' --engine hl2dm "$@"
