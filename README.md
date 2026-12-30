# Winc Material Icon Theme

[中文使用说明](./plugins/winc-material-icon-theme/README.md) · [English](./plugins/winc-material-icon-theme/README.en.md) · [更新日志](./plugins/winc-material-icon-theme/CHANGELOG.md) · [许可证](./LICENSE)

这是 [Material Icon Theme](https://github.com/material-extensions/vscode-material-icon-theme) 的 [Winc](https://winc.si/) 独立移植版，为文件树、编辑器标签页、快速打开、搜索结果和 Git 列表提供文件图标。支持 **Winc 0.4.0 及以上版本**，适用于 macOS、Linux 和 Windows。

当前版本启用 **493 个图标**，覆盖 2,007 个完整文件名和 1,392 个扩展名。Winc 优先匹配完整文件名，再按最长的扩展名匹配。[查看更多示例](./plugins/winc-material-icon-theme/README.md#图标预览)

| 源文件 | 配置与构建 | 文档 |
| --- | --- | --- |
| <img src="./plugins/winc-material-icon-theme/icons/rust.svg" width="20" height="20" alt=""> `main.rs` | <img src="./plugins/winc-material-icon-theme/icons/neutral/file-JS-green.svg" width="20" height="20" alt=""> `package.json` | <img src="./plugins/winc-material-icon-theme/icons/readme.svg" width="20" height="20" alt=""> `README.md` |
| <img src="./plugins/winc-material-icon-theme/icons/python.svg" width="20" height="20" alt=""> `app.py` | <img src="./plugins/winc-material-icon-theme/icons/container.clone.svg" width="20" height="20" alt=""> `Dockerfile` | <img src="./plugins/winc-material-icon-theme/icons/license.svg" width="20" height="20" alt=""> `LICENSE` |

## 安装

1. 在 Winc 的 **Settings → Modules**（设置 → 模块）中启用 **Plugins**（插件）。
2. 打开 **Settings → Plugins → Add Plugin**（设置 → 插件 → 添加插件），根据文件来源选择安装方式。
   - **Install from Git URL**（从 Git 地址安装）　粘贴本仓库的 Git 地址。Winc 会从默认分支检查更新。
   - **Choose ZIP Archive**（选择 ZIP 压缩包）　选择打包好的插件或从 GitHub 下载的源码 ZIP。
   - **Load Development Plugin**（加载开发插件）　选择 [`plugins/winc-material-icon-theme/`](./plugins/winc-material-icon-theme/) 文件夹，里面直接包含 [`plugin.json`](./plugins/winc-material-icon-theme/plugin.json)。
3. 在 **Installed**（已安装）中启用 **Winc Material Icon Theme**，打开项目后即可查看文件图标。

## 校验与打包

在仓库根目录运行以下 [Winc 命令](https://winc.si/zh-cn/manual/command-line/)。第一条检查插件清单和资源，第二条将插件目录打包成可安装的 ZIP 文件。

```sh
winc plugin check plugins/winc-material-icon-theme
winc plugin pack plugins/winc-material-icon-theme -o winc-material-icon-theme-0.2.0.zip
```

## 同步上游图标

维护者可使用 Python 3.9 或更高版本运行 [`tools/sync_icons.py`](./tools/sync_icons.py)。将[上游 v5.41.0 发布页](https://github.com/material-extensions/vscode-material-icon-theme/releases/tag/v5.41.0)中的 `material-icon-theme-5.41.0.vsix` 放到仓库根目录，在该目录运行以下命令核对文件关联。

```sh
python3 tools/sync_icons.py material-icon-theme-5.41.0.vsix --check
```

脚本从 [`tools/replacements.json`](./tools/replacements.json) 读取替代规则，并在插件的 [`icons/`](./plugins/winc-material-icon-theme/icons/) 目录中校验图标。去掉 `--check` 后，脚本会在关联规则有变化时更新插件清单。升级上游版本前请阅读[同步步骤](./plugins/winc-material-icon-theme/README.md#同步图标)。

## 致谢与许可

感谢 **Material Extensions** 团队和 [Material Icon Theme](https://github.com/material-extensions/vscode-material-icon-theme) 的所有贡献者维护这些图标和文件关联规则。

插件代码、维护工具和原创图标采用 [MIT 许可证](./LICENSE)。第三方图标遵循各自的许可条款，详见[图标来源、版权声明与第三方许可](./plugins/winc-material-icon-theme/LICENSE)。

如果本项目中的任何内容侵犯了您的权益或超出了授权范围，请联系我（**chinring7**）并指出涉及的文件或图标。我会尽快删除相关内容。
