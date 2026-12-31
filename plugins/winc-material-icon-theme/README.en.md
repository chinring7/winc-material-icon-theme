# Winc Material Icon Theme

[简体中文](./README.md) · **English** · [Changelog](./CHANGELOG.md#english) · [License](./LICENSE)

An independent port of [Material Icon Theme](https://github.com/material-extensions/vscode-material-icon-theme) for Winc. File icons appear in the file tree, editor tabs, Quick Open, search results and Git lists.

Requires **Winc 0.4.0 or later** on macOS, Linux or Windows. The plugin is declarative and runs without external programs or additional permissions.

[Icon preview](#icon-preview) · [Installation](#installation) · [Matching rules](#matching-rules) · [Coverage](#coverage) · [Upstream versions](#upstream-versions) · [Syncing icons](#syncing-icons) · [Acknowledgments and contact](#acknowledgments-and-contact) · [Licenses and credits](#licenses-and-credits)

## Icon preview

These examples use the SVGs bundled with the plugin. Select a file name to open its icon.

| Source files | Configuration and builds | Documents and assets |
| --- | --- | --- |
| <img src="./icons/rust.svg" width="20" height="20" alt=""> [`main.rs`](./icons/rust.svg) | <img src="./icons/neutral/file-JS-green.svg" width="20" height="20" alt=""> [`package.json`](./icons/neutral/file-JS-green.svg) | <img src="./icons/readme.svg" width="20" height="20" alt=""> [`README.md`](./icons/readme.svg) |
| <img src="./icons/go_gopher.svg" width="20" height="20" alt=""> [`main.go`](./icons/go_gopher.svg) | <img src="./icons/neutral/config-TS-blue.svg" width="20" height="20" alt=""> [`tsconfig.json`](./icons/neutral/config-TS-blue.svg) | <img src="./icons/license.svg" width="20" height="20" alt=""> [`LICENSE`](./icons/license.svg) |
| <img src="./icons/python.svg" width="20" height="20" alt=""> [`app.py`](./icons/python.svg) | <img src="./icons/container.clone.svg" width="20" height="20" alt=""> [`Dockerfile`](./icons/container.clone.svg) | <img src="./icons/image.svg" width="20" height="20" alt=""> [`cover.png`](./icons/image.svg) |
| <img src="./icons/react_ts.svg" width="20" height="20" alt=""> [`App.tsx`](./icons/react_ts.svg) | <img src="./icons/makefile.svg" width="20" height="20" alt=""> [`Makefile`](./icons/makefile.svg) | <img src="./icons/zip.svg" width="20" height="20" alt=""> [`archive.zip`](./icons/zip.svg) |

## Installation

1. Enable **Plugins** in **Settings → Modules**.
2. Open **Settings → Plugins → Add Plugin** and select the option for your source.
   - **Install from Git URL** accepts this repository’s Git URL. Winc checks the default branch for updates.
   - **Choose ZIP Archive** accepts a packaged plugin or a source ZIP downloaded from GitHub.
   - **Load Development Plugin** loads a local checkout. Select `plugins/winc-material-icon-theme/` in the repository. This directory contains [`plugin.json`](./plugin.json).
3. Under **Installed**, enable **Winc Material Icon Theme** and open a project. Compare `README.md` and `package.json` with the preview above.

If some files still show other icons, open the plugin’s **Overview** and check **Problems** for conflicting rules from other icon plugins.

## Matching rules

Winc checks the **full file name** first, then uses the **longest matching extension**. File names are case-sensitive. Extensions are case-insensitive. Winc uses its built-in icon for unmatched files.

| File | Matching rule | Displayed icon |
| --- | --- | --- |
| `tsconfig.json` | Full name `tsconfig.json` | <img src="./icons/neutral/config-TS-blue.svg" width="20" height="20" alt=""> TypeScript configuration |
| `types.d.ts` | Compound extension `d.ts` | <img src="./icons/neutral/file-TS-blue.svg" width="20" height="20" alt=""> Type declaration |
| `user.spec.ts` | Compound extension `spec.ts` | <img src="./icons/test-ts.svg" width="20" height="20" alt=""> Test file |
| `index.ts` | Extension `ts` | <img src="./icons/neutral/code-TS-blue.svg" width="20" height="20" alt=""> TypeScript source |

## Coverage

The plugin uses **493 icons** for **2,007 full file names** and **1,392 extensions**. The set includes 247 upstream SVGs and 246 original, non-branded symbols.

- The port uses the default upstream associations and adds exact file names such as `README.md`, `Dockerfile`, `Makefile` and `.env`.
- Alternate icons and original symbols replace artwork with restricted or unverified redistribution rights and SVGs exceeding Winc’s 16 KiB limit. For example, Go files use the Go gopher and VS Code workspaces use a gear.
- Winc 0.4.0 matches file icons by name and extension. The port omits 204 directory-specific rules such as `.github/FUNDING.yml` to avoid applying them to files with the same name elsewhere.
- Folder icons and expanded states, language-ID-only associations, automatic light and dark variants and VS Code settings fall outside this interface. The source tree retains reviewed folder and light variants.

## Upstream versions

| Reference | Version or identifier |
| --- | --- |
| Winc plugin | [`1.0.1`](./CHANGELOG.md#english) |
| Upstream release | [v5.41.0](https://github.com/material-extensions/vscode-material-icon-theme/releases/tag/v5.41.0) |
| Release commit | [`fc676cab6b20f7db908c22bebc518a51349bf8e0`](https://github.com/material-extensions/vscode-material-icon-theme/commit/fc676cab6b20f7db908c22bebc518a51349bf8e0) |
| Source snapshot used for the port | [`ff62907519f405c15166b7ba1188472aeceb3adf`](https://github.com/material-extensions/vscode-material-icon-theme/tree/ff62907519f405c15166b7ba1188472aeceb3adf) |
| Git tree ID of `icons/` before filtering | `f8470fcd3a55722d22a6cf0f69fa008e63e2189a` |
| Original inventory | 914 SVGs, 719,025 bytes, verified on 2026-12-28 |

The source snapshot adds the `blood`, `mediawiki` and `wikitext` extensions and the `cloudflare.config.ts` file name to the release associations. The Winc plugin has its own version number.

## Syncing icons

Maintainers need Python 3.9 or later, Winc and the VSIX package from the [upstream release](https://github.com/material-extensions/vscode-material-icon-theme/releases/tag/v5.41.0). The offline script reads associations from the VSIX and uses reviewed icons in the checkout.

**Verify the current version** by placing `material-icon-theme-5.41.0.vsix` in the repository root, alongside `plugins/` and `tools/`. Run the following commands from that directory. The `--check` flag verifies the manifest without writing to it.

```sh
python3 tools/sync_icons.py material-icon-theme-5.41.0.vsix --check
winc plugin check plugins/winc-material-icon-theme
```

**Update to a new upstream release** in this order.

1. Compare artwork, mappings and licenses against the recorded [source snapshot](#upstream-versions). Include generated SVGs inside the VSIX in the review.
2. Update `VERSION` and `PACKAGE_SHA256` in `tools/sync_icons.py`. Review any license changes before updating `LICENSE_SHA256`. Remove additions from `EXTRA_FILES`, `EXTRA_EXTENSIONS` and `EXTRA_ICONS` once the release includes them.
3. Place reviewed artwork in `plugins/winc-material-icon-theme/icons/`. In `tools/replacements.json`, map each upstream icon ID to a path relative to that icon directory. Resolve any missing files, digest mismatches or rule conflicts the script reports.
4. Use the new VSIX file name in the example and run the first command without `--check` to rebuild the manifest. Repeat both verification commands. Update the version table, [license notices](./LICENSE) and [changelog](./CHANGELOG.md#english).

## Acknowledgments and contact

Thank you to the **Material Extensions** team and everyone who contributes to [Material Icon Theme](https://github.com/material-extensions/vscode-material-icon-theme). The icons and file associations you maintain made this Winc port possible.

If any material in this plugin infringes your rights or goes beyond what you authorized, please contact me (**chinring7**) and identify the file or icon in question. I’ll remove it promptly.

## Licenses and credits

The plugin code and original symbols use the **MIT License**. Third-party artwork retains its own terms. [LICENSE](./LICENSE) includes the upstream copyright notice, MIT and Apache 2.0 texts, artwork sources and credits.

The [Jenkins® project](https://jenkins.io/) artwork by Frontside is included under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).

Jenkins® is a registered trademark of LF Charities Inc.

[Back to top](#winc-material-icon-theme) · [简体中文](./README.md)
