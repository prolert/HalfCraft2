#pragma once

// what HalfCraft.exe tells the player, in english and russian (halfcraft_launcher.cpp picks one). {0}, {1}, ...
// are filled in where a text is said. the games keep steam's names, untranslated. tools/build/package.py checks
// the built exe's texts (HalfCraft.exe --strings): ALL lists every one, and each language has the same {N}s.

// utf-8: the launcher's cl line has /utf-8. without it msvc reads this file in the windows code page
static_assert(L"я"[0] == 0x044F, "build HalfCraft.exe with /utf-8: its russian texts are utf-8");

namespace halfcraft::launcher
{
	struct Text
	{
		const wchar_t* english;
		const wchar_t* russian;
	};

	namespace texts
	{
		constexpr Text OUTSIDE_FOLDER{
			L"HalfCraft.exe has to stay in the HalfCraft folder, next to its game-hl2, game-hl2dm and minecraft folders.",
			L"HalfCraft.exe должен лежать в папке HalfCraft, рядом с папками game-hl2, game-hl2dm и minecraft."
		};
		// {0}: the folder's name
		constexpr Text MISSING_FOLDER{
			L"The {0} folder next to HalfCraft.exe is missing. Unpack the whole HalfCraft zip again.",
			L"Рядом с HalfCraft.exe нет папки {0}. Распакуйте весь архив HalfCraft заново."
		};
		// {0}: HalfCraft's folder
		constexpr Text ODD_PATH{
			L"HalfCraft's folder has characters in its path that Half-Life 2 may not read:\n{0}\n\n"
			L"If the game doesn't start, move the HalfCraft folder somewhere with a plain English path, like C:\\Games\\HalfCraft.\n\nStart anyway?",
			L"В пути к папке HalfCraft есть символы, которые Half-Life 2 может не прочитать:\n{0}\n\n"
			L"Если игра не запустится, перенесите папку HalfCraft в место с путём из одних латинских букв, например C:\\Games\\HalfCraft.\n\nВсё равно запустить?"
		};
		// {0}: -hc_link or HALFCRAFT_LINK, {1}: the id it gave
		constexpr Text BAD_LINK_ID{
			L"{0} \"{1}\" isn't a link id: that's 1 to 32 of A-Z, a-z, 0-9, _ and -. Fix it, or leave it out for the default link.",
			L"{0} «{1}» — не идентификатор связи: это от 1 до 32 символов из A-Z, a-z, 0-9, _ и -. Исправьте его или уберите, чтобы играть на обычной связи."
		};

		constexpr Text NO_STEAM{
			L"Steam isn't installed. HalfCraft needs Half-Life 2 from Steam.",
			L"Не найден Steam. Для HalfCraft нужна Half-Life 2 из Steam."
		};
		constexpr Text NO_HALF_LIFE_2{
			L"Half-Life 2 isn't installed. HalfCraft needs it from Steam.\n\nOpen Steam to install it?",
			L"Half-Life 2 не установлена, а без неё HalfCraft не работает.\n\nОткрыть Steam, чтобы установить её?"
		};
		// {0}: the episodes' names, each on a line of its own
		constexpr Text MISSING_EPISODES{
			L"Steam hasn't installed:{0}\n\nThey come with Half-Life 2. Their chapters won't load without them; Half-Life 2's will.\n\nOpen Steam to install them?",
			L"В Steam не установлены:{0}\n\nОни идут в комплекте с Half-Life 2. Без них главы эпизодов не загрузятся, а главы Half-Life 2 будут работать.\n\n"
			L"Открыть Steam, чтобы установить их?"
		};
		// {0}: the game, {1}: its exe
		constexpr Text ALREADY_RUNNING{
			L"{0} ({1}) is already running, and only one Source game can run at a time. Close it, then start HalfCraft again.",
			L"{0} ({1}) уже запущена, а одновременно может работать только одна игра на Source. Закройте её и снова запустите HalfCraft."
		};
		// {0}: the game, {1}: the exe it lacks
		constexpr Text MISSING_ENGINE_EXE{
			L"{0} has no {1}. Let Steam update it, or check its files (Properties, Installed Files, Verify integrity).",
			L"В игре {0} нет файла {1}. Дайте Steam обновить игру или проверьте её файлы (Свойства → Установленные файлы → Проверить целостность файлов игры)."
		};
		constexpr Text STEAM_WONT_START{
			L"Couldn't start Steam. Start it, sign in, then start HalfCraft again.",
			L"Не удалось запустить Steam. Запустите его, войдите в аккаунт и снова запустите HalfCraft."
		};
		constexpr Text STEAM_SIGNED_OUT{
			L"Steam isn't signed in. Sign in, then start HalfCraft again.",
			L"Вход в Steam не выполнен. Войдите в аккаунт и снова запустите HalfCraft."
		};

		// {0}: what followed --engine
		constexpr Text UNKNOWN_ENGINE{
			L"--engine \"{0}\" isn't an engine HalfCraft runs on. Use --engine hl2dm (Half-Life 2: Deathmatch's 64-bit engine) "
			L"or --engine hl2 (Half-Life 2's own 32-bit engine).",
			L"--engine «{0}» — такого движка нет. Укажите --engine hl2dm (64-битный движок Half-Life 2: Deathmatch) "
			L"или --engine hl2 (32-битный движок самой Half-Life 2)."
		};
		constexpr Text GET_DEATHMATCH{
			L"HalfCraft runs on Half-Life 2: Deathmatch's engine (only there can you dig through Half-Life's walls), "
			L"and Half-Life 2: Deathmatch isn't installed.\n\n"
			L"Open Steam to get it? If you own it, Steam installs it; if not, Steam opens its store page. Then start HalfCraft again.\n\n"
			L"Otherwise HalfCraft starts on Half-Life 2's own engine, where you can't dig, and doesn't ask again. "
			L"Hold Shift while starting HalfCraft to be asked again.",
			L"HalfCraft работает на движке Half-Life 2: Deathmatch (только на нём можно копать стены Half-Life), "
			L"а Half-Life 2: Deathmatch не установлена.\n\n"
			L"Открыть Steam, чтобы получить её? Если игра у вас есть, Steam её установит, а если нет — откроет её страницу в магазине. "
			L"Потом снова запустите HalfCraft.\n\n"
			L"Иначе HalfCraft запустится на движке самой Half-Life 2, где копать нельзя, и больше не будет об этом спрашивать. "
			L"Чтобы он спросил снова, держите Shift при запуске HalfCraft."
		};

		// the engine question (shift): a command link for each (its first line, then a note under it)
		constexpr Text HL2DM_CHOICE{
			L"Half-Life 2: Deathmatch (64-bit engine, more memory)\nRecommended: digging through Half-Life's walls works only on this engine.",
			L"Half-Life 2: Deathmatch (64-битный движок, больше памяти)\nРекомендуется: копать стены Half-Life можно только на нём."
		};
		constexpr Text HL2_CHOICE{
			L"Half-Life 2 (32-bit engine)\nDigging through Half-Life's walls doesn't work on it.",
			L"Half-Life 2 (32-битный движок)\nНа нём нельзя копать стены Half-Life."
		};
		constexpr Text WHICH_ENGINE{
			L"Which engine should run HalfCraft?",
			L"На каком движке запустить HalfCraft?"
		};
		constexpr Text ENGINE_SAVES{
			L"Each engine keeps its own saves.",
			L"У каждого движка свои сохранения."
		};
		// {0}: the error code
		constexpr Text ASK_ENGINE_FAILED{
			L"Couldn't ask which engine to run (error {0}).",
			L"Не удалось показать выбор движка (ошибка {0})."
		};

		constexpr Text FIRST_START{
			L"First start: Prism Launcher opens and asks you to sign in with the Microsoft account that owns Minecraft: Java Edition. "
			L"Then it downloads Minecraft and Java by itself.\n\n"
			L"Half-Life 2 starts as soon as you're signed in. Minecraft joins it once it's ready (the first time takes a few minutes).",
			L"Первый запуск: откроется Prism Launcher и попросит войти в аккаунт Microsoft, на котором куплен Minecraft: Java Edition. "
			L"Затем он сам скачает Minecraft и Java.\n\n"
			L"Half-Life 2 запустится, как только вы войдёте. Minecraft подключится к ней, когда будет готов (в первый раз это займёт несколько минут)."
		};
		// {0}: prism's exe and why it didn't start
		constexpr Text MINECRAFT_WONT_START{
			L"Couldn't start Minecraft.\n\n{0}",
			L"Не удалось запустить Minecraft.\n\n{0}"
		};
		constexpr Text NO_ACCOUNT{
			L"HalfCraft needs Minecraft, and Minecraft needs an account. Start HalfCraft again to sign in.",
			L"Для HalfCraft нужен Minecraft, а для Minecraft — аккаунт. Запустите HalfCraft снова и войдите в аккаунт."
		};
		// {0}: the engine's exe, {1}: the error code
		constexpr Text ENGINE_WONT_START{
			L"Couldn't start {0} (error {1}).",
			L"Не удалось запустить {0} (ошибка {1})."
		};

		// the local copy of the games (HalfCraft.exe --copy-local, HalfCraft.ini's local_dir)
		// {0}: the folder HalfCraft.ini's local_dir names
		constexpr Text NO_LOCAL_COPY{
			L"HalfCraft.ini's local_dir names a folder without a copy of Half-Life 2 in it:\n{0}\n\n"
			L"Run \"HalfCraft copy games.cmd\" to make the copy there, or take local_dir out of HalfCraft.ini to play the games in Steam.",
			L"В HalfCraft.ini параметр local_dir указывает на папку без копии Half-Life 2:\n{0}\n\n"
			L"Запустите «HalfCraft copy games.cmd», чтобы сделать там копию, или уберите local_dir из HalfCraft.ini, чтобы играть в игры из Steam."
		};
		// {0}: a folder of a game HalfCraft plays from (given, or the local copy)
		constexpr Text LOCAL_ODD_PATH{
			L"A folder HalfCraft is to play Half-Life from has characters in its path that Half-Life 2 can't read:\n{0}\n\n"
			L"Move the game to a folder with a plain English path, like C:\\Games\\Half-Life 2, and give that one.",
			L"В пути к папке, из которой HalfCraft должен запускать Half-Life, есть символы, которые Half-Life 2 не прочитает:\n{0}\n\n"
			L"Перенесите игру в папку с путём из одних латинских букв, например C:\\Games\\Half-Life 2, и укажите её."
		};
		// {0}: the game, {1}: the folder given for it, {2}: the exe it lacks, {3}: what gave it (--hl2-dir, HalfCraft.ini: hl2_dir)
		constexpr Text NOT_A_GAME_FOLDER{
			L"{3} names a folder without {2} in it, so it isn't {0}'s:\n{1}\n\nGive the folder {2} is in.",
			L"{3} указывает на папку без {2}, это не папка {0}:\n{1}\n\nУкажите папку, в которой лежит {2}."
		};
		// {0}: the game, {1}: the folder it's played from, {2}: the engine's launcher dll it lacks (bin\launcher.dll)
		constexpr Text INCOMPLETE_GAME_FOLDER{
			L"{0} can't start from this folder: it has no {2}, so its files are incomplete:\n{1}\n\n"
			L"- HalfCraft's local copy (local\\): run \"HalfCraft copy games.cmd\" again, or delete that folder to play Steam's game.\n"
			L"- A folder you gave (--hl2-dir, --hl2dm-dir, HalfCraft.ini): give the whole game's folder, not only its exe.\n"
			L"- Steam's: check its files (Properties, Installed Files, Verify integrity).",
			L"{0} не запустится из этой папки: в ней нет {2}, файлы игры неполные:\n{1}\n\n"
			L"- Локальная копия HalfCraft (local\\): запустите «HalfCraft copy games.cmd» заново или удалите эту папку, чтобы играть из Steam.\n"
			L"- Папка, которую вы указали (--hl2-dir, --hl2dm-dir, HalfCraft.ini): укажите всю папку игры, а не только exe.\n"
			L"- Папка Steam: проверьте файлы игры (Свойства → Установленные файлы → Проверить целостность файлов игры)."
		};
		// {0}: the game folder's gameinfo.txt
		constexpr Text GAMEINFO_FAILED{
			L"Couldn't set up {0} for the games HalfCraft plays from. Unpack the whole HalfCraft zip again.",
			L"Не удалось настроить {0} под игры, из которых запускается HalfCraft. Распакуйте весь архив HalfCraft заново."
		};
		// {0}: the games' names, each on a line of its own, {1}: the local copy's folder
		constexpr Text COPY_LOCAL{
			L"Copy these games from Steam into HalfCraft's own folder?{0}\n\nInto: {1}\n\n"
			L"HalfCraft then plays from this copy and never from Steam's: Steam's updates don't change it. "
			L"It takes as much disk space as the games do in Steam.\n\n"
			L"Steam still has to be running and signed in to the account that owns them.",
			L"Скопировать эти игры из Steam в собственную папку HalfCraft?{0}\n\nКуда: {1}\n\n"
			L"После этого HalfCraft запускается только из этой копии, а не из Steam: обновления Steam её не меняют. "
			L"Копия занимает столько же места на диске, сколько игры в Steam.\n\n"
			L"Steam при этом всё равно должен быть запущен, и в нём нужно войти в аккаунт, на котором куплены игры."
		};
		// {0}: the game, {1}: the error code
		constexpr Text COPY_LOCAL_FAILED{
			L"Couldn't copy {0} (error {1}). Check there's enough free space and try again.",
			L"Не удалось скопировать {0} (ошибка {1}). Проверьте, хватает ли места на диске, и попробуйте снова."
		};
		// {0}: the local copy's folder
		constexpr Text COPY_LOCAL_DONE{
			L"Done. HalfCraft now plays the games from\n{0}\n\nTo play Steam's again, delete that folder.",
			L"Готово. Теперь HalfCraft запускает игры из\n{0}\n\nЧтобы снова играть в игры из Steam, удалите эту папку."
		};
		constexpr Text NO_STEAM_NEEDS_FOLDER{
			L"Without Steam (--no-steam), HalfCraft needs to be told where the games are. "
			L"Give the folder Half-Life 2 (and, for digging, Half-Life 2: Deathmatch) is in with --hl2-dir and --hl2dm-dir, "
			L"or hl2_dir and hl2dm_dir in HalfCraft.ini.\n\n"
			L"The game itself must run without Steam: open its exe directly first to check it does.",
			L"Без Steam (--no-steam) HalfCraft нужно указать, где лежат игры. "
			L"Укажите папку с Half-Life 2 (и, чтобы копать, с Half-Life 2: Deathmatch) через --hl2-dir и --hl2dm-dir "
			L"или строками hl2_dir и hl2dm_dir в HalfCraft.ini.\n\n"
			L"Сама игра должна запускаться без Steam: сначала проверьте это, открыв её exe напрямую."
		};

		/// every text above, for HalfCraft.exe --strings
		constexpr const Text* ALL[]{
			&OUTSIDE_FOLDER,
			&MISSING_FOLDER,
			&ODD_PATH,
			&BAD_LINK_ID,
			&NO_STEAM,
			&NO_HALF_LIFE_2,
			&MISSING_EPISODES,
			&ALREADY_RUNNING,
			&MISSING_ENGINE_EXE,
			&STEAM_WONT_START,
			&STEAM_SIGNED_OUT,
			&UNKNOWN_ENGINE,
			&GET_DEATHMATCH,
			&HL2DM_CHOICE,
			&HL2_CHOICE,
			&WHICH_ENGINE,
			&ENGINE_SAVES,
			&ASK_ENGINE_FAILED,
			&FIRST_START,
			&MINECRAFT_WONT_START,
			&NO_ACCOUNT,
			&ENGINE_WONT_START,
			&NO_LOCAL_COPY,
			&LOCAL_ODD_PATH,
			&NOT_A_GAME_FOLDER,
			&INCOMPLETE_GAME_FOLDER,
			&GAMEINFO_FAILED,
			&COPY_LOCAL,
			&COPY_LOCAL_FAILED,
			&COPY_LOCAL_DONE,
			&NO_STEAM_NEEDS_FOLDER,
		};
	}
}
