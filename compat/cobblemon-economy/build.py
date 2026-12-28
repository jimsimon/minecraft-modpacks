"""Rebuild the small Fabric override from source with a JDK 21 and Python 3."""
from hashlib import sha256
from pathlib import Path
import os
import subprocess
import tempfile
from urllib.request import urlopen
from zipfile import ZipFile, ZipInfo

HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parents[1] / "packs/cobblemon/mods/family-balance-guard.jar"
MAVEN = "https://maven.fabricmc.net/net/fabricmc/"


def dependency(folder, artifact, version, digest):
    path = folder / f"{artifact}-{version}.jar"
    with urlopen(f"{MAVEN}{artifact}/{version}/{path.name}", timeout=60) as response:
        data = response.read()
    if sha256(data).hexdigest() != digest:
        raise ValueError(f"Incorrect SHA-256 for {path.name}")
    path.write_bytes(data)
    return path


def build(tmp):
    mixin = dependency(tmp, "sponge-mixin", "0.17.5+mixin.0.8.7",
                       "03f0065023bfc3045d71bfb99872451d9ad5a0800a5a0dac34ab8c7d5c134f5d")
    loader = dependency(tmp, "fabric-loader", "0.20.1",
                        "d0c5a082e07410aaff9de7ab196aa6b4236002870f9ba3ad5c1260fcce5110ad")
    with ZipFile(loader) as jar:
        extras = jar.extract("META-INF/jars/mixinextras-fabric-0.5.5.jar", tmp)
    classes = tmp / "classes"
    classes.mkdir()
    subprocess.run(["javac", "--release", "21", "-proc:none", "-g:none",
                    "-cp", os.pathsep.join([str(mixin), extras]), "-d", classes,
                    *sorted(HERE.glob("*.java"))], check=True)
    with ZipFile(tmp / OUTPUT.name, "w") as jar:
        for src in sorted(HERE.glob("*.json")):
            jar.writestr(ZipInfo(src.name), src.read_bytes())
        for src in sorted(classes.rglob("*.class")):
            jar.writestr(ZipInfo(src.relative_to(classes).as_posix()), src.read_bytes())
    OUTPUT.write_bytes((tmp / OUTPUT.name).read_bytes())
    print(sha256(OUTPUT.read_bytes()).hexdigest(), OUTPUT.name)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        build(Path(directory))
