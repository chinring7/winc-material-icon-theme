"""Rebuild Winc's file associations from a reviewed Material Icon Theme VSIX."""

import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path, PurePosixPath
from tempfile import NamedTemporaryFile
from zipfile import ZipFile

TOOLS_DIR = Path(__file__).resolve().parent
PLUGIN_DIR = TOOLS_DIR.parent / "plugins" / "winc-material-icon-theme"
MANIFEST = PLUGIN_DIR / "plugin.json"
ICONS_DIR = PLUGIN_DIR / "icons"
VERSION = "5.41.0"
PACKAGE_SHA256 = "80dde1f393b9be78f372eab9056ade2333c675dee3f48d43d1dbd081236a97d2"
LICENSE_SHA256 = "cdab3014d4f69b49dde2b85e81792208c72de613aa6aed7f7a9b5c6609b89670"
LIMIT = 128

# src/core/icons/fileIcons.ts at ff62907519f405c15166b7ba1188472aeceb3adf.
# Remove these additions once they ship in the pinned release.
EXTRA_FILES = {"cloudflare.config.ts": "cloudflare"}
EXTRA_EXTENSIONS = {"mediawiki": "mediawiki", "wikitext": "mediawiki", "blood": "blood"}
EXTRA_ICONS = {
    "cloudflare": (
        "cloudflare.svg",
        "a7f44b625a2410c0678f9334bafcee8bfa3d758604c500241cae4b3985752e2b",
    ),
    "blood": (
        "blood.svg",
        "c57ff4446b086368a1c28217333e97f684763a9b1bc95353093d7c36c305e65e",
    ),
}

# Winc matches file names exactly. These spellings occur in the source tree,
# GitHub Linguist's languages.yml, and the respective tools' documentation.
FILE_ALIASES = {
    "AndroidManifest.xml": "androidmanifest.xml",
    "Brewfile": "brewfile",
    "CHANGELOG.md": "changelog.md",
    "CMakeCache.txt": "cmakecache.txt",
    "CMakeLists.txt": "cmakelists.txt",
    "CODEOWNERS": "codeowners",
    "CODE_OF_CONDUCT.md": "code_of_conduct.md",
    "CONTRIBUTING.md": "contributing.md",
    "Containerfile": "containerfile",
    "Dockerfile": "dockerfile",
    "Fastfile": "fastfile",
    "GNUmakefile": "gnumakefile",
    "Gemfile": "gemfile",
    "Gruntfile.js": "gruntfile.js",
    "Jenkinsfile": "jenkinsfile",
    "Justfile": "justfile",
    "JUSTFILE": "justfile",
    ".Justfile": ".justfile",
    ".JUSTFILE": ".justfile",
    "Kbuild": "kbuild",
    "LICENSE": "license",
    "Makefile": "makefile",
    "Pipfile": "pipfile",
    "Podfile": "podfile",
    "Procfile": "procfile",
    "README": "readme",
    "README.md": "readme.md",
    "Rakefile": "rakefile",
    "SConscript": "sconscript",
    "SConstruct": "sconstruct",
    "SECURITY.md": "security.md",
    "Vagrantfile": "vagrantfile",
}

# Winc requires a nonempty stem for suffix matches. Keep dotfiles explicit.
DOTFILES = (
    ".bash_aliases", ".bash_logout", ".bash_profile", ".bashrc", ".cshrc",
    ".dockerignore", ".containerignore", ".env", ".gitlab-ci.yml", ".profile",
    ".vscodeignore", ".xsession", ".zlogin", ".zlogout", ".zprofile", ".zshenv",
    ".zshrc",
)


def read_theme(archive):
    package = json.loads(archive.read("extension/package.json"))
    if (package["publisher"], package["name"], package["version"]) != (
        "PKief", "material-icon-theme", VERSION
    ):
        raise ValueError("Expected the official material-icon-theme " + VERSION + " VSIX")
    if hashlib.sha256(archive.read("extension/LICENSE.txt")).hexdigest() != LICENSE_SHA256:
        raise ValueError("Review the updated upstream license before syncing")
    return json.loads(archive.read("extension/dist/material-icons.json"))


def associations(theme):
    names = {name: icon for name, icon in theme["fileNames"].items() if "/" not in name}
    extensions = {}
    for suffix, icon in theme["fileExtensions"].items():
        if suffix.startswith("."):
            if names.setdefault(suffix, icon) != icon:
                raise ValueError("Conflicting dotfile association for " + suffix)
        else:
            extensions[suffix] = icon

    for mapping, additions in ((names, EXTRA_FILES), (extensions, EXTRA_EXTENSIONS)):
        for key, icon in additions.items():
            if mapping.setdefault(key, icon) != icon:
                raise ValueError("Review the new upstream association for " + key)
    for spelling, original in FILE_ALIASES.items():
        names.setdefault(spelling, names[original])
    for name in DOTFILES:
        names.setdefault(name, extensions[name[1:]])
    return {"extensions": extensions, "fileNames": names}


def reviewed_icons(archive, theme, icon_ids):
    replacements = json.loads((TOOLS_DIR / "replacements.json").read_text("utf-8"))
    icons = {}
    for icon_id in sorted(icon_ids):
        if icon_id in replacements:
            filename = replacements[icon_id]
        elif icon_id in EXTRA_ICONS:
            filename, _ = EXTRA_ICONS[icon_id]
        else:
            source = theme["iconDefinitions"][icon_id]["iconPath"]
            filename = PurePosixPath(source).name
            if source != "./../icons/" + filename:
                raise ValueError("Unexpected upstream path " + source)

        icons[icon_id] = filename

    snapshot_files = dict(EXTRA_ICONS.values())
    archive_files = set(archive.namelist())
    problems = []
    for filename in sorted(set(icons.values())):
        path = ICONS_DIR / filename
        if not path.is_file() or path.is_symlink() or not path.resolve().is_relative_to(ICONS_DIR):
            problems.append(f"Missing or unreviewed icon {filename}")
            continue
        content = path.read_bytes()
        if path.suffix != ".svg" or not 0 < len(content) <= 16384:
            problems.append(f"Expected an SVG of at most 16 KiB: {filename}")
        elif filename in snapshot_files:
            if hashlib.sha256(content).hexdigest() != snapshot_files[filename]:
                problems.append(f"Review changed snapshot artwork {filename}")
        elif not filename.startswith("neutral/"):
            source = "extension/icons/" + filename
            if source not in archive_files or archive.read(source) != content:
                problems.append(f"Review changed artwork {filename}")

    if problems:
        raise ValueError("\n".join(problems))
    return icons


def file_icons(archive):
    theme = read_theme(archive)
    rules = associations(theme)
    icon_ids = {icon for mapping in rules.values() for icon in mapping.values()}
    icons = reviewed_icons(archive, theme, icon_ids)
    groups = defaultdict(lambda: {"extensions": [], "fileNames": []})
    for field, mapping in rules.items():
        for key, icon in sorted(mapping.items()):
            groups["icons/" + icons[icon]][field].append(key)

    entries = []
    for path, fields in sorted(groups.items()):
        for start in range(0, max(map(len, fields.values())), LIMIT):
            entry = {"icon": path}
            for field, values in fields.items():
                if start < len(values):
                    entry[field] = values[start:start + LIMIT]
            entries.append(entry)
    return entries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vsix", type=Path)
    parser.add_argument("--check", action="store_true", help="Verify without writing")
    args = parser.parse_args()
    with args.vsix.open("rb") as package:
        if hashlib.sha256(package.read()).hexdigest() != PACKAGE_SHA256:
            parser.error("VSIX digest differs from the pinned release")
        with ZipFile(package) as archive:
            try:
                entries = file_icons(archive)
            except ValueError as error:
                parser.error(str(error))

    manifest = json.loads(MANIFEST.read_text("utf-8"))
    if manifest["contributes"]["fileIcons"] != entries:
        if args.check:
            parser.error("plugin.json is out of sync")
        manifest["contributes"]["fileIcons"] = entries
        content = json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
        output = NamedTemporaryFile("w", dir=MANIFEST.parent, encoding="utf-8", delete=False)
        temporary = Path(output.name)
        try:
            with output:
                output.write(content)
            temporary.chmod(0o644)
            temporary.replace(MANIFEST)
        finally:
            temporary.unlink(missing_ok=True)

    print(f"{len(entries)} entries, {len({row['icon'] for row in entries})} distinct SVGs")
    for field in ("extensions", "fileNames"):
        print(field, sum(len(row.get(field, [])) for row in entries))


if __name__ == "__main__":
    main()
