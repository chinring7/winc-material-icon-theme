# Winc Material Icon Theme

**简体中文** · [English](./README.en.md) · [更新日志](./CHANGELOG.md#简体中文) · [许可证](./LICENSE)

为 Winc 的文件树、编辑器标签页、快速打开、搜索结果和 Git 列表提供 Material 风格的文件图标。本插件独立移植自 [Material Icon Theme](https://github.com/material-extensions/vscode-material-icon-theme)。

支持 **Winc 0.4.0 及以上版本**，适用于 macOS、Linux 和 Windows。插件采用声明式配置，运行时无需外部程序或额外权限。

[图标预览](#图标预览) · [安装与启用](#安装与启用) · [匹配规则](#匹配规则) · [移植范围](#移植范围) · [上游版本](#上游版本) · [同步图标](#同步图标) · [致谢与联系](#致谢与联系) · [许可与署名](#许可与署名)

## 图标预览

下表直接引用插件实际使用的 SVG。点击文件名可以查看对应的图标。

| 源文件 | 配置与构建 | 文档与资源 |
| --- | --- | --- |
| <img src="./icons/rust.svg" width="20" height="20" alt=""> [`main.rs`](./icons/rust.svg) | <img src="./icons/neutral/file-JS-green.svg" width="20" height="20" alt=""> [`package.json`](./icons/neutral/file-JS-green.svg) | <img src="./icons/readme.svg" width="20" height="20" alt=""> [`README.md`](./icons/readme.svg) |
| <img src="./icons/go_gopher.svg" width="20" height="20" alt=""> [`main.go`](./icons/go_gopher.svg) | <img src="./icons/neutral/config-TS-blue.svg" width="20" height="20" alt=""> [`tsconfig.json`](./icons/neutral/config-TS-blue.svg) | <img src="./icons/license.svg" width="20" height="20" alt=""> [`LICENSE`](./icons/license.svg) |
| <img src="./icons/python.svg" width="20" height="20" alt=""> [`app.py`](./icons/python.svg) | <img src="./icons/container.clone.svg" width="20" height="20" alt=""> [`Dockerfile`](./icons/container.clone.svg) | <img src="./icons/image.svg" width="20" height="20" alt=""> [`cover.png`](./icons/image.svg) |
| <img src="./icons/react_ts.svg" width="20" height="20" alt=""> [`App.tsx`](./icons/react_ts.svg) | <img src="./icons/makefile.svg" width="20" height="20" alt=""> [`Makefile`](./icons/makefile.svg) | <img src="./icons/zip.svg" width="20" height="20" alt=""> [`archive.zip`](./icons/zip.svg) |

## 安装与启用

1. 在 **Settings → Modules**（设置 → 模块）中启用 **Plugins**（插件）。
2. 进入 **Settings → Plugins → Add Plugin**（添加插件），按文件来源选择安装方式。
   - **Install from Git URL**（从 Git 地址安装）适用于远程仓库。粘贴本仓库的 Git 地址，Winc 会从默认分支检查更新。
   - **Choose ZIP Archive**（选择 ZIP 压缩包）适用于打包好的插件或从 GitHub 下载的源码 ZIP。
   - **Load Development Plugin**（加载开发插件）适用于本地源码。选择仓库中的 `plugins/winc-material-icon-theme/`，该目录直接包含 [`plugin.json`](./plugin.json)。
3. 在 **Installed**（已安装）中启用 **Winc Material Icon Theme**，然后打开项目。可以用 `README.md` 和 `package.json` 对照上面的预览。

如果某些文件仍显示其他图标，打开插件详情的 **Overview**（概览），查看 **Problems**（问题）中是否列出了与其他图标插件冲突的规则。

## 匹配规则

Winc 优先匹配**完整文件名**，再选择**最长的匹配扩展名**。完整文件名区分大小写，扩展名忽略大小写。没有命中规则的文件使用 Winc 内置图标。

| 文件 | 命中的规则 | 显示效果 |
| --- | --- | --- |
| `tsconfig.json` | 完整文件名 `tsconfig.json` | <img src="./icons/neutral/config-TS-blue.svg" width="20" height="20" alt=""> TypeScript 配置 |
| `types.d.ts` | 复合扩展名 `d.ts` | <img src="./icons/neutral/file-TS-blue.svg" width="20" height="20" alt=""> 类型声明 |
| `user.spec.ts` | 复合扩展名 `spec.ts` | <img src="./icons/test-ts.svg" width="20" height="20" alt=""> 测试文件 |
| `index.ts` | 扩展名 `ts` | <img src="./icons/neutral/code-TS-blue.svg" width="20" height="20" alt=""> TypeScript 源码 |

## 移植范围

当前版本包含 **493 个启用的图标**，覆盖 **2,007 个完整文件名**和 **1,392 个扩展名**。其中 247 个 SVG 来自上游，246 个是本项目绘制的非品牌图标。

- 采用上游默认文件关联，并为 `README.md`、`Dockerfile`、`Makefile`、`.env` 等补充精确文件名规则。
- 对再分发受限、授权范围未核实或超过 Winc 单文件 16 KiB 上限的图案，使用其他可用图标或原创符号。例如，Go 文件使用 Gopher 吉祥物，VS Code 工作区使用齿轮图标。
- Winc 0.4.0 的文件图标接口按文件名和扩展名匹配。依赖父目录的 204 条规则未启用，例如 `.github/FUNDING.yml`，以免影响其他目录下的同名文件。
- 文件夹及其展开状态、仅按语言 ID 匹配、自动切换深浅色变体和 VS Code 专属设置超出当前接口范围。源码中保留了筛选后的文件夹和浅色素材。

## 上游版本

| 项目 | 对应版本或标识 |
| --- | --- |
| Winc 插件 | [`0.2.0`](./CHANGELOG.md#简体中文) |
| 上游正式版 | [v5.41.0](https://github.com/material-extensions/vscode-material-icon-theme/releases/tag/v5.41.0) |
| 正式版提交 | [`fc676cab6b20f7db908c22bebc518a51349bf8e0`](https://github.com/material-extensions/vscode-material-icon-theme/commit/fc676cab6b20f7db908c22bebc518a51349bf8e0) |
| 本次移植的源码快照 | [`ff62907519f405c15166b7ba1188472aeceb3adf`](https://github.com/material-extensions/vscode-material-icon-theme/tree/ff62907519f405c15166b7ba1188472aeceb3adf) |
| 筛选前 `icons/` 的 Git 目录标识 | `f8470fcd3a55722d22a6cf0f69fa008e63e2189a` |
| 原始素材 | 914 个 SVG，共 719,025 字节，核对日期为 2026-12-28 |

源码快照比正式版多出 `blood`、`mediawiki`、`wikitext` 三个扩展名和 `cloudflare.config.ts` 文件名的关联。本插件独立维护版本号。

## 同步图标

本节供维护者使用。准备 Python 3.9 或更高版本、Winc 和[上游发布页](https://github.com/material-extensions/vscode-material-icon-theme/releases/tag/v5.41.0)中的 VSIX（VS Code 扩展包）。同步工具从本地 VSIX 读取关联规则，使用仓库中已审核的图标。

**核对当前版本**时，将 `material-icon-theme-5.41.0.vsix` 放在仓库根目录（`plugins/` 和 `tools/` 的上级目录），在该目录运行以下命令。`--check` 只核对插件清单。

```sh
python3 tools/sync_icons.py material-icon-theme-5.41.0.vsix --check
winc plugin check plugins/winc-material-icon-theme
```

**跟进新版上游**时，按以下顺序更新。

1. 对照[源码快照](#上游版本)检查图标、关联规则和许可的变化，包括 VSIX 内生成的 SVG。
2. 在 `tools/sync_icons.py` 中更新 `VERSION` 和 `PACKAGE_SHA256`。上游许可变更时，先核对条款再更新 `LICENSE_SHA256`。正式版已包含的快照补充项应从 `EXTRA_FILES`、`EXTRA_EXTENSIONS` 和 `EXTRA_ICONS` 中移除。
3. 将已审核的素材放入 `plugins/winc-material-icon-theme/icons/`，按上游图标 ID 在 `tools/replacements.json` 中记录替代关系。替代路径相对于该图标目录。遇到素材缺失、摘要不符或规则冲突时，先处理报错。
4. 用对应版本的 VSIX 文件名替换上例中的文件名，去掉 `--check` 重新生成清单，再执行两条核对命令。同步更新版本表、[许可证](./LICENSE)和[更新日志](./CHANGELOG.md#简体中文)。

## 致谢与联系

感谢 **Material Extensions** 团队和 [Material Icon Theme](https://github.com/material-extensions/vscode-material-icon-theme) 的所有贡献者。你们长期维护的图标和文件关联规则，让我得以将这套主题移植到 Winc。

如果本插件中的任何内容侵犯了您的权益或超出了授权范围，请联系我（**chinring7**）并指出涉及的文件或图标。我会尽快删除相关内容。

## 许可与署名

插件代码与原创符号采用 **MIT 许可证**。第三方图标分别遵循各自的许可条款。[LICENSE](./LICENSE) 收录了上游版权声明、MIT 和 Apache 2.0 许可文本、图标来源及署名。

[Jenkins® 项目](https://jenkins.io/)的原始图标由 Frontside 创作，采用 [CC BY-SA 3.0（署名—相同方式共享）](https://creativecommons.org/licenses/by-sa/3.0/) 许可。

Jenkins® is a registered trademark of LF Charities Inc.

[返回顶部](#winc-material-icon-theme) · [English](./README.en.md)
