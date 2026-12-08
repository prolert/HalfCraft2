"""builds both halves of halfcraft and packs a release into dist\\:

HalfCraft-<version>.zip       unpack anywhere, start HalfCraft.exe (package\\README.txt says the rest)
HalfCraft-<version>-pdb.zip   both engines' client.dll and server.dll debug symbols (hl2\\, hl2dm\\), for crash dumps

python tools/build/package.py [--no-build]

the zip's HalfCraft folder: HalfCraft.exe, "HalfCraft EN.cmd" and "HalfCraft RU.cmd" (HalfCraft.exe in english or
russian, from package\\), game-hl2\\ and game-hl2dm\\ (the game folders of the two engines,
tools/halfcraft/game_folder.py), minecraft\\ (portable Prism Launcher with the HalfCraft instance and its mods,
from package\\minecraft), README.txt and README_RU.txt (english, russian), LICENSE.txt, THIRD-PARTY-NOTICES.md.
its names are ascii, which every unzip reads (windows 11's own reads utf-8 names, older ones may not). HalfCraft.exe's
english and russian texts are checked first (check_launcher_texts).

building needs what tools/build/build_hl2.py needs plus JDK 25 (tools/halfcraft/gradle.py finds it). Prism Launcher
and Fabric API are downloaded once into .cache\\package and checked against the hashes pinned below.
"""

import argparse
import os
import re
import shutil
import stat
import sys
import tempfile
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # tools\, where the halfcraft package is
from halfcraft import REPO, ToolError, build, commands, downloads, engines, folders, game_folder, gradle, shaders, visual_studio
from halfcraft.version import version

PRISM_VERSION = "11.1.1"
PRISM_ZIP = f"PrismLauncher-Windows-MSVC-Portable-{PRISM_VERSION}.zip"
PRISM_URL = f"https://github.com/PrismLauncher/PrismLauncher/releases/download/{PRISM_VERSION}/{PRISM_ZIP}"
PRISM_SHA256 = "ab35a770fb06d89d2ccc098079db5db329fb4e68f42b72babd8b095efde3d2d7"
PRISM_LICENSE_URL = f"https://raw.githubusercontent.com/PrismLauncher/PrismLauncher/{PRISM_VERSION}/LICENSE"
PRISM_LICENSE_SHA256 = "3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986"
FABRIC_API_VERSION = "0.161.0+26.3"
FABRIC_API_URL = "https://cdn.modrinth.com/data/P7dR8mSH/versions/bNnaTiuM/fabric-api-0.161.0%2B26.3.jar"
FABRIC_API_SHA512 = "ed6b2586d6fde11fde8472f5a527c51e99b67026e46f94d4bfd85e7e28ce5ee299173ee16ad576ceb51f39f98d30a811086a6deb1a86a524859cc16e12da109d"
CACHE = REPO / ".cache/package"
# --on-base (package_on_base): the release a zip is made from when the sdk trees can't be cloned, the commit it was
# built from, and what may have changed since for its dlls and minecraft mod to still be current
BASE_VERSION = "0.6.0"
BASE_URL = f"https://github.com/prolert/HalfCraft2/releases/download/v{BASE_VERSION}/HalfCraft-{BASE_VERSION}.zip"
BASE_SHA256 = "0a88e813e93f5b46566b3e5bfb5159a4333540be74f34ad33638340ee4032a8f"
BASE_COMMIT = "ab5b704e113f59cd477c3b1f1e59baf905abca2b"
ON_BASE_CHANGES = re.compile(r"^(source/launcher/.*|package/[^/]+\.(cmd|txt)|package/mac/.*|tools/.*|\.github/.*|[^/]+\.md|\.gitattributes)$")
DIST = REPO / "dist"
# the .cmd files at the zip's top, from package\: the language launchers, and the one that copies steam's games into
# HalfCraft's folder (HalfCraft.exe --copy-local)
LAUNCHERS = ["HalfCraft EN.cmd", "HalfCraft RU.cmd", "HalfCraft copy games.cmd"]


def gradle_property(name: str) -> str:
    properties = (gradle.MINECRAFT / "gradle.properties").read_text(encoding="utf-8")
    found = re.search(rf"(?m)^{re.escape(name)}=(.+)$", properties)
    if not found:
        raise ToolError(f"no {name} in minecraft\\gradle.properties")
    return found[1].strip()


def write_zip(path: Path, entries: dict[str, Path]) -> None:
    """entries named with forward slashes, as the zip format expects. a mac script (.command) is marked executable,
    with unix's file mode, so the mac's unzip lets it run with a double click."""
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, file in entries.items():
            if name.endswith(".command"):
                info = zipfile.ZipInfo.from_file(file, name)
                info.create_system = 3  # unix: the mac reads the mode below
                info.external_attr = (stat.S_IFREG | 0o755) << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                archive.writestr(info, file.read_bytes())
            else:
                archive.write(file, name)


def folder_entries(folder: Path, prefix: str) -> dict[str, Path]:
    files = sorted((file for file in folder.rglob("*") if file.is_file()), key=lambda file: str(file).lower())
    return {prefix + file.relative_to(folder).as_posix(): file for file in files}


def copy_text(source: Path, target: Path, values: dict[str, str] | None = None) -> None:
    """text the player opens in notepad: crlf, placeholders ({KEY}) filled in, utf-8, with a bom when it isn't
    ascii (so no viewer reads the russian in another code page).
    """
    text = source.read_text(encoding="utf-8-sig")
    for key, value in (values or {}).items():
        text = text.replace(f"{{{key}}}", value)
    target.write_bytes(text.replace("\n", "\r\n").encode("utf-8" if text.isascii() else "utf-8-sig"))


def copy_script(source: Path, target: Path) -> None:
    """a .cmd the player double-clicks: crlf and ascii only (cmd misreads a batch file's other bytes under some
    code pages, 65001 among them).
    """
    data = source.read_bytes()
    if not data.isascii():
        raise ToolError(f"{source} has non-ascii bytes: cmd can misread it; say it in HalfCraft.exe's texts instead")
    target.write_bytes(data.decode("ascii").replace("\r\n", "\n").replace("\n", "\r\n").encode("ascii"))


def copy_mac_scripts(stage: Path) -> None:
    """mac\\: the scripts that set HalfCraft up in a CrossOver bottle on a mac and start it there. lf, as bash needs."""
    (stage / "mac").mkdir()
    for script in sorted((REPO / "package/mac").glob("*.command")):
        data = script.read_bytes().replace(b"\r\n", b"\n")
        (stage / "mac" / script.name).write_bytes(data)


def copy_launchers(launcher: Path, stage: Path) -> None:
    """HalfCraft.exe, the .cmd files that start it in english or russian or copy the games, and the mac's scripts."""
    shutil.copy2(launcher, stage)
    for name in LAUNCHERS:
        copy_script(REPO / "package" / name, stage / name)
    copy_mac_scripts(stage)


def check_launcher_texts(launcher: Path) -> None:
    """HalfCraft.exe --strings in each language it speaks: every text in source\\launcher\\halfcraft_texts.h comes out
    (its ALL lists them all), english as ascii and russian in cyrillic (the exe was built with /utf-8), and each text
    has the same {N}s in both. it starts nothing.
    """
    header = (REPO / "source/launcher/halfcraft_texts.h").read_text(encoding="utf-8")
    count = len(re.findall(r"constexpr Text \w+\{", header))
    said: dict[str, list[str]] = {}
    with tempfile.TemporaryDirectory() as folder:
        for language in ("en", "ru"):
            out = Path(folder) / f"{language}.txt"
            commands.run([launcher, "--strings", out], timeout=60, env={**os.environ, "HALFCRAFT_LANG": language}, what=f"HalfCraft.exe --strings ({language})")
            head, *texts = re.split(r"(?m)^---\n", out.read_text(encoding="utf-8"))
            if not head.startswith(f"language: {language}\n"):
                raise ToolError(f"HalfCraft.exe with HALFCRAFT_LANG={language} picked another language: {head.splitlines()[0]}")
            if len(texts) != count:
                raise ToolError(f"HalfCraft.exe --strings gave {len(texts)} texts, halfcraft_texts.h has {count}: list them all in its ALL")
            said[language] = [text.removesuffix("\n") for text in texts]
    for english, russian in zip(said["en"], said["ru"], strict=True):
        if not english.isascii() or not re.search("[Ѐ-ӿ]", russian):  # cyrillic
            raise ToolError(f"HalfCraft.exe's text isn't english and russian (built without /utf-8?): {english!r} / {russian!r}")
        if sorted(re.findall(r"\{\d\}", english)) != sorted(re.findall(r"\{\d\}", russian)):
            raise ToolError(f"HalfCraft.exe's english and russian fill in different values: {english!r} / {russian!r}")


def package_on_base(text: str) -> None:
    """--on-base: a release made from BASE_VERSION's zip with HalfCraft.exe built anew and the zip's own files (the
    .cmd files, mac\\, the readmes) put in again. for while the sdk trees can't be cloned (hl2dm-sp, which both
    engines' builds need, left github after BASE_VERSION) and so the dlls, shaders and the minecraft mod can't be
    built: it refuses when the commits since BASE_COMMIT change anything but HalfCraft.exe and those files, since
    the base's dlls and mod would then be out of date. needs git's history (a full clone) and visual studio.
    """
    changed = commands.run(["git", "diff", "--name-only", f"{BASE_COMMIT}..HEAD"], timeout=60, capture=True, what="git diff").stdout.split("\n")
    if beyond := [path for path in changed if path and not ON_BASE_CHANGES.match(path)]:
        raise ToolError(f"changed since {BASE_VERSION}, and only a full build makes it: {', '.join(beyond)}")
    base = CACHE / f"HalfCraft-{BASE_VERSION}.zip"
    downloads.fetch(BASE_URL, base, "sha256", BASE_SHA256)
    vs = visual_studio.installation("Microsoft.Component.MSBuild")
    if not vs:
        raise ToolError("visual studio not found")
    launcher = build.build_launcher(vs)
    check_launcher_texts(launcher)

    stage = DIST / "HalfCraft"
    DIST.mkdir(exist_ok=True)
    for old in DIST.glob("HalfCraft-*.zip"):
        old.unlink()
    folders.remove_tree(stage)
    with zipfile.ZipFile(base) as archive:
        archive.extractall(DIST)  # its HalfCraft\\ folder
    if not (stage / "HalfCraft.exe").is_file():
        raise ToolError(f"{base.name} isn't laid out as a release: no HalfCraft\\HalfCraft.exe")
    copy_launchers(launcher, stage)
    copy_text(REPO / "package/README.txt", stage / "README.txt", {"VERSION": text})
    copy_text(REPO / "package/README_RU.txt", stage / "README_RU.txt", {"VERSION": text})
    write_zip(DIST / f"HalfCraft-{text}.zip", folder_entries(stage, "HalfCraft/"))
    folders.remove_tree(stage)
    for archive in sorted(DIST.glob("HalfCraft-*.zip")):
        print(f"{archive.name:<32} {archive.stat().st_size / 2**20:8,.1f} MB (on {BASE_VERSION}'s dlls and mod)")


def parse_options() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="pack a halfcraft release into dist\\")
    parser.add_argument("--no-build", action="store_true", help="pack what's built")
    parser.add_argument("--on-base", action="store_true", help=f"on {BASE_VERSION}'s zip, building HalfCraft.exe only (package_on_base)")
    return parser.parse_args()


def main() -> None:
    options = parse_options()
    if options.on_base:
        package_on_base(version())
        return

    if gradle_property("fabric_api_version") != FABRIC_API_VERSION:
        raise ToolError(
            f"the mod builds against Fabric API {gradle_property('fabric_api_version')} but {FABRIC_API_VERSION} is pinned here: pin the new one's download and hash"
        )
    text = version()
    both = engines.chosen("all")
    if not options.no_build:
        gradle.run(["build"])
        build.build(both)

    jar = gradle.MINECRAFT / f"build/libs/halfcraft-{text}.jar"
    launcher = REPO / "build/launcher/HalfCraft.exe"
    for file in [jar, launcher, *(dll for engine in both for dll in engine.dlls()), *(shader.vcs for shader in shaders.SHADERS)]:
        if not file.is_file():
            raise ToolError(f"missing {file} (build first, or drop --no-build)")
    check_launcher_texts(launcher)

    prism_zip = CACHE / PRISM_ZIP
    prism_license = CACHE / f"PrismLauncher-{PRISM_VERSION}-LICENSE.txt"
    fabric_api = CACHE / f"fabric-api-{FABRIC_API_VERSION}.jar"
    downloads.fetch(PRISM_URL, prism_zip, "sha256", PRISM_SHA256)
    downloads.fetch(PRISM_LICENSE_URL, prism_license, "sha256", PRISM_LICENSE_SHA256)
    downloads.fetch(FABRIC_API_URL, fabric_api, "sha512", FABRIC_API_SHA512)

    stage = DIST / "HalfCraft"
    DIST.mkdir(exist_ok=True)
    for old in DIST.glob("HalfCraft-*.zip"):
        old.unlink()
    folders.remove_tree(stage)
    stage.mkdir()

    # game-hl2\ and game-hl2dm\: one game folder per engine (their saves don't mix), laid out like the dev ones
    for engine in both:
        game_folder.copy_game_folder(engine, stage / f"game-{engine.name}")

    # minecraft\: portable prism with the halfcraft instance and its mods (names without versions, so
    # unpacking a new release over an old one replaces them)
    minecraft = stage / "minecraft"
    shutil.copytree(REPO / "package/minecraft", minecraft)
    with zipfile.ZipFile(prism_zip) as archive:
        archive.extractall(minecraft / "Prism")
    if not (minecraft / "Prism/prismlauncher.exe").is_file():
        raise ToolError(f"{PRISM_ZIP} isn't laid out the way it used to be: no prismlauncher.exe at its top")
    shutil.copy2(prism_license, minecraft / "Prism/LICENSE-PrismLauncher.txt")
    third_party = {"PRISM_VERSION": PRISM_VERSION, "FABRIC_API_VERSION": FABRIC_API_VERSION}
    copy_text(REPO / "package/minecraft/Prism/THIRD-PARTY.txt", minecraft / "Prism/THIRD-PARTY.txt", third_party)
    mods = minecraft / "Prism/instances/HalfCraft/.minecraft/mods"
    mods.mkdir(parents=True, exist_ok=True)
    shutil.copy2(jar, mods / "halfcraft.jar")
    shutil.copy2(fabric_api, mods / "fabric-api.jar")

    copy_launchers(launcher, stage)
    copy_text(REPO / "package/README.txt", stage / "README.txt", {"VERSION": text})
    copy_text(REPO / "package/README_RU.txt", stage / "README_RU.txt", {"VERSION": text})
    copy_text(REPO / "LICENSE", stage / "LICENSE.txt")
    copy_text(REPO / "THIRD-PARTY-NOTICES.md", stage / "THIRD-PARTY-NOTICES.md")

    write_zip(DIST / f"HalfCraft-{text}.zip", folder_entries(stage, "HalfCraft/"))
    symbols = {f"{engine.name}/{dll.with_suffix('.pdb').name}": dll.with_suffix(".pdb") for engine in both for dll in engine.dlls()}
    write_zip(DIST / f"HalfCraft-{text}-pdb.zip", symbols)
    folders.remove_tree(stage)

    for archive in sorted(DIST.glob("HalfCraft-*.zip")):
        print(f"{archive.name:<32} {archive.stat().st_size / 2**20:8,.1f} MB")


if __name__ == "__main__":
    main()
