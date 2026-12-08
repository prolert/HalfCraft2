HalfCraft {VERSION}
==================

Half-Life 2 по правилам Minecraft. Настоящий Minecraft незаметно работает в фоне и отвечает за
физику, инвентарь, блоки и бой, а Half-Life 2 ведёт вокруг вас свой мир, NPC и сюжет. Стройте на её
картах, бейте Альянс алмазным мечом, освещайте Сити 17 факелами. Episode One, Episode Two и Lost
Coast тоже здесь: их главы идут в «Новой игре» после глав Half-Life 2.


ЧТО НУЖНО

- Windows 10 или 11, 64-битная
- Steam с установленной Half-Life 2, а для глав эпизодов — и оба эпизода (они входят
  в комплект Half-Life 2; если Steam их не установил, HalfCraft.exe предложит это сделать)
- по желанию: Half-Life 2: Deathmatch. HalfCraft может работать и на её движке: он 64-битный
  (может использовать больше памяти, чем 32-битный движок самой Half-Life 2), и только на нём
  можно копать стены Half-Life
- аккаунт Microsoft с купленным Minecraft: Java Edition
- около 1 ГБ свободного места: Minecraft и Java скачаются при первом запуске


КАК ИГРАТЬ

1. Распакуйте архив куда угодно, например в C:\Games\HalfCraft. Надёжнее всего путь только
   из латинских букв. Если до распаковки открыть свойства архива (правой кнопкой → Свойства)
   и отметить «Разблокировать», Windows не будет предупреждать при запуске.
2. Запустите HalfCraft RU.cmd: так сообщения HalfCraft будут на русском. HalfCraft EN.cmd
   запускает его на английском, а сам HalfCraft.exe выбирает язык по языку Windows. Windows
   может предупредить о неизвестном издателе: нажмите «Подробнее», затем «Выполнить в любом
   случае» (или просто «Запустить»). Если у вас есть Half-Life 2: Deathmatch, HalfCraft
   работает на её движке: копать стены можно только на нём. Чтобы играть на движке самой
   Half-Life 2, держите Shift при запуске HalfCraft.exe, пока не появится вопрос, или
   запустите HalfCraft.exe --engine hl2. Если Deathmatch не установлена, HalfCraft предложит
   открыть Steam, чтобы её получить; откажитесь, чтобы играть на движке Half-Life 2.
3. В первый раз откроется Prism Launcher (он на английском): войдите в аккаунт Microsoft.
   Half-Life 2 запустится, как только вы войдёте. Minecraft скачается (на это уйдёт несколько
   минут) и подключится сам; строка вверху экрана показывает, как идут дела.
4. Начните новую игру или загрузите сохранение.

Параметры запуска Half-Life 2 пишутся после HalfCraft.exe (или после имени .cmd-файла),
например в ярлыке:
   HalfCraft.exe -windowed -w 1920 -h 1080


УПРАВЛЕНИЕ

Как в Minecraft, с вашими настройками клавиш (WASD, мышь, E — инвентарь, 1–9, F5 — камера, ...),
плюс клавиши Half-Life:

  Shift      «Красться» в Minecraft — это приседание в Half-Life: так можно пролезть в вентиляцию
             и лазы. Присядьте в прыжке, чтобы поджать ноги (прыжок с приседанием, как в Half-Life)
  G          использовать: двери, кнопки, зарядные станции, лестницы; поднять предмет
             (или клавиша, назначенная на «Использовать» в настройках клавиатуры Half-Life)
  мышь       с предметом в руках: левая кнопка бросает его, правая — кладёт
  V          фонарик
  Esc        меню Half-Life: сохранение, загрузка, настройки, выход
  F6 / F9    быстрое сохранение / быстрая загрузка


СОХРАНЕНИЯ

Сохранения Half-Life лежат в game-hl2\save, а на движке Deathmatch — в game-hl2dm\save: у каждого
движка свои. Мир Minecraft лежит в
minecraft\Prism\instances\HalfCraft\.minecraft\saves\HalfCraft.
Загрузка сохранения Half-Life возвращает к этому моменту и блоки Minecraft, и ваш инвентарь.


НА MAC (CROSSOVER, ЭКСПЕРИМЕНТАЛЬНО)

Всё, из чего состоит HalfCraft, — программы для Windows: Half-Life 2 и Deathmatch из Windows-Steam,
Minecraft через Windows-версию Prism Launcher и HalfCraft.exe, и все они должны работать в одной
Windows. На Mac это одна бутылка CrossOver (https://www.codeweavers.com/crossover). Пока это
не проверялось: может и не заработать.

1. Установите CrossOver и запустите его один раз.
2. Распакуйте этот архив на Mac. Откройте Терминал и выполните (путь к файлу можно вставить,
   перетащив файл в окно Терминала):
      bash "<распакованная папка>/HalfCraft/mac/Install in CrossOver.command"
   Скрипт создаст бутылку CrossOver HalfCraft, установит в неё Windows-версию Steam, скопирует
   HalfCraft в C:\HalfCraft внутри неё, положит HalfCraft.command на рабочий стол и запустит Steam.
3. В этом Steam войдите в аккаунт и установите Half-Life 2 и Half-Life 2: Deathmatch (игры из
   маковского Steam не подойдут: в бутылке нужны Windows-версии).
4. Запустите HalfCraft.command на рабочем столе (двойным щелчком; если macOS не даёт, нажмите
   на него правой кнопкой → «Открыть» или запустите через bash в Терминале).

Чтобы обновить HalfCraft, распакуйте новый архив и снова выполните шаг 2: сохранения и вход
в Minecraft останутся. Если в Half-Life чёрный или битый экран, выберите в CrossOver для бутылки
HalfCraft другой вариант графики (DXVK, D3DMetal или Wine). На Mac с 8 ГБ памяти Minecraft
получает 3 ГБ вместо 4.


СВОЯ КОПИЯ ИГР

HalfCraft может запускать Half-Life 2 и Half-Life 2: Deathmatch из копии в своей папке, а не из
установки Steam. Тогда обновления этих игр в Steam её не изменят и не сломают:

1. Запустите «HalfCraft copy games.cmd». Он спросит подтверждение, затем скопирует Half-Life 2
   (вместе с эпизодами) и Half-Life 2: Deathmatch из Steam в папку local\ рядом с HalfCraft.exe.
   Копия займёт столько же места, сколько игры в Steam.
2. Запускайте HalfCraft как обычно. Пока есть папка local\Half-Life 2, игра идёт только из копии.

Или запускайте игры из своей папки: укажите папку, где лежит hl2.exe, и папку, где лежит
hl2mp_win64.exe, после HalfCraft.exe или имени .cmd-файла (например, в ярлыке):
   "HalfCraft RU.cmd" --hl2-dir "D:\Games\Half-Life 2" --hl2dm-dir "D:\Games\Half-Life 2 Deathmatch"
или в HalfCraft.ini рядом с HalfCraft.exe:
   [launcher]
   hl2_dir=D:\Games\Half-Life 2
   hl2dm_dir=D:\Games\Half-Life 2 Deathmatch
Игра, для которой папка не указана, берётся из копии в local\, а если её там нет — из Steam.

Чтобы держать копию на другом диске, до копирования добавьте в HalfCraft.ini рядом с HalfCraft.exe
такие строки (путь только из латинских букв):
   [launcher]
   local_dir=D:\HalfCraft-games
Чтобы снова играть в игры из Steam, удалите копию (и строку local_dir). Steam при этом всё равно
должен быть запущен, и в нём нужно войти в аккаунт, на котором куплены игры: игра спрашивает его,
с копией или без.


ОБНОВЛЕНИЕ

Распакуйте новый архив поверх этой папки с заменой файлов. Сохранения, аккаунт Minecraft
и скачанный Minecraft останутся.


ЕСЛИ ЧТО-ТО НЕ ТАК

- Строка вверху экрана (она на английском) говорит, что делает Minecraft. «Sign in to Minecraft
  in the Prism Launcher window» значит, что нужно войти в аккаунт: переключитесь в окно Prism
  Launcher по Alt+Tab. Если в этой строке написано «Minecraft isn't running», выйдите из игры
  и снова запустите HalfCraft.
- Логи: game-hl2\console.log или game-hl2dm\console.log (Half-Life, по движку),
  minecraft\Prism\instances\HalfCraft\.minecraft\logs\latest.log (Minecraft), minecraft\Prism\logs
  (Prism Launcher).


HalfCraft распространяется по лицензии MIT (LICENSE.txt) и основан на SkyCraft от chasmlol. Что
входит в комплект, перечислено в THIRD-PARTY-NOTICES.md. HalfCraft не связан с Valve, Mojang
и Microsoft и не одобрен ими.
