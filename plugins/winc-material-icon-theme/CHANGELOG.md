# 更新日志 · Changelog

[简体中文](#简体中文) · [English](#english) · [中文说明](./README.md) · [English README](./README.en.md)

## 1.0.1

### 简体中文

**版本更新** · 2026-12-31 · [返回中文说明](./README.md) · [English](#english)

- 将插件版本更新为 `1.0.1`。

### English

**Version update** · 2026-12-31 · [Back to the English README](./README.en.md) · [简体中文](#简体中文)

- Updated the plugin version to `1.0.1`.

## 0.2.0

### 简体中文

**主题分类** · 2026-12-30 · [返回中文说明](./README.md) · [English](#english)

- **插件分类**　在插件清单中加入 `themes` 分类，使插件显示在 Winc Registry 的 Themes（主题）分类下。
- **版本更新**　将插件版本从 `0.1.0` 更新为 `0.2.0`。

### English

**Theme category** · 2026-12-30 · [Back to the English README](./README.en.md) · [简体中文](#简体中文)

- **Plugin category** — Added the `themes` category to the plugin manifest so the plugin appears under Themes in Winc Registry.
- **Version update** — Bumped the plugin version from `0.1.0` to `0.2.0`.

## 0.1.0

### 简体中文

**首次移植** · 2026-12-28 · [返回中文说明](./README.md) · [English](#english)

- **文件图标**　将 Material Icon Theme 的默认文件关联移植到 Winc 0.4.0，覆盖文件树、编辑器标签页、快速打开、搜索结果和 Git 列表。共启用 493 个图标，匹配 2,007 个完整文件名和 1,392 个扩展名。
- **匹配规则**　补充 `README.md`、`Dockerfile`、`Makefile`、`.env` 等精确文件名。保留 `d.ts`、`spec.ts` 等复合扩展名，让类型声明、测试和普通源码各自显示对应的图标。
- **素材与许可**　采用 247 个上游 SVG 和 246 个原创非品牌符号。替换再分发受限、授权范围未核实或超过 16 KiB 的图案。Go 文件使用 Gopher 吉祥物，VS Code 工作区使用齿轮。补齐[版权声明、第三方许可与署名](./LICENSE)。
- **插件与文档**　提供简体中文和英文的插件描述与使用说明。移除模板中的 Git 状态按钮、命令和进程权限，改用声明式文件图标配置。
- **上游同步**　以 [v5.41.0](https://github.com/material-extensions/vscode-material-icon-theme/releases/tag/v5.41.0) 为基础，加入[源码快照 `ff629075`](https://github.com/material-extensions/vscode-material-icon-theme/tree/ff62907519f405c15166b7ba1188472aeceb3adf) 中的 `blood`、`mediawiki`、`wikitext` 和 `cloudflare.config.ts` 规则。提供[离线同步和校验工具](./README.md#同步图标)。

**接口限制**　Winc 0.4.0 按文件名和扩展名匹配图标。204 条限定目录的规则、文件夹展开和折叠图标、仅依赖语言 ID 的规则、深浅色自动切换和 VS Code 专属设置未接入。

### English

**Initial port** · 2026-12-28 · [Back to the English README](./README.en.md) · [简体中文](#简体中文)

- **File icons** — Ported Material Icon Theme’s default file associations to Winc 0.4.0 across the file tree, editor tabs, Quick Open, search results and Git lists. The plugin uses 493 icons for 2,007 full file names and 1,392 extensions.
- **Matching rules** — Added exact names such as `README.md`, `Dockerfile`, `Makefile` and `.env`. Preserved compound extensions such as `d.ts` and `spec.ts` so declarations, tests and regular source files have distinct icons.
- **Artwork and licenses** — Included 247 upstream SVGs and 246 original, non-branded symbols. Replaced artwork with restricted or unverified redistribution rights and SVGs larger than 16 KiB. Go files use the Go gopher and VS Code workspaces use a gear. Included [copyright notices, third-party terms and credits](./LICENSE).
- **Plugin and documentation** — Added Simplified Chinese and English descriptions and guides. Replaced the template’s Git status button, command and process permission with declarative file icon mappings.
- **Upstream sync** — Based the port on [v5.41.0](https://github.com/material-extensions/vscode-material-icon-theme/releases/tag/v5.41.0) and included the `blood`, `mediawiki`, `wikitext` and `cloudflare.config.ts` rules from [source snapshot `ff629075`](https://github.com/material-extensions/vscode-material-icon-theme/tree/ff62907519f405c15166b7ba1188472aeceb3adf). Added an [offline sync and verification tool](./README.en.md#syncing-icons).

**Interface limits** — Winc 0.4.0 matches file names and extensions. This port omits 204 directory-specific rules, collapsed and expanded folder icons, language-ID-only rules, automatic light and dark variants, and VS Code settings.
