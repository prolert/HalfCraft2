"""builds HalfCraft.exe on its own (tools/halfcraft/build.py's build_launcher) and checks its texts.

the launcher needs only visual studio, not the sdk trees, so this builds and checks it while the full build is
disabled (hl2dm-sp, which both engines' trees need, left github after 0.6.0). run it to check a launcher change:

    python tools/build/build_launcher.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # tools\, where the halfcraft package is
sys.path.insert(0, str(Path(__file__).resolve().parent))  # tools\build, for package
from package import check_launcher_texts

from halfcraft import ToolError, build, visual_studio


def main() -> None:
    vs = visual_studio.installation("Microsoft.Component.MSBuild")
    if not vs:
        raise ToolError("visual studio with msbuild not found")
    launcher = build.build_launcher(vs)
    check_launcher_texts(launcher)
    print(f"built and checked {launcher}")


if __name__ == "__main__":
    main()
