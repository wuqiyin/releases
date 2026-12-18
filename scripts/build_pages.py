"""Build a clean Pages artifact from the public release assets. Requires Python 3 and curl."""

import argparse
import hashlib
import html
import json
import os
from pathlib import Path
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
REPO = "wuqiyin/releases"
SITE = "https://dl.vloam.com"
APPS = {"clip": "VloamClip", "db": "VloamDB", "editor": "VloamEditor"}
PACKAGES = {"darwin": ("mac", ".dmg"), "windows": ("win", "-amd64-installer.exe")}
STATIC = ("CNAME", ".nojekyll", "robots.txt", "sitemap.xml", "llms.txt", "llms-full.txt")
CURL = ["curl", "--fail", "--silent", "--show-error", "--proto", "=https",
        "--retry", "3", "--connect-timeout", "15", "--max-time", "180"]


def release_assets(tag):
    url = f"https://api.github.com/repos/{REPO}/releases/tags/{tag}"
    if os.environ.get("GH_TOKEN"):
        raw = subprocess.check_output(["gh", "api", url])
    else:
        raw = subprocess.check_output([*CURL, url])
    release = json.loads(raw)
    if release["tag_name"] != tag or release["draft"]:
        raise ValueError(f"Unexpected or unpublished release: {tag}")
    return {asset["name"]: asset for asset in release["assets"]}


def download(asset, direct, destination):
    if asset["browser_download_url"] != direct or asset["state"] != "uploaded":
        raise ValueError(f"Unexpected asset for {destination.name}")
    subprocess.run([*CURL, "--location", "--output", destination, direct], check=True)
    size = destination.stat().st_size
    digest = hashlib.sha256()
    with destination.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    if not size or size != asset["size"] or asset["digest"] != "sha256:" + digest.hexdigest():
        raise ValueError(f"Release size or SHA-256 mismatch: {destination.name}")
    print(f"Verified {destination.name} ({size:,} bytes)", flush=True)


def render_card(page, app, manifest):
    """Keep the no-JavaScript links current when a new release replaces the old one."""
    def replace(pattern, value):
        nonlocal page
        page, count = re.subn(pattern, lambda m: m[1] + html.escape(value), page, flags=re.S)
        if count != 1:
            raise ValueError(f"Expected one match for {pattern}, found {count}")

    replace(rf'(<span id="{app}-ver"[^>]*>)[^<]*', manifest["tag"])
    replace(rf'(<div id="{app}-changelog"[^>]*>).*?(?=</div>)', manifest["changelog"])
    for platform, (button, _) in PACKAGES.items():
        for suffix, key in (("btn", platform), ("direct", platform + "_direct")):
            replace(rf'(<a id="{app}-{button}-{suffix}" href=")[^"]*', manifest["downloads"][key])
    return page


def build(output):
    # Refuse to merge stale packages into a new deployment.
    output.mkdir(parents=True, exist_ok=False)
    for name in STATIC:
        shutil.copyfile(ROOT / name, output / name)
    page = (ROOT / "index.html").read_text(encoding="utf-8")
    for app, product in APPS.items():
        manifest = json.loads((ROOT / app / "version.json").read_text(encoding="utf-8"))
        version = manifest["version"]
        tag = f"{app}-v{version}"
        if (not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version)
                or manifest["tag"] != f"v{version}" or manifest["release_tag"] != tag):
            raise ValueError(f"Inconsistent release version for {app}")
        assets = release_assets(tag)
        folder = output / app
        folder.mkdir()
        for platform, (_, suffix) in PACKAGES.items():
            filename = f"{product}-{version}{suffix}"
            direct = f"https://github.com/{REPO}/releases/download/{tag}/{filename}"
            if manifest["downloads"][platform + "_direct"] != direct:
                raise ValueError(f"Unexpected GitHub download URL for {filename}")
            download(assets[filename], direct, folder / filename)
            # Older publishers may still supply a third-party mirror as the primary.
            manifest["downloads"][platform] = f"{SITE}/{app}/{filename}"
        (folder / "version.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        page = render_card(page, app, manifest)
    (output / "index.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New directory for the Pages artifact")
    build(parser.parse_args().output)
